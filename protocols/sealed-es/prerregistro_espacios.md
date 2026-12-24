# Prerregistro: ancho físico de los espacios en el MS 408

Escrito antes de descargar o abrir las imágenes de alta resolución. Ya conocía el PDF comprimido, la transcripción y los resultados de las secciones 1–8. Cualquier cambio posterior se anota en «Desviaciones», al final del informe de resultados, sin tocar este archivo.

## 1. Muestra

Folios 1v, 99r, 58v (Currier A); 39v, 76v, 105v, 113v, 66r (Currier B). Texto en párrafos de la transliteración ZL3b. No se añaden ni quitan folios después de ver resultados. Un folio se excluye solo si falla la verificación de líneas, y se dice.

## 2. Categorías

- **Débil:** espacio transcrito (seguro o dudoso) en `r|a`, `s|a`, `l|a`, `l|k`, `o|l`.
- **Firme:** espacio transcrito en `y|o`, `y|q`, `n|ch`, `n|sh`, `n|o`, `n|q`.
- **Intra:** dos signos contiguos de la misma palabra.
- `ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` son un signo. Se excluyen las uniones con signo ilegible y las cortadas por un dibujo (`<->` en la transcripción).

## 3. Segmentación

1. **Tinta:** umbral local de Sauvola sobre la luminancia (ventana de unas 1,5 veces la altura de línea). Se quitan motas menores de 12 píxeles y los píxeles con color de pigmento (verde, azul, rojo saturado).
2. **Líneas:** perfil horizontal de tinta por franjas verticales, seguido de izquierda a derecha para admitir renglones curvos. El número de líneas debe coincidir con la transcripción. Si falla, se permite fijar a mano la altura de un renglón, nunca la posición de un hueco.
3. **Signos:** alineación forzada con un modelo de estados por signo, aprendido de estas mismas líneas. **El alineador es ciego:** recibe la cadena de signos sin espacios, y entre dos signos cualesquiera permite el mismo blanco opcional. No sabe dónde hay espacio ni de qué tipo.

## 4. Medida del hueco

Entre el centro de un signo y el centro del siguiente se busca la columna de separación: la mitad del tramo más largo sin tinta en la zona del cuerpo de las letras, o la columna con menos tinta si se tocan. Con esa columna fija:

- **D_min (principal):** la menor distancia horizontal entre tinta izquierda y derecha, fila a fila, en la zona del cuerpo.
- **D_nucleo (control de remates):** mediana de esa distancia en las filas centrales del cuerpo, donde no llegan los remates altos de `r`, `s`, `n` ni la cola de `y`.
- **G (secundaria):** ancho del tramo de columnas totalmente vacías (perfil vertical).

**Normalización:** cada hueco se divide por el ancho medio de signo de su línea, corregido por composición: mediana de (ancho del signo / ancho mediano de ese tipo de signo) por el ancho medio global. Sensibilidad: dividir por la altura del cuerpo de la línea.

## 5. Control de forma de glifo

El tamaño de un espacio se mide como **incremento** sobre el hueco que esas mismas letras dejan dentro de palabra:

- Δ débil = hueco del espacio débil − hueco intra del mismo par (`ra`, `sa`, `la`, `lk`, `ol`), con el peso de cada par en los débiles.
- Δ firme = hueco del espacio firme − hueco intra ante el mismo signo derecho, porque `yo` o `nch` casi no existen dentro de palabra.
- **Índice I = Δ débil / Δ firme.** 0 = como dentro de palabra; 1 = tan ancho como un espacio firme.

## 6. Estadística

- Intervalos del 95 % por remuestreo de líneas dentro de cada folio (2000 repeticiones). Sensibilidad: remuestreo de folios enteros y quitar un folio cada vez.
- Se dan también las distribuciones y el porcentaje de débiles que cae por debajo del umbral que mejor separa intra y firme.

## 7. Criterio de decisión (sobre I con D_min)

| Resultado | Condición |
|---|---|
| **Los débiles son cortes accidentales / intra-palabra** | Extremo superior del IC 95 % de I < 0,50 |
| **Los débiles son tan reales como los firmes** | IC 95 % de I entero por encima de 0,80 |
| **Son una categoría intermedia** | IC 95 % entero entre 0,50 y 0,80 |
| **No concluyente** | Cualquier otro caso |

- La conclusión solo se da por firme si D_nucleo cae en la misma casilla. Si no, se declara dependiente de la medida.
- Los transcriptores ya usaron el ancho para decidir qué es espacio y qué es dudoso. Por eso se repite el cálculo sin espacios dudosos, y se mira la distribución de **todos** los `r·a`, `s·a`, `l·a`, `l·k` y `o·l`, con y sin espacio transcrito: dos grupos separados apoyan un corte real en unos casos y no en otros; una sola nube continua apoya que el espacio transcrito es una partición arbitraria.

## 8. `aiin` / `daiin`

- (a) hueco antes de `aiin` (y `ain`, `aiiin`) tras `r` o `s`; (b) hueco antes de `daiin` (y `dain`, `daiiin`) tras `y`. Diferencia de incrementos con IC 95 %.
- (c) `daiin` a inicio de línea no tiene hueco anterior. Se da su distancia al margen izquierdo ajustado de la página frente a otras palabras iniciales, solo como descripción.
- Potencia prevista: 48, 22 y 17 casos; diferencia mínima detectable, unas 0,7 desviaciones típicas entre (a) y (b). Si el IC incluye a la vez 0 y una diferencia de ese tamaño, se declara sin potencia.

## 9. Control de calidad

1. Verificación visual de cada línea de la transcripción contra el renglón real.
2. Auditoría a ciegas de al menos 48 uniones al azar, sin ver la categoría: ¿está la marca entre los dos signos correctos? Si falla más del 15 %, los resultados se declaran exploratorios.
3. Se excluyen por criterio automático las líneas con peor ajuste del alineador (peor 5 %).
4. Los ajustes de localización se hacen mirando solo líneas y signos, sin calcular resultados por categoría.
