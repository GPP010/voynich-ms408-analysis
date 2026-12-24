# Prerregistro 2: ¿depende el ancho del espacio de la letra siguiente?

Escrito antes de descargar o abrir las imágenes de los 12 folios nuevos. Ya conocía la transcripción completa, sus recuentos y los resultados de los 8 folios anteriores (secciones 9 y 10), de donde sale la hipótesis. Este archivo no se modifica después: los cambios se anotan como «Desviaciones» en el informe.

## 1. Hipótesis

**H12:** ante `a`, `k` y `l` el espacio es más estrecho que ante `o`, con la misma letra delante, y no solo por la forma de los trazos.

Predicción a partir de los 8 folios ya medidos (espacios seguros, anchos medios de signo; no son datos nuevos):

| Diferencia | Cuerpo entero (D_min) | Franja central (D_nuc) |
|---|---|---|
| `y\|k` − `y\|o` | −0,52 | −0,56 |
| `y\|l` − `y\|o` | −0,31 | −0,24 |
| `y\|a` − `y\|o` | −0,40 | −0,21 |
| `n\|a` − `n\|o` | −0,28 | −0,27 |
| `o\|l` − `y,r,l\|l` | −0,34 | −0,40 |

## 2. Muestra

| Var. | Folios (mano) e ID de Yale |
|---|---|
| A | 58r (3) 1006188; 1r (1) 1006076; 56r (1) 1006184; 8r (1) 1006090; 21v (1) 1006115; 99v (1) 1006247 |
| B | 76r (2) 1006210; 75r (2) 1006208; 104r (3) 1006256; 108r (3) 1006264; 111r (3) 1006266; 48v (5) 1006169 |

Texto en párrafos de ZL3b. No se añaden, cambian ni sustituyen folios. Los 8 folios anteriores no entran en ningún contraste principal.

### Exclusión de 1r (y de cualquier otro folio)

Un folio se excluye entero si cumple **al menos una** de estas condiciones, comprobadas antes de calcular ningún hueco por categoría:

1. Menos del 80 % de sus renglones se puede trazar y cotejar con la transcripción (en 1r, menos de 23 de 28).
2. En una revisión de 24 uniones suyas al azar, sin la categoría escrita, más del 15 % (4 o más) tiene la marca mal puesta o trazos que no se distinguen.
3. Más de un tercio de sus trozos de renglón cae en el 5 % peor ajustado de todo el lote.

La condición 2 se comprueba siempre en 1r; en los demás folios, si la auditoría general encuentra 2 o más fallos en el mismo folio. Un renglón suelto ilegible se excluye solo, y se dice. Si 1r queda fuera, no se sustituye, y el contraste `y|k` en A pasa a ser descriptivo.

## 3. Segmentación

El mismo programa y los mismos parámetros que en la sección 9, congelados:

- **Tinta:** Sauvola con k = 0,06, fondo estimado sin tinta, contraste mínimo 22 en la primera pasada y 1,1 × Otsu de la página en la definitiva, histéresis a 0,6, motas menores de 30 píxeles fuera, pigmento fuera.
- **Renglones:** altura de comienzo de cada renglón y bloque de texto leídos a mano; el seguimiento es automático. Límites laterales a mano solo donde un dibujo toca el texto. Nunca se fija a mano la posición de un hueco.
- **Signos:** alineación forzada ciega, entrenada solo con los 12 folios nuevos. No recibe los espacios.
- Se excluyen los signos ilegibles, los cortes por dibujo (`<->`) y el 5 % de trozos con peor ajuste.

## 4. Medidas

Con la columna de separación fijada en la zona del cuerpo:

- **D_nuc (decisiva):** mediana de la distancia horizontal entre tintas en la mitad central del cuerpo. No la alcanzan las astas de `k`, `t`, el trazo alto de `q` ni la cola de `y`.
- **D_min:** menor distancia fila a fila en todo el cuerpo (la principal de la sección 9).
- **D_total:** menor distancia fila a fila en la altura completa del renglón, desde 1,2 alturas de cuerpo por encima hasta 0,8 por debajo. Si un trazo cruza la columna de separación, vale 0.

Todas se dividen por el ancho medio de signo del renglón, corregido por composición.

## 5. Contrastes

Entran los espacios seguros y los dudosos. Sensibilidad: solo seguros.

| | Contraste | Papel |
|---|---|---|
| C1 | `y\|k` − `y\|o` | Principal |
| C2 | `y\|l` − `y\|o` | Principal |
| C3 | `y\|a` − `y\|o` | Principal, potencia media |
| C4 | `n\|a` − `n\|o` | Réplica con otra letra fija, potencia baja |
| C5 | `o\|l` − `y,r,l\|l` | Réplica de `o\|l`, potencia media |
| S1 | `y\|q` − `y\|o` | Secundario: `q` va aparte |
| S2 | `y\|ch,sh` − `y\|o` | Secundario |

`n|k` y `n|l` tienen 2 y 3 casos: no se analizan.

