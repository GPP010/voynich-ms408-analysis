# Resumen final — Investigación del Manuscrito Voynich (MS 408)

**Estado:** Cerrado y ordenado tras **31 secciones** de análisis reproducible (23–24 de diciembre de 2026).  
**Base técnica completa:** [informe_voynich.md](informe_voynich.md) (3.015 líneas, con todos los protocolos sellados en `protocolos/` y las 48 gráficas en `figuras/`).

---

## Conclusión principal en tres frases

1. **No hay traducción demostrada ni prueba directa de mensaje (`H7` sigue abierta):** no aparece relación gruesa entre el texto y los dibujos analizados, ni frases con orden propio tras quitar palabras partidas, ni suficiente longitud para detectar cadenas de 3 palabras entre manos.
2. **Tampoco un generador local sencillo sin mensaje lo explica todo:** en la prueba cruzada entre la mano 2 y la mano 3 (sección 29), **ambas comparten familias (`+6,7`) y parejas concretas de palabras (`+3,5`)** que ningún modelo sin mensaje probado (`0/24`) reproduce.
3. **Lo más sólido del proyecto es el mapa de reglas mecánicas y de renglón del manuscrito:** espacios físicos medidos sobre 20 folios reales de Yale, márgenes diferenciados, corte de enlaces y rimas en cada renglón, memoria corta a 1–2 palabras y el papel del par `e+d`.

---

## 1. Qué quedó **firme** o **replicado**

| Hallazgo | Evidencia principal | Secciones |
|---|---|---|
| **No es sustitución letra a letra** de latín, italiano, español ni inglés medio | Validado contra cifras reales de control; en Voynich la clave no es estable (1/18 latín, 7/18 italiano) y falla la prueba global | 3, 4, 13 |
| **`d-` inicial de `daiin`/`aiin` depende del signo anterior** (estilo `e/ed` italiano, `a/ab` latín) | Elimina el **46 %** de la incertidumbre solo con la unión (frente al 42 % italiano y 40 % latín; −2 % homófonos al azar) | 7 |
| **El ancho físico del espacio depende de la letra siguiente** (`y|k` y `y|l` más estrechos que `y|o`) | **Replicado con prerregistro** en 12 folios nuevos de Yale (`y|k` −0,63, `y|l` −0,32, `y|a` −0,23 frente a `y|o`), también en la franja central | 9–12 |
| **Los espacios no son aleatorios** (6–8 % débiles/dudosos) | Predicción de espacios del 76–83 %; las uniones dentro y fuera se parecen más al italiano por sílabas (0,60–0,69 frente a 0,50) que a prosa normal (0,08–0,20) | 8, 10 |
| **El renglón es una unidad independiente** (enlaces, repeticiones cercanas y rimas mueren al saltar de renglón) | Enlace: `1,41` dudoso → `1,01` interior → `0,28` dibujo → **`0,01` salto de renglón**; rimas: `+24 % → −19 %` (A) y `+20 % → −7 %` (B), frente a `+40 %` continuo en latín | 22, 26, 28 |
| **Reglas propias en los márgenes y cortes** | `y-, t-` ante `ch-/sh-` son exclusivas del borde izquierdo de página (`×7–11,5` frente a `×0,6–0,7` en etiquetas/dibujos); `-m` domina el fin de renglón (`19,3 + 0,2 = 19,5` frente a `7,7 + 11,8 = 19,5` con `-ly/-ldy` en mano 2) | 18–22 |
| **El enlace dentro del renglón cae con el ancho del hueco en B** | De `1,10/1,16` (estrecho/medio) a `0,61` (muy ancho), 0/500 permutaciones; indicio (×6) de que se debe a parejas habituales escritas más juntas, no a la distancia física | 23–24 |
| **Parejas compartidas entre manos 2 y 3** | Familias **`+6,7` (`p = 0,0025`)** y parejas concretas **`+3,5` (`p = 0,0005`)**; `0/24` textos sin mensaje pasan (`S1`, Timm y `S2` desordenado). Sentido: `+1,7` (`p = 0,036`, no llega al corte estricto) | 29 |
| **El cambio entre bloques ocurre en las piezas, no en palabras enteras** | En Currier A (`O–S`), incluso la Botánica (`f87, f90, f96`) adopta piezas tipo Farmacéutica y baja `d-` (×3); el par **`e+d`** actúa como interruptor entre A y B | 14–18 |

---

## 2. Qué quedó **descartado** o **muy debilitado**

- **B como reescritura fija palabra por palabra de A (`H3b`):** refutada para las reglas probadas (sección 6).
- **Espacios puestos al azar (`H11`):** refutada (sección 8).
- **Texto sin vocales en latín/italiano (40 variantes):** ninguna supera las huellas 1, 2 y 4 (sección 13).
- **Sílabas puras y rejilla de piezas independientes (también por secciones):** descartadas (secciones 13–14).
- **Cifra *Naibbe* publicada (Greshko 2025) y con tablas por página:** no reproduce ni los efectos de margen/enlace, ni las palabras nuevas (`24,5` bits frente a `17,6` de Piezas), ni la agrupación por página (fija), ni la falta de orden de las parejas (por página) (secciones 13–14, 21, 25–26).
- **`-ol`/`-edy` como concordancia gramatical (`H9`):** debilitada; el contexto y el corte de rimas en el renglón van en contra (secciones 7, 18, 28).
- **Rótulos de recipientes como nombres exclusivos (`H6`):** debilitada; no son más raros que los de plantas ni que los de Astronomía/Zodíaco (sección 14).
- **Correlación gruesa con las ilustraciones probadas:**
  - Texto corrido de plantas repetidas Farmacéutica ↔ Botánica: negativo (`p = 0,98` firmes; `0,64` todas) (sección 26).
  - Color del agua en Balnearia (19 páginas): **descartada** al nivel medido (`p = 0,88`) (sección 30).
  - Anillo interior/exterior del Zodíaco (293 rótulos): **descartada** al nivel medido (`p = 0,086`; `0,26` a igual longitud) (sección 30).
  - Ninfa con tocado (exploratoria, 239 rótulos): sin señal (`p = 0,29`) (sección 30).
