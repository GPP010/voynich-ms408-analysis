# Manuscrito Voynich (MS 408) — Análisis estructural y paleográfico reproducible

Investigación computacional, estadística y paleográfica del **Manuscrito Voynich** (Beinecke Rare Book & Manuscript Library, Yale, MS 408), estructurada en **31 secciones** con **prerregistros y protocolos sellados mediante SHA-256**, controles reales y replicaciones en hojas no vistas.

> **Empieza por aquí:** [RESUMEN_FINAL.md](RESUMEN_FINAL.md) (conclusiones ejecutivas, tabla de hipótesis `H1`–`H17`, qué se descartó y por dónde retomar).  
> **Informe técnico completo:** [informe_voynich.md](informe_voynich.md) (3.015 líneas, secciones 1–31).

## Hallazgos principales

- **Sin prueba directa de mensaje (`H7` abierta):** no aparece correlación gruesa con los dibujos evaluados (color del agua en Balnearia `p = 0,88`, anillo del Zodíaco `p = 0,086 / 0,26`, ninfa con tocado `p = 0,29`, texto corrido de plantas repetidas Farmacéutica ↔ Botánica `p = 0,98`), ni frases con orden propio tras quitar palabras partidas (`−0,12` A, `−0,08` B, `−0,71` B no usado), ni longitud suficiente para detectar cadenas de 3 palabras (`5/20` en `S2`, `9/20` en Celso cifrado).
- **Pero un generador local simple sin mensaje (`S1`) tampoco basta:** en la prueba cruzada **mano 2 ↔ mano 3** (sección 29), ambas comparten **familias (`+6,7`, `p = 0,0025`)** y **parejas concretas (`+3,5`, `p = 0,0005`)** que `0/24` textos sin mensaje reproducen (sentido `+1,7`, `p = 0,036`).
- **Espacios físicos en folios reales de Yale (`H12`):** replicado con prerregistro en 12 folios nuevos (`y|k` −0,63, `y|l` −0,32, `y|a` −0,23 frente a `y|o`), también midiendo solo la franja central del renglón.
- **El renglón como unidad (`H16`):** el enlace entre palabras cae de `1,41` (espacio dudoso) → `1,01` (interior) → `0,28` (dibujo) → **`0,01` (salto de renglón)**; las rimas caen de `+24 % → −19 %` (A) y `+20 % → −7 %` (B), frente a `+40 %` continuo en latín.
- **Reglas de margen y bloque (`H5`, `H14`, `H15`):** `y-, t-` ante `ch-/sh-` exclusivas del borde izquierdo de página (`×7–11,5` frente a `×0,6–0,7` en etiquetas/dibujos); relevo `-m` ↔ `-ly/-ldy` en mano 2 (`19,3 + 0,2 = 19,5` frente a `7,7 + 11,8 = 19,5`); interruptor `e+d` entre A y B.
- **Pruebas contra *Naibbe* (Greshko 2025):** ni la versión publicada ni con tablas por página reproducen simultáneamente las huellas locales, el orden de las parejas y las palabras nunca vistas (`24,5` bits frente a `17,6` del modelo de piezas).

## Figuras destacadas

| Espacios físicos en Yale | Reglas de margen y renglón | Mano 2 ↔ Mano 3 |
|---|---|---|
| ![Espacios por pareja](figuras/huecos_por_pareja.png) | ![Rimas al saltar de renglón](figuras/rimas_salto.png) | ![Manos cruzadas](figuras/manos_cruzadas.png) |

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `RESUMEN_FINAL.md` | Síntesis ejecutiva final del proyecto y tabla `H1`–`H17` |
| `informe_voynich.md` | Informe técnico completo (secciones 1–31) |
| `figuras/` | 48 gráficas PNG y recortes visuales de medición sobre folios de Yale |
| `protocolos/` | 47 archivos de prerregistros, protocolos sellados, notas y huellas `.sha256.txt` |
| `datos/` | Transliteración `ZL3b-n.txt`, textos de control (Celso, recetario s. XIV, Project Gutenberg), IDs de Yale y materiales de `seccion13/` |
| `analisis/` | 435 scripts Python, utilidades de sellado y salidas `r1.txt`–`r180.txt` |

> **Imágenes de Yale (no incluidas en el repo por peso):** los 28 folios JPEG de alta resolución usados en las secciones 9–12, 16 y 30 son de acceso público en el repositorio IIIF de Yale (`https://collections.library.yale.edu/iiif/2/<ID>/full/full/0/default.jpg`). Los IDs exactos están en `datos/yale_ids.txt` y en `protocolos/diseno_seccion30_fase1.md`.

> **Nota sobre `.sha256.txt` y reproducibilidad:** los scripts de `analisis/` y las huellas `.sha256.txt` asumen que los archivos de `protocolos/` estaban originalmente en la raíz del proyecto. Para verificar un sello o reejecutar un script de sellado, basta copiar temporalmente el archivo correspondiente de `protocolos/` a la raíz.

## Transparencia metodológica

Este proyecto se ha ejecutado en colaboración con sistemas de IA (diseño experimental, programación Python, análisis estadístico y redacción) bajo dirección y revisión humana. Todas las conclusiones distinguen explícitamente entre pruebas prerregistradas, análisis exploratorios, correcciones de errores propios y límites de potencia. **No se afirma ningún desciframiento del manuscrito.**

## Fuentes principales

- **Imágenes (MS 408):** Beinecke Rare Book & Manuscript Library, Yale — https://collections.library.yale.edu/catalog/2002046
- **Transliteración:** `ZL3b-n.txt` — https://www.voynich.nu/data/ZL3b-n.txt
- **Cifra *Naibbe*:** Greshko (2025), *Cryptologia* — https://github.com/greshko/naibbe-cipher
- **Autocita:** Timm — https://github.com/TorstenTimm/SelfCitationTextgenerator
- **Textos médicos/control:** Celso (*De medicina*, PerseusDL), *Libro della cucina del sec. XIV* (Gutenberg 33954) y Project Gutenberg (218, 1000, 2000, 2383)
