# Protocolo sellado de la sección 19: el cierre de renglón y el duelo con las reglas nuevas

Sellado antes de comparar raíces de `-m` y `-ly`/`-ldy`, antes de medir qué terminación baja al cierre y antes de puntuar ningún modelo nuevo.

**Lo que ya se había visto (sección 18):**
- Las tasas de `-m` y `-ly`/`-ldy` al cierre y en el interior de cada bloque. En f58, `-ly`/`-ldy` sale casi igual en el interior (10 %) que al cierre (13 %).
- En Balnearia, las palabras más frecuentes: `oly`, `oldy`, `ldy`, `ly` frente a `dam`, `qokam`, `am`. **La predicción de raíces iguales no es ciega ahí, y ya parecía ir mal en la vocal.**
- Las clases de final al cierre por bloque, y la última línea de párrafo en la mano 2.
- Las siete huellas de la Naibbe encadenada y de los barajados (sección 14).

## Parte 1. ¿Mismo marcador?
Renglones de 3 palabras o más; ocho zonas: Botánica B, Balnearia, solo texto (mano 2), Q2, Recetas, f58, O–S y A–G.
- **C1, cierre:** razón de probabilidades cierre/interior ≥ 3, con IC 90 % por encima de 1,5, en las dos formas (conjunta por zonas).
- **C2, raíces:** lo que queda al quitar `-m` o `-ly`/`-ldy`, con su vocal (`oka-`). Afinidad entre las dos listas dividida por la que da permutar las etiquetas dentro de cada zona. **Mismas:** ≥ 0,85 y p ≥ 0,01. **Distintas:** < 0,85 y p < 0,01. Se informa también sin la vocal.
- **C3, párrafo:** las dos evitan el último renglón del párrafo (IC 90 % de la razón por debajo de 1).
- **Mismo marcador** = C1 + C2 «mismas» + C3. **Misma función, formas distintas** = C1 + C3 con C2 «distintas». **No es el mismo cierre** = alguna de las dos falla C1. Lo demás, sin decidir.
- **Potencia de C2 conjunta (`r75.txt`):** con raíces de la misma terminación dice «mismas» el 62 % y «distintas» el 1 %. Con raíces de `-aiin` o de `-y` dice «distintas» el 100 %. **No separa `-l` de `-r`** (38 % «mismas»). Por zonas solo tienen potencia Balnearia, Recetas, O–S y A–G.

## Regla de reescritura
A igual prefijo (hasta la última `a`/`o`), cuánto baja cada cola (`-l`, `-r`, `-iin`, `-s`, `-dy`, `-y`, nada, otra) al cierre, como parte de lo que ganan `-m` y `-ly`. **Regla fija** si una sola cola aporta ≥ 0,50 (IC 90 % por encima de 0,25) y es la primera en todas las zonas con 40 cierres o más.

## Parte 2. Duelo
- **Datos, partes y puntuación:** los de la sección 14 (validación cruzada en tres partes por bifolio, 8 semillas, huellas 1–7). Bloques: Botánica A–G; Botánica tardía + Farmacéutica; Botánica B mano 2; Balnearia; Recetas.
- **Piezas:** palabras compuestas signo a signo con una base común de A y B. Tres versiones: sin pesos; con 16 pesos de terminación por bloque; con un peso por pareja de signos y bloque (la que contiene `e`+`d`). Regla de unión de la sección 14.
- **Naibbe encadenada:** tablas publicadas sin tocar, latín y recetario.
  - **Cierre:** en la última palabra se elige, si existe, un homófono que ya acabe en `-m` o en `-l(d)y`. **El mensaje se descifra igual** (4000 palabras, 0 errores).
  - **`e`+`d`:** se aceptan o rechazan homófonos hasta acercarse a la tasa del bloque. Tampoco toca el mensaje.
  - Tres versiones: sin capa; con cierre; con cierre y `e`+`d`.
- **Cierre en Piezas y barajado:** se sobrescribe el final de la última palabra, en cualquiera o solo tras `a`/`o` + `l`, `r`, `n` (se elige en el ajuste).
- **Listón:** palabras del Voynich barajadas dentro de cada bloque, sin capa. También con unión y cierre.
- **Contra el sobreajuste:** todos los parámetros salen de los pliegos de ajuste. Se da el número de parámetros sacados del Voynich y el % de palabras copiadas.
- **Prueba 8, plano:** en los dos contrastes de mano fija, piezas entre 0,5 y 1,5 veces las del Voynich (si no, 0) y exceso de palabra entera ≤ el del Voynich + 0,005 (1; si no, 0,5).
- **Prueba 9, bloques:** `e`+`d`, `-m`, `-l(d)y` al cierre y `d-` interior en los cinco bloques. 1 si cae dentro de la tolerancia (1,96 errores o el 15 % del recorrido), 0,5 si dentro del doble. Los tres primeros son parámetros de los modelos con capa: **solo `d-` es una predicción.**
- **Gana** quien tenga más puntos (7 huellas + pruebas 8 y 9) en al menos el 95 % de 200 remuestreos del Voynich; si no, empate. **Supera al listón** si lo hace en las 7 huellas con la misma regla.
- **Descartado:** falla la huella 1, 2 o 4, o tres o más de las siete.
- **Circularidad:** Piezas y barajado reciben las formas del Voynich, así que las huellas 1, 2 y 4 cuentan poco para ellos.
- **Dificultad conocida:** ningún modelo tiene una regla propia para el comienzo de renglón en B, así que se espera que la huella 3 siga sin cumplirse.
