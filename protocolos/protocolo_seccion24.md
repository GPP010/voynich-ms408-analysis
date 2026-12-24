# Protocolo sellado, sección 24: tres reglas para Currier A y desempate de H17

Sellado **antes** de puntuar ningún reparto de hojas nuevo y **antes** de cruzar el enlace con el hueco previsto. No se descarga nada.

## Parte 1. El modelo
Todo se aprende en los pliegos de ajuste y se puntúa sobre moldes de pliegos reservados (tres partes).

- **a) Comienzo.** La clase de la primera palabra (29 clases, entre ellas `qo-` ante horca y `o-` sin horca) sale de su frecuencia, **aparte en el margen de la página y tras un dibujo**.
- **b) Cierre.** La última palabra se elige entera: clase de comienzo (`d-`, `ch-`/`sh-`, otra) × último signo. También aparte en el margen y ante un dibujo.
- **c) Uniones evitadas.** Si el modelo fabrica una pareja de signos más del doble de veces que el ajuste, se rechaza en proporción. Vale para `sd`, `rk`, `rt` y cualquier otra.
- **Añadida (no pedida):** en el enlace entre palabras, las casillas con pocos datos se encogen hacia lo que anuncian las uniones de dentro de palabra, no hacia cero.
- Las reglas valen igual para A y B. La fuerza del enlace es 1: no hay parámetro que ajustar.

**Desarrollado mirando el reparto de siempre (`r117.txt`).** Allí: base 8,28 a 8,43; a+b 8,68; a+b+añadida 8,83; con c, 8,68. Lo aprendido:
- El objetivo del comienzo en A (0,076) no lo alcanzan ni las palabras reales barajadas por sitio si se mezclan margen y dibujo (0,057). Al separarlos, 0,070.
- La regla c no ayudó en desarrollo. Se mantiene en el modelo principal porque es lo pedido, y se puntúa también sin ella.
- Espero que quede hueco en el comienzo en A: 0,056 a 0,063, con el límite en 0,064.

**Prueba:** 10 repartos de pliegos nuevos, 5 textos por reparto. Decide el modelo principal (a + b + c + añadida) frente al de la sección 22.
- **MEJORA FIRME:** mejor en 9 o más de 10 repartos y gana en el 95 % o más de los remuestreos del Voynich.
- **MEJORA SIN FIRMEZA:** mejor de media, sin lo anterior. **NO MEJORA:** lo demás.
- **9 DE 9 EN LA PRÁCTICA:** total de 8,9 o más en 8 o más repartos. Si no, se nombran las pruebas que no se cumplen en 8 repartos.
- **INESTABLE:** más de 0,5 puntos entre el mejor y el peor reparto.

Informan: sin c, sin la añadida, y palabras reales barajadas con lo mismo.

**Límite:** los repartos son nuevos, el texto no. Las reglas nacieron de mirar el libro entero.

## Parte 2. ¿Distancia o parejas habituales?
**Contraste:** se predice el hueco que tocaría en cada sitio **sin mirar ese hueco ni su pareja**, por la compresión del renglón: huecos de dentro de palabra (20 445), los demás espacios, ancho de los signos, palabras y espacios vecinos y sitio en el renglón. La predicción se aprende en los otros folios y se compara dentro de cada folio.
- Si la distancia debilita el enlace, debe bajar también con el hueco previsto.
- Si solo hay parejas que se escriben juntas, el hueco previsto da igual.

Ya se sabía al sellar: la caída con el hueco propio (sección 23), y que la soltura simple del renglón no decidía. El hueco previsto tiene correlación 0,30 con el real; los sitios apretados y holgados se separan 0,22 anchos de signo.

**Criterio** (espacios seguros, todo junto): razón de verosimilitud entre la pendiente que da el hueco propio y pendiente cero, con el error del remuestreo de pliegos.
- 10 o más: **APUNTA A**. De 3 a 10: **INDICIO DE**. Menos de 3: **SIN DECIDIR**.

**Potencia** (48 textos inventados por caso, `r118.txt`):

| Verdad inventada | Apunta bien | Indicio bueno | Sin decidir | Indicio o fallo contrario |
|---|---|---|---|---|
| Solo hábito | 30 | 12 | 4 | 2 |
| Solo distancia (−0,7) | 24 | 13 | 8 | 3 |
| Mitad y mitad (−0,35) | — | — | 19 | reparte: 15 distancia, 14 hábito |

**Una mezcla de las dos causas no se puede reconocer:** el veredicto diría cuál de los dos extremos encaja mejor.

Informan: A y B, sin el sitio, solo huecos de dentro de palabra, solo renglón, con dudosos, la misma pareja en sitios apretados y holgados, y si dentro de las palabras las parejas preferidas también van más juntas.

## Parte 3. Balance
Resumen de hipótesis, sin criterio nuevo.