**Estimador:** diferencia de medias dentro de cada folio, combinada con peso n₁n₂/(n₁+n₂). Así un folio de letra ancha no se confunde con el efecto. **Intervalos:** 2000 remuestreos de renglones dentro de cada folio. Sensibilidad: folios enteros, quitar un folio cada vez, y A y B por separado (en A solo C1 tiene potencia).

## 6. Criterio de decisión (cada contraste, con D_nuc)

Diferencia mínima relevante: 0,15 anchos de signo. Como hay cinco contrastes, la confirmación exige el IC del 99 %.

| Resultado | Condición |
|---|---|
| **Confirmado** | IC 99 % entero por debajo de 0 |
| **Indicio** | IC 95 % entero por debajo de 0, pero no el del 99 % |
| **Sin diferencia relevante** | IC 95 % entero entre −0,15 y 0,15 |
| **Contrario** | IC 95 % entero por encima de 0 |
| **No concluyente** | Lo demás |

Si un contraste cumple a la vez «Indicio» o «Confirmado» y «Sin diferencia relevante», se dice: existe, pero es muy pequeño.

- **H12 confirmada:** C1 confirmado y además C2 o C3 confirmado.
- **H12 parcial:** solo uno de C1, C2, C3 confirmado. Se dice para qué letra.
- **H12 refutada:** C1 y C3 dan «sin diferencia relevante» o «contrario».
- **No concluyente:** lo demás.
- **C5 (`o|l`):** se da por replicado solo si está confirmado con todos los espacios y, solo con seguros, la diferencia mantiene el signo y es al menos la mitad. Si no, se informa como indicio o no concluyente.

## 7. ¿Es solo la forma del trazo?

Para cada contraste confirmado en D_nuc o D_min:

- **Solo forma:** aparece en D_total o D_min (IC 95 % bajo 0), pero en D_nuc no hay diferencia relevante.
- **No solo forma:** D_nuc bajo 0 (IC 95 %) **y** también tras restar el hueco que esa letra derecha deja dentro de palabra (el incremento), con IC 95 % bajo 0.
- **Ambiguo:** cualquier otro caso.

## 8. ¿Caligrafía o pausa?

Que el hueco entre cuerpos cambie descarta la forma, pero no demuestra una pausa lingüística. Dos pruebas, ambas con D_nuc:

**8a. Dentro de palabra.** Entre signos contiguos de la misma palabra, efecto de la letra derecha (`k`, `l`, `a` frente a `o`), ajustado por la letra izquierda y el folio.
- Si alguna letra se acerca también dentro (IC 95 % bajo 0), en esa letra hay un componente **caligráfico**.
- Si no, el resultado no lo descarta: dentro de palabra los huecos están cerca de 0 y hay poco margen para que se estrechen.

**8b. Según la palabra.** Se comparan espacios con el mismo folio, la misma letra anterior y **los mismos dos primeros signos** de la palabra siguiente. Lo que varíe ya no depende de los trazos contiguos.
- **Identidad:** ¿explica la palabra siguiente (con 2 o más casos en el grupo) más varianza que al permutar los huecos dentro de cada grupo? 5000 permutaciones.
- **Frecuencia:** pendiente del hueco según el logaritmo de la frecuencia de la palabra siguiente en el resto del manuscrito de su misma variedad, fuera de los 12 folios. IC por renglones.
- **Depende de la palabra:** p < 0,01 en identidad, o IC 99 % de la pendiente sin el 0.
- **No depende de forma apreciable:** p > 0,05 en identidad e IC 95 % de la pendiente entre −0,05 y 0,05 por unidad de logaritmo natural.
- **No concluyente:** lo demás.

**Lectura conjunta**

| 8a, dentro de palabra | 8b, según la palabra | Lectura |
|---|---|---|
| Sí | No | Hábito caligráfico |
| No | Sí | Apunta a algo lingüístico o de agrupación |
| Sí | Sí | Ambos componentes |
| No | No | Regla propia del espacio, sin explicación decidida |
| Cualquier caso no concluyente | | No se decide |

Un resultado positivo en 8b tampoco prueba una pausa: una palabra frecuente puede escribirse con más soltura.

## 9. Control de calidad

1. Cotejo visual de cada renglón con la transcripción.
2. Cada trozo debe encajar mejor en su renglón que en los dos de arriba y abajo.
3. Auditoría de 72 uniones al azar (24 débiles, 24 firmes, 24 intra), sin la categoría escrita. Si falla más del 15 %, todo se declara exploratorio.
4. Los ajustes de localización se hacen antes de calcular huecos por categoría.
5. Circularidad: los transcriptores decidieron los espacios mirando el ancho. Los espacios muy estrechos pueden faltar, sobre todo en `o|l`; eso haría que las diferencias reales fueran mayores que las medidas.

## 10. Potencia prevista

Casos seguros: `y|a` 22, `y|k` 48, `y|l` 129, `y|o` 303, `n|a` 33, `n|o` 132, `o|l` 31 (17 dudosos), `y,r,l|l` 170. Con la mitad del efecto previo la potencia es del 96 % en C1, 80 % en C2, 55 % en C3, 38 % en C4 y 59 % en C5, sin contar el ajuste por folio, que la baja algo más. **Un resultado no concluyente en C3, C4 o C5 se informa como tal y no cuenta a favor ni en contra.**
