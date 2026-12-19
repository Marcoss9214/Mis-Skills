# Recon map: Influence AI (Android, también iOS)

Alcance: fiel a la original. Análisis de conversaciones (banderas rojas, tácticas de manipulación,
perfil de personalidad y patrones ocultos, dinámica de poder, riesgo de conflicto), sugerencias de
respuesta, consejos de influencia y persuasión, Relationship Tracker, coach y paywall. Misma estética
y tono "dark psychology" con marca propia. Única excepción: no se generan puntos débiles ni tácticas
para manipular o controlar a una persona concreta (ver Fuera de alcance).
Para: un producto propio para vender (app móvil de suscripción).
Fecha: 2026-12-19

> Recon hecho **solo con fuentes públicas** (fichas de tiendas, buscadores, webs de descarga).
> No se pudo abrir Google Play ni el App Store directamente desde este entorno, así que no hay
> capturas en `screens/` y las pantallas son **inferidas** de las descripciones. Para subir la
> confianza: recorre la app tú con tu propia cuenta y guarda capturas en `replica/screens/`.

## Fuentes

| # | fuente | URL | notas |
| --- | --- | --- | --- |
| 1 | Google Play | https://play.google.com/store/apps/details?id=com.influence.influence_ai | ~4.4★, ~3k reseñas, 10K+ descargas, categoría Lifestyle, compras in-app; datos recogidos: info personal, mensajes y 3 más; "no cifrados en tránsito" |
| 2 | App Store (US) | https://apps.apple.com/us/app/influence-ai/id6743999780 | desarrollador Jace Inglis; precios de suscripción; menciona Relationship Tracker, análisis de conversaciones, consejo personalizado |
| 3 | App Store (DO) | https://apps.apple.com/do/app/influence-ai/id6743999780 | ficha más antigua con planes mensual y trimestral |
| 4 | App Store (RU, iPad) | https://apps.apple.com/us/app/influence-ai/id6743999780?l=ru&platform=ipad | reseñas críticas ("va a arruinar tu relación", "no es IA de verdad") |
| 5 | AppBrain | https://www.appbrain.com/app/influence-ai/com.influence.influence_ai | ~37k instalaciones; desarrollador activo desde 2025, una sola app |
| 6 | APKPure | https://apkpure.net/influence-ai/com.influence.influence_ai | versión más reciente vista 1.32.0 (2026-07-09); historial de versiones |
| 7 | Softonic | https://influence-ai.en.softonic.com/android | "responder con precisión en distintas situaciones" (sugerencias de respuesta) |
| 8 | Google Sites del desarrollador | https://sites.google.com/view/influence-ai/home | la app necesita historial de mensajes y perfiles de la pareja; usa el feedback para mejorar recomendaciones |
| 9 | AppGoblin | https://appgoblin.info/apps/6743999780 | estimación ~11k instalaciones iOS, < 10k USD/mes |
| 10 | tu propia cuenta | — | **pendiente**: la fuente más valiosa, la recorres tú |

Términos: la política de privacidad y los términos están en influenceaiapp.com (enlazados desde la
ficha). No se pudieron leer. Si creas una cuenta para estudiarla, lee si prohíben usarla para crear
un producto competidor; si lo prohíben, nos quedamos solo con fuentes públicas.

## Núcleo (core loop)

El usuario pega una conversación con alguien (pareja, ex, jefe, familiar), la IA la analiza y le
devuelve un informe con banderas rojas, tácticas de manipulación, patrones de personalidad y qué
responder. Lo que se paga es el análisis ilimitado + el seguimiento de la relación.

## Pantallas (inferidas, confianza baja-media)

| ID | pantalla | cómo se llega | propósito | componentes clave | estados |
| --- | --- | --- | --- | --- | --- |
| S01 | Onboarding / quiz | primer arranque | explicar la propuesta, preguntar objetivo (pareja, ex, trabajo...) | carrusel, opciones de selección, progreso | — |
| S02 | Paywall | tras onboarding y al tocar funciones premium | vender la suscripción | tarjetas de plan (semanal/anual), botón comprar, restaurar, legales | cargando, error de compra, ya suscrito |
| S03 | Inicio / lista de personas | pestaña principal | ver las relaciones seguidas | lista de tarjetas de persona, botón "+", último análisis | vacío, lleno |
| S04 | Crear persona | "+" en S03 | dar de alta a alguien a seguir | nombre, tipo de relación, notas | validación |
| S05 | Nuevo análisis (entrada) | botón principal / dentro de una persona | introducir la conversación | área de texto para pegar, subir capturas (OCR) *(sin confirmar)*, quién es quién | vacío, texto demasiado corto, procesando |
| S06 | Informe de análisis | tras S05 | el resultado | resumen, banderas rojas, tácticas detectadas con cita, perfil de personalidad, mapa de dinámica de poder, riesgo de conflicto, consejos de influencia, puntuación | cargando, lleno, error IA, bloqueado por paywall |
| S07 | Sugerencias de respuesta | desde S06 | qué contestar | 2-3 respuestas con tono, copiar, regenerar | cargando, lleno |
| S08 | Detalle de persona / Relationship Tracker | tocar persona en S03 | evolución en el tiempo | línea de tiempo de análisis, gráfico de tendencia emocional, patrones recurrentes | 1 análisis, varios |
| S09 | Chat con el "coach" | pestaña o desde S06 | preguntas libres sobre la situación | chat, mensajes, sugerencias rápidas | vacío, escribiendo, error |
| S10 | Ajustes / cuenta | pestaña | cuenta, suscripción, privacidad | gestionar suscripción, borrar datos, legales, soporte | — |