- **Cadenas de 3 palabras de mano 2 a mano 3:** **no medible** con la longitud real del Voynich (`5/20` en `S2`, `9/20` en *Celso cifrado*; haría falta más del doble de texto) (sección 31).

---

## 3. Estado final de las hipótesis (`H1`–`H17`)

| Estado | Hipótesis |
|---|---|
| **Alta / confirmadas** | `H1` (no sustitución simple), `H8` (`d-` de `daiin` según signo anterior), `H12` (ancho del espacio según letra siguiente), `H16` (renglón como unidad en B; media en A) |
| **Media-alta** | `H3` (A y B mismo sistema), `H5` (`-m` como abreviatura de margen), `H14` (`e+d` como interruptor), `H15` (reglas de margen), `H17` (enlace más débil en huecos anchos en B) |
| **Media** | `H2` (cada palabra codifica poco), `H4` (`p`/`f` en primera línea), `H10` (espacios firmes y débiles), `H13` (pesos por bloques en A) |
| **Baja / descartadas** | `H3b` (B = A reescrito fijo), `H6` (rótulos de recipientes específicos), `H9` (`-ol`/`-edy` gramatical), `H11` (espacios al azar) |
| **Abierta** | **`H7` (si el texto tiene mensaje o no)** |

---

## 4. Gráficas clave para ver todo de un vistazo

- Espacios físicos en Yale: [huecos_por_pareja.png](figuras/huecos_por_pareja.png) · [contrastes_letra_siguiente.png](figuras/contrastes_letra_siguiente.png) · [mapa_y_letra_siguiente.png](figuras/mapa_y_letra_siguiente.png)
- Bloques `A–G`, `O–S`, `B` y `e+d`: [deriva_o_salto.png](figuras/deriva_o_salto.png) · [piezas_o_palabras_15.png](figuras/piezas_o_palabras_15.png) · [escala_ab.png](figuras/escala_ab.png) · [escala_habitos.png](figuras/escala_habitos.png)
- Márgenes y cortes de renglón: [regla_cierre.png](figuras/regla_cierre.png) · [margen_y_dibujo.png](figuras/margen_y_dibujo.png) · [zonas_virgenes.png](figuras/zonas_virgenes.png) · [enlace_renglones.png](figuras/enlace_renglones.png) · [rimas_salto.png](figuras/rimas_salto.png)
- Largo alcance, palabras nuevas y duelo `S1`/`S2`: [palabras_nuevas.png](figuras/palabras_nuevas.png) · [mapa_largo_alcance.png](figuras/mapa_largo_alcance.png) · [orden_parejas.png](figuras/orden_parejas.png) · [pico_desglose.png](figuras/pico_desglose.png) · [duelo_mapa.png](figuras/duelo_mapa.png) · [pregunta_sin_parecido.png](figuras/pregunta_sin_parecido.png)
- Parejas entre manos, dibujos y potencia de tríos: [manos_cruzadas.png](figuras/manos_cruzadas.png) · [texto_y_dibujos.png](figuras/texto_y_dibujos.png) · [tres_palabras.png](figuras/tres_palabras.png)

---

## 5. Por dónde retomar el proyecto si se reabre

1. **Sección 32 (rápida, cero descargas):** añadir a `S1` una regla sencilla de vecindad entre familias aprendida en una sola mano y comprobar si iguala las **parejas concretas** entre la mano 2 y la mano 3 (sección 29).
2. **Frentes completamente nuevos (sin repetir `S1` vs `S2`):**
   - **Morfología botánica a gran escala (60–100+ folios):** color de flor, tipo de raíz y margen de hoja etiquetados a ciegas, con mucha más potencia que las 19 páginas de Balnearia.
   - **Otras familias de lenguas:** aglutinantes (turco, húngaro, finés), semíticas (hebreo, árabe) o eslavas, usando ya los filtros limpios del proyecto.
   - **Otros sistemas históricos:** taquigrafía medieval (notas tironianas), cifrados silábicos distintos de *Naibbe* y análisis de diagramas/rosetas.
   - **Visión por computador sobre los 200+ folios de Yale:** raspaduras, correcciones, tintas y errores de copia.
3. **Revisión externa:** el material está listo para empaquetar en GitHub o compartir en *voynich.ninja* para contrastar qué hallazgos (en especial las mediciones físicas en Yale, el relevo `-m`/`-ly/-ldy`, el corte de rimas/enlaces y las pruebas contra *Naibbe* 2025) son nuevos en la literatura.
