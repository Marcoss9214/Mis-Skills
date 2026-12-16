"""Rehace el paquete de Colab para la T4 gratuita: solo imágenes + voz (español) + música.
Quita los trabajos de video LTX (no caben en Colab gratis) y resuelve el codificador de texto
de FLUX.2 Klein en tiempo de ejecución desde Hugging Face.
Uso: python3 build_free_bundle.py <carpeta del paquete generado por direct.py package>"""
import base64, io, json, os, re, shutil, sys, zipfile

SK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".claude", "skills", "google-colab-runner", "scripts")
sys.path.insert(0, SK)
import notebook  # noqa: E402

b = os.path.abspath(sys.argv[1]); name = os.path.basename(b)
jobs = json.load(open(f"{b}/jobs.json")); models = json.load(open(f"{b}/models.json"))
t = jobs["tiers"]["draft"]
for j in [j for j in t["jobs"] if j["kind"] == "video"]:
    os.remove(f"{b}/{j['workflow']}")
t["jobs"] = [j for j in t["jobs"] if j["kind"] != "video"]
t["notes"].append("Colab gratis: sin video LTX; el montaje con movimiento se hace aparte con ffmpeg")
keep = {"flux-2-klein-4b-fp8.safetensors", "flux2-vae.safetensors", "qwen_3_4b_fp8_mixed.safetensors",
        "acestep_v1.5_xl_turbo_bf16.safetensors", "ace_1.5_vae.safetensors", "qwen_0.6b_ace15.safetensors", "qwen_4b_ace15.safetensors"}
t["models"] = sorted(keep & set(t["models"]))
models["files"] = {k: v for k, v in models["files"].items() if k in keep}
models["files"]["qwen_3_4b_fp8_mixed.safetensors"].update(
    {"resolve": {"repos": ["Comfy-Org/Flux-2-Klein-4B", "Comfy-Org/flux2-klein", "Comfy-Org/z_image_turbo"], "prefix": "qwen_3_4b"},
     "license": "Apache-2.0 (Qwen3 4B; confirm on the model card)"})

# Voz: español, sin voz de referencia (voz propia del modelo), recorte a la longitud del texto
vo = f"{b}/workflows/draft/voiceover.api.json"; g = json.load(open(vo))
g["1"]["inputs"]["language"] = "Spanish (es)"; g["1"]["inputs"].pop("audio_prompt", None); g.pop("2", None)
g["1"]["inputs"]["exaggeration"] = 0.4
g["5"]["inputs"]["duration"] = round(min(40, 2 + 0.12 * len(g["1"]["inputs"]["text"])), 1)
json.dump(g, open(vo, "w"), indent=1)

tot = sum(v.get("bytes") or 0 for v in models["files"].values())
t["estimate"]["download_gb"] = round(tot / 1e9, 1)
json.dump(jobs, open(f"{b}/jobs.json", "w"), indent=1); json.dump(models, open(f"{b}/models.json", "w"), indent=1)

lock = json.load(open(f"{b}/nodes.lock.json"))
lock["packs"] = {u: s for u, s in lock["packs"].items() if "GGUF" not in u}  # GGUF solo lo usaba el video LTX
json.dump(lock, open(f"{b}/nodes.lock.json", "w"), indent=1)
buf = io.BytesIO()
with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, fs in os.walk(b):
        for f in fs:
            rel = os.path.relpath(os.path.join(root, f), b)
            if rel.startswith("assets") or rel.endswith(".ipynb") or rel == "README.md": continue
            zf.write(os.path.join(root, f), rel)
m = json.load(open(f"{b}/manifest.json"))
nb = notebook.build(m, jobs["tiers"], lock, models["files"], base64.b64encode(buf.getvalue()).decode())

RESOLVE = '''
def _resolve(e):
    """Busca en Hugging Face un archivo cuyo nombre empiece por e['resolve']['prefix']."""
    r = e.get("resolve")
    if not r: return None
    hdr = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else {}
    for repo in r["repos"]:
        try:
            req = urllib.request.Request(f"https://huggingface.co/api/models/{repo}/tree/main?recursive=1", headers=hdr)
            files = [x["path"] for x in json.load(urllib.request.urlopen(req, timeout=60)) if x.get("type") == "file"]
        except Exception as ex:
            print("  resolve", repo, "->", type(ex).__name__); continue
        c = sorted((p for p in files if p.split("/")[-1].startswith(r["prefix"]) and p.endswith(".safetensors")),
                   key=lambda p: ("fp8" not in p, len(p)))
        if c:
            print("  resolved ->", repo, c[0]); return f"https://huggingface.co/{repo}/resolve/main/{c[0]}"
    return None
'''
for c in nb["cells"]:
    s = "".join(c["source"])
    if "#@title 5." in s:
        s = s.replace("need = JOBS", RESOLVE + "need = JOBS", 1)
        s = s.replace('if not e.get("url"): skipped.append(f); continue',
                      'if not e.get("url"): e["url"] = _resolve(e)\n    if not e.get("url"): skipped.append(f); continue', 1)
        assert "_resolve(e)" in s
        c["source"] = s.splitlines(True)
    if "#@title 1." in s:
        c["source"] = s.replace('OUTPUT = "drive"', 'OUTPUT = "zip"').splitlines(True)
nb["cells"][0]["source"] = ("# Gato astronauta en la Luna — Colab gratis (GPU T4)\n\n"
    "Genera **4 imágenes, la voz en español y la música**. Pasos: Entorno de ejecución > Cambiar tipo > **T4 GPU**; "
    "añade el secreto `HF_TOKEN` (icono de la llave); luego **Entorno de ejecución > Ejecutar todo**. "
    "Al final se descarga `" + name + "-outputs.zip`: súbelo al chat de Claude.\n\n---\n\n").splitlines(True) + nb["cells"][0]["source"]
json.dump(nb, open(f"{b}/{m['id']}.ipynb", "w"), indent=1)
print(json.dumps({"jobs": [j["id"] for j in t["jobs"]], "models": t["models"], "download_gb": t["estimate"]["download_gb"]}, indent=1))