## Flujos

```
F01 Analizar una conversación (núcleo)
    S03 -> S05 (pegar texto) -> S06 informe -> S07 respuestas
    clics camino feliz: ~4 (abrir, pegar, analizar, ver respuesta)
    edge: texto muy corto, idioma distinto, quién es quién ambiguo, captura ilegible,
          contenido de crisis (violencia, autolesión) -> mostrar recursos de ayuda, no "estrategia"

F02 Primer uso hasta pagar
    S01 quiz -> S02 paywall -> compra -> S03
    edge: compra cancelada, restaurar compra, ya suscrito en otro dispositivo

F03 Seguir una relación en el tiempo
    S03 "+" -> S04 -> S05 -> S06 -> S08 (se acumulan análisis)
    edge: borrar persona y todos sus análisis

F04 Preguntar al coach
    S06 -> S09 chat -> respuesta
    edge: límite de mensajes del plan, pregunta fuera de tema

F05 Gestionar privacidad y suscripción
    S10 -> borrar todos mis datos / gestionar suscripción
    edge: borrar cuenta con suscripción activa
```

## Componentes

| componente | variantes | estados | usado en |
| --- | --- | --- | --- |
| Botón | primario, secundario, ghost, peligro | normal, pulsado, deshabilitado, cargando | todas |
| Tarjeta de persona | — | con/sin análisis | S03 |
| Tarjeta de plan | destacado, normal | seleccionado | S02 |
| Área de texto grande | — | vacío, lleno, error | S05 |
| Subida de imagen | — | vacío, subiendo, error | S05 |
| Chip de bandera roja / táctica | severidad baja/media/alta | expandido/colapsado | S06, S08 |
| Indicador de puntuación (gauge) | — | — | S06 |
| Tarjeta de respuesta sugerida | por tono | copiado | S07 |
| Gráfico de tendencia | — | 1 punto, varios | S08 |
| Burbuja de chat | usuario, IA | escribiendo | S09 |
| Skeleton / loader de análisis | — | — | S06, S07, S09 |
| Barra de pestañas | — | activa | global |

## Modelo de datos inferido

```
User          id, email, created_at, goal (pareja|ex|trabajo|familia|otro), locale
              evidencia: quiz de onboarding (S01), cuentas en ficha de Play
              confianza: media

Subscription  id, user_id, plan (weekly|monthly|quarterly|yearly|yearly_full), store (play|app_store),
              status, renews_at
              evidencia: precios en App Store US y DO
              confianza: alta

Person        id, user_id, name, relationship_type, notes, created_at
              evidencia: "Relationship Tracker", "partner profiles" (Google Sites)
              confianza: media

Analysis      id, user_id, person_id?, input_text, input_images[], created_at,
              summary, red_flags (json), tactics (json: name, quote, severity),
              patterns (json), conflict_risk (0-100), model_version
              evidencia: descripción de la ficha (red flags, manipulación, patrones, predicción de conflicto)
              confianza: media (campos exactos: suposición)

Reply         id, analysis_id, text, tone
              evidencia: Softonic "responder con precisión"; App Store "personalized advice"
              confianza: media

CoachMessage  id, user_id, person_id?, role (user|assistant), content, created_at
              evidencia: "personalized advice"
              confianza: suposición

Feedback      id, analysis_id, rating, comment
              evidencia: Google Sites "behavioral feedback is used to improve recommendations"
              confianza: suposición
```

Relaciones: User 1-n Person, User 1-n Analysis, Person 1-n Analysis, Analysis 1-n Reply,
User 1-1 Subscription, Analysis 1-n Feedback.

## Matriz de funciones

Ver `features.csv`. Must: 11, should: 10, could: 3, skip: 4.

## Fuera de alcance (no se puede o no se debe clonar)

- **Explotar los "puntos débiles psicológicos" de una persona concreta y darle tácticas para controlarla.**
  Es lo único que no se reconstruye: sería una herramienta de manipulación (sobre todo de parejas).
  El resto del posicionamiento se mantiene: perfil psicológico, dinámica de poder descriptiva y consejos
  de influencia y persuasión legítimos (negociación, encuadre, asertividad) para que el usuario consiga
  lo que quiere.
- **Su marca, nombre, textos, iconos e ilustraciones.** Se reescribe todo (lo hace `/replica-brand`).
- **Sus prompts y modelos internos.** Se escriben prompts propios.
- **Sus datos de usuarios y feedback acumulado.**

Riesgos que hay que diseñar desde el principio (no son opcionales en esta categoría):
- Las conversaciones contienen mensajes de **terceros que no han dado permiso**. Minimizar: no guardar
  el texto original por defecto, cifrar lo que se guarde, borrado en un toque, y no usarlo para entrenar.
  La original declara en Play que sus datos no van cifrados: hacerlo bien es un argumento de venta.
- Contenido de **violencia, abuso o autolesión** en la conversación: el informe debe mostrar recursos
  de ayuda en lugar de "estrategia".
- Las quejas más repetidas son de **cobros** (cargos tras un día, sin opción gratis): prueba gratis
  clara y cancelación fácil.

## Tamaño

Pantallas 10, flujos 5, entidades 7. Partes difíciles: (1) calidad y consistencia del análisis con
LLM (prompts, salida JSON estructurada, idiomas), (2) suscripciones in-app en Play y App Store
(RevenueCat o similar), (3) privacidad y seguridad de datos sensibles de terceros. Extra si se
confirma: OCR de capturas de chat. Tamaño: **M** (unas semanas) para Android + iOS con Flutter o
React Native.
