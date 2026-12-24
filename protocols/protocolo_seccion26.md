# Protocolo sellado, sección 26: plantas repetidas, orden y pico a 1–2 palabras

Sellado **antes** de puntuar ninguna pareja publicada, de medir el orden en el texto no usado y de descomponer el pico. No se descargan imágenes ni ficheros: las parejas se han leído en páginas web públicas.

## Parte 1. Plantas repetidas entre Botánica y Farmacéutica
**Fuente.** Las descripciones de página de voynich.nu (cuadernos 1 a 8, 15, 17 y 19). Las parejas y su grado de certeza son suyos; no he añadido ni quitado ninguna mirando dibujos o texto. La transliteración ZL3b anota aparte quién vio cada una. Lista completa en `plantas26.py`.
- **Firmes (9):** «appears to be the same plant». f1v–f102r1, f18v–f102r2, f19r–f102v1, f23r–f102r2, f32v–f102r2, f37v–f102r1, f47v–f102r2 (Currier A, mano 1) y f48r–f89v2, f48v–f89v2 (Botánica B, mano 5).
- **Dudosas (27):** «shows some similarity», «somewhat similar» o «similar» (Petersen).

**Control.** Solo entran parejas con los dos lados en A y mano 1: **7 firmes** y 27 en total. Cada página de Botánica se compara con otras de su mismo bloque (A–G u O–S), mano y variedad. Ninguna pareja publicada sirve como azar. f48r y f48v son de otra variedad y otra mano: solo informan.

**Medidas.** (a) Palabras de los párrafos compartidas por las dos páginas, con más peso para las raras, descontando el largo y el parecido de signos de las páginas. (b) El rótulo del fragmento frente a la palabra más parecida de la página de Botánica. Solo tienen rótulo asignable 3 firmes (f18v, f19r, f23r) y 8 en total. Los dos de f102r2 se asignan a la tercera fila por ir al final de la página.

**Potencia, sin tocar las parejas publicadas (`r130.txt`, p ≤ 0,025):**

| Si hubiera… | 7 firmes | 27 |
|---|---|---|
| 1 palabra propia compartida por planta | 18 % | 49 % |
| 2 palabras | 57 % | 95 % |
| 3 palabras | 81 % | 100 % |
| Celso o recetario, con 15 palabras seguidas sobre cada planta | 5–6 % | 11–19 % |
| Rótulo = palabra de la página, en la mitad de los casos | 72 % (3) | 98 % (8) |

**Un «no se ve» no descartaría prosa normal sobre la planta.** Sí pesaría contra rótulos que nombren la planta con una palabra de su página.

**Decisión.** Cuatro pruebas (páginas y rótulos; firmes y todas), corrección de Holm. **PARECIDO DE CONTENIDO** si alguna la supera; **INDICIO** si alguna tiene p ≤ 0,05 sin corregir; **NO SE VE** si no. Informan: palabras a un signo (con muy poca potencia), sin descontar signos, mismo cuaderno, quitar cada pareja, puesto de cada pareja.

**Fuga.** Al ensayar el programa se imprimieron los rótulos de f48r y f48v con sus páginas (no coinciden). No cuentan para la decisión.

## Parte 2. ¿Tienen orden propio las parejas repetidas?
**Medida.** Cuántas veces más se repite una pareja en su orden que en el inverso (log2, descontando palabras de la página y enlace de letras). Se quitan las parejas que, juntas en cualquiera de los dos órdenes, forman una palabra existente, y las que llevan un trozo de un solo signo. **Cambio frente a la 25:** allí solo se miraba un orden, lo que podía sesgar el resultado.

**Muestras.** A y B ya se vieron: ahí solo se comprueba que el cambio no altera nada. **La confirmación es U:** los párrafos de Currier B que no entraron en las secciones 24 y 25 (unas 4000 palabras: Botánica de las manos 3 y 5, f66, f76r, f85–f86, f115r). En A no queda texto suficiente sin usar.

**Decisión en cada muestra** (bandas de 16 textos, `r131.txt`): **SIN ORDEN PROPIO** si queda por debajo del 2,5 % inferior de los bloques cortos, con y sin tablas por página; **CON ORDEN PROPIO** si supera el 97,5 % de Piezas con costumbres de página; si no, **SIN DECIDIR**. El hallazgo queda **CONFIRMADO** solo si U sale sin orden propio.

## Parte 3. El pico a 1–2 palabras
**Medida 5 de la sección 25, partida por:** palabras seguidas o con una en medio; mismo renglón o cruzando un salto; palabras raras (2–3 veces), medias, frecuentes (por encima del tope); y palabras que difieren en un signo.

**Deciden** cuatro filas, por variedad: iguales seguidas, iguales con una en medio, raras y parecidas (las cuatro en el mismo renglón; las dos últimas, a 1–2 palabras). **«Más que las costumbres»** si supera a 0 con claridad (1,96 errores, quitando hojas) y al 97,5 % de Piezas con costumbres de página.
**El salto de renglón:** LO CORTA si renglón menos salto es claramente mayor que 0 y al cruzarlo no se superan las costumbres; LO CRUZA si al cruzarlo se superan con claridad; si no, SIN DECIDIR. Hay pocos casos y espero dudas.
Las palabras concretas se listan sin criterio.

**Predicciones mías:** parte 1, no se ve en páginas; parte 2, se confirma; parte 3, cuentan más las parecidas y las frecuentes que las raras.
