"""Monta el video final desde las salidas de Colab (sin GPU): movimiento de cámara sobre cada imagen,
fundidos, voz en off, música de fondo bajada y subtítulos quemados.
Uso: python3 make_film.py <outputs.zip o carpeta> <salida.mp4>"""
import glob, json, os, subprocess, sys, tempfile, zipfile

src, out = sys.argv[1], sys.argv[2]
here = os.path.dirname(os.path.abspath(__file__))
m = json.load(open(os.path.join(here, "manifest.json")))
if src.endswith(".zip"):
    d = tempfile.mkdtemp(); zipfile.ZipFile(src).extractall(d); src = d
def find(pat):
    f = sorted(glob.glob(os.path.join(src, "**", pat), recursive=True)); return f[0] if f else None
def dur(f):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))

shots = m["shots"]; X = 0.5; W, H, FPS = 1280, 720, 24
voice = find("voiceover/*.*"); music = find("music/*.*")
total = max(m["brief"]["length_s"], (dur(voice) + 1.5) if voice else 0)
seg = (total + X * (len(shots) - 1)) / len(shots)
moves = {"slow push-in": "zoom", "slow crane up": "up", "static locked-off": "drift"}
tmp = tempfile.mkdtemp(); clips = []
for i, s in enumerate(shots):
    img = find(f"{s['id']}_still/*.png") or find(f"{s['id']}_still/*.*")
    n = int(seg * FPS); mv = moves.get(s["camera"], "zoom")
    z = {"zoom": f"1+0.12*on/{n}", "up": "1.12", "drift": f"1.06+0.03*on/{n}"}[mv]
    y = {"zoom": "ih/2-(ih/zoom/2)", "up": f"(ih-ih/zoom)*(1-on/{n})", "drift": "ih/2-(ih/zoom/2)"}[mv]
    x = "iw/2-(iw/zoom/2)" if mv != "drift" else f"(iw-iw/zoom)*(0.3+0.4*on/{n})"
    c = os.path.join(tmp, f"{i}.mp4"); clips.append(c)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-i", img, "-vf",
        f"scale={W*2}:{H*2}:force_original_aspect_ratio=increase,crop={W*2}:{H*2},"
        f"zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={W}x{H}:fps={FPS},format=yuv420p",
        "-frames:v", str(n), "-c:v", "libx264", "-crf", "18", c], check=True)
# subtítulos: una frase por plano, repartidas en el tiempo de la voz
def ts(t): return f"{int(t//3600):02}:{int(t%3600//60):02}:{int(t%60):02},{int(t*1000%1000):03}"
lines = [s["narration"] for s in shots if s.get("narration")]
vlen = dur(voice) if voice else total; chars = sum(len(l) for l in lines); t = 0.3; srt = []
for k, l in enumerate(lines):
    d_ = (vlen - 0.3) * len(l) / chars; srt.append(f"{k+1}\n{ts(t)} --> {ts(t+d_)}\n{l}\n"); t += d_
srtf = os.path.join(tmp, "subs.srt"); open(srtf, "w").write("\n".join(srt))
open(os.path.splitext(out)[0] + ".srt", "w").write("\n".join(srt))
# cadena de fundidos
inp, fc, last, off = [], [], "0:v", 0.0
for c in clips: inp += ["-i", c]
for i in range(1, len(clips)):
    off += seg - X; o = f"v{i}"
    fc.append(f"[{last}][{i}:v]xfade=transition=fade:duration={X}:offset={off:.3f}[{o}]"); last = o
fc.append(f"[{last}]subtitles={srtf}:force_style='FontSize=22,Outline=2,MarginV=30'[vout]")
a = len(clips); amix = []
if voice: inp += ["-i", voice]; amix.append(f"[{a}:a]adelay=300|300,volume=1.6[vo]"); a += 1
if music: inp += ["-i", music]; amix.append(f"[{a}:a]volume=0.25,afade=t=out:st={total-1.5:.2f}:d=1.5[mu]")
if voice and music: amix.append("[vo][mu]amix=inputs=2:duration=longest:normalize=0[aout]")
elif voice or music: amix.append(("[vo]" if voice else "[mu]") + "anull[aout]")
cmd = ["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc + amix), "-map", "[vout]"]
if amix: cmd += ["-map", "[aout]", "-c:a", "aac", "-b:a", "192k"]
cmd += ["-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-t", f"{total:.2f}", "-movflags", "+faststart", out]
subprocess.run(cmd, check=True); print("ok:", out, f"{total:.1f}s")
