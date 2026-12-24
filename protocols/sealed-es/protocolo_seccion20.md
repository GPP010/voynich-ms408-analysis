# Protocolo sellado de la sección 20: el margen izquierdo y el duelo con los dos márgenes

Sellado antes de comparar los restos de las palabras de comienzo de renglón con el interior, antes de medir qué decide el signo, antes de mirar qué pasa tras un dibujo o en cada línea del párrafo, y antes de puntuar ningún modelo nuevo.

**Lo que ya se había visto (sección 19, exploratorio):**
- Al comienzo de renglón bajan las palabras en `ch-`, `sh-` y `a-` y suben las que llevan `d-`, `y-`, `s-` o `t-` delante, por zonas. La suma de las dos clases se conserva en Botánica B, Balnearia, solo texto y O–S. **No se conserva en Recetas (+13), Q2 (+11), A–G (−10) ni f58 (−8).** La conservación, por tanto, no cuenta como prueba.
- Qué signo es más frecuente en cada zona.
- Piezas con pesos de comienzo por bloque: huella 3 de 0,17 a 0,50 (total 7,60). Naibbe con pesos de pares e inicio: 6,22.
- `-m` y `-ly` suben algo antes de un dibujo.

## Parte 1. ¿Signo añadido o palabras distintas?
**Datos.** Primeras palabras de renglones de 3 palabras o más, sin las que abren párrafo; ocho zonas, tres manos. **Validación:** 5 partes por hoja doble dentro de cada zona. Solo texto, Q2 y f58 son una sola hoja doble: se parten por folio (f58, por cara), y su control es más débil.

**Prueba principal.** Se quita el signo y se mira el resto, a igual signo y a igual clase (`ch`, `sh`, `a`). Tres fuentes, con muestras del mismo tamaño y aprendidas en otras hojas:
- **P:** palabras corrientes del interior (`chedy`, `aiin`…).
- **N:** palabras del interior que ya llevan ese signo (`dchedy`, `daiin`…).
- **O:** restos que quedan al quitar cualquier otro signo inicial (`o-`, `k-`, `l-`…).

Se compara con textos inventados que tienen los mismos recuentos de signo y clase:
- **kW:** 0 = solo suben palabras que ya llevaban el signo; 1 = se añade a palabras corrientes.
- **kO:** 0 = restos de otros signos; 1 = palabras corrientes.
- **Parecido:** afinidad entre las frecuencias de las palabras al comienzo (con el signo quitado, si lo llevan) y en el interior de otras hojas, dividida por la de una muestra igual del interior.

**Criterios (IC 90 % por remuestreo de hojas):**
- **PREFIJO:** kW ≥ 0,75 y kO ≥ 0,75, con los dos IC por encima de 0,5, y parecido ≥ 0,92.
- **PALABRAS DISTINTAS:** kW ≤ 0,25 con IC por debajo de 0,5.
- **SIGNO ANTE UN RESTO CUALQUIERA:** kW como en PREFIJO y kO ≤ 0,25 con IC por debajo de 0,5.
- Lo demás, **SIN DECIDIR**.

**Potencia (`r83.txt`, 20 textos por caso):** signo añadido de verdad, PREFIJO en 19 de 20. Palabras que ya llevaban el signo, PALABRAS DISTINTAS en la mitad y nunca PREFIJO. Mitad y mitad, siempre SIN DECIDIR. Por zonas solo hay potencia en Balnearia, Recetas, Botánica B y Q2.

**Qué decide el signo.** Regresión multinomial con motivos: clase, raíz entera, zona, párrafo, último signo del renglón anterior y signo inicial del anterior. Se mide qué parte de la incertidumbre quita en hojas no vistas. Un motivo **cuenta** si quita ≥ 5 % con IC por encima de 0. **Elección en gran parte libre** si todos juntos quitan < 20 %; **decidido** si quitan ≥ 50 %. Calibración: con signos al azar da entre −2 y 0 %; con un motivo que explica el 20 %, recupera entre el 10 y el 20 %.

**Dibujo.** Índice = (tasa tras el dibujo − interior) / (margen − interior), ponderado por zona. **También tras el dibujo** si ≥ 0,5 con IC por encima de 0,25. **Solo en el margen** si el IC queda por debajo de 0,25. El mismo índice para `-m` y `-ly` antes del dibujo.

**Párrafo.** Razón de probabilidades de la primera y de la última línea frente a las medias, con IC. Hay cambio si el IC excluye 1.

## Parte 2. Duelo
- **Datos, partes, puntuación y listón:** los de la sección 19, con los mismos cinco bloques, 3 partes por hoja y 8 semillas. No se cambia ninguna de las 9 pruebas.
- **Regla izquierda (los dos modelos):** al empezar renglón que no abre párrafo, una palabra en `ch-`, `sh-` o `a-` toma un signo con probabilidad según su clase. 12 números; comunes a todo el manuscrito o por bloque.
- **Regla derecha:** la de la sección 19, solo tras `a`/`o` + `l`, `r`, `n` en Piezas y barajado.
- **Piezas:** todos los pares (691 números, regla por bloque); 40, 20, 10 y 0 pesos por bloque con regla común (224, 124, 74 y 24). **Versión parca oficial: 20 por bloque.** Los pesos se eligen por la desviación que corrigen en el ajuste. Un número por variedad gradúa cuánto se evitan las uniones raras.
- **Naibbe:** el signo del margen es nulo; el lector lo quita siempre, porque se evita todo homófono que ya empiece así. Homófonos ajustados a `e`+`d`, cierre y `-m` interior.
  - **Tablas por bloque:** se intercambian cadenas entre casillas de la misma tabla. Las cadenas son las publicadas; solo cambia qué letra representan. 0, 20 o todos los cambios útiles (unos 230 por bloque).
  - **A tope:** todos los cambios más los pesos de pares para elegir homófonos. Es el techo, no una versión verosímil.
  - **Descifrado comprobado:** 0 errores y 0 ambigüedades en 2000 palabras por bloque y versión.
- **Barajado con reglas:** palabras del bloque, unión y los dos márgenes.
- **Gana** quien tenga más puntos de 9 en ≥ 95 % de 200 remuestreos; si no, empate.
- **Supera al listón** (Voynich barajado por bloque) si lo hace en las 7 huellas en ≥ 95 %. Se da también sobre las 9 pruebas y frente al barajado con reglas.
- **Descartado:** falla la 1, la 2 o la 4, o tres o más de las siete.
- **Ventaja de parámetros:** se da la puntuación de cada versión junto a sus números tomados del Voynich. Si la versión parca no gana a la Naibbe, la victoria se atribuye a los parámetros.
- **Circularidad:** la regla izquierda sale del mismo fenómeno que mide la huella 3, aunque en otros pliegos. Cumplirla no es una predicción independiente. `d-` interior y el plano sí lo son en parte.
