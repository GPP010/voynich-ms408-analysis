# Manuscrito Voynich (MS 408): análisis estructural y pruebas de desciframiento

**Resultado:** no he obtenido ninguna traducción. Las claves de sustitución simples u homófonas que probé no dan texto legible en latín, italiano, español ni inglés medio. Sí salen patrones medibles que limitan qué puede ser el texto.

## Datos y límites

- Texto: transliteración Zandbergen-Landini ZL3b (voynich.nu), unas 39 000 palabras. Se excluyen las que tienen signos ilegibles. Los espacios dudosos cuentan como espacios; unirlos cambia h2 de 2,24 a 2,25.
- `ch`, `sh`, `cth`, `ckh`, `cph` y `cfh` cuentan como un solo signo.
- Controles: César (latín), Dante (italiano), Quijote (español) y Chaucer (inglés medio), un solo autor por lengua. No son herbarios del siglo XV, y no hay controles germánicos, eslavos, semíticos ni asiáticos.
- Las etiquetas EVA (`daiin`, `chedy`) son convenciones de transcripción, no pronunciaciones.

## 1. Estructura del texto (10 000 palabras por muestra)

| Medida | Voynich A | Voynich B | Latín | Italiano | Español | Inglés medio |
|---|---|---|---|---|---|---|
| Entropía condicional h2 (bits) | 2,33 | 2,02 | 3,28 | 3,11 | 3,02 | 3,23 |
| Rigidez signo-posición (bits) | 0,72 | 0,79 | 0,19 | 0,30 | 0,29 | 0,29 |
| Palabras distintas | 2975 | 2302 | 3404 | 2783 | 2318 | 2507 |
| Desviación de la longitud | 1,60 | 1,58 | 2,88 | 2,22 | 2,48 | 2,02 |
| Palabra idéntica seguida, frente a barajar la línea | 0,93× | 0,89× | 0,13× | 0,13× | 0,09× | 0,05× |

- **Signos con sitio fijo:** `q` es inicial el 99 % de las veces, `n` final el 99 %, `m` final el 97 %, `y` final el 88 %.
- **La línea importa:** el 15,4 % de las palabras a final de línea acaban en `m`, frente al 1,0 % en el interior.
- **El párrafo importa:** `p`/`f` aparecen en el 22,2 % de las palabras de la primera línea y en el 1,3 % del resto. El 85,5 % de los párrafos empieza por `p`, `t`, `k` o `f`; en las demás líneas, el 8,7 %.
- **Unión entre palabras:** el final de una palabra condiciona el inicio de la siguiente (B: 0,24 bits; italiano: 0,14; latín: 0,03). Por ejemplo, `r→a` sale 3,7 veces más de lo esperado.
- **Orden de palabras:** existe señal (B: 0,15 bits, z=12,9), menor que en los controles (0,19–0,31). En B, unos 0,09 bits quedan sin explicar por la regla de unión.

## 2. Secciones, escribas y dibujos

| % de palabras | Botánica A | Farmacéutica A | Botánica B | Balnearia B | Recetas B |
|---|---|---|---|---|---|
| empieza por `qo` | 8,9 | 12,2 | 9,6 | 24,3 | 16,9 |
| acaba en `edy` | 0,1 | 0,5 | 13,4 | 26,0 | 14,6 |
| empieza por `cho` | 10,9 | 6,9 | 2,0 | 0,3 | 2,7 |
| acaba en `ol`/`or` | 24,1 | 29,8 | 8,8 | 14,9 | 9,1 |

- **Hay dos variedades, A y B.** Dentro de Botánica, con el mismo tipo de dibujo, A y B difieren (p=0,001).
- **El tema también cuenta.** Con la mano fija y 40 palabras por página, el vocabulario cambia con la sección: mano 2, Botánica y Balnearia; mano 3, Botánica (solo 5 páginas) y Recetas; mano 1, Botánica y Farmacéutica (p=0,001 en los tres casos). En la mano 1, la sección 15 atribuye el cambio al bloque de hojas y no al dibujo. Alternativa no descartada: que cambie la época de copia y no el tema.
- **Un clasificador por vocabulario** acierta la sección en 171 de 185 páginas (elegir siempre la mayoritaria acertaría 95). Aquí la longitud de página no está igualada.
- **Astronomía y Zodíaco:** el 46,5 % de los rótulos zodiacales empieza por `ok`/`ot`, frente al 8–14 % del texto corrido en las secciones principales. De 344 rótulos, `qo` inicial solo sale en el 0,3 %.
- **Rótulos de recipientes:** entre los de 5–8 signos, el 90 % (n=29) no vuelve a aparecer en el manuscrito; en los de fragmentos de planta es el 53 % (n=135). Es el mejor candidato a nombres propios o términos específicos.
- **Resultado negativo:** los rótulos de plantas no aparecen más en las páginas botánicas (38,1 %) que en una muestra igual de Balnearia y Recetas (38,2 %).
- **Primera palabra de página botánica:** es única el 57 % de las veces, pero en los párrafos de otras secciones también lo es el 50 %. No basta para afirmar que sean nombres de plantas.

## 3. Intentos de desciframiento

Ataque por trigramas con búsqueda aleatoria, 4000 palabras por prueba y cuatro lenguas. Se probaron la clave directa, la inversa, la escritura sin vocales y la fusión de 12 o 25 pares frecuentes (cifra verbosa).

| Texto | Aciertos de diccionario (palabras de 4+ letras) |
|---|---|
| Control: textos reales cifrados con clave simple | 70–94 %, igual que el texto claro |
| Control: cifra homófona, con vocales | 72–94 %, texto recuperado |
| Voynich, todas las variantes con vocales | 1–28 % |
| Voynich, sin vocales | 0–39 % |
| Voynich con letras barajadas (ruido) | 0–37 % |

- El Voynich queda en el rango del ruido. Las salidas con más aciertos son degeneradas, del tipo `lalea la le lal e le`.
- Prueba de estabilidad: al descifrar por separado dos mitades, una cifra real da la misma clave en 18 de 18 signos. Voynich B da 1 de 18 (latín) y 7 de 18 (italiano).
- El control homófono sin vocales falló en latín, así que esa variante concreta no quedó descartada aquí. La sección 13 la descarta por otra vía.

## 4. Simulaciones

Distancia media a la huella de Voynich B (0 = idéntica; Voynich A = 0,10):

| Mecanismo | Distancia | Qué falla |
|---|---|---|
| Letras al azar con memoria de 2 signos | 0,13 | No genera orden de palabras |
| Cifra verbosa sobre italiano / latín | 0,16 / 0,19 | Pocas palabras únicas; no agrupa palabras parecidas |
| Letras al azar con memoria de 1 signo | 0,20 | Longitudes demasiado variables |
| Tabla con plantilla móvil | 0,27 | Demasiadas palabras distintas |
| Autocopia con cambios | 0,32 | Agrupa demasiado y varía poco |
| Lenguas sin cifrar | 0,46–0,57 | Entropía y rigidez muy distintas |

La comparación no es neutral: Markov, la tabla y la cifra verbosa se construyeron con trozos de Voynich B, y no ajusté los parámetros. La cifra verbosa es una versión mía inspirada en la Naibbe de Greshko (2025), no la original. La distancia no elige ganador; lo útil es la columna de fallos.

## 5. Hipótesis verificables

| | Hipótesis | Confianza | Qué la refutaría |
|---|---|---|---|
| H1 | No es sustitución letra a letra de una lengua como las probadas | Alta (reforzada, sección 13) | Una clave única que lea dos mitades del texto |
| H2 | Cada «palabra» codifica poco: una sílaba, 1–2 letras o un código | Media (fallan sílabas y Naibbe publicada, sección 13; Naibbe encadenada reproduce el núcleo, sección 14, pero para el cambio por bloques necesita rehacer dos tercios de sus tablas, sección 20, y no alcanza tres de cada cuatro palabras nuevas, sección 21; con tablas fijas tampoco agrupa las palabras por página, sección 25; con tablas por página conserva un orden que el Voynich no tiene, sección 26; y también con muchos más homófonos, sección 27, o con rimas y palabras partidas, sección 28) | Que la distribución de palabras exija unidades de palabra completa |
| H3 | A y B son un mismo sistema con hábitos distintos, no dos lenguas | Media-alta (reforzada, ver secciones 6 y 15 a 17; no son los extremos de una sola escala) | Que las reglas A→B dejaran de funcionar en páginas reservadas; no ha ocurrido |
| H3b | B es A reescrito con una conversión fija, palabra por palabra | Muy baja (refutada para las reglas probadas) | — |
| H4 | `p`/`f` en la primera línea de párrafo son variantes de `t`/`k` o adornos añadidos | Media | Que otros signos encajen igual de bien (primera prueba abajo) |
| H8 | La `d-` inicial de `daiin`/`aiin` depende del signo anterior, no del significado | Alta (sección 7) | Que la dependencia desaparezca al medir los espacios sobre las imágenes |
| H9 | `-ol`/`-edy` son terminaciones gramaticales con concordancia, como `-o`/`-a` | Baja (debilitada, secciones 7, 18 y 28: las rimas se cortan al saltar de renglón, y la concordancia del latín no) | — |
| H10 | Hay espacios firmes y espacios débiles; los débiles (6–8 %) no siempre separan palabras | Media: el refuerzo de la sección 9 se retira en la 10, y la 11 lo ratifica; la 24 da un indicio a favor y la 25 otro: buena parte de las parejas repetidas son palabras partidas; la 26 lo repite en texto no usado | Que, ante la misma letra siguiente, las parejas débiles tengan tantos espacios dudosos y tantas formas unidas como las demás |
| H11 | Los espacios están puestos sin relación con las unidades del texto | Muy baja (refutada, sección 8) | — |
| H12 | El ancho del espacio depende de la letra siguiente: es más estrecho ante `k`, `l`, `a` que ante `o` | Alta para `k` y `l`, media para `a` (confirmada en folios nuevos, sección 11; la 12 sugiere que también cuenta la letra anterior) | Que en otros folios, con la misma medida, `y\|k` y `y\|l` midan igual que `y\|o` |
| H5 | `-m` al final de línea es una abreviatura: sustituye a `-l`, `-r` o `-aiin` tras `a`/`o` | Media-alta (secciones 18 a 22: sobre todo a fin de renglón; la mitad en fin de párrafo, etiquetas, radios y círculos; apenas ante un dibujo) | Que no dependa del espacio libre medido en las imágenes |
| H6 | Los rótulos de recipientes son nombres específicos | Baja (ganaba un poco en la 13; en la 14, los recipientes no son más raros que las plantas) | Que otros rótulos de igual longitud y contexto sean igual de únicos |
| H7 | El texto carece de mensaje (autocopia o tabla) | Abierta (ningún modelo, con o sin mensaje, da las siete huellas, sección 13; cae la rejilla de piezas independientes, sección 14; la copia con un signo cambiado predice mal las palabras nuevas, sección 21; un modelo de piezas sin mensaje llega a 8,80 de 9, sección 24, lo que no la prueba; en la prueba de largo alcance no aparece ninguna señal que exija un mensaje, pero un cifrado por páginas podría dar lo mismo, sección 25; el de bloques cortos con tablas por página falla en el orden y en las repeticiones cercanas, y las páginas con la misma planta no comparten vocabulario, sección 26; en el duelo a presupuesto igual gana por poco el modelo sin mensaje, pero caen los dos: al Voynich le sobran parejas para uno y le falta orden para el otro, sección 27; con rimas y palabras partidas, entre palabras sin parecido quedan parejas de más en B, casi todas entre las mismas familias, y no se confirma orden propio, sección 28; las parejas de la mano 2 predicen las de la mano 3, y al revés, cosa que S1 no da, pero el sentido no llega al corte, sección 29; ni el color del agua de Balnearia ni el anillo del Zodíaco se notan en el vocabulario, al nivel medido, sección 30; la prueba de tres palabras seguidas no se puede hacer con tan poco texto, sección 31) | Que ningún generador sin contenido reproduzca a la vez el orden, la agrupación y el efecto del tema |
| H13 | Los pesos de las piezas de palabra cambian por bloques de hojas, no por el dibujo | Media en A, baja en B (secciones 15 a 17) | Que otra Botánica de la mano 1 junto a Farmacéutica usara las piezas de A–G |
| H14 | La secuencia `e`+`d` (y con ella `-edy`) funciona como un interruptor entre A y B, en cualquier posición de la palabra | Media-alta (secciones 17 y 18) | Una hoja con texto suficiente y entre el 2 y el 8 % de palabras con `ed` |
| H15 | El renglón tiene reglas propias en los márgenes: al empezar, `ch-`, `sh-` y `a-` toman `d-`, `y-`, `s-` o `t-`; al cerrar, la consonante final pasa a `-m`. `y-` y `t-` ante `ch-`/`sh-` son solo de página; `d-`, `s-` y `-ly` salen en cualquier corte; `-m` marca el margen, con un nivel menor en cualquier final | Media-alta para la regla y para `y-`/`t-`, media para `-m` (secciones 20 a 23; en A, el margen derecho atrae además palabras en `d-`) | Que, al quitar ese signo, las primeras palabras no se parezcan a las `ch-`, `sh-`, `a-` del interior |
| H16 | El renglón es una unidad: el enlace entre el final de una palabra y el comienzo de la siguiente se corta al cambiar de renglón | Alta en B, media en A (sección 22); las palabras repetidas a 1–2 de distancia tampoco cruzan el salto (sección 26), ni las rimas, en A y en B (sección 28), ni la afinidad entre familias de palabras en B (sección 29) | Que con otra transcripción las parejas de un renglón al siguiente casen mejor que barajadas |
| H17 | Dentro del renglón, el enlace entre palabras se debilita en los huecos más anchos | Media-alta en B, sin decidir en A (sección 23); la causa, indicio de parejas habituales y no de distancia (sección 24) | Que en otros folios, con la misma medida, el cuarto más ancho enlace como el más estrecho |

### Primera prueba de H4

En las palabras con `p` (n=1203) y `f` (n=325) de la primera línea de párrafo, cambié ese signo y miré cuántas pasan a ser palabras conocidas en el resto del texto:

| | Sin cambiar | → `t` | → `k` | → `d` | → `l` | → `r` | → `s` | → `ch` | Borrar |
|---|---|---|---|---|---|---|---|---|---|
| `p` | 34 % | 56 % | 54 % | 40 % | 46 % | 27 % | 22 % | 21 % | 66 % |
| `f` | 15 % | 55 % | 58 % | 39 % | 35 % | 22 % | 19 % | 19 % | 59 % |

`t` y `k` encajan mejor que cualquier otro signo, pero borrar `p`/`f` encaja aún más. Eso favorece en parte la idea del adorno, aunque las palabras cortas son más fáciles de encontrar. La prueba no decide entre ambas lecturas.

## 6. ¿Hay una regla que convierta A en B?

**Resultado:** hay reglas parciales que generalizan, no una conversión completa.

### Diseño

- Solo Botánica, para que el tipo de dibujo sea el mismo en A y B.
- Folios de prueba fijados antes de ajustar (`analisis/holdout.json`), por pliegos enteros: 39 páginas A y 14 páginas B reservadas. B solo tiene 8 pliegos, así que se repitió con otras 11 particiones, que se solapan entre sí.
- Reglas de prefijo, sufijo o glifo, aplicadas al 50 % o al 100 % de los casos, con un máximo de 12. El número se eligió con validación interna.
- Medida: qué parte de la distancia entre A y B se cierra en los folios reservados. 0 % es no hacer nada; 100 % es predecir B con otras páginas de B.

### Generalización

| | Distancia de vocabulario (JSD) | Bits por palabra |
|---|---|---|
| Partición principal | 60 % | 59 % |
| Media de 12 particiones [mín., máx.] | 55 % [25, 65] | 58 % [34, 69] |
| Solo cambiar frecuencias, sin crear formas | 4 % | −7 % |
| Control: A con 4 reglas ocultas | 85 % | 84 % |
| Control: italiano → español | 27 % | −17 % |
| Control: latín → italiano | 29 % | 14 % |
| Control: inglés medio → español | 38 % | −56 % |
| Farmacéutica A → Recetas B (secciones no usadas) | 31 % | 22 % |
| Farmacéutica A → Balnearia B (secciones no usadas) | 27 % | 38 % |

- En el control con reglas ocultas, el método recuperó `o→a` y `y→ar` en 4 de 4 intentos y `ol→edy` en 3 de 4. No recuperó `ch→qok` como tal.
- Hay algo de sobreajuste: en la partición principal, con 12 reglas, la JSD es 0,40 en entrenamiento y 0,47 en prueba. Más reglas casi no ayudan (0,467 con 20).

### Reglas más estables

| Regla | Particiones (de 12) | Ejemplo por 10 000 palabras |
|---|---|---|
| `-ol → -edy` | 12 | `chol` 272 → 29; `chedy` 0 → 188 |
| `d- →` (nada) | 11 | `daiin` 486 → 211; `aiin` 48 → 205 |
| `-o → -dy` | 9 | |
| `-chy → -ar` | 8 | |
| `cho- → che-` | 7 | |

### ¿Conectan palabras concretas?

- **A favor:** las reglas crean 770 formas ausentes de A y del B de entrenamiento. El 18,7 % existe en otras páginas de B, frente al 7,0 % con reglas al azar (p=0,003).
- **A favor:** en 5 de 11 reglas de prefijo o sufijo, el cambio aprendido es el que mejor empareja las raíces de A con las de B no visto.
- **En contra:** la ventaja es pequeña (`-edy` 0,60; `-eey` 0,58), y en las otras 6 reglas hay un cambio mejor.
- **En contra:** con un A de raíces y finales mezclados al azar, las reglas mejoran la JSD lo mismo (0,121 de media en ambos casos, 6 particiones). En bits por palabra, el A real mejora el doble (1,97 frente a 0,99). Buena parte de la mejora viene de repartir terminaciones, no de emparejar palabras.
- **No es fija:** `chol` y `chedy` conviven en B, y `dol` no pasa a `dedy` (0 casos en Botánica B; 2 en todo B, ver sección 7).

### Qué cambia en las hipótesis

- **H3, reforzada:** A y B comparten raíces y mecanismo, y difieren sobre todo en las terminaciones.
- **H3b, refutada** para este tipo de reglas: ninguna conversión fija explica B.
- **H7, sigue abierta:** dos hábitos de escritura distintos encajan con un texto con mensaje y con uno sin él.
- **Sin resolver:** si la diferencia es de dialecto, de ortografía, de tabla de cifra o de evolución del copista. A y B también coinciden con manos distintas, así que no se puede separar escriba de variedad.
- **Cuidado con la circularidad:** Currier separó A y B en parte por terminaciones como `-dy`. Que `-edy` los distinga no es un hallazgo nuevo; que las reglas acierten en páginas no vistas sí es información.

La prueba de contexto dentro de B está en la sección 7.

## 7. ¿Decide el contexto entre `-ol`/`-edy` y entre `d-`/sin `d-`?

**Resultado:** la `d-` inicial se predice bien por el último signo de la palabra anterior, solo dentro de la línea. La elección `-ol`/`-edy` casi no se predice.

### Método

- Se predice la variante sabiendo ya la raíz. La medida es el porcentaje de la incertidumbre restante que elimina cada bloque, en pliegos no vistos. 0 % es no ayudar; por debajo de 0 es ruido.
- Bloques: sección y mano; maquetación (posición en línea y párrafo); unión (signo final de la anterior e inicial de la siguiente); resto de las palabras vecinas; palabras a distancia 2.
- Maquetación y vecinas se separan usando solo palabras del interior de la línea, y añadiendo las vecinas después de la maquetación.
- Se excluyen las palabras junto a un espacio dudoso, porque `or,aiin` podría ser una sola palabra. Los controles no tienen ese problema.

### Resultado y controles (interior de línea)

| Par | n | Sección + maquetación | Unión | Resto de vecinas |
|---|---|---|---|---|
| Voynich B: `aiin`/`daiin`, `ain`/`dain` | 505 | 4 % | **46 %** | 1 % |
| Voynich B: todas las palabras con y sin `d-` | 1216 | 9 % | **34 %** | −1 % |
| Voynich B: `chol`/`chedy`, `shol`/`shedy` | 858 | 3 % | 6 % | 0 % |
| Voynich B: todas las raíces, `-ol`/`-edy` | 1401 | 0 % | 3 % | −1 % |
| Italiano, unión: e/ed, a/ad, o/od | 1461 | −2 % | 42 % | −1 % |
| Italiano, unión: amor/amore | 916 | 0 % | 30 % | 1 % |
| Latín, unión: a/ab, e/ex, ac/atque | 592 | −1 % | 40 % | −1 % |
| Italiano, gramática: -o/-a | 1035 | 0 % | 14 % | **33 %** |
| Italiano, gramática: -o/-i | 1114 | −1 % | 19 % | **19 %** |
| Latín, gramática: -um/-o | 691 | 0 % | 13 % | **13 %** |
| Cifra simulada, homófonos al azar | 1058 | −1 % | −2 % | −6 % |
| Cifra simulada, homófonos por turno | 1050 | −1 % | 9 % | **28 %** |
| Cifra simulada, homófono según el signo siguiente | 1063 | 1 % | 41 % | −1 % |

El par latino -us/-um solo tiene 200 casos y no es fiable (8 % en total). En los pares del Voynich, las vecinas superan siempre a 39 barajados dentro de la misma página y zona de línea (p=0,025, el mínimo posible con esa prueba).

### Maquetación

- **`d-` al inicio de línea:** en B la llevan el 90 % de los casos (n=195), frente al 36 % en el interior. En A, 82 % y 75 %.
- **La unión no cruza el salto de línea.** Tras `r`, en B, hay `d-` en el 6 % de los casos dentro de la línea (n=452) y en el 91 % si `r` cerraba la línea anterior (n=22).
- Con todas las posiciones, la maquetación y la sección explican por sí solas un 18 % de `d-` en B, y entre 0 y 5 % de `-ol`/`-edy`.

| % con `d-` tras… | `y` | `l` | `n` | `r` | `s` |
|---|---|---|---|---|---|
| Voynich B | 70 | 48 | 24 | 6 | 1 |
| Voynich A | 93 | 88 | 78 | 50 | 22 |

El orden es el mismo en A y en B; cambia el nivel general.

### `-ol`/`-edy`: página y sección

- La poca señal viene de la palabra siguiente (4–8 %), no de la anterior (0 %).
- La proporción cambia con la sección: `chedy`/`shedy` son el 94 % en Balnearia y el 79 % en Recetas.
- Varía entre páginas más de lo esperable por azar, a igual sección y mano (×1,4 en `ch`/`sh`; ×2,2 en todas las raíces).
- No alterna: una cifra que usara homófonos por turno daría menos variación que el azar (×0,37 en la simulada).

### El hueco `dol`/`dedy`

Es una regla general sobre qué signo puede ir antes de `e`, no una rareza de `d`.

| Raíz | con `-ol` | con `-edy` | `-edy` esperado |
|---|---|---|---|
| `d` | 43 | 2 | 141 |
| `s` | 45 | 0 | 148 |
| `l` | 35 | 0 | 115 |
| `r` | 18 | 0 | 59 |
| `p` | 16 | 0 | 53 |
| `q` | 136 | 1 | 447 |

- En B, `e` sigue a `ch`, `sh`, `k`, `t` y sus combinaciones el 25–71 % de las veces. Tras `d`, `l`, `r`, `s`, `p`, `f`, `a`, `o` o `q`, entre el 0 y el 2,4 %.
- En A se repite (13–32 % frente a 0–6 %), aunque la regla se dedujo mirando B.
- Con un `ch` o `sh` en medio, el hueco desaparece: `dchedy` 28, `dshedy` 32, `lchedy` 115.
- No depende de que la raíz sea corta: `ch`, `sh`, `k` y `t` son raíces de un signo y sí dan `-edy`.

### Qué cambia en las hipótesis

- **Reforzada, H8:** `daiin` y `aiin` se comportan como variantes de una misma forma según la unión, igual que «e/ed».
- **Reforzada, H3:** A y B comparten la regla de unión y la regla de `e`.
- **Debilitada, H9:** `-ol`/`-edy` no se comporta como la concordancia italiana o latina.
- **Debilitada:** una cifra que elija homófonos al azar palabra por palabra no produce la regla de `d-`. Una que los elija por turno tampoco encaja con `-ol`/`-edy`.
- **Debilitada, H4 en su versión simple:** `p` y `f` casi nunca van ante `e`, y `t` y `k` sí. No son intercambiables sin más.
- **Sigue abierta, H7:** una regla de unión puede venir de una lengua, de una cifra o de un hábito del copista.
- **Límite:** que el contexto no prediga `-ol`/`-edy` no demuestra que sean equivalentes. `chol` y `chedy` pueden ser dos palabras distintas.

La prueba sobre los espacios está en la sección 8, que matiza la lectura de `daiin`/`aiin` como variantes.

## 8. ¿Son los espacios límites de palabra reales?

**Resultado:** la mayoría marca unidades reales del sistema, sin que se pueda decir si son palabras, sílabas o grupos de cifra. Una minoría, concentrada en unas pocas uniones, se comporta como si no hubiera corte.

**Cifras recalculadas.** La primera versión contaba como espacio normal el corte que deja un dibujo en mitad del renglón: 742 uniones, el 2,4 % del total, pero repartidas de forma desigual (5,3 % en A y 1,1 % en B). Sin ellas ninguna conclusión cambia. Lo que más se mueve es `d-` tras `s` en A (de 22 % a 15 %) y la fusión de débiles en B (de 29,6 % a 26,8 %). Las tablas ya llevan los valores nuevos.

### ¿Predicen los signos vecinos el espacio?

Porcentaje de la incertidumbre «¿hay espacio aquí?» eliminada en datos no vistos, con unas 10 000 palabras por texto y sin espacios dudosos.

| Texto | 1 signo a cada lado | 3 signos a cada lado | 1 signo, palabras barajadas |
|---|---|---|---|
| **Voynich A** | **71 %** | **76 %** | 72 % |
| **Voynich B** | **78 %** | **83 %** | 79 % |
| Italiano | 38 % | 60 % | 40 % |
| Latín | 37 % | 66 % | 37 % |
| Español | 47 % | 66 % | 46 % |
| Inglés medio | 41 % | 66 % | 42 % |
| Latín con grafías de copista | 55 % | 75 % | 55 % |
| Italiano, un espacio por sílaba | 61 % | 81 % | 56 % |
| Italiano, bloques cortados al azar | −1 % | −11 % | 12 % |
| Cifra verbosa, letra → grupo, espacios reales | 42 % | 62 % | 43 % |
| Cifra verbosa, bloques de 1–2 letras | 27 % | 57 % | 27 % |
| Cifra tipo Naibbe | 85 % | 93 % | 85 % |

- El espacio del Voynich es mucho más predecible que en las lenguas. Con más contexto la distancia se reduce y se acerca al latín de copista y a las sílabas.
- Barajar las palabras no cambia nada: la predicción viene de que cada signo tiene su sitio dentro de la palabra, no de las uniones.
- **Por sí solo no demuestra espacios falsos.** Unas grafías distintas al principio y al final (s larga, v/u, abreviaturas) también suben la cifra. Ese latín lo generé con reglas mías.
- Sí descarta los espacios puestos al azar, que serían impredecibles.
- La cifra tipo Naibbe está hecha con trozos de Voynich B, así que su valor alto no es una prueba independiente.

### ¿Son iguales las uniones dentro y fuera de palabra?

Se compara qué pares de signos se buscan o se evitan a través del espacio y dentro de palabra. Se excluyen los espacios dudosos y las palabras de un solo signo.

| Texto | Parecido dentro/fuera (rho) | Con palabras barajadas | Fuerza de la regla fuera (dentro = 1) |
|---|---|---|---|
| **Voynich A** | **0,70** | 0,38 | 0,20 |
| **Voynich B** | **0,61** | 0,25 | 0,20 |
| Italiano | 0,20 | 0,08 | 0,10 |
| Latín | 0,08 | 0,00 | 0,00 |
| Español | −0,01 | −0,03 | 0,00 |
| Inglés medio | 0,11 | 0,03 | 0,00 |
| Italiano por sílabas | 0,50 | 0,20 | 0,25 |
| Italiano, bloques al azar | 0,96 | 0,53 | 1,10 |
| Cifra verbosa, letra → grupo | 0,01 | 0,06 | 0,05 |
| Cifra tipo Naibbe | 0,11 | 0,11 | 0,00 |

- El parecido es alto y se mantiene en Botánica, Balnearia y Recetas de B (0,56–0,64). Los pares comparables cubren algo más del 60 % de las uniones.
- La regla es la misma, pero mucho más débil a través del espacio. Si los espacios fueran cortes arbitrarios, la fuerza estaría cerca de 1.
- La columna barajada no usa el mismo filtro de palabras de un signo. En A, parte del parecido (0,38) queda aun barajando.

**La prueba de la `d-`** (% con `d` ante `aiin`, `ain`, `air`, `ar`, `al`, `am`, `or`, `ol`):

| Signo previo | B, tras espacio | B, dentro | A, tras espacio | A, dentro |
|---|---|---|---|---|
| `y` | 63 % | 52 % (n=29) | 92 % | 83 % (n=47) |
| `l` | 44 % | 10 % | 85 % | 35 % |
| `n` | 21 % | 6 % (n=17) | 76 % | 0 % (n=2) |
| `r` | 5 % | 1 % | 48 % | 1 % |
| `s` | 1 % | 0 % | 15 % (n=52) | 0 % |

El orden es el mismo dentro y fuera: `yd` se busca, `rd` y `sd` se evitan. Dentro de palabra la regla es más estricta.

### Espacios firmes y débiles

- Los espacios que la transcripción marca como dudosos son el 8–9 % de media, pero el 28–47 % en `r|a`, `s|a`, `l|a`, `l|k` y `o|l` (B). Tras `n` ante `ch` o `sh`, y en `y|o`, son el 0–1 %.
- Definí como débiles las uniones con un 25 % o más de dudosos en la mitad de los pliegos, y las medí en la otra mitad. Son el 8 % de los espacios en B y el 6 % en A.
- Al juntar las dos palabras de una unión débil no dudosa, sale una palabra que ya existe el 26,8 % de las veces en B y el 15,5 % en A. En las firmes, el 2,7 % y el 2,9 %.
- Eso depende del tipo de unión, no de la pareja concreta: otras palabras con la misma unión dan casi lo mismo (24,2 % en B).
- **Límite:** «dudoso» es el juicio de los transcriptores. Las distancias se miden en las secciones 9 a 11.

### ¿Sigue `chol`/`chedy` una regla parecida?

% de incertidumbre eliminada en B por cada signo vecino, descontadas sección y mano:

| Variante | Final de la anterior | Inicio de la siguiente |
|---|---|---|
| `d-` / sin `d-` | **31** | 1 |
| `l-` / sin `l-` | **11** | 1 |
| `o-` ante `k`, `t` / sin `o-` | **15** | 0 |
| `y-` / sin `y-` | **13** | 1 |
| `qo-` / `o-` | **11** | 0 |
| `ch-` / `sh-` | 0 | 2 |
| **`chol`/`chedy`, `shol`/`shedy`** | **−1** | **7** |
| `-ar` / `-al` | 0 | 7 |
| `chey`/`chedy`, `shey`/`shedy` | 3 | 3 |
| `chor` / `chol` | 0 | 0 |
| `-aiin` / `-ain`, `-eedy` / `-edy`, `chedy` / `chdy` | 0 | 0 |

- **El final de la palabra anterior no influye en `chol`/`chedy`:** hay `-edy` entre el 83 % y el 89 % tras `y`, `l`, `n` o `r`. Mirar dos signos tampoco muestra un patrón claro.
- **La siguiente influye un poco:** `-edy` es el 95 % ante `q` y el 33 % ante `k` (n=21). `l|k` es justo una unión débil.
- Si se borra la `q-` de la palabra siguiente, el efecto baja de 6,9 a 4,5. Una parte es que `q-` prefiere ir tras `y`, no que `chedy` se elija por la siguiente.
- **Patrón general:** los principios de palabra se ajustan al final de la anterior; los finales dependen poco de la siguiente. Se probaron 14 variantes, así que los efectos de 3 puntos o menos no son concluyentes.

### Qué cambia en las hipótesis

- **Gana, H10:** existen espacios débiles que no siempre separan unidades.
- **Matizada, H8:** `aiin` tras `r` o `s` puede ser, en parte, el final de la palabra anterior y no una variante de `daiin`. Encaja con que al inicio de línea, donde el corte es seguro, `d-` suba al 90 %.
- **Gana algo, H2:** las unidades se parecen más a sílabas que a palabras de las lenguas probadas.
- **Gana, H3:** A y B comparten las mismas uniones.
- **Pierde, H9:** `chol`/`chedy` tampoco sigue la regla de la palabra anterior. Es una elección distinta de la de `d-`.
- **Pierde fuerza:** una cifra que genere cada palabra por separado. Ninguna de las simuladas reproduce el parecido entre uniones.
- **Refutada, H11:** los espacios no están puestos al azar.
- **Sigue abierta, H7:** también un hábito de escritura sin mensaje puede ajustar el inicio de cada palabra a la anterior.

**Siguiente prueba recomendada:** medir en imágenes de alta resolución el ancho de los espacios `r|a`, `s|a` y `l|k` frente a `y|q`, `y|o` y `n|ch`. Es la única forma de confirmar los espacios débiles sin depender del juicio de los transcriptores.

## 9. ¿Son más estrechos los espacios débiles en el pergamino?

**Según el criterio fijado de antemano, el resultado es no concluyente.** Los espacios débiles miden cerca de la mitad que los firmes (índice 0,52; IC 95 % de 0,46 a 0,57). El intervalo cruza el límite de 0,50, así que no se pueden llamar «accidentales» ni «intermedios». Sí queda descartado que sean tan anchos como los firmes.

El método y el criterio se escribieron antes de descargar las imágenes: [prerregistro_espacios.md](protocolos/prerregistro_espacios.md), con fecha y huella en `prerregistro_espacios.sha256.txt`.

### Muestra y controles de calidad

Ocho folios de Yale (18,8 MB): 1v, 99r y 58v (A); 39v, 76v, 105v, 113v y 66r (B). Son 241 renglones y 10 568 uniones de signos.

| Control | Resultado |
|---|---|
| Renglones trazados frente a transcritos | 241 de 241, vistos uno a uno sobre la imagen |
| Cada transcripción encaja mejor en su renglón que en los dos de arriba y abajo | 265 de 265 trozos |
| Marca entre los dos signos correctos, 72 uniones al azar | 71 bien, 1 dudosa |
| Uniones sin medida posible | 118 (1,1 %) |

El programa que coloca los signos no sabe dónde hay espacios. La revisión de las 72 uniones no fue ciega del todo: la categoría no aparecía, pero se veían las letras y el hueco.

### Resultado principal

El hueco es la menor distancia horizontal entre tintas, en anchos medios de signo del renglón. El incremento descuenta lo que esas letras ya se separan dentro de palabra. El índice es incremento débil / incremento firme: 0 es como dentro de palabra; 1, como un espacio firme.

| Categoría | Casos | Hueco medio | Incremento (IC 95 %) |
|---|---|---|---|
| Dentro de palabra | 7955 | 0,18 | — |
| Débil | 205 | 0,95 | 0,58 (0,52–0,64) |
| Firme | 592 | 1,24 | 1,11 (1,09–1,16) |

![Recortes elegidos por percentil, no a ojo](figuras/recortes_huecos.png)

| Variante | Índice (IC 95 %) | Casilla |
|---|---|---|
| **Principal** | **0,52 (0,46–0,57)** | **No concluyente** |
| Control de remates curvos (filas centrales) | 0,56 (0,49–0,61) | No concluyente |
| Columnas totalmente vacías | 0,52 (0,47–0,58) | No concluyente |
| Normalizado por altura | 0,53 (0,47–0,58) | No concluyente |
| Remuestreo de folios enteros | 0,52 (0,40–0,61) | No concluyente |
| Mismo control para débiles y firmes | 0,66 (0,61–0,71) | Intermedia |
| Sin espacios dudosos | 0,62 (0,55–0,68) | Intermedia |
| Solo débiles dudosos (59) | 0,27 (0,22–0,31) | Accidental |
| Currier A | 0,42 (0,30–0,55) | No concluyente |
| Currier B | 0,54 (0,48–0,60) | No concluyente |
| Con medianas (no prerregistrada) | 0,44 (0,36–0,47) | Accidental |

- **Los débiles no son huecos normales de palabra.** Solo el 7,8 % queda por debajo del umbral que separa mejor «dentro» de «firme».
- **Tampoco son firmes.** Ninguna variante alcanza 0,80, ni en el extremo del intervalo.
- **La etiqueta depende del método.** Según la variante sale «accidental», «intermedia» o «no concluyente». Por eso no se elige una.
- **La forma de `r`, `s`, `l`, `y` no lo explica:** en las filas centrales, sin remates, el índice casi no cambia.
- **Mano 3:** 0,42 (0,31–0,66) en A y 0,60 (0,52–0,68) en B. Los intervalos se solapan: no hay diferencia demostrada.

### ¿Dos grupos o una escala continua?

Los pares `ra`, `sa`, `la`, `lk`, `ol` miden de media 0,28 sin espacio transcrito, 0,65 con espacio dudoso y 1,07 con espacio seguro. En el histograma conjunto no hay un valle entre grupos. Eso encaja con una escala continua que el transcriptor corta en algún punto, pero no la demuestra: dos grupos solapados darían algo parecido.

Hay además una **circularidad**: los transcriptores ya se guiaron por el ancho. Un `ra` estrecho se anotó unido y uno ancho, separado. Eso agranda la diferencia entre débil e intra, y por tanto sube el índice.

### `aiin` y `daiin`: potencia justa

| | Casos | Hueco | Incremento |
|---|---|---|---|
| `aiin` tras `r`, `s` | 43 | 1,05 | 0,63 |
| `daiin` tras `y` | 19 | 1,32 | 1,19 |

- **Con el control previsto** la diferencia es −0,56 (−0,80 a −0,29): el hueco de `aiin` es menor.
- **Ese control no es simétrico:** `yd` solo aparece 4 veces dentro de palabra. Con el mismo control en ambos lados baja a −0,34 (−0,55 a −0,15), y en las filas centrales a −0,16 (−0,37 a 0,06), que incluye el cero.
- **Lectura:** hay un indicio de que `aiin` va más pegado, sin conclusión firme. Con 19 casos solo se detectan diferencias de unas 0,8 desviaciones típicas, y 12 de los 19 vienen de dos folios (105v y 76v). En A hay 6 y 4 casos: no permite decir nada.
- **`aiin` no es especial:** mide lo mismo que los demás `r|a` y `s|a` (1,05 y 1,03).
- **`daiin` a inicio de línea** (17 casos) no tiene hueco anterior. Empieza 0,3 anchos de signo más adentro que otras palabras (0,05 a 0,53). Es solo descriptivo.

### Qué cambia en las hipótesis

- **H10, algo reforzada (rectificado en la sección 10):** superó la prueba que podía refutarla, porque los débiles no miden igual que los firmes. Falta saber si son cortes accidentales o una separación menor intencionada.
- **Pierde fuerza la idea de que todos los espacios transcritos son equivalentes.** Conviene tratar los dudosos en pares débiles como uniones: miden mucho menos (índice 0,27).
- **`aiin`/`daiin` como variantes por contexto (sección 7):** ni gana ni pierde.

**Siguiente prueba:** ampliar a folios con muchos `y daiin`. Con unos 60 casos por grupo se detectaría media desviación típica. Una segunda transcripción independiente ayudaría con la circularidad.

### Desviaciones del prerregistro

Todas se decidieron antes de calcular resultados por categoría, salvo la última.

1. **Umbral de tinta:** el inicial perdía la tinta clara. Se bajó el parámetro de Sauvola, se añadió un contraste mínimo por página y se quitaron motas de menos de 30 píxeles, no de 12.
2. **Renglones:** el trazado automático se saltaba líneas. Se fijó a mano la altura inicial de todas, y los límites laterales donde un dibujo toca el texto. Ninguna posición de hueco se tocó a mano.
3. **Agujero de 99r:** su primer renglón se midió en dos trozos.
4. **Control de `q`:** solo hay un `q` dentro de palabra. Sin los firmes con `q` el índice es 0,50 (0,45–0,56) (posterior).

## 10. Espacios débiles por pareja, mezcla y base

**No aparecen parejas que sean espacios reales y otras que sean uniones, ni dos poblaciones mezcladas.** Buena parte de la estrechez de los débiles se debe a la letra que sigue: ante `a` y `k` también son estrechos los espacios de otras parejas. Por eso se retira el refuerzo que la sección 9 daba a H10.

Todo lo de esta sección es exploratorio: usa los mismos 8 folios y se decidió después de ver los resultados.

### Desglose por pareja

![Hueco de cada unión por pareja](figuras/huecos_por_pareja.png)

| Pareja | Espacios (dudosos) | Hueco bruto (IC 95 %) | Casos de base | Base intra (IC 95 %) | Incremento (IC 95 %) |
|---|---|---|---|---|---|
| `o\|l` | 21 (11) | 0,73 (0,64–0,83) | 305 | 0,22 (0,20–0,24) | 0,51 (0,41–0,61) |
| `l\|k` | 36 (12) | 0,82 (0,76–0,88) | 82 | 0,33 (0,29–0,36) | 0,49 (0,43–0,56) |
| `l\|a` | 16 (5) | 0,84 (0,66–1,03) | 42 | 0,24 (0,19–0,29) | 0,60 (0,42–0,78) |
| `s\|a` | 19 (4) | 1,00 (0,80–1,20) | 34 | 0,53 (0,44–0,64) | 0,47 (0,26–0,69) |
| `r\|a` | 113 (27) | 1,04 (0,98–1,11) | 39 | 0,39 (0,33–0,46) | 0,65 (0,56–0,74) |

- **El orden por pareja existe en el hueco bruto** (p < 0,001, permutando dentro de folio), pero explica solo el 10 % de la variación y las parejas se solapan mucho.
- **Al descontar la base de cada pareja, las diferencias no quedan demostradas** (p = 0,06; 4 % de la variación).

### Por escriba y variedad

Hueco medio de los espacios débiles y número de casos:

| Pareja | Mano 1, A | Mano 3, A (58v) | Mano 2, B | Mano 3, B (105v, 113v) | Mano 5, B |
|---|---|---|---|---|---|
| `o\|l` | 0,80 (5) | 0,47 (1) | — | 0,70 (14) | 1,11 (1) |
| `l\|k` | 0,80 (7) | 1,04 (2) | 0,69 (3) | 0,82 (20) | 0,84 (4) |
| `l\|a` | — | 0,59 (7) | — | 1,12 (7) | 0,69 (2) |
| `s\|a` | 1,09 (1) | 0,90 (6) | 0,80 (4) | 1,16 (8) | — |
| `r\|a` | 0,99 (5) | 0,90 (21) | 1,04 (20) | 1,11 (61) | 0,93 (6) |
| Firmes | 1,11 | 1,23 | 1,34 | 1,23 | 1,09 |

- **Mano 3:** a igual pareja, los débiles son 0,23 más estrechos en A que en B (IC 0,05 a 0,39), mientras que los firmes miden igual (1,23). Es un indicio: todo el lado A es un solo folio, y sus bases tienen a veces 2 casos.
- Las demás casillas son demasiado pequeñas para comparar parejas dentro de cada escriba.

### ¿Una campana o dos poblaciones?

- **Se descarta la mezcla de «uniones» y «espacios firmes».** Sin contar la base, las uniones están en 0 y los firmes en 1,15; los débiles se concentran entre ambos (media 0,59). Ese modelo ajusta mucho peor que una sola población (ΔBIC > 300) y no reproduce la distribución (p < 0,002).
- **Hay una sola cresta** (prueba de Silverman, p = 0,68), también en `r|a` por separado (p = 0,72).
- **El método habría visto la mezcla:** con mezclas simuladas de 205 casos la detecta casi siempre (98–100 %), incluso con solo un 10 % de uniones.
- **La forma no es una campana simétrica:** tiene cola hacia la derecha. Dos campanas muy solapadas (0,41 y 0,72) ajustan casi igual que una sola población asimétrica (ΔBIC 2,3), y ninguna está pegada a los extremos.
- **Límite:** los huecos más estrechos ya se transcribieron como unión y faltan en esta muestra. Al incluirlos, `ra` y `sa` siguen sin valle. En `la` y `lk` dos campanas ajustan mejor (0,28 y 0,74), aunque tampoco hay dos crestas claras.

### Control de la base intra-palabra

- **Revisión visual:** 196 casos, todos los de `ra` (39), `sa` (35) y `la` (42), y 40 de `lk` y 40 de `ol`. Hay 2 malos: un `lk` mal alineado en 113v y un `s` de lectura dudosa en 99r. Sin ellos el índice pasa de 0,52 a 0,53.
- **Uniones con hueco visible:** 15 casos transcritos unidos parecen llevar espacio (6 de `ra`, 4 de `sa`, 5 de `lk`). Es un juicio de una sola persona lectora, sin ver la cifra. Quitarlos sube el índice a 0,54, y es una corrección extrema, porque solo elimina casos anchos.
- **`sa` es la base menos fiable:** 34 casos, y el 41 % supera 0,51. Casi siempre es una `s` a comienzo de palabra, separada del resto.
- **La asimetría sí importaba.** Al débil se le descontaba la pareja exacta (0,37) y al firme solo la letra derecha (0,13). Con la misma base para ambos (letra izquierda más letra derecha) son 0,32 y 0,25, y el índice sube a **0,63 (0,57–0,69)**.

El veredicto prerregistrado no cambia, porque el método se fijó antes. Pero 0,52 subestima los espacios débiles; 0,63 es mejor estimación y caería en «intermedia».

### El control que faltaba: la letra siguiente

Los firmes van seguidos de `o`, `q`, `ch`, `sh`, y los débiles de `a`, `k`, `l`. Se comparaban letras distintas.

| Espacio | Incremento con la misma base (IC 95 %) | Respecto a firmes |
|---|---|---|
| Firmes | 1,00 (0,95–1,04) | 1 |
| Otras parejas ante `a`, `k`, `l` (188) | 0,75 (0,69–0,81) | 0,75 (0,68–0,81) |
| Débiles (205) | 0,63 (0,58–0,68) | 0,63 (0,57–0,69) |

- **Tras la misma letra el espacio cambia con la siguiente:** `n,y|a` mide 0,98 y `n,y|o`, 1,33; `y|k` mide 0,85 y `y|o`, 1,39.
- **Ante la misma letra, los débiles casi se igualan:** `r,s,l|a` mide 1,01 y `n,y,d|a`, 0,99; `l|k` mide 0,82 y `y,r,n|k`, 0,89.
- **Queda una diferencia pequeña:** −0,12 (−0,21 a −0,03). Con solo espacios seguros es −0,05 (−0,14 a 0,04), que incluye el cero.
- **La excepción es `o|l`:** 0,73 frente a 1,07 en otros espacios ante `l`. Son 21 casos, 11 dudosos. Es la candidata más clara a unión parcial, pero tras `o` otros espacios también son estrechos, así que no está demostrado.

### Qué cambia en las hipótesis

- **H10 vuelve a «media».** La sección 9 la reforzó porque los débiles medían menos que los firmes, pero otros espacios ante `a`, `k`, `l` también miden menos. Conserva el apoyo estadístico de la sección 8 y los espacios dudosos: 24 % en `r,s,l|a` frente a 5 % en `n,y,d|a`.
- **Pierde fuerza la versión de dos clases** (espacio real o unión). Encaja mejor una escala gradual.
- **Los débiles transcritos como seguros** se comportan como otros espacios ante la misma letra. La cautela debe centrarse en los **dudosos**.
- **Gana una idea nueva (probada en la sección 11):** el ancho del espacio depende de la letra que sigue. Se refuta si, en folios nuevos y con el criterio fijado antes, `y|a` y `y|k` miden igual que `y|o`.

## 11. ¿Depende el ancho del espacio de la letra siguiente?

**Sí. En 12 folios nuevos, con el criterio sellado antes de descargarlos, el espacio es más estrecho ante `k`, `l` y `a` que ante `o` (H12 confirmada).** No se debe solo a la forma de los trazos. Tampoco se ve dentro de palabra ni cambia según qué palabra siga, así que la causa queda sin decidir.

`n|a` se queda en indicio. `o|l` cumple el criterio, pero con una reserva seria (más abajo).

### Muestra y controles

- **Folios:** A: 58r, 1r, 56r, 8r, 21v, 99v. B: 76r, 75r, 104r, 108r, 111r, 48v. Son 382 renglones, 3135 espacios (267 dudosos) y 12 659 uniones dentro de palabra, ya sin el 5 % de trozos peor ajustados.
- **1r se queda.** Está pálido, pero se trazaron sus 28 renglones, ningún trozo cae en el 5 % peor y solo 1 de 24 marcas revisadas estaba mal puesta (el límite era 4).
- **Alineación:** revisé a la vista todos los renglones contra la transcripción. De 474 trozos, solo un rótulo corto de 75r encaja mejor con el texto vecino.
- **Auditoría:** ninguna marca mal puesta en 72 uniones al azar. La hice yo mismo: el recorte no decía la categoría, pero las letras se ven.

### Contrastes prerregistrados

![Predicción y resultado de los cinco contrastes](figuras/contrastes_letra_siguiente.png)

Diferencias en anchos medios de signo, comparando dentro de cada folio, en la franja central del cuerpo (adonde no llegan las astas ni las colas).

| Contraste | Casos | Predicho | Obtenido (IC 95 %) | IC 99 % | Veredicto |
|---|---|---|---|---|---|
| `y\|k` − `y\|o` | 60 / 295 | −0,56 | **−0,63** (−0,72 a −0,54) | −0,75 a −0,50 | Confirmado |
| `y\|l` − `y\|o` | 129 / 295 | −0,24 | **−0,32** (−0,39 a −0,24) | −0,42 a −0,22 | Confirmado |
| `y\|a` − `y\|o` | 22 / 295 | −0,21 | **−0,23** (−0,38 a −0,10) | −0,43 a −0,05 | Confirmado, por poco |
| `n\|a` − `n\|o` | 34 / 134 | −0,27 | **−0,21** (−0,37 a −0,04) | −0,41 a 0,00 | Indicio |
| `o\|l` − `y,r,l\|l` | 31 / 161 | −0,40 | **−0,53** (−0,67 a −0,40) | −0,71 a −0,37 | Confirmado, con reserva |
| `y\|q` − `y\|o` (secundario) | 395 / 295 | — | −0,35 (−0,40 a −0,30) | −0,42 a −0,28 | Confirmado |
| `y\|ch,sh` − `y\|o` (secundario) | 253 / 295 | — | −0,17 (−0,23 a −0,11) | −0,24 a −0,09 | Confirmado |

### Los tres contrastes de potencia media

- **`y|a`: confirmado, pero frágil.** Son 22 casos. El intervalo del 99 % sigue bajo cero al quitar cualquier folio, aunque en el peor caso por solo 0,01. A altura completa la diferencia no se ve (−0,10; −0,29 a 0,08), y sin los renglones con límites puestos a mano se queda en indicio.
- **`n|a`: indicio, no confirmado.** El intervalo del 99 % toca el cero. La dirección coincide con lo predicho; el tamaño no queda fijado. En 111r, el folio con más casos (11), no hay diferencia (+0,06).
- **`o|l`: replicado según la regla sellada, pero la muestra no permite interpretarlo como un espacio más estrecho.**
  - Solo con los 14 seguros la diferencia es −0,41 (−0,58 a −0,24): mismo signo y más de la mitad, como se exigía.
  - De 520 uniones `o-l`, 489 van sin espacio. Hay un solo grupo de anchos con cola larga, no dos.
  - Solo 9 de los 31 «espacios» pasan de 0,8 anchos. Contando las transcritas unidas, pasa de 0,8 el 2,3 % de las uniones `o-l`; es la cola más larga que alcanzan las parejas que casi nunca llevan espacio (0,4 % de media, máximo 2,3 %).
  - Muchos de esos espacios pueden ser variación normal dentro de palabra que el transcriptor marcó como corte.
  - Los casos comparables son todos de B, y 129 de los 161 espacios de referencia son `y|l`.

### ¿Es solo la forma del trazo?

| Contraste | Franja central | Cuerpo entero | Altura completa | Franja central, descontado lo que esa letra deja dentro de palabra |
|---|---|---|---|---|
| `y\|k` | −0,63 | −0,56 | −0,45 | −0,58 (−0,67 a −0,48) |
| `y\|l` | −0,32 | −0,35 | −0,49 | −0,27 (−0,35 a −0,19) |
| `y\|a` | −0,23 | −0,25 | −0,10 | −0,23 (−0,38 a −0,09) |
| `n\|a` | −0,21 | −0,19 | −0,25 | −0,21 (−0,37 a −0,04) |

- **No es solo forma** en `y|k`, `y|l` y `y|a`: el estrechamiento está en la franja central y se mantiene al descontar la base de cada letra.
- **En `l` la forma suma algo:** a altura completa la diferencia crece, porque su cola se mete bajo la letra anterior.
- **En `o|l` este control dice poco:** la letra derecha es la misma en ambos lados y la base se anula.

### ¿Hábito caligráfico o algo de la palabra?

- **Dentro de palabra no hay estrechamiento.** Frente a `o`, los huecos ante `k`, `a` y `l` cambian 0,00 (−0,02 a 0,03), +0,01 (−0,01 a 0,02) y +0,05 (0,03 a 0,08). Había margen para verlo: el hueco medio ante `o` es 0,38. Según lo sellado, este nulo no descarta el componente caligráfico.
- **No depende de la palabra concreta.** Con el mismo folio, la misma letra delante y los mismos dos primeros signos detrás, la palabra no explica más que el azar (23,3 % frente a 21,3 %; p = 0,22). La pendiente con la frecuencia es −0,007 (−0,016 a 0,001), muy por debajo del límite de 0,05.
- **Lectura prevista para «no» y «no»:** es una regla propia del espacio, sin explicación decidida. No hay apoyo para una pausa lingüística que varíe con cada palabra. Una pausa ligada a la letra o clase inicial no se puede separar de la caligrafía con estos datos.

### Intentos de tumbarlo (exploratorio)

- **Permutando dentro de folio:** p < 0,001 en `y|k`, `y|l` y `o|l`; 0,007 en `y|a`; 0,015 en `n|a`.
- **Dentro del mismo renglón**, ajustando posición, letra anterior y longitud de la palabra, el orden frente a `o` es: `k` −0,43, `q` −0,29, `a` −0,26, `l` −0,19, `sh` −0,15, `ch` −0,11. Todos los intervalos excluyen el cero.
- **Sesgo del transcriptor:** si solo se cuentan las uniones con hueco mayor que 0,8, lleven o no espacio transcrito, `y|k` baja a −0,41 (−0,52 a −0,30) y `y|l` a −0,28. Parte del efecto de `y|k` puede venir de que ahí se aceptan espacios más estrechos, pero no todo.
- **Por escriba:** `y|k` es más estrecho en los diez folios comparables y en los cinco grupos de mano y variedad. En A es −0,44 (−0,66 a −0,20). Los demás contrastes dependen casi por completo de B.

![Recortes elegidos por percentil](figuras/recortes_letra_siguiente.png)

### Qué cambia en las hipótesis

- **Gana, H12:** pasa de idea exploratoria a resultado replicado en folios nuevos. Lo más sólido es `y|k` y `y|l`.
- **H12 se queda corta:** no es algo especial de `a`, `k`, `l`. También `q`, `ch` y `sh` van más cerca que `o`. Se describe mejor como una escala según la letra siguiente, con `o` en el extremo ancho.
- **H10 sigue en «media».** Se ratifica que un espacio estrecho no prueba un corte falso: antes hay que comparar con la misma letra siguiente. `o|l` es la pareja que más apoya que algunos espacios transcritos no separen nada.
- **Pierde fuerza** usar el ancho del espacio como medida directa de cuánto se separan dos palabras.
- **H7 y H2 no se mueven:** la regla cabe tanto en un texto con mensaje como en un hábito de escritura sin él.

### Desviaciones del prerregistro

1. **Límites laterales a mano sin un dibujo al lado.** Solo estaban previstos junto a dibujos. De los 252 renglones con límite, 38 lo llevan al final del texto en folios sin dibujo en ese lado. En los renglones cortos el programa llevaba las últimas letras a las astas del renglón de abajo. En una segunda pasada añadí 33 límites y ajusté otros 65, tras ver las tiras y antes de medir ningún hueco.
   - Sin esos 38 renglones ningún veredicto cambia.
   - Sin ninguno de los 252 (quedan 2100 espacios) `y|k`, `y|l` y `o|l` siguen confirmados. `y|a` baja a indicio (−0,17; IC 95 % −0,32 a −0,03) y `n|a`, a no concluyente.
2. **Un renglón de 1r (el 10)** tiene la altura fijada a mano en dos puntos, porque una mancha desviaba el trazado.
3. **Detalles que el texto sellado no concretaba:** la frecuencia entra como ln(f + 1), para admitir palabras que no salen fuera de la muestra, la prueba dentro de palabra usa solo uniones ante `o`, `a`, `k`, `l`; la base de cada letra se calcula con los 12 folios juntos, y la prueba de identidad usa solo grupos con al menos dos palabras distintas repetidas.

El archivo sellado no se ha modificado (SHA-256 `b8b4e6bb…b3b499`).

## 12. Horcas, segunda letra y mapa de `y|` (exploratorio)

**Ni las horcas ni la segunda letra explican la regla.** Las partes altas no quedan igualadas, y `y|l` es estrecho también sin `lk`. Sí aparece un posible ajuste a ojo secundario: tras `n` y `r`, que acaban en un rasgo alto, el espacio ante horca deja de ser estrecho.

Todo es exploratorio. Usa los 20 folios ya vistos (5139 espacios, 608 renglones), los que dieron la hipótesis y los que la replicaron. Se hicieron muchas comparaciones sin corregir, así que nada de aquí cuenta como confirmado.

### Medidas nuevas

- **Franja alta:** distancia horizontal entre el cuerpo de la letra anterior y el punto más a la izquierda de la siguiente por encima del cuerpo. Tras `y` no hay tinta alta propia con la que chocar, y por eso se mide desde su cuerpo.
- **Voladizo:** cuánto sobresale esa parte alta a la izquierda del cuerpo de su propia letra.
- **Centros:** distancia entre los centros de los dos cuerpos.
- **Control:** en 60 recortes al azar, 2 tienen la franja alta contaminada por una cola del renglón de arriba. Las demás medidas no usan esa franja.

### ¿Es kerning óptico?

Medias tras `y`, en anchos de signo:

| Siguiente | Casos | Franja central | Franja alta | Voladizo | Entre centros |
|---|---|---|---|---|---|
| `k` | 89 | 0,92 | 0,79 | 0,02 | 1,71 |
| `t` | 51 | 1,13 | 0,50 | 0,54 | 1,86 |
| `p` | 23 | 1,25 | 0,54 | 0,56 | 1,75 |
| `f` | 8 | 1,48 | 0,98 | 0,42 | 1,98 |
| `l` | 190 | 1,19 | 1,25 | −0,16 | 1,89 |
| `q` | 581 | 1,18 | — | — | 2,07 |
| `d` | 169 | 1,29 | 1,46 | −0,34 | 2,06 |
| `a` | 31 | 1,29 | — | — | 2,14 |
| `ch` | 277 | 1,38 | — | — | 2,52 |
| `sh` | 119 | 1,36 | — | — | 2,52 |
| `o` | 456 | 1,52 | — | — | 2,32 |

En las letras con «—» lo alto pertenece casi siempre a la letra que va detrás. Los centros de `p` y `f` engañan, porque su cuerpo es una sola asta.

**En contra de que sea la causa:**

- **La franja alta no se iguala.** El hueco alto ante `k`, `t` y `p` es entre 0,55 y 0,82 menor que el hueco normal de `y|o`. Con `f` no se sabe (8 casos).
- **El signo es el contrario.** Evitar que las partes altas se toquen obligaría a separar más las horcas, y el escriba las acerca. La más pegada es `k`, que apenas tiene voladizo.
- **Ser alta no basta.** Las horcas con banco (`cth`, `ckh`, `cph`, `cfh`) son igual de altas y se separan casi como `ch` (−0,06; −0,20 a 0,08).
- **Tampoco hace falta.** `a` y `o` tienen casi la misma forma y ninguna sube, pero ante `a` el espacio es 0,28 más estrecho (0,23 a 0,32; ajustado por letra anterior y folio).
- **Los centros no son constantes.** Si lo fueran, el hueco bajaría 0,5 por cada ancho de más de la letra siguiente; baja 0 (pendiente +0,03).

**A favor de un ajuste secundario:**

- **`t`, `p`, `f` dejan más hueco que `k`:** +0,28 (0,20 a 0,36). Compensa cerca de la mitad de su voladizo. Pero dentro de cada tipo de horca, los ejemplares con más voladizo no dejan claramente más hueco (+0,13; −0,09 a 0,35).
- **Depende de la letra anterior** (diferencia con `o` en la franja central):

| Tras | Horcas | `l` | `q` | `a` | `ch` |
|---|---|---|---|---|---|
| `y` | −0,44 | −0,32 | −0,32 | −0,24 | −0,12 |
| `n`, `r` | **+0,07** (28 casos) | **+0,14** (12) | −0,06 (82) | −0,26 (287) | −0,08 (352) |

- Tras `n` y `r`, la distancia mínima entre tintas ante horca es como la de `o` (−0,07; −0,24 a 0,10); tras `y` es mucho menor (−0,48). El cambio (+0,48; 0,29 a 0,65) aguanta al quitar cualquier folio. Encaja con evitar el choque con el rasgo alto.
- **Alternativa no descartada:** `y|q`, `y|k` y `y|l` son uniones habituales y `n|k`, `r|k`, raras. El espacio podría estrecharse en las parejas preferidas y no por la forma. Con 28 y 12 casos no se pueden separar.

### ¿Influye la segunda letra?

- **`lk` no domina `y|l`.** Son 64 de 190 casos (34 %); `lch` y `lsh` suman 66.
- **`y|l` no depende de `lk`.** Sin esos casos el espacio es aún más estrecho respecto a `y|o` (−0,39; −0,46 a −0,32).
- **Con horca detrás el espacio es más ancho, no más estrecho:** 1,30 ante `lk`, `lt` (71 casos) y 1,15 ante `l` + `o`, `a`, `ch`, `sh` (92). La diferencia es +0,18 (0,07 a 0,28; p = 0,001) y no depende de un solo folio.
- **Ese +0,18 es solo un indicio.** En los 11 renglones que tienen ambos tipos no se ve (−0,01; −0,23 a 0,22), y `lk` no difiere de `lsh`.
- **`o|l`: sin casos suficientes.** Son 15 con `k`, `t` y 9 con letra baja: −0,01 (−0,54 a 0,51).
- **Hallazgo lateral en `o|l`:** la mitad (26 de 52) es una `l` sola, como `okeeo l`, y 16 de esas son dudosas. Refuerza que muchos `o|l` son una terminación `-ol` partida por el transcriptor.

### Mapa de `y|`

![Mapa de y| por letra siguiente](figuras/mapa_y_letra_siguiente.png)

De más estrecho a más ancho, con las medias ajustadas por folio:

| Unión | Media | Casos (dudosos) | Diferencia con `y\|o` (IC 95 %) |
|---|---|---|---|
| `y\|k` | 0,94 | 89 (16) | −0,58 (−0,64 a −0,51) |
| `y\|t` | 1,14 | 51 (7) | −0,37 (−0,47 a −0,28) |
| `y\|s` | 1,18 | 44 (4) | −0,33 (−0,45 a −0,22) |
| `y\|q` | 1,19 | 581 (4) | −0,33 (−0,37 a −0,28) |
| `y\|r` | 1,22 | 33 (0) | −0,30 (−0,41 a −0,18) |
| `y\|l` | 1,23 | 190 (10) | −0,29 (−0,35 a −0,23) |
| `y\|p` | 1,26 | 23 (2) | −0,26 (−0,39 a −0,13) |
| `y\|d` | 1,28 | 169 (8) | −0,24 (−0,31 a −0,17) |
| `y\|a` | 1,28 | 31 (1) | −0,24 (−0,36 a −0,11) |
| `y\|ckh` | 1,30 | 15 (0) | −0,22 (−0,40 a −0,05) |
| `y\|cph` | 1,30 | 6 (0) | −0,22 (−0,51 a 0,04) |
| `y\|cth` | 1,34 | 16 (0) | −0,18 (−0,35 a 0,01) |
| `y\|sh` | 1,35 | 119 (3) | −0,16 (−0,24 a −0,08) |
| `y\|ch` | 1,39 | 277 (5) | −0,13 (−0,18 a −0,07) |
| `y\|y` | 1,48 | 40 (1) | −0,03 (−0,17 a 0,09) |
| `y\|f` | 1,50 | 8 (0) | −0,02 (−0,37 a 0,36) |
| `y\|o` | 1,52 | 456 (3) | — |

- **Firme:** `k` es la más estrecha en todos los remuestreos; `o`, con `y`, está en el extremo ancho; `ch` y `sh` quedan cerca de él.
- **No ordenable:** de `t` a `cth` los puestos se solapan. `y|t`, por ejemplo, puede ser el 2 o el 7.
- **`y|e` no se puede medir:** hay un solo caso, porque casi ninguna palabra empieza por `e`. `y|f` tiene 8.
- **Acuerdo entre lotes:** el orden de los 8 folios previos y el de los 12 nuevos coincide a medias (rho 0,64; 14 letras).
- **La escala es más plana en A:** el estrechamiento medio es −0,15 en A y −0,35 en B (diferencia 0,19; 0,10 a 0,30). La mano 1 está entera en A, así que no se sabe si es la variedad o el escriba.
- **Ojo con la selección:** `y-k`, `y-t` y `y-p` se escriben sin espacio el 51 %, el 51 % y el 34 % de las veces. En esas uniones el transcriptor decide más a menudo.

![Recortes por percentil](figuras/recortes_horcas_lk.png)

### Qué cambia en las hipótesis

- **H12 se mantiene y se precisa:** es una regla de parejas, no solo de la letra siguiente. La anterior también cuenta.
- **Pierde fuerza el kerning como causa principal.** Queda como posible ajuste secundario tras `n` y `r`.
- **Pierde la explicación por `lk`** en `y|l`.
- **H10, solo para `o|l`:** gana algo de apoyo.

### Qué fijar antes de bajar más folios

1. **Letra anterior por forma alta:** el estrechamiento ante `k`, `t`, `p`, `f`, `l` desaparece tras `n`, `r`. Se refuta si es igual que tras `y`. Es la prueba más útil, porque separa forma y pareja: si es kerning, `a` y `ch` no deben cambiar.
2. **`y|lk` frente a `y|lch`:** más ancho el primero.
3. **`y|k` < `y|t` < `y|ch` < `y|o`**, y escala más plana en A.

La primera necesita folios elegidos por tener muchos `n|k`, `r|k`, `n|t`, `r|t`: en 20 folios solo hay 28 con horca.

## 13. Cuatro familias de sistema frente a siete huellas

**Ninguna familia reproduce las siete huellas a la vez.** Sílabas (B) y texto sin vocales (C) quedan eliminadas en las formas probadas. La cifra Naibbe publicada (A) también, por un fallo que quizá tenga arreglo. La que mejor resiste es una rejilla sin mensaje (D3), pero está hecha con trozos del propio Voynich y no supera a barajar sus palabras. Esto no demuestra que el texto carezca de mensaje.

### Preparación

- **Texto:** ZL3b sin cortes de dibujo, A y B por separado. Los espacios dudosos cuentan como espacios y se repite todo uniéndolos.
- **Reserva:** 16 bifolios (3686 palabras de A y 7590 de B), elegidos antes de ajustar nada. Las reglas, los umbrales y el programa de medida se sellaron antes de generar ningún modelo (`protocolo_seccion13.md`).
- **Controles nuevos:** en latín, Celso (medicina) y Plinio (libro XVI, árboles), además de César; en italiano, un recetario de cocina del siglo XIV, además de Dante. Ninguno es un herbario del siglo XV.
- **Puntuación:** cada medida se sitúa entre el texto claro (0) y el Voynich reservado (1), con la tolerancia que da remuestrear páginas. Las variantes se eligieron solo con los pliegos de ajuste; cada resultado final es la media de 5 semillas.
- **Comprobación:** los pliegos de ajuste del Voynich, tratados como un modelo más, cumplen las siete huellas. La reserva con los dudosos unidos, también.

| Modelo | Qué es |
|---|---|
| A1 | Cifra Naibbe con las tablas de su autor, reprogramada por mí. Da las mismas medidas que su texto cifrado (h2 2,17 en ambos) |
| A2 | Cifra verbosa de 1–2 letras con tablas inventadas, sin nada del Voynich (12 variantes) |
| A3 | Tipo Naibbe con trozos de los pliegos de ajuste |
| B | Sílabas, con signos inicial y final propios, fusiones y homófonos opcionales (36 variantes) |
| C | Sin vocales, con 1–3 homófonos, abreviaturas y marca de vocal inicial opcionales (40 variantes) |
| D1 | Texto original publicado por Timm |
| D2 | Autocita propia, según esa idea (9 variantes) |
| D3 | Rejilla sobre una tabla de prefijo, centro y final (6 variantes) |

La **capa de escriba** es un añadido igual para todos: un signo especial al cerrar renglón y uno inicial que depende del final anterior. Lo que solo arregla la capa no distingue familias.

### Resultado en los pliegos reservados

![Huella por modelo](figuras/huellas_modelos.png)

| Huella | A1 Naibbe | A2 verbosa | B sílabas | C sin vocales | D1 Timm | D2 autocita | D3 rejilla |
|---|---|---|---|---|---|---|---|
| 1. Entropía y posiciones | cumple | falla | parcial (capa: falla) | falla | cumple | parcial | parcial |
| 2. Espacios y uniones | falla | falla | parcial | falla | falla | falla | parcial |
| 3. Inicio según lo anterior | falla | falla | falla | falla | falla | falla | falla |
| 4. Pares prohibidos | cumple | falla | falla | falla | falla | falla | cumple (capa: parcial) |
| 5. Cierre de renglón | falla | falla (capa: cumple) | falla (capa: cumple) | falla (capa: cumple) | cumple | falla (capa: cumple) | falla (capa: cumple) |
| 6. Variedades A y B | cumple | parcial | parcial | parcial (capa: cumple) | cumple | cumple | cumple |
| 7. Vocabulario por sección | parcial → falla | parcial → falla | cumple | cumple | parcial → falla | cumple | parcial → falla |

A1, A2, B y C están en italiano, que sin la capa puntúa igual o mejor que el latín en total. En la fila 7, «→ falla» es una corrección posterior: en B el valor reservado (0,18) no se distingue de cero, así que esa mitad regalaba medio punto a modelos sin ningún efecto de sección. La 5 y la 7 en D dependen de cómo se construye cada generador.

Medidas principales, variedad A / variedad B:

| | h2 | Espacio predicho (%) | Parecido de uniones | Inicio según final (bits) | Masa prohibida | Efecto de sección |
|---|---|---|---|---|---|---|
| **Voynich reservado** | 2,33 / 2,07 | 73 / 83 | 0,69 / 0,46 | 0,11 / 0,21 | 0,44 / 0,48 | 0,38 / 0,18 |
| A1 Naibbe | 2,28 / 2,21 | 82 / 86 | −0,07 / −0,02 | 0,00 / 0,01 | 0,53 / 0,52 | 0,03 / 0,01 |
| B sílabas | 2,82 / 2,89 | 73 / 75 | 0,32 / 0,39 | 0,62 / 0,60 | 0,13 / 0,15 | 0,52 / 0,22 |
| C sin vocales | 2,80 / 2,91 | 84 / 90 | — | 0,23 / 0,14 | 0,10 / 0,09 | 0,47 / 0,22 |
| D1 Timm | 1,97 / 2,22 | 69 / 67 | −0,01 / 0,15 | 0,01 / 0,01 | 0,61 / 0,53 | −0,07 / 0,01 |
| D3 rejilla | 2,53 / 2,26 | 71 / 82 | −0,02 / 0,02 | 0,03 / 0,01 | 0,39 / 0,45 | 0,01 / −0,01 |
| Texto claro italiano | 3,03 / 3,11 | 61 / 56 | 0,01 / 0,15 | 0,10 / 0,12 | 0,31 / 0,29 | 0,81 / 0,41 |

En `aiin`/`daiin` y compañeras, la `d-` aparece en el 76 % de los casos en el interior y el 72 % al inicio de renglón en A; en B, 32 % y 80 %. El 46 % de la sección 7 es otra cosa: la parte de la incertidumbre sobre la `d-` que explica la unión en B. El 90 % al inicio de línea también era de B, con todos los folios.

### Qué familia cae y cuál resiste

- **C, eliminada.** Falla las tres huellas del núcleo (1, 2 y 4) y ninguna de las 40 variantes las salva en los pliegos de ajuste. Esto cierra el control pendiente de la sección 3 para latín e italiano con hasta 3 homófonos: aquel ataque no sabía descifrar esos textos, pero esos textos tampoco se parecen al Voynich.
- **B, eliminada en esta forma.** Acierta el tema y se acerca en los espacios. Falla de lleno en los pares prohibidos (0,13–0,15 frente a 0,44–0,48), une las palabras con demasiada fuerza y ninguna de las 36 variantes baja de h2 2,49.
- **A, eliminada tal como está publicada.** A1 falla la huella 2: en el Voynich las uniones entre palabras se parecen a las internas, y en Naibbe no. Además borra el tema, porque reparte cada palabra real en trozos de 1–2 letras. A2 indica que su buena entropía viene de las tablas, diseñadas para imitar al Voynich, y no del método.
- **D, resiste solo la rejilla.** D1 y D2 fallan el núcleo. D3 no falla ninguna de las tres con tolerancias mínimas de 0,10, 0,15 o 0,20, y tampoco al unir los dudosos.

**Dos reservas sobre la ganadora:**

- **Ganar era fácil.** Las palabras del Voynich barajadas sacan más puntos que D3 (4,00 frente a 3,25). La rejilla recibe hechas las formas de las palabras, así que las huellas 1, 2 y 4 apenas cuentan a su favor.
- **El protocolo dejó un hueco.** Hablaba de «la mejor variante» de cada familia sin decir si se elegía por submodelo. Aquí se juzga cada submodelo. Tomando una sola variante por familia, en D saldría D2 (desajuste 0,60 frente a 0,62) y caerían las cuatro.

**Dónde falla D3:** no enlaza cada palabra con la anterior, no cierra el renglón sin la capa y no cambia de vocabulario con el dibujo.

### ¿Tiene arreglo la unión entre palabras? (exploratorio)

Hice que A1, D2, D3 y las palabras barajadas eligieran, entre seis opciones, la que mejor enlaza con el final anterior según sus propias reglas internas.

- **La huella 2 mejora:** en A1 pasa de falla a parcial y el parecido de uniones sube a 0,79–0,87, incluso más que en el Voynich.
- **La 3 sigue fallando:** el enlace llega a 0,10 en B, la mitad de lo necesario, y el inicio de renglón sigue sin efecto.
- **Consecuencia:** con ese arreglo, Naibbe ya no falla el núcleo en latín; en italiano aún falla la huella 4. Entre una Naibbe arreglada y una rejilla, estos datos no deciden.

### Prueba inversa: agrupar palabras del Voynich

| Texto | Unidad | h2 | Longitud | Palabras de una mitad vistas en la otra |
|---|---|---|---|---|
| Voynich A / B | palabra | 2,33 / 2,08 | 4,2 / 4,6 | 68 % / 72 % |
| Voynich A / B | dudosos unidos | 2,35 / 2,10 | 4,5 / 5,0 | 63 % / 67 % |
| Voynich A / B | pares | 2,60 / 2,32 | 8,3 / 9,3 | 7 % / 9 % |
| Voynich barajado A / B | pares | 2,66 / 2,39 | 8,3 / 9,3 | 4 % / 5 % |
| Naibbe sobre Plinio | palabra | 2,18 | 4,8 | 67 % |
| Naibbe sobre Plinio | pares | 2,48 | 9,6 | 5 % |
| Latín / italiano | palabra | 3,36 / 3,01 | 5,7 / 4,3 | 53 % / 83 % |

- **Agrupar no lo acerca a una lengua.** La entropía sube poco, la longitud se dobla y la estabilidad se hunde. Con tríos ya no se repite casi nada (0,1–0,2 %).
- **Pero la prueba no descarta la familia A:** una Naibbe auténtica, con mensaje, se comporta igual al agruparla.
- **Orden de las palabras** (interior de renglón, frente a barajarlo): los tríos repetidos son 2,5–2,9 veces los esperados en el Voynich, 3,3–4,5 en Naibbe, 1,5 en Timm y 10–12 en latín e italiano. Hay algo de orden, mucho menos que en una lengua escrita palabra a palabra.

### Rótulos de recipientes

- De los de 5–8 signos, 27 de 30 no aparecen en el texto corrido (90 %). En los fragmentos de planta son 79 de 128 (62 %; p = 0,002, exploratorio). La sección 2 contaba 29 porque medía la longitud en letras EVA (`ch` = 2) y aquí `ch` cuenta como un signo.
- En el texto corrido, las palabras de esa longitud que salen una sola vez son el 23 %. En los modelos A1, D1, D2 y D3 son del 2 al 21 %.
- Si los rótulos salieran del mismo proceso que el texto, ninguno de ellos daría tantos únicos. Puede ser que nombren cosas o que se inventaran con otra costumbre; esto no lo decide.

### Siguiente experimento: ¿cambia la tabla o cambia el texto?

La huella 7 es la que mejor puede separar mensaje y generador:

1. **Generador:** dar a la rejilla una tabla por sección y la elección por unión. Si basta, el vocabulario de cada sección debe deducirse de sus prefijos, centros y finales. No deben sobrar palabras enteras propias de una sección.
2. **Mensaje:** si hay contenido, sobrarán palabras enteras concentradas en una sección o página, más de lo que predicen sus partes.
3. **Controles:** latín e italiano claros, sílabas y Naibbe arreglada deben dar el resultado conocido. Si Naibbe no se distingue de la rejilla, la prueba no sirve contra ella y hay que decirlo.
4. **Cruce con los rótulos:** la tabla de Farmacéutica, ajustada solo con párrafos, asigna una probabilidad a cada rótulo. Si los 30 de recipientes son mucho más raros de lo que predice y los de plantas no, no salen de esa tabla.

Antes de medir hay que calcular la potencia, porque 30 rótulos son pocos, y sellar el diseño. La reserva de esta sección ya está gastada: hará falta validación cruzada por bifolios o las páginas de Astronomía, Cosmológica y Zodíaco, no usadas aquí.

### Qué cambia en las hipótesis

- **H1 se refuerza:** tampoco encajan las sílabas ni las consonantes, con o sin homófonos.
- **H2 pierde algo:** las dos formas concretas de «cada palabra codifica poco» (sílaba, 1–2 letras) fallan tal como están. Una Naibbe con unión entre palabras la mantiene viva.
- **H6 gana un poco:** los rótulos de recipientes son más singulares que los de plantas y que cualquier modelo.
- **H7 sigue abierta:** ningún generador sin contenido reproduce las siete huellas, pero ningún sistema con mensaje tampoco.

### Desviaciones y límites

- **Correcciones posteriores al sellado:** la de la huella 7 y la del orden de palabras, que se limitó al interior del renglón porque los extremos tienen palabras propias y falseaban la comparación.
- **Homófonos por unión, rótulos y agrupaciones por estabilidad** son exploratorios.
- **La reserva protege el ajuste, no la elección de huellas:** estas se descubrieron mirando todo el manuscrito.
- **Eliminar una variante no elimina toda la familia.** No se han probado códigos por palabra, lenguas germánicas, eslavas, semíticas ni asiáticas, ni tablas verbosas diseñadas con reglas internas estrictas.
- **Fuera de las siete:** la palabra idéntica seguida es tan frecuente en el Voynich como al azar (0,9–1,1 veces). Las lenguas la evitan (0–0,1), las sílabas y Naibbe quedan en medio (0,3–0,8) y los generadores se acercan más (0,75–1).

## 14. ¿Cambia la tabla o cambia el texto?

**Casi todo lo que cambia entre secciones son las piezas de las palabras, como si cambiara la tabla.** En A, con la mano fija, no sobran palabras enteras. En B sobran unas pocas, que un generador sin mensaje también puede dar. Con el criterio sellado, la pregunta queda sin decidir del todo.

**En el duelo gana la Naibbe encadenada a la rejilla.** Es el primer modelo que no falla la huella 3, aunque solo la cumple en parte. No conserva el tema (huella 7) y no supera a barajar las palabras del Voynich dentro de cada sección.

### Preparación

- **Bloques limpios:** una variedad y una mano en cada uno. A = Botánica (24 bifolios) y Farmacéutica (3), mano 1. B = Botánica (5) y Balnearia (5), mano 2, y Recetas (6), mano 3. Recetas cambia a la vez de sección y de mano, así que no cuenta para separar tema y escriba.
- **Validación cruzada:** tres partes por bifolio. Cada modelo toma sus parámetros y tablas de dos partes y escribe la tercera.
- **Sello:** `protocolo_seccion14.md`, después de calibrar con textos de control y antes de medir nada nuevo en el Voynich. El recuento 27/30 ya se conocía, así que no es una prueba ciega.

### ¿Piezas o palabras enteras?

Cada palabra se corta en prefijo, centro y final. Se mide, en bifolios no vistos, cuánto dicen esas piezas sobre la sección y cuánto añade conocer la palabra entera.

![Piezas o palabras](figuras/piezas_o_palabras.png)

| Contraste, mano fija | Lo que dicen las piezas (bits) | Lo que añade la palabra entera | Parte entera | p |
|---|---|---|---|---|
| Voynich A, Botánica / Farmacéutica | 0,104 | 0,002 | 2 % | 0,010 |
| Voynich B, Botánica / Balnearia | 0,134 | 0,010 | 7 % | 0,005 |
| Pares de libros de Celso (14 detectados de 16) | 0,010–0,169 | 0,007–0,047 | 8–44 % | 0,025 |
| Rejilla de 300 filas por secciones, sin mensaje | 0,035–0,154 | 0,003–0,016 | 3–31 % | — |
| Naibbe encadenada sobre Celso o recetario | ≈ 0 | ≈ 0 | — | — |

- **A: no sobran.** El exceso existe, pero no llega al mínimo sellado de 0,005 bits, y se borra al quitar un bifolio de Farmacéutica.
- **B: sobran con el corte en tercios y con el de la rejilla** (0,010 y 0,015), y al unir los dudosos. Con mitades baja a 0,003. Como el corte cambia el veredicto, pasa a «sin decidir». Al quitar cualquier bifolio el exceso sigue ahí (0,006–0,012).
- **Qué palabras son:** `shey` sale 4 veces en Botánica B y 86 en Balnearia, y `dol`, 0 y 28, repartidas por los cinco bifolios de Balnearia. Al revés, `cheody` sale 8 y 0.
- **Frente a una lengua:** los pares de Celso con un cambio de piezas parecido tienen un exceso de 0,034 a 0,047. El Voynich queda entre 3 y 20 veces por debajo. Hay una excepción, Celso III frente a VIII, con solo 0,007.
- **Recetario:** su principio y su final solo se distinguen en el molde de B (0,012). Es corto y habla siempre de cocina.
- **Un exceso no probaría un mensaje.** Una autocita y una rejilla de pocas filas, hechas por secciones, también lo producen. Esta prueba solo puede tumbar la tabla de piezas independientes.

### Rótulos de Farmacéutica

**Resultado: no concluyente en recipientes; los de plantas rompen la tabla.** Los recipientes no son más raros que las plantas.

Se puntúa lo probable que es cada rótulo nuevo según la tabla, frente a 287 palabras nuevas de los párrafos. Diferencia en desviaciones típicas:

| Rótulos nuevos de 5–8 signos | Corte de rejilla | Corte en tercios | Veredicto sellado |
|---|---|---|---|
| Recipientes (27) | −0,73 (−1,05 a −0,42) | −0,12 (−0,50 a 0,24) | no concluyente |
| Plantas (79) | −0,73 (−0,99 a −0,46) | −0,61 (−0,86 a −0,37) | rompen la tabla |
| Zodíaco (124), exploratorio | −0,42 | −0,33 | — |
| Astronomía (54), exploratorio | −0,31 | −0,44 | — |
| Palabras nuevas de Botánica A (955), exploratorio | −0,26 | −0,22 | — |

- **Lo raro es rotular, no nombrar recipientes.** Los rótulos de otras secciones también se apartan, y parte de la distancia (−0,2) la tiene cualquier texto de fuera de Farmacéutica.
- **El 27 de 30:** la tabla daría un 61 % de palabras nuevas con el corte de rejilla (p = 0,0005) y un 79 % con tercios (p = 0,11). Depende del corte. Los párrafos reales solo tienen un 27 %, así que la tabla inventa demasiadas palabras y es mala vara de medir.
- **No son dos palabras pegadas:** lo parecen el 41 % de los recipientes nuevos y el 38 % de las palabras de control.
- **Potencia:** con 27 rótulos solo se ven diferencias de 0,57 desviaciones. Vocabulario real de otro tema, en latín e italiano, se detectaría entre el 2 y el 70 % de las veces. Ser compatible con la tabla no descartaría que fueran nombres, y romperla no lo demuestra.

### El duelo en las siete huellas

**La regla de la Naibbe encadenada:** si la unión con el signo final anterior resulta rara dentro de palabra, se saca otra carta, hasta cuatro veces; y cada renglón empieza por la primera tabla. Solo elige entre homófonos, así que el mensaje se descifra igual (comprobado). Es verosímil para el siglo XV, pero no conozco un testimonio de esa regla. La rejilla usa la misma regla, saltando a la fila siguiente.

![Duelo en las siete huellas](figuras/duelo_huellas.png)

| Huella | Naibbe encadenada (latín / recetario) | Rejilla por secciones + unión | Voynich barajado en la variedad | Voynich barajado en la sección |
|---|---|---|---|---|
| 1. Entropía y posiciones | cumple / cumple | parcial | cumple | cumple |
| 2. Espacios y uniones | cumple / parcial | **falla** | parcial | parcial |
| 3. Inicio según lo anterior | **parcial / parcial** | falla | falla | falla |
| 4. Pares prohibidos | cumple / cumple | parcial | cumple | cumple |
| 5. Cierre de renglón | falla / falla | falla (capa: cumple) | falla (capa: parcial) | falla (capa: parcial) |
| 6. Variedades A y B | cumple / cumple | cumple | cumple | cumple |
| 7. Vocabulario por sección | parcial* / falla | cumple | falla | cumple |
| **Total sin capa** | **4,25 / 3,79** | **3,29** | **3,50** | **4,50** |

\* Ese «parcial» es un regalo de la tolerancia: en A el margen (±0,22) es casi tan grande como el efecto (0,25). Su valor real es 0,06 en A y 0,00 en B.

| Medida (A / B) | Voynich | Naibbe enc., latín | Naibbe enc., recetario | Rejilla por secciones + unión |
|---|---|---|---|---|
| Inicio según el final anterior (bits) | 0,11 / 0,22 | 0,20 / 0,19 | 0,20 / 0,22 | 0,23 / 0,16 |
| Efecto de comienzo de renglón (bits) | 0,08 / 0,12 | 0,08 / 0,04 | 0,08 / 0,05 | 0,01 / 0,00 |
| Efecto de sección | 0,25 / 0,30 | 0,06 / 0,00 | 0,04 / 0,00 | 0,50 / 0,21 |
| h2 | 2,31 / 2,07 | 2,28 / 2,17 | 2,29 / 2,21 | 2,58 / 2,31 |

- **Huella 3: avance, no pase.** El enlace entre palabras ya sale con la fuerza debida en B. Falta el comienzo de renglón en B, que se queda en un tercio. Ninguna de las 8 semillas cumple. Tampoco copia el detalle: en B, `d-` abre el 82 % de los renglones con `daiin` y compañeras, y en la cifra, el 26–33 %.
- **Huella 7: Naibbe borra el tema.** Los mismos textos sin cifrar sí cambian de vocabulario entre secciones (0,48 en A y 0,10 en B en latín; 0,28 con mano 2). Cambiar los pesos de la baraja por sección no lo arregla (0,01–0,09).
- **El listón:** la Naibbe encadenada supera a las palabras barajadas en la variedad en el 96 % (latín) y el 100 % (recetario) de los remuestreos. Frente a las barajadas por sección, solo en el 8 % y el 18 %. Barajadas por sección y con la regla de unión, llegan a 5,00.
- **La rejilla cae** por la huella 2, con y sin regla de unión. Sus piezas independientes dan palabras menos rígidas que las reales.
- **Variante «puntero»** (el signo final señala la tabla): falla la huella 2 y queda descartada.

### Un tercer sospechoso: cambio de clave por sección (exploratorio)

Si a la Naibbe encadenada se le cambia la clave en cada sección, el vocabulario ya cambia, pero demasiado: el efecto de sección sube a 0,59–0,75 y el exceso de palabras enteras a 0,059–0,070, entre 7 y 34 veces el del Voynich. **Una clave del todo nueva en cada sección no encaja.** Un cambio parcial queda sin probar.

### Qué cae, qué sigue vivo

- **Descartado:** la rejilla de piezas independientes, única o por secciones; la Naibbe publicada; la variante puntero. También baja mucho la idea de que los rótulos de recipientes sean especiales.
- **Sigue vivo:** la Naibbe encadenada, que falla el cierre de renglón, el comienzo de renglón en B y el tema. Y un generador cuya tabla cambie poco a poco y cuyas piezas no sean independientes.
- **Lo que comparten:** en ambos, el cambio entre secciones tendría que venir de la tabla. Si el Voynich fuera una Naibbe, su vocabulario por sección no reflejaría el tema del mensaje.

### Siguiente experimento: ¿la tabla salta con el dibujo o deriva con el orden de escritura?

1. Con mano y variedad fijas, medir el parecido de piezas entre bifolios según dos distancias: si comparten tipo de dibujo y lo cerca que están en el orden de los cuadernos.
2. **Si deriva con el orden** también dentro de Botánica, el cambio es de hábito del escriba y el tema pierde su mejor argumento.
3. **Si salta con el dibujo** y es plano dentro de cada sección, el contenido vuelve a pesar, y habría que buscar una cifra con cambio parcial de clave.
4. Antes de sellar: el orden de los cuadernos puede estar alterado, así que hace falta un orden alternativo, y calcular la potencia con 24 bifolios de Botánica A y 10 de la mano 2.

No necesita imágenes nuevas.

### Qué cambia en las hipótesis

- **H2 se recupera algo:** una cifra de 1–2 letras por palabra, con una regla sencilla de unión, reproduce el núcleo.
- **H6 pierde:** los recipientes no son más raros que las plantas, y todos los rótulos se apartan del texto corrido.
- **H7 sigue abierta:** cae el generador más simple, pero el cambio de tabla no necesita mensaje.
- **H3 se mantiene.**

### Desviaciones y límites

- **Rectifica la sección 13:** allí la rejilla resistía. Aquí falla la huella 2 con más texto y bloques limpios. La Naibbe encadenada, que allí era exploratoria, pasa ahora con validación cruzada.
- **Hueco del protocolo:** no decía qué corte decide si un rótulo es «compatible». Con tercios los recipientes lo serían y con el corte de rejilla no, y por eso quedan en «no concluyente».
- **Huella 3 en A:** el enlace entre palabras no se distingue ahí del de los textos claros, y solo puntúa el comienzo de renglón.
- **Huella 2:** al remuestrear bifolios se repiten páginas, y el propio Voynich solo la cumple en el 28 % de los remuestreos. La comparación con el listón es más ruidosa por eso; los totales por semilla dan el mismo orden.
- **Farmacéutica tiene 3 bifolios.** Todo lo que se dice de ella es frágil.
- **Tolerancias de 0,10 y 0,20, espacios dudosos unidos y otro reparto de las partes** no cambian qué modelo gana. Al unir los dudosos, la Naibbe en latín baja a «parcial» en la huella 2 y a «falla» en la 7, y su ventaja sobre la rejilla con unión queda en casi nada (3,75 frente a 3,67). La rejilla sigue fallando la huella 2.
- **Más de cuatro cartas empeora:** con 8 o 16, el enlace entre palabras se pasa (0,34–0,60).
- Las tablas de Naibbe se diseñaron imitando el Voynich, así que sus huellas 1 y 4 valen poco como prueba.

## 15. ¿Las piezas saltan con el dibujo o derivan con el orden?

**En Currier A, ni una cosa ni la otra: cambian por bloques de hojas.** La Botánica encuadernada junto a Farmacéutica usa casi las mismas piezas que Farmacéutica, aunque sus dibujos sean de plantas. Dentro de los cuadernos A–G no hay deriva. El cambio que la sección 14 veía entre Botánica y Farmacéutica no necesita el dibujo.

**En Currier B no está claro,** y hay un indicio contrario: la Botánica de otras dos manos conserva las piezas de Botánica B. Con el criterio sellado, el veredicto conjunto es **mixto**.

### Preparación

- **Datos:** párrafos, por folio, con mano y variedad fijas. En A, mano 1: Botánica en los cuadernos A–G (22 hojas) y también en O y Q (2 hojas), y Farmacéutica en O y S (3 hojas). Cada hoja es un bifolio.
- **El caso clave:** en el cuaderno O conviven los dos tipos de dibujo. Si las piezas siguen al dibujo, la Botánica de O y Q debe parecerse a la de A–G. Si siguen al lugar en el libro, a Farmacéutica.
- **Medida:** cada folio recibe una nota: 0 si sus piezas son como las de la Botánica A–G, 1 si son como las de Farmacéutica. El muestreo no cuenta como distancia y nunca se usa la propia hoja.
- **Potencia, calculada con folios barajados de sitio:** en A, la nota de la Botánica tardía separa bien los dos extremos (−0,06 ± 0,20 sin deriva y 1,24 ± 0,10 con deriva completa). **En B no hay potencia para medir deriva** (12 %).
- **Sello:** `protocolo_seccion15.md`, antes de mirar el orden real.

### Resultado en A, mano 1

![Deriva o salto](figuras/deriva_o_salto.png)

| Prueba sellada | Resultado | Qué dice |
|---|---|---|
| Nota de la Botánica de O y Q | **0,78** (0,53 a 1,04) | no sigue al dibujo |
| Las 231 parejas de hojas de A–G, como control | −0,01 ± 0,16, máximo 0,43 | ninguna se acerca |
| Pendiente en toda la Botánica A | 0,88 (0,29 a 1,46), p = 0,001 | hay cambio con el orden |
| Pendiente solo en A–G | 0,24 ± 0,17, p = 0,18 | pero no es gradual |
| Mitades de A–G, frente al salto | −0,18 | sin cambio interno |
| Dentro de cuaderno, por separación de folios | p = 0,42 | sin deriva |
| Mejor reorden posible de A–G, frente al salto | 0,38 | reordenar no lo explica |
| Cuaderno O: f87, f88, f89, f90 | 0,77; 0,95; 0,61; 1,07 | no hay frontera entre dibujos |

- **Los dos niveles no coinciden.** Con el orden completo hay cambio; dentro de cada cuaderno, no. Por eso el protocolo baja el veredicto a mixto. La forma es un escalón entre los cuadernos A–G y O–S, no una rampa.
- **Que siga al dibujo queda descartado en A con todos los cortes.** La nota va de 0,71 a 0,89 y siempre supera a cualquier pareja de A–G. Que además pase el umbral de deriva (0,5) depende del corte: lo pasa con tercios (0,53) y solo con el interior del renglón (0,58), y se queda cerca con mitades (0,48), dudosos unidos (0,48) y corte de rejilla (0,38).
- **No es la forma de la página.** Sin primeras líneas de párrafo ni extremos de renglón, el resultado es más fuerte (0,89).
- **No son copias exactas:** la distancia entre Botánica tardía y Farmacéutica es 0,50; entre Botánica tardía y temprana, 0,89; entre temprana y Farmacéutica, 0,98. El folio f93 queda a medio camino.
- **Qué cambia:** el final `-ey` pasa del 4 al 7 y al 11 % (Botánica A–G, Botánica de O y Q, Farmacéutica); `-ol`, del 6 al 10 y al 13 %; `-chy` baja del 4,1 al 1,1 y al 0,5 %.

### Resultado en B

- **Botánica y Balnearia, mano 2:** el salto es real (p = 0,008, el mínimo posible con 10 hojas), pero nunca comparten cuaderno. Sección y lugar no se pueden separar.
- **Dentro de Balnearia y de Recetas no hay deriva** (p = 0,87 y 0,15).
- **Indicio a favor de la sección (exploratorio):** la Botánica B de la mano 3, en el cuaderno Q, y la de la mano 5, en F y H, se parecen a la Botánica B de la mano 2. En los ejes hacia Balnearia y Recetas sus notas van de 0,08 a 0,28. La de la mano 3 es una sola hoja, y se parece más a la Botánica de otro escriba (0,52) que a las Recetas del suyo (0,76).

### La unidad es la hoja (exploratorio)

| Distancia² entre folios del mismo cuaderno | Misma hoja | Otra hoja | Contiguos de hojas distintas | p |
|---|---|---|---|---|
| Botánica A–G | 0,42 | 0,95 | 0,81 | 0,0007 |
| Balnearia | 0,27 | 0,51 | 0,50 | 0,014 |
| Recetas | 0,33 | 0,67 | 0,60 | 0,001 |
| Celso, vertido en orden de lectura | 0,33 | 0,28 | 0,18 | — |

- Los dos folios de una hoja se parecen aunque haya tres o más folios en medio. Dos folios contiguos de hojas distintas, apenas.
- En un texto seguido pasa lo contrario: lo contiguo se parece más. **El Voynich se comporta como hojas escritas una a una,** no como un texto que corre en el orden actual.
- Encaja con la idea de hojas sueltas que [Live Science](https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds) atribuye a Davis y Layfield. Stolfi ya usó el parecido de palabras entre bifolios para [reordenar Balnearia](https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/052/Note-052.txt).

### A no es uniforme (exploratorio)

En un eje de Botánica A–G (0) a Botánica B (1), la Botánica de O y Q queda en 0,38 y Farmacéutica en 0,53 (control: ±0,14). El bloque O–S está a medio camino entre A y B. Puede ser una fase intermedia del mismo hábito.

### En el plano de la sección 14

![Piezas o palabras, con Celso y Naibbe](figuras/piezas_o_palabras_15.png)

- **Botánica A–G frente a Botánica de O y Q** cae junto a los otros rombos negros: 0,075 bits en las piezas y 0,003 en la palabra entera. Mismo tipo de cambio, sin cambiar de dibujo.
- **Dos mitades de una misma sección** quedan en cero o por debajo. El valor negativo es un efecto del reparto, porque separa las dos mitades de cada hoja.
- **Celso, principio y final del mismo libro:** 11 de 13 casos quedan por debajo de 0,04 bits. El libro II llega a 0,110, tanto como dos libros distintos, porque cambia de tema a mitad. Un libro real también da saltos internos.

### Naibbe con cambios leves de baraja (exploratorio)

| Cambio entre secciones | Piezas, A / B (bits) | Palabra entera, A / B | Efecto de sección, A / B |
|---|---|---|---|
| **Voynich** | **0,104 / 0,134** | **0,002 / 0,010** | **0,25 / 0,42** |
| Mover 5–10 de las 78 cartas | ≈ 0 / 0,006 | 0,001 / 0,001 | 0,06 / 0,04 |
| Mover 20 cartas | 0,014 / 0,020 | 0,002 / 0,003 | 0,10 / 0,08 |
| Tabla principal distinta, 36 cartas | 0,072 / 0,094 | 0,017 / 0,020 | 0,13 / 0,27 |
| Tabla principal distinta, 44 cartas | 0,124 / 0,152 | 0,027 / 0,031 | 0,23 / 0,44 |
| Cambiar 5 parejas de letras de la clave | 0,039 / 0,038 | 0,020 / 0,023 | 0,21 / 0,16 |

- **Un cambio leve no basta.** Mover hasta 20 cartas apenas se nota.
- **Un cambio fuerte de baraja sí alcanza la huella 7,** sin tocar la clave ni el mensaje. Pero trae demasiadas palabras enteras: 3 veces las del Voynich en B y 15 en A. Ningún ajuste cae cerca de los rombos negros.
- **Por qué:** cada tabla de Naibbe trae sus propias palabras hechas. En el Voynich cambian los trozos sueltos.

### Qué sale reforzado

- **Gana: el hábito por tandas de hojas,** no la deriva gradual. En A, el mismo escriba dibuja plantas con dos juegos de piezas según el bloque.
- **Pierde: el salto ligado al dibujo,** en A. En B sigue en pie.
- **No queda descartado que haya contenido.** Una tanda podría tratar otro tema aunque los dibujos sean iguales.

### Siguiente experimento: ¿cambian a la vez los hábitos ajenos al contenido?

1. **Si el bloque O–S es una tanda,** también deberían cambiar en su Botánica rasgos que no dependen del tema: espacios dudosos, `-m` al cierre, horcas en primera línea, `d-` según el final anterior y signos raros.
2. **Si es contenido,** cambiaría el vocabulario y esos hábitos seguirían como en A–G.
3. **Cadena de hojas:** ordenar las hojas por sus piezas con la mitad de las palabras y comprobar si esos hábitos, medidos en la otra mitad, siguen el mismo orden.
4. **Caso más limpio, con poca potencia:** hojas con dos tipos de página y una sola mano. Solo hay unas cuatro (A1, H1, M2 y N1).

### Qué cambia en las hipótesis

- **H13, nueva:** las piezas cambian por tandas de hojas, no por el dibujo. Confianza media en A, baja en B.
- **H3 se refuerza:** el bloque O–S ocupa un lugar intermedio entre A y B.
- **H7 sigue abierta,** pero el argumento del tema se debilita en A. La sección 2 lo apoyaba, en la mano 1, en Botánica frente a Farmacéutica.
- **Huella 7:** en A mide un cambio de bloque más que de sección.

### Desviaciones y límites

- **La Botánica tardía son solo 4 folios en 2 hojas** (849 palabras). El resultado es fuerte frente a los controles, pero descansa en ellas. Cada una por separado da 0,96 (O1) y 0,57 (Q1). ZL3b clasifica los cuatro folios como herbario.
- **Con ese tamaño, el plano no decide si la Botánica tardía equivale a Farmacéutica:** da 0,011, dentro de lo que dan parejas de A–G (−0,02 a 0,14).
- **La atribución de manos viene de fuera** (ZL3b). Si O, Q y S fueran de otra mano, el cambio sería de escriba.
- **Cambio al informar:** la comparación sellada de la hoja Q2 con Recetas estaba mal normalizada y no se interpreta. La sustituye la distancia directa.
- **El orden de encuadernación no es el de escritura.** Se prueba el lugar en el libro, no el tiempo.

## 16. ¿Es O–S otra tanda de escritura o un cambio de contenido?

**Veredicto sellado: inconcluyente.** De los cinco hábitos solo cambia con claridad uno, la `d-` inicial. Horcas, espacios dudosos y signos raros siguen como en A–G, y `-m` al cierre queda sin decidir.

**Lo que sí se ve:** en O–S cambia el modo de formar palabras y va hacia Currier B. No se ve que cambien los hábitos de página.

### Preparación

- **Grupos:** la base es la Botánica A de los cuadernos A–G (22 hojas). Se comparan la Botánica de O y Q (2 hojas, 855 palabras) y la Farmacéutica de O y S (3 hojas, 2339 palabras).
- **Medida:** cuánto se aparta cada hábito de lo esperado en A–G. Se descuenta la composición: qué signos se tocan en cada espacio y, en `d-`, la raíz y el final anterior. El error incluye lo que varían normalmente las hojas de A–G.
- **Criterio de tanda:** los cinco hábitos en conjunto difieren en la Botánica tardía, y al menos dos cambian en el bloque con el mismo signo.
- **Criterio de contenido:** no cambia ninguno y al menos cuatro son iguales, entre la mitad y el doble.
- **Potencia, calculada antes:** si los cinco hábitos se doblan, la prueba dice «tanda» el 90 % de las veces. Si solo cambian dos, el 35 %. Si no cambia nada, dice «contenido» el 51 %.
- **Sello:** `protocolo_seccion16.md`, antes de contar un solo suceso en O, Q o S.

### Los cinco hábitos

![Hábitos en O–S](figuras/habitos_tanda.png)

| Hábito (%) | A–G | Botánica O, Q | Farmacéutica O, S | Botánica B | Cambio en el bloque (p corregida) |
|---|---|---|---|---|---|
| Espacios dudosos | 9,2 | 5,9 | 8,4 | 7,4 | igual (p = 1) |
| `-m` al cierre | 9,4 | 10,1 | 14,7 | 20,9 | sin decidir (p = 1) |
| Horcas en primera línea | 22,6 | 30,0 | 18,8 | 26,7 | igual (p = 1) |
| **`d-` inicial** | **42,1** | **20,0** | **33,7** | **25,6** | **÷3 (p < 0,001)** |
| Signos raros y ligaduras | 3,1 | 3,7 | 2,7 | 2,4 | igual (p = 1) |

Los porcentajes son brutos; el cambio está ajustado y se mide como razón de probabilidades.

- **En conjunto, la Botánica tardía difiere de A–G** (p = 0,020), pero casi todo viene de `d-`. Falta el segundo hábito que exigía el protocolo.
- **La bajada de `d-` es extrema.** Ninguna de las 231 parejas de hojas de A–G llega a tanto en ningún sentido. Aparece en las dos hojas de Botánica tardía y en las tres de Farmacéutica.
- **La regla de unión se conserva:** sigue habiendo más `d-` tras `y` que tras `r` o `s`. Cambia el nivel, como entre A y B.
- **`d-` no arrastra el resultado de la sección 15.** Quitando la `d-` y los extremos de renglón, las piezas de la Botánica tardía siguen en 0,87.
- **Hacia B:** en un eje de Botánica A–G (0) a Botánica B (1), los hábitos de la Botánica tardía están en 0,62 ± 0,22 y los de Farmacéutica en 0,47 ± 0,15. Pesa sobre todo `d-`.
- **Sensibilidades:** el veredicto es inconcluyente en las siete. Con una sola de las dos hojas de Botánica tardía, el conjunto deja de ser significativo (p = 0,10 y 0,15).

### El punto alto del cuaderno G

- **Es f51** (0,58), y forma hoja con f54. La hoja completa se llama G3.
- **f51 solo no destaca en hábitos:** puesto 16 de 43 folios. El que se sale es su pareja, f54.
- **La hoja G3 es la primera de las 22 de A–G en las dos cosas:** en piezas (0,47) y en hábitos (1,20 ± 0,50). Tiene menos `d-` (÷2,8) y más `-m` al cierre (14 de 56 renglones, 4,8 esperados).
- **No pertenece a O–S:** sus piezas distan 0,82 de la Botánica tardía y 0,89 del resto de A–G. Es candidata a hoja intermedia, no una hoja traspapelada.
- **Límite:** se eligió por ser la más alta. Entre las 22 hojas, piezas y hábitos se relacionan poco (r = 0,35; p = 0,056, sin `d-` ni extremos en las piezas), y menos sin G3 (r = 0,17).

### Rasgos físicos de la mano 1 (descriptivo)

| Rasgo | 1r | 1v | 8r | 21v | 56r | **99r** | **99v** |
|---|---|---|---|---|---|---|---|
| Ancho/alto del signo | 1,67 | 1,58 | 1,73 | 1,75 | 1,50 | **1,58** | **1,36** |
| Espacio entre palabras (anchos de signo) | 1,29 | 1,34 | 1,22 | 1,14 | 1,17 | **1,38** | **1,38** |
| Separación dentro de palabra | 0,45 | 0,50 | 0,45 | 0,37 | 0,48 | **0,35** | **0,34** |
| `y\|k` (casos) | 1,24 (10) | 1,29 (1) | 0,99 (6) | — | 1,05 (8) | **1,02 (1)** | — |
| `y\|o` (casos) | 1,54 (11) | 1,20 (2) | 1,33 (2) | — | 1,28 (1) | **1,39 (9)** | **1,60 (9)** |

- **Palabras algo más compactas y más separadas** en 99r y 99v. Ambos valores quedan justo fuera del rango de los cinco folios de A–G.
- **La forma del signo no distingue los grupos:** 99r cae dentro del rango y 99v, por debajo.
- **`y|k` frente a `y|o` no se puede comparar:** hay un solo `y|k` en 99r y ninguno en 99v.
- **99r y 99v son solo dos páginas, y del mismo folio.** Puede ser la pluma de ese día, la maquetación de Farmacéutica o el azar. No confirma ni descarta otra mano.

### Qué cambio mueve las piezas y deja quietas las palabras (exploratorio)

![Qué mueve las piezas](figuras/que_mueve_piezas.png)

Apliqué siete tipos de cambio a parte de las hojas de A–G, o a Celso, con los tamaños de la comparación real:

| Cambio | Palabra entera cuando las piezas se mueven como en O–S |
|---|---|
| **Voynich real** | **+0,002** (0,001 a 0,004) |
| **Otros pesos para las mismas piezas** | **−0,001** |
| Mezclar palabras de Currier B | +0,016 |
| Reescribir con reglas, al azar o como las de O–S | +0,021 |
| Cambiar palabras enteras | se dispara sin mover las piezas |
| Latín, otra proporción de grafías | en el suelo, pero solo llega a la mitad en piezas |

- **La respuesta es un cambio de pesos.** El sistema compone cada palabra con las mismas piezas, y en otro bloque prefiere otras: más `-ey` y `-ol`, menos `d-` y `-chy`.
- **No es una regla de reescritura** aplicada a palabras ya hechas. Las palabras frecuentes cambiarían en bloque y se notaría en la palabra entera.
- **No es una mezcla de páginas A y B:** entrarían las palabras hechas de B. O–S va hacia B, pero con palabras propias.
- **La ortografía de una lengua no queda descartada.** En latín, el escriba que cambia de proporción de grafías también se queda en el suelo. Le falta fuerza: siete grafías a la vez mueven las piezas la mitad que en O–S.
- **Por qué Naibbe sube en diagonal:** cada tabla trae palabras hechas. Haría falta una tabla de piezas cuyos pesos cambien.
- **Encaja con un sistema que sigue componiendo:** el 32 % de las palabras de Farmacéutica y el 42 % de las de la Botánica tardía no salen en A–G. Entre hojas de A–G es el 25 %.
- **Límite:** la simulación de pesos cumple la condición por construcción. Muestra que esa clase basta, no que sea la única.

### Qué sale reforzado

- **Gana: un mismo sistema con pesos que se desplazan** de A hacia B. O–S es un punto intermedio, y G3 quizá otro.
- **Pierde: la versión fuerte de «tanda»,** en la que cambia todo el modo de escribir. Tres hábitos siguen iguales.
- **No gana el cambio de contenido.** El protocolo pedía que no cambiara ningún hábito, y `d-` cambia mucho.
- **Matiz posterior a los datos:** `d-` es el hábito más cercano a las piezas de palabra. Que cambie solo ese apunta al sistema de componer palabras, no a la sesión de escritura.

### Siguiente experimento: ¿hay una sola escala de A a B?

1. **Ordenar todas las hojas de A y B** por sus piezas, sin `d-` ni extremos de renglón, con la mitad de los renglones.
2. **Predecir en la otra mitad** `d-` y `-m`. Si hay una sola escala, el orden acierta también dentro de A y dentro de B, con cualquier mano.
3. **Refutación:** si solo separa A de B y no ordena nada dentro, son dos estados y O–S es un tercero.
4. **Si algún día se bajan imágenes:** f87r, f90r, f93r y f96r dirían si la letra compacta de f99 es del bloque o solo de ese folio.

### Qué cambia en las hipótesis

- **H3 se refuerza:** O–S queda entre A y B también en `d-`, y conserva la regla de unión.
- **H13 se precisa:** por bloques cambian los pesos de las piezas, no los hábitos de página. Se mantiene en media para A.
- **H8 se mantiene:** el orden de la regla de `d-` es el mismo en O–S.
- **H7 sigue abierta.** Un repertorio con pesos cambiantes cabe en un texto sin mensaje y en una cifra por piezas.

### Desviaciones y límites

- **Pocos datos:** 105 casos de `d-` y 129 cierres de renglón en la Botánica tardía. Con dos hábitos cambiados, la prueba fallaría dos de cada tres veces.
- **«Igual» significa** entre la mitad y el doble que en A–G. Un cambio menor pasaría inadvertido.
- **Espacios dudosos y signos raros** dependen del juicio del transcriptor.
- **No fue del todo ciego:** ya conocía las piezas de O–S y algunos resultados generales de Farmacéutica.
- **La simulación de cambios se rehízo una vez:** la primera versión usaba más palabras que la comparación real y repetía palabras raras en una sola mitad.

## 17. ¿Una sola escala de A a B o estados separados?

**Veredicto sellado: sin decidir.** La prueba principal, `d-` dentro de cada bloque, sale en la dirección de una escala única, pero es compatible también con que no haya ninguna.

**La exploración posterior sí inclina la balanza: una sola perilla no basta.** Hay tres comportamientos a la vez:

- **Las piezas** llenan el camino entre A y B sin dejar un hueco.
- **`-edy` es un interruptor:** 1,2 % como máximo en las 28 hojas de A y 8,6 % como mínimo en las 21 de B.
- **`d-` y `-m` cambian por bloques,** y no siempre en la dirección de la escala.

### Preparación

- **Hojas:** 49 con 140 palabras o más, 28 de A y 21 de B, incluidas f58 y las páginas de solo texto.
- **Partición:** en cada hoja, la mitad de los renglones construye el eje y la otra mitad mide los hábitos. Se promedian 100 particiones.
- **Eje:** piezas sin la `d-` inicial y sin los extremos de renglón. 0 es la media de la Botánica A–G y 1, la de Currier B. Ninguna hoja define sus propios polos, y O–S y f58 tampoco.
- **Medida, R:** cuánto cambia el hábito a lo largo del eje dentro de un grupo, comparado con el salto de A–G a B. R = 1 es la misma escala; R = 0, ninguna.
- **La prueba que decide compara hojas dentro de cada bloque.** Mezclar bloques da un resultado significativo aunque solo haya estados separados.
- **Potencia:** 83 % para `d-` dentro de bloques; 19 % para `-m`.
- **Sello:** `protocolo_seccion17.md`. Las posiciones en el eje y las tasas por bloque ya se habían visto.

### Todas las hojas sobre el eje

![Hojas entre A y B](figuras/escala_ab.png)

- **No hay hueco entre A y B.** El mayor salto entre hojas vecinas es de 0,12, y está dentro de Balnearia.
- **O–S va de 0,32 a 0,66** y **G3 (f51, f54) queda en 0,39,** entre las hojas de O–S.
- **f58 (A, mano 3) está en 0,70,** a la altura de la Botánica B.
- **Estar a medio camino no es estar en la línea recta.** O–S se aparta de A–G en una dirección que solo coincide en parte con la de B (coseno 0,58; 0,39 a 0,66). Entre los bloques de B el coseno es de 0,73 a 0,82.

### ¿Predice el eje los hábitos en la otra mitad?

| Dónde | Hojas | `d-`: R (IC 90 %) | p | `-m`: R (IC 90 %) | p |
|---|---|---|---|---|---|
| Todo el manuscrito | 49 | 0,93 (0,74 a 1,12) | 0,001 | 0,88 (0,31 a 1,39) | 0,005 |
| **Dentro de bloques (decide)** | 43 | **0,36 (−0,23 a 0,98)** | **0,17** | 2,06 (0,44 a 3,80) | 0,015 |
| A entera | 28 | 0,99 (0,61 a 1,38) | 0,001 | 2,18 (1,27 a 3,09) | 0,001 |
| Solo A–G | 22 | 0,71 (−0,17 a 1,45) | 0,13 | 4,38 (2,82 a 6,05) | 0,004 |
| Solo O–S | 5 | −0,64 (−2,10 a 2,05) | 0,73 | 2,98 (−0,82 a 10,1) | 0,07 |
| B entera | 21 | 0,16 (−0,45 a 0,88) | 0,36 | −2,48 (−5,30 a −0,49) | 0,98 |
| Mano 1 (solo A) | 27 | 0,84 (0,56 a 1,28) | 0,001 | 1,85 (1,13 a 3,06) | 0,005 |
| **Mano 2 (solo B)** | 11 | **−0,42 (−0,66 a −0,11)** | 0,98 | **−4,97 (−6,79 a −3,62)** | 0,998 |
| Mano 3 (A y B) | 8 | 1,24 (0,60 a 4,34) | 0,03 | 0,49 (−1,68 a 2,02) | 0,32 |

La p es de una cola: cerca de 1 significa que el hábito va al revés.

- **En todo el manuscrito la escala acierta,** pero eso solo dice que A y B son distintas.
- **En la mano 1, `d-` baja al pasar de A–G a O–S.** Dentro de cada bloque no se demuestra que siga bajando.
- **En la mano 2, la escala falla.** Balnearia es la más B por sus piezas, pero lleva más `d-` y mucho menos `-m` que la Botánica B del mismo escriba. No es un cambio de mano.
- **En A–G, `-m` sí sigue al eje,** y con cuatro veces más pendiente que el salto entre A y B. No es la misma escala. Sin G3 se debilita (p ≈ 0,04), y aguanta al descontar el largo de los renglones y el orden en el libro.
- **`-edy` y `-ol`,** con un eje que no usa esas palabras: ninguno se ordena dentro de los bloques (R = −0,13 y −0,66).

### ¿Cuántas perillas?

![Tres hábitos sobre la misma escala](figuras/escala_habitos.png)

El segundo eje sellado, la dirección propia de O–S, no predice `d-` ni `-m` (p = 0,34 y 0,22). La potencia era baja, un 47 %.

Exploratorio: qué parte de la variación entre hojas acierta cada modelo en hojas que no ha visto.

| Modelo | `d-` | `-m` | `-edy` |
|---|---|---|---|
| Solo saber si es A o B | 59 % | 13 % | **98 %** |
| Escala única | 67 % | 15 % | 88 % |
| Escala única con curva | 67 % | 31 % | 86 % |
| 4 componentes de las piezas | 70 % | 56 % | 91 % |
| **Bloques** | **85 %** | **60 %** | 93 % |
| Bloques y escala | 83 % | 56 % | 96 % |

- **Los bloques ganan a la escala, y no por azar.** Simulé 400 manuscritos con una escala única: ninguno iguala la ventaja en `d-` y uno la iguala en `-m` (p = 0,0025 y 0,005).
- **Añadir la escala a los bloques no aporta nada.**
- **Las piezas tienen varias direcciones reales.** La primera recoge el 42 % de la variación y las siete siguientes, entre el 3 y el 10 % cada una. Todas se confirman en la otra mitad de los renglones.
- **Límite:** en B, cada bloque es a la vez una sección, unos cuadernos y casi siempre una mano. No se sabe cuál manda.

### `-edy`, el interruptor, y f58

- **Ninguna hoja queda entre el 2 y el 8 %.** Por folios, el máximo de A es 1,5 % y el mínimo de B, 5,1 % (f55).
- **No depende de la escala:** S1 (0,66) y f58 (0,70) tienen `-edy` casi a cero; E2, también en 0,70, tiene un 12 %.
- **f58 es casi B con el interruptor apagado** (rectificado en la sección 18: también cambian `-al` y `-aiin`). En `d-`, `-m` y `-ol` está con B. Si se quitan del eje las palabras en `-edy`, sube a 0,99. La mano 3 escribe B en el resto de sus hojas.
- **Parte es definición:** `-edy` es uno de los rasgos con que se separan A y B. Que falten valores intermedios no lo es.
- **Encaja con dos lecturas publicadas.** Una ve un [cambio gradual al ordenar por `chedy`](https://www.lesswrong.com/posts/Adxnsud5siZTRAaT3/not-deciphering-the-voynich-manuscriptraft) y otra, [dos regímenes separados](https://arxiv.org/abs/2604.25979). Aquí aparecen ambas cosas, en rasgos distintos.

### Latín: ¿llegan dos o tres hábitos ortográficos? (exploratorio)

Probé 13 hábitos gráficos en todas las parejas y tríos, con los tamaños de la comparación real. Objetivo: 0,13 bits en piezas con la palabra entera en el suelo.

| Hábitos a la vez | Proporción en una tanda y otra | Piezas (bits) | Palabra entera |
|---|---|---|---|
| Voynich, Botánica A–G / Farmacéutica | — | 0,133 | +0,002 |
| Dos (`-s` y `-t`) | 10 % → 90 % | 0,082 | 0,000 |
| **Tres (`-m`, `-s` y `-t`)** | **10 % → 90 %** | **0,136** | **0,000** |
| Los mismos tres | 20 % → 80 % | 0,059 | 0,000 |
| Los mismos tres | 30 % → 70 % | 0,018 | −0,001 |

- **Sí llega, sin despegarse,** pero con los tres finales más frecuentes, que tocan el 44 % de las palabras, y casi invirtiendo la costumbre.
- **Es raro:** solo 2 de los 286 tríos llegan a 0,115 bits, y ninguna de las 78 parejas.
- **El Voynich lo consigue de otra manera:** muchos cambios moderados a la vez. `d-` pasa del 42 al 34 % y `-ey`, del 4 al 11 %.
- **Consecuencia:** un cambio de ortografía dentro de una lengua sigue siendo posible. La huella 7 por sí sola no lo descarta.

### Qué sale reforzado

- **Gana: bloques con su propia mezcla de costumbres,** más un interruptor `-edy`.
- **Pierde: una única perilla de A a B.** Falla sobre todo en Balnearia.
- **Pierde también: tres estados limpios.** O–S, G3 y f58 no comparten una misma mezcla, y A–G tiene orden interno en `-m`.

### Siguiente experimento: ¿qué ocupa el lugar de `-edy`?

1. **La mejor comparación es la mano 3:** f58 (sin `-edy`) frente a Recetas y Q2 (con `-edy`). Mismo escriba y, por lo demás, casi las mismas costumbres.
2. **Si `-edy` sustituye a otra terminación,** alguna debe sobrar en f58 en los mismos contextos y con las mismas raíces.
3. **Si es un añadido,** las demás terminaciones guardarán entre sí las mismas proporciones.
4. **Réplica:** repetir con S1 y O2 frente a la Botánica B más cercana en la escala.

### Qué cambia en las hipótesis

- **H3 se mantiene y se precisa:** un mismo sistema, pero A y B no son los extremos de una sola escala.
- **H13 se refuerza:** los bloques predicen mejor que la escala y que la variedad.
- **H14, nueva:** `-edy` funciona como un interruptor, aparte del resto de las piezas. Confianza media-alta.
- **H7 sigue abierta.** La ortografía de una lengua recupera algo de terreno.

### Desviaciones y límites

- **El programa sellado falló al arrancar,** antes de dar resultados. Se corrigió un detalle técnico y se volvió a sellar; protocolo y medidas no cambiaron.
- **Lo decisivo es exploratorio.** La ventaja de los bloques, el interruptor y el caso de la mano 2 se analizaron después de abrir los datos.
- **Sensibilidades:** en `d-` dentro de bloques, ninguna de las seis llega a p < 0,05. Al quitar hojas una a una, p va de 0,11 a 0,37. La de `-m` dentro de bloques depende de G3 (p = 0,14 sin ella).
- **La primera partición sola** da R = 0,59 y p = 0,055 en `d-`: cerca del límite, sin cambiar el veredicto.
- **f58 es una sola hoja.**

## 18. ¿Qué ocupa el lugar de `-edy`, y qué pasó con `-m` en Balnearia?

**Veredicto sellado para f58: «añadido», pero frágil.** Ninguna terminación ocupa la mitad del hueco de `-edy`. La que más recoge es `-al`, un 37 %. No hay un reemplazo fijo: cada paso de B a A rellena el hueco de otra manera.

**Rectificación de la sección 17: a f58 no le falta solo `-edy`.** Le falta toda secuencia `e`+`d`, también en medio de palabra, y además tiene el doble de `-al` y la mitad de `-aiin` que la mano 3 en B.

**`-m` en Balnearia: no es la maquetación, es otro cierre.** Cae 11,6 puntos y `-ly`/`-ldy` sube 11,6. Este relevo es exploratorio, pero se repite en las hojas de Balnearia que no se usaron para buscarlo.

### Preparación

- **Datos:** f58 (750 palabras, 80 renglones), Q2 y T1–T6 de la mano 3, y como control A–G, O–S, Botánica B y Balnearia.
- **Medida:** cada palabra se parte en raíz y terminación. A igual raíz y posición en el renglón, se calcula qué parte del hueco de `-edy` ocupa cada terminación (θ). γ dice si las raíces siguen ahí (0, sustitución) o faltan con su `-edy` (1, añadido).
- **Potencia de una sola hoja** (`r65.txt`), quitando `-edy` a hojas de B del tamaño de f58:

| Si lo ocurrido fuera… | f58 lo detectaría |
|---|---|
| Una terminación concreta sustituye a `-edy` | 84–99 % (`-ey`, 71 %) |
| Solo se pierde la `d` (`-edy` → `-ey`) | 37 % |
| Vocabulario distinto, como el de A–G / O–S | 100 % / 80 % |
| **Añadido independiente** | **14 %** |

- **Sello:** `protocolo_seccion18.md`, antes de abrir las terminaciones de f58 y los finales de Balnearia.

### ¿De quién es f58?

| Se parece más a… (sin contar `-edy`) | Raíces | Terminaciones a igual raíz |
|---|---|---|
| Mano 3 en B (Q2 y Recetas) | −0,08 | **0,00** |
| Botánica B, mano 2 | **0,00** | −0,01 |
| O–S | −0,01 | −0,46 |
| Balnearia | −0,26 | −0,27 |
| A–G | −0,27 | −0,35 |

Bits por palabra respecto a la mejor referencia; 0 es la más parecida.

- **Su estructura es de B, no de A–G.** Pero no señala a la mano 3 frente a la mano 2: empatan. La atribución a la mano 3 sigue apoyada en la letra, no en el texto.
- **En las raíces, O–S empata** con la Botánica B.
- **f58r y f58v no son dos cosas distintas en lo que importa.** Las dos caras carecen de `-edy` (0,5 y 1,1 %) y abundan en `-al` (15 y 16 %).
- **Sí cambian de vocabulario:** las raíces `qok-` y `ok-` salen 17 veces en el recto y 78 en el vuelto. Es la pareja de caras más distinta de las 30 comparadas.

### ¿Qué ocupa el hueco de `-edy`?

![Terminaciones de f58](figuras/terminaciones_f58.png)

| Paso | Hueco (% de palabras) | Quién lo ocupa (θ, IC 90 %) | Sustitución ≥ 0,50 |
|---|---|---|---|
| **f58 frente a la mano 3 en B** | 11,9 | `-al` 0,37 (0,25 a 0,46); `-ar` 0,13; `-or` 0,12 | No |
| A–G frente a Botánica B | 16,5 | `-ol` 0,27 (0,22 a 0,30); `-or` 0,23; `-y` 0,17 | No |
| O–S frente a Botánica B | 14,7 | `-ol`/`-eol` 0,43 (0,35 a 0,48); `-or` 0,18 | No |
| Botánica B frente a Balnearia, mano 2 | 8,3 | `-ody` 0,24 (0,15 a 0,32); `-y` 0,15; `-dy` 0,12 | No |

- **`-ey` y `-eey` no sobran en f58** (0,07). La idea de que solo se pierde la `d` no se ve.
- **El exceso de `-al` es real y se concentra donde iría `-edy`:** 76 casos frente a 23 esperados con raíces que aceptan `-edy`, y 38 frente a 28 con las que no. En 1400 hojas simuladas sin sustitución concreta, ninguna llega a ese 0,37.
- **El control cruzado falla:** la terminación que más crece es otra en cada paso. No es el mismo reemplazo.
- **Lo que comparten los tres casos de A (exploratorio):** entre el 52 y el 68 % del hueco lo ocupan vocal + `l` o `r`. A–G y O–S lo hacen con `o`; f58, con `a`. Dentro de la mano 2 solo es el 11 %.
- **γ = 2,15 (1,35 a 2,80):** en f58 faltan incluso más raíces de las que explica borrar `-edy`. Es más un cambio de vocabulario que un simple añadido.

### El interruptor es `e`+`d`, no la terminación (exploratorio)

| | `-edy` al final | `ed` en otros sitios | `-al` | `-aiin`/`-ain` |
|---|---|---|---|---|
| f58 | 0,8 % | **0,1 %** | 15,3 % | 10,3 % |
| Q2 | 8,8 % | 3,6 % | 5,1 % | 23,1 % |
| Recetas | 14,5 % | 4,5 % | 6,4 % | 19,7 % |
| Botánica B, mano 2 | 13,4 % | 2,4 % | 3,5 % | 14,6 % |
| Balnearia | 25,6 % | 2,4 % | 6,1 % | 13,8 % |
| O–S | 0,4 % | 0,1 % | 3,7 % | 12,3 % |
| A–G | 0,1 % | 0,0 % | 2,6 % | 17,3 % |

- **Palabras como `chedaiin` o `chedal` también desaparecen en A.** No es una terminación gramatical: es una secuencia que el sistema usa o no usa.
- **`ed` separa del todo las hojas de A y las de B:** como máximo 1,2 % en A y como mínimo 9,1 % en B. También lo hacen `cth-` inicial y `dy`.
- **f58 es una mezcla.** De los 16 pares de signos que mejor separan A y B, cae con A en 5 (`ed`, `dy`, `sho`, `chd` y `l-` inicial), con B en 6 y en terreno común en 5.

### `-m` en Balnearia

![Cierres de renglón](figuras/cierre_balnearia.png)

- **La maquetación no explica nada:** −4 % del salto (−25 a 13). Se descuentan palabras y signos por renglón, dibujos en medio y primera y última línea de párrafo.
- **La regla sellada da «sustitución»,** pero reparte la `-m` perdida entre dos signos, `-r` (0,90) y `-y` (0,71). En `-r` engaña: al cierre casi no cambia (7,2 a 8,8 %), es que baja en el interior.
- **La forma concreta es `-ly`/`-ldy`** (`oly`, `oldy`, `ldy`, `ly`). En Balnearia sale en el 12,9 % de los cierres y en el 1,1 % del interior. En la Botánica B, 2,4 y 2,2 %.

| Mano 2: exceso al cierre sobre el interior | `-m` | `-ly`/`-ldy` | Suma |
|---|---|---|---|
| Botánica B | 19,3 | 0,2 | 19,5 |
| Balnearia | 7,7 | 11,8 | 19,5 |
| **Diferencia (IC 90 %)** | −11,6 (−16,5 a −6,7) | +11,6 (9,3 a 14,3) | 0,0 (−4,8 a 5,4) |

- **Comprobación:** `-ly` se buscó en M1, M3 y M5. En M2 y M4 hay 32 cierres en `-ly`/`-ldy` y el azar da 8 (máximo 17 en 2000 sorteos). Sale en las 20 páginas.
- **Las dos formas evitan la última línea del párrafo,** que no suele llegar al margen: `-m`, 1 frente a 9 % en Balnearia; `-ly`/`-ldy`, 6 frente a 14 %.
- **Límite:** la suma no es una constante del manuscrito. En las páginas de solo texto de la misma mano es 31.

### Qué regla habría que añadir (para la sección 19)

**Regla 1, de palabra y por bloque: el peso de `d` después de `e`.** Tomando B (Botánica B y mano 3) como 1, vale 0,01 en A–G, 0,02 en O–S, 0,08 en f58 y 2 en Balnearia.

**Regla 2, de renglón: un hueco de cierre.** En la mano 2, uno de cada cinco renglones termina con una forma propia del margen. El bloque decide cuál: `-m` en la Botánica B, y sobre todo `-ly`/`-ldy` en Balnearia.

Prueba con un modelo que compone palabras signo a signo, aprendido en B. 100 % sería aprender el bloque entero:

| Bloque | Solo `e`+`d` | Peso de 16 terminaciones | Peso de todos los pares de signos |
|---|---|---|---|
| f58 | 16 % | 58 % | 87 % |
| O–S | 22 % | 43 % | 88 % |
| A–G | 5 % | 26 % | 80 % |
| Balnearia | 9 % | 38 % | 93 % |

- **La regla 1 sola no basta.** Apaga `-edy`, pero no trae la `-al` de f58: el modelo da 6,0 % y f58 tiene 15,4 %. Con todos los pesos sube a 13,7 %.
- **Las dos reglas más los pesos imitan los rasgos de Balnearia:** `-edy` 29,5 % (real, 25,7), `-m` al cierre 8,5 % (7,3) y `-ly`/`-ldy` 14,0 % (12,9). Los cierres salen en parte por construcción, porque sus tasas son parámetros.
- **Para la Naibbe encadenada:** la regla 2 es una capa añadida que no toca el mensaje, y ataca la huella que falla, el cierre de renglón. La regla 1 pediría barajas con otros pesos en cada bloque. Está sin probar.

**¿Cifra, gramática o hábito?**

| | Gramática | Hábito personal del escriba | Variante de cifra, ortografía o abreviatura por bloque |
|---|---|---|---|
| `e`+`d` | En contra: afecta a todas las posiciones y va por hojas enteras | En contra: la mano 3 escribe con y sin ella | **Lo que mejor encaja,** pero sin un sustituto fijo |
| `-m` y `-ly`/`-ldy` | En contra: depende del margen | En contra: la mano 2 usa los dos cierres | **Lo que mejor encaja:** mismo sitio, misma función |

Que `e`+`d` no tenga sustituto fijo va contra un simple cambio de homófonos. Encaja mejor con un cambio general de pesos.

### Siguiente experimento (sección 19)

1. **Duelo sellado** entre el modelo de piezas y la Naibbe encadenada, los dos con las reglas 1 y 2 y los mismos parámetros por bloque, en las siete huellas y en hojas reservadas.
2. **Predicción que puede fallar:** si `-m` y `-ly` son el mismo cierre, deben salir tras las mismas raíces (`okam`/`okaly`) con la misma frecuencia que en otros cierres.
3. **Otra transcripción:** repetir `-ly` y `e`+`d` con una lectura independiente del manuscrito.

### Qué cambia en las hipótesis

- **H14 se reformula:** el interruptor es la secuencia `e`+`d`, no la terminación `-edy`.
- **H5 gana:** `-m` tiene un relevo en Balnearia, como corresponde a una forma de cierre y no a una letra del mensaje.
- **H9 pierde más:** `-edy` no se comporta como una desinencia.
- **H13 y H3 se mantienen:** el mismo escriba cambia de costumbres por bloques, con el mismo sistema.

### Desviaciones y límites

- **El veredicto de f58 está al borde.** D es 5,60 y a partir de 5,63 habría sido «vocabulario distinto». Al remuestrear f58 y las hojas de referencia, el 53 % da vocabulario distinto, el 33 % añadido y el 14 % sin decidir.
- **Sensibilidades:** 12 de 14 dan añadido y 2, vocabulario distinto. Ninguna da sustitución.
- **«Añadido» pesa poco:** con una sola hoja, la prueba solo lo reconoce el 14 % de las veces, y se equivoca así hasta un 5 % de las veces cuando hay sustitución.
- **Raíz y terminación son un corte mío.** `okaly` cuenta como `okal` + `y`, y eso infla las raíces raras de f58.
- **Exploratorio:** la secuencia `e`+`d`, las vocales con `l`/`r`, `-ly`/`-ldy` y las reglas simuladas.

## 19. ¿Qué hacen `-m` y `-ly` al margen, y quién gana el duelo con las reglas nuevas?

**`-m` y `-ly`/`-ldy` no son el mismo marcador en dos grafías.** El veredicto sellado queda sin decidir: las dos se concentran al cierre, pero salen tras raíces distintas y solo `-m` evita la última línea del párrafo.

**Al final del renglón no baja una terminación, baja una clase entera.** `-l`, `-r` y `-aiin`/`-ain` tras `a` u `o` caen a la vez, y `-m` ocupa su sitio. No es una regla que cambie siempre la misma letra.

**El duelo lo ganan las piezas con pesos por bloque:** 7,49 de 9 frente a 5,29 de la mejor Naibbe encadenada. No supera al listón con el margen sellado (77 % de los remuestreos; hacía falta el 95 %). Y no prueba que falte un mensaje: recibe unos 600 pesos del Voynich y la Naibbe, 15.

### Preparación

- **Zonas del cierre:** Botánica B, Balnearia y solo texto (mano 2); Q2, Recetas y f58 (mano 3); O–S y A–G (mano 1).
- **Potencia:** la comparación de raíces dice «distintas» el 100 % de las veces si vienen de `-aiin` o de `-y`, y el 1 % si vienen de la misma terminación. No separa `-l` de `-r`.
- **Sello:** `protocolo_seccion19.md`, antes de comparar raíces y de puntuar modelos. En Balnearia la predicción no era ciega: ya había visto `oly` y `dam` entre las palabras más frecuentes.

### ¿Son el mismo marcador?

| Prueba | `-m` | `-ly`/`-ldy` |
|---|---|---|
| Concentración al cierre, cierre/interior | ×14,9 (12,3 a 18,5) | ×5,7 (5,0 a 6,6) |
| Última línea del párrafo frente a las demás | ×0,50 (0,38 a 0,68) | ×0,96 (0,73 a 1,30) |
| Raíces en común (1 = las mismas) | 0,70, p = 0,001: **distintas** | |

| Zona | `-m`: cierre / interior | `-ly`/`-ldy`: cierre / interior | Raíces en común |
|---|---|---|---|
| Botánica B | 20,9 / 1,6 % | 2,4 / 2,2 % | sin potencia |
| **Balnearia** | 7,7 / 0,0 % | **12,9 / 1,1 %** | **0,40** (p = 0,001) |
| Solo texto | 29,4 / 1,1 % | 2,8 / 0,3 % | sin potencia |
| Q2 | 19,7 / 0,0 % | 8,2 / 1,0 % | sin potencia |
| Recetas | 23,7 / 0,6 % | 5,0 / 0,4 % | 1,01 (p = 0,54) |
| f58 | 27,8 / 3,7 % | 12,7 / **10,5** % | sin potencia |
| O–S | 13,0 / 1,4 % | 5,8 / 1,8 % | 0,95 (p = 0,41) |
| A–G | 9,3 / 1,8 % | 3,2 / 1,4 % | 0,74 (p = 0,008) |

- **`-ly` no es un cierre en todo el manuscrito.** En f58 sale casi igual en mitad de renglón, y en la Botánica B también. Sumar f58 al fenómeno era engañoso.
- **La predicción `okam`/`okaly` falla en Balnearia y A–G, y se sostiene en Recetas y O–S.** Falla sobre todo por la vocal: `-m` va casi siempre tras `a`; `-ly`, tras `o`.
- **En Balnearia, `-ly` son sobre todo palabras cortas:** `oly`, `oldy`, `ldy`, `ly`, `aly` y `aldy` suman 56 de los 99 cierres. En el interior son el 0,2 % de las palabras.
- **Las raíces de `-ly` son las de `-l` y `-r`** (0,96 y 0,94). Es una `-l` a la que se añade `y`.
- **En mitad de renglón,** las dos suben antes de un dibujo. En Balnearia, `-ly`/`-ldy` llega ahí al 19 % (n = 57), más que al margen. Encaja con una forma que marca un corte del texto.

### ¿Qué baja al final del renglón?

![Regla de cierre](figuras/regla_cierre.png)

A igual prefijo, casos vistos frente a los esperados por el interior del renglón:

| `-l` | `-r` | `-aiin`/`-ain` | `-s` | `-dy` | `-m` |
|---|---|---|---|---|---|
| **0,65** (0,59–0,70) | **0,50** (0,45–0,54) | **0,62** (0,58–0,66) | 1,19 | 1,60 | 10,5 |

- **La regla sellada pedía una terminación fija y no la hay.** La que más cede cambia con la zona: `-r` en la Botánica B, `-aiin` en Balnearia y Recetas, `-l` en O–S y A–G.
- **Lo constante es la clase (exploratorio).** Las tres pierden entre un tercio y la mitad, y `-s` no baja. La suma de la clase y `-m` se conserva casi exacta del interior al cierre en Balnearia (40 y 40 %), O–S (50 y 49) y A–G (50 y 49). En Botánica B y Recetas sube 9 y 8 puntos.
- **La regla explícita:** al margen, una consonante final tras `a` u `o` puede escribirse `-m`. Botánica B, solo texto y la mano 3 la aplican al 37–53 % de esas palabras; O–S, al 27 %; A–G y Balnearia, al 19 %.
- **Consecuencia:** `-m` borra la diferencia entre `-al`, `-ar` y `-aiin`. Así funciona una abreviatura. Si fuera una letra del mensaje, el lector tendría que adivinarla.

### El duelo

- **Naibbe:** la capa elige homófonos que ya acaban en `-m` o `-ly`. El mensaje se descifra igual (4000 palabras, ningún error).
- **Piezas:** palabras compuestas signo a signo, con una base común y pesos por bloque.
- **Todo se aprende en unos pliegos y se puntúa en otros,** con 8 textos por modelo.

![Duelo con las reglas nuevas](figuras/duelo_reglas.png)

| Modelo | Huellas 1–7 | Plano | Bloques | **Total** | Supera al listón | Tomado del Voynich |
|---|---|---|---|---|---|---|
| Naibbe encadenada, recetario | 4,42 | 0 | 0,43 | 4,84 | 18 % | — |
| Naibbe + cierre + `e`+`d`, latín | 4,42 | 0 | 0,88 | **5,29** | 46 % | 15 tasas |
| Piezas, 16 terminaciones | 5,33 | 0 | 0,80 | 6,13 | 71 % | base + 90 pesos |
| **Piezas, todos los pares** | 5,54 | 1 | 0,95 | **7,49** | 77 % | base + 619 pesos |
| Listón: Voynich barajado por bloque | 4,50 | 0,50 | 0,62 | 5,62 | — | todas las palabras |
| Barajado + unión + cierre | 5,67 | 0,50 | 0,97 | 7,14 | 100 % | todas las palabras |

- **Piezas gana a la Naibbe en el 100 % de los remuestreos,** con diferencia de 1,4 puntos. Con solo 16 pesos por bloque la ventaja no es firme (72 %).
- **Es mérito de los pesos por bloque.** Sin ellos, Piezas saca 4,83, lo mismo que la Naibbe.
- **La regla de cierre ayuda poco a la Naibbe:** la huella 5 pasa de 0 a 0,25. Tanto en A como en B se queda cerca de la mitad del efecto.
- **`e`+`d` arregla la huella 6** (A y B): pasa a 1.
- **Acierto no regalado:** la `d-` interior de cada bloque. Voynich, 80, 57, 33, 40 y 19 %; Piezas, 74, 57, 27, 27 y 12 %; la Naibbe se queda entre 43 y 51 % en todos.

![Plano con las reglas nuevas](figuras/plano_reglas.png)

### Qué sigue fallando

| | Piezas, todos los pares | Naibbe + cierre + `e`+`d` |
|---|---|---|
| **3. Comienzo de renglón** (Voynich: A 0,08; B 0,12 bits) | **Falla:** 0,02 y 0,04. Además une de más las palabras en A (0,37; Voynich 0,11) | **Parcial:** 0,06 y 0,04. A sale por empezar en la primera tabla; B, a un tercio |
| **5. Cierre** | Cumple | Falla |
| **7. Vocabulario por sección** (0,25 y 0,30) | Cumple: 0,18 y 0,20 | **Falla:** 0,04 y 0,02 |
| **8. Plano** | Cumple | **Falla:** las piezas no se mueven con la sección |

**El fallo 7 y 8 de la Naibbe parece de fondo (exploratorio).** Le di los pesos de todos los pares de cada bloque, eligiendo siempre entre homófonos. Sube a 5,83, y a 6,22 si además se guía el comienzo del renglón, pero el plano sigue en 0. Elegir entre seis tablas fijas no mueve las piezas lo bastante.

### La regla que falta: el comienzo de renglón (exploratorio)

Quitando las primeras líneas de párrafo:

| Zona | Empiezan por `ch-`, `sh-` o `a-`: comienzo / interior | Las mismas con `d-`, `y-`, `s-` o `t-` delante |
|---|---|---|
| Botánica B | 6 / 37 % | 36 / 8 % |
| Balnearia | 6 / 29 % | 30 / 7 % |
| Solo texto | 6 / 30 % | 35 / 8 % |
| Q2 | 8 / 33 % | 42 / 6 % |
| Recetas | 9 / 37 % | 45 / 4 % |
| f58 | 7 / 38 % | 34 / 11 % |
| O–S | 8 / 33 % | 38 / 10 % |
| A–G | 15 / 33 % | 24 / 16 % |

- **Es la otra mitad de la regla de margen.** Al empezar renglón, `ch-`, `sh-` y `a-` casi desaparecen y toman un signo delante. Ocurre en las ocho zonas, con las tres manos y las dos variedades.
- **El renglón es una unidad:** el final de uno no influye en el comienzo del siguiente (0,00 bits, p = 0,65).
- **Prueba rápida:** con pesos de comienzo por bloque, Piezas sube la huella 3 de 0,17 a 0,50. En B se pasa (0,18 bits; Voynich, 0,12).

### Siguiente experimento (sección 20)

1. **Regla de margen sellada:** al empezar renglón, `ch-`/`sh-`/`a-` toma `d-`, `y-`, `s-` o `t-`; al cerrarlo, `a`/`o` + `l`, `r`, `-in` pasa a `-m`.
2. **Predicción que puede fallar:** al quitar ese signo, las primeras palabras deben tener las mismas frecuencias que las palabras en `ch-`, `sh-` y `a-` del interior de su bloque.
3. **¿Qué decide el signo añadido?** La raíz, el bloque o el azar. Si lo decide la raíz, forma parte de la palabra; si no, es una marca de margen.
4. **Repetir el duelo** con la regla en los dos modelos. Para la Naibbe, probar además tablas que cambien en parte en cada bloque: es lo único que podría salvar las huellas 7 y 8.

### Qué cambia en las hipótesis

- **H5 gana y se precisa:** `-m` sustituye al margen a cualquier consonante final tras `a`/`o`. Pasa a confianza media-alta.
- **H15, nueva:** el renglón tiene reglas propias en los dos márgenes.
- **H2 pierde algo:** la Naibbe con las reglas nuevas sigue sin mover el vocabulario por bloques.
- **H7 sigue abierta:** gana un modelo sin mensaje, pero construido con trozos del Voynich.
- **La sección 18 se matiza:** el relevo de `-m` por `-ly` en Balnearia se mantiene en número, pero no son dos grafías de la misma forma.

### Desviaciones y límites

- **Sin cambios en el protocolo.** El generador de Naibbe tenía un fallo de nombres que se corrigió antes de sellar.
- **Tolerancias de 0,10 y 0,20, dudosos unidos y semillas sueltas** no cambian el ganador. La ventaja de Piezas sobre el barajado con reglas es pequeña (7,49 y 7,14).
- **Las huellas 1, 2 y 4 le salen casi gratis a Piezas,** y también `e`+`d` y los cierres. Sin las huellas 1, 2, 4 y 6, gana igual: 3,87 frente a 1,79.
- **El 85 % de las palabras de Piezas existe en el Voynich;** en los pliegos reales de prueba, el 81 % ya salía en los de ajuste.
- **La clase de consonantes y la regla de comienzo** se encontraron mirando los datos.
- **Una sola transcripción.** `-m` podría ser un trazo final que el transcriptor lee como otro signo.

## 20. ¿Hay también una regla en el margen izquierdo, y quién gana el duelo con las dos?

**La regla del margen izquierdo existe en las ocho zonas y las tres manos, pero no es solo «añadir un signo».** Al quitar `d-`, `y-`, `s-` o `t-`, las primeras palabras tienen las frecuencias del interior (parecido 1,00). El veredicto sellado queda sin decidir: la mano 2 se porta como un signo añadido a palabras corrientes; la mano 3, no.

**Hay dos clases de marcas de margen.** `d-` y `s-` suben también tras un dibujo; `y-` y `t-` ante `ch-`/`sh-`, casi solo en el margen real. Al otro lado pasa lo mismo: `-ly`/`-ldy` sube antes de un dibujo y `-m` apenas.

**En el duelo, las piezas llegan a 7,97 de 9 y superan al listón en el 99 % de los remuestreos.** Ganan a la mejor Naibbe (7,69) en el 98 %. La Naibbe salva la huella 7, pero solo cambiando unas 230 parejas de casillas por bloque: siete de cada diez casillas de las tablas.

### Preparación

- **Datos:** primeras palabras de renglón de las ocho zonas y las tres manos, sin las que abren párrafo (3119 renglones; 1045 empiezan por signo + `ch-`, `sh-`, `a-`).
- **Hojas no vistas:** cada palabra se compara con el interior de otras hojas dobles. Solo texto, Q2 y f58 son una sola hoja doble, así que ahí se separan folios o caras.
- **Dos mundos de contraste:** textos inventados con los mismos recuentos. En uno, el signo se añade de verdad a palabras corrientes. En el otro, solo suben palabras que ya lo llevaban.
- **Potencia:** si el signo es añadido, la prueba lo dice 19 de cada 20 veces; si son palabras distintas, nunca dice «prefijo».
- **Sello:** `protocolo_seccion20.md`, antes de comparar restos, dibujos o líneas de párrafo y antes de puntuar modelos.

### ¿Signo añadido o palabras distintas?

![Regla de inicio](figuras/regla_inicio.png)

| Al comienzo de renglón | Suben palabras que ya lo llevaban (0) o corrientes con signo (1) | Restos de otros signos (0) o corrientes (1) | Parecido de frecuencias al quitar el signo |
|---|---|---|---|
| **Todo** | **0,52** (0,25 a 0,80) | 0,48 (0,19 a 0,78) | 1,00 |
| **Mano 2** (Botánica B, Balnearia, solo texto) | **0,97** (0,66 a 1,23) | 0,76 (0,30 a 1,26) | 0,98 a 1,09 |
| Mano 3 (Q2, Recetas, f58) | 0,31 (0,04 a 0,62) | 0,02 (−0,50 a 0,53) | 0,88 a 1,21 |
| Mano 1 (O–S, A–G) | −0,13 (−0,90 a 0,68) | 0,77 (0,34 a 1,19) | 0,97 a 1,03 |

- **Las frecuencias sí coinciden.** Al quitar el signo, las palabras del comienzo se parecen a las del interior de otras hojas tanto como una muestra del propio interior (1,00). Si solo subieran palabras que ya llevaban el signo, saldría 0,87.
- **Pero la palabra concreta no es una cualquiera,** y por eso no llega a «prefijo». Vale en la mano 2; en la mano 3 no; en la mano 1 no hay potencia.
- **Por signo:** `s-` (0,88) y `y-` (0,68) se portan más como añadidos que `d-` (0,14), que ya abunda en el interior (`daiin`).

### Qué se salta la regla (exploratorio)

Porcentaje de palabras, comienzo / interior:

| Resto | Mano 2: sin signo | Con signo | Suma | Recetas y Q2: suma | Mano 1: suma |
|---|---|---|---|---|---|
| `ch-`, `sh-` sin galaza | 5,3 / 18,6 | 14,4 / 0,7 | **19,7 / 19,4** | 26,4 / 19,6 | 24,8 / 28,3 |
| **`ch-`, `sh-` con galaza** (`chckhy`, `chkaiin`) | 0,6 / 8,0 | 1,4 / 0,1 | **2,0 / 8,1** | 2,0 / 7,4 | 6,0 / 7,6 |
| `aiin`, `ain` | **0,0** / 2,0 | 8,3 / 2,2 | 8,3 / 4,2 | **15,5 / 4,3** | 6,4 / 6,4 |

- **Una palabra en `a-` casi nunca abre renglón sin signo,** en ninguna mano. Es la parte más estricta de la regla.
- **Las que llevan galaza no toman signo: desaparecen** del comienzo. Las tres manos hacen lo mismo.
- **En Recetas sobran `daiin`, `dain`, `saiin` y `sain`.** Ahí el signo también ocupa el sitio de otros comienzos que bajan (`qo-`, `ok-`, `ot-`, `lk-`).
- **Sin contar las palabras con galaza,** los índices suben a 0,91 (0,57 a 1,23) y 0,89 (0,48 a 1,28). Roza el criterio de «prefijo», pero lo busqué después de ver los datos.

### ¿Qué decide el signo?

| Motivo | Parte de la incertidumbre que quita en hojas no vistas |
|---|---|
| **Clase** (`ch-`, `sh-`, `a-`) | **13,4 %** (11,0 a 15,7) |
| Raíz entera | 10,9 % (9,1 a 12,4) |
| Zona y mano | 1,6 % (0,0 a 3,6) |
| Signo inicial del renglón anterior | 1,4 % (0,4 a 2,7) |
| Línea del párrafo (media o última) | 0,2 % (−0,1 a 0,5) |
| Final del renglón anterior | −1,5 % |
| **Todo junto** | **18,1 %** (15,8 a 20,4) |

- **Veredicto sellado: elección en gran parte libre,** por poco: el límite era el 20 %.
- **La clase manda en una cosa:** ante `a-` van `d-` (57 %) y `s-` (33 %), y casi nunca `y-` (2 %). Ante `ch-` y `sh-` van `d-` y `y-`.
- **La raíz entera no añade nada a la clase.** Y las tres manos reparten los signos de forma parecida.

### ¿Pasa también después de un dibujo?

![Margen y dibujo](figuras/margen_y_dibujo.png)

Índice: 0 = como en mitad de renglón, 1 = como en el margen.

| Signo | Índice tras un dibujo |
|---|---|
| Los cuatro juntos (sellado) | 0,48 (0,30 a 0,70): **sin decidir** |
| `s-` | 1,11 (0,56 a 1,83) |
| `d-` | 0,90 (0,53 a 1,54) |
| **`y-`** | **0,11** (0,03 a 0,20) |
| **`t-`** | **−0,46** (−1,11 a −0,26) |
| `-ly`/`-ldy`, antes del dibujo | 1,41 (0,92 a 2,13) |
| **`-m`**, antes del dibujo | **0,12** (0,04 a 0,20) |

- **Hay dos clases de marcas.** `d-`, `s-` y `-ly`/`-ldy` aparecen en cualquier corte del texto. `y-` y `t-` ante `ch-`/`sh-`, y `-m`, casi solo en el margen real de la página.
- **Una corrección a la petición:** `-m` apenas sube antes de un dibujo (2,6 % frente a 11,7 % en el margen). La que sube es `-ly`/`-ldy`.
- **`y-` ante galaza** (`ykeedy`, `ytaiin`) sí sube tras el dibujo (10,8 %), más que en el margen (8,0 %) y que en el interior (3,1 %; exploratorio).

### ¿Cambia dentro del párrafo?

| Línea | Con signo | Sin signo |
|---|---|---|
| Primera | 17,3 % (×0,42; 0,33 a 0,55) | 0,3 % (×0,14; 0,10 a 0,24) |
| Medias | 32,3 % | 9,6 % |
| Última | 38,2 % (×1,13; 1,00 a 1,33) | 9,4 % (×1,06; 0,82 a 1,49) |

- **En la primera línea mandan las galazas:** `p-`, `t-`, `k-` y `f-` abren 578 de 654 párrafos. No es la misma regla con otro signo: al quitar la galaza queda una palabra conocida el 59 % de las veces; al quitar `d-`, `y-`, `s-`, `t-` en el margen, el 90 %.
- **En la última línea la regla izquierda no cambia.** Se parece a `-ly`, no a `-m`, que ahí baja a la mitad.

### El duelo con los dos márgenes

- **Regla izquierda:** al empezar renglón, una palabra en `ch-`, `sh-` o `a-` toma un signo con una probabilidad según su clase. En la Naibbe es un signo nulo que el lector siempre puede quitar.
- **Naibbe con tablas por bloque:** se intercambian cadenas entre casillas. Las cadenas son las publicadas; cambia la letra que representan. Se descifra sin errores ni ambigüedad en 2000 palabras por bloque y versión.
- **Nada se aprende en los pliegos de prueba.** Ocho textos por modelo.

![Duelo con los dos márgenes](figuras/duelo_margenes.png)

| Modelo | Números del Voynich | Huellas 1–7 | Plano | Bloques | **Total de 9** | Supera al listón (7 huellas / 9) | Falla o queda a medias |
|---|---|---|---|---|---|---|---|
| **Piezas, todos los pares** | 691 + base | 6,00 | 1 | 0,97 | **7,97** | **99 % / 100 %** | 3 a medias |
| Piezas, 20 pesos por bloque (parca) | 124 + base | 5,62 | 0,50 | 1,00 | 7,12 | 98 % / 100 % | 3, 7 y plano a medias |
| Piezas, sin pesos | 24 + base | 4,46 | 0 | 0,72 | 5,18 | 32 % / 6 % | 3, 7 y plano |
| Naibbe, tablas publicadas | 84 | 4,96 | 0 | 0,90 | 5,86 | 80 % / 60 % | 7 y plano; 5 a medias |
| Naibbe, 20 cambios por bloque | 184 | 5,25 | 0 | 0,93 | 6,17 | 84 % / 76 % | plano; 3, 5 y 7 a medias |
| **Naibbe, todas las tablas** | 1243 | 6,29 | 0,50 | 0,90 | **7,69** | 95 % / 100 % | 3, 5 y plano a medias |
| Naibbe a tope (con pesos de pares) | 1862 | 5,71 | 0,50 | 0,95 | 7,16 | 100 % / 100 % | 3; 5 y plano a medias |
| Barajado + unión + dos márgenes | todas las palabras | 6,42 | 0,25 | 0,97 | 7,64 | 100 % / 100 % | plano; 3 a medias |
| Listón: Voynich barajado | todas las palabras | 4,50 | 0,50 | 0,62 | 5,62 | — | 3 y 5 |

(Naibbe con texto de recetario; en latín salen 5,50, 6,17, 7,49 y 7,23.)

- **Piezas gana a la mejor Naibbe** en el 98 % de los remuestreos (+0,72): se cumple el criterio sellado.
- **El listón ya no es exigente.** Lo superan casi todos, también la Naibbe. **Al barajado con las mismas reglas no lo supera nadie en las 7 huellas** (0–4 %), y Piezas solo en el 68 % con las 9 pruebas.

### ¿Es mérito del modelo o de los parámetros?

![Puntos y parámetros](figuras/puntos_y_parametros.png)

- **Veredicto sellado: la victoria se atribuye a los parámetros.** La versión parca no gana a la mejor Naibbe (60 %).
- **Esa Naibbe usa diez veces más números que la versión parca.** A igual gasto (fuera del protocolo), Piezas con 124 números gana a la Naibbe con 184 en el 98 a 100 % de los remuestreos.
- **Sin pesos por bloque, Piezas pierde** (5,18 frente a 5,86).
- **Falta contar la base de Piezas:** sus transiciones entre signos salen del Voynich. También las tablas de la Naibbe se diseñaron para parecérsele.

### ¿Se salva la Naibbe?

| Cambios de tabla por bloque | Huella 7 | Plano: piezas en A (Voynich 0,116) | Plano: piezas en B (0,141) | Palabra entera, A / B (0,002 / 0,011) |
|---|---|---|---|---|
| 0 | 0 | −0,006 | 0,002 | −0,001 / −0,001 |
| 20 (10 % de las casillas) | 0,50 | 0,018 | 0,030 | 0,013 / 0,005 |
| 120 (exploratorio) | 1 | 0,022 | 0,073 | 0,005 / 0,007 |
| Todos (62 a 82 %) | 1 | 0,021 | 0,076 | 0,005 / 0,008 |

- **La huella 7 se salva** con muchos cambios, y sin pasarse en palabras enteras.
- **El plano se salva solo en B.** Entre Botánica y Farmacéutica de la mano 1 se queda en la quinta parte.
- **Lo verosímil es dudoso:** rehacer dos tercios de las tablas en cada bloque equivale casi a un cuaderno de claves nuevo. Con el 10 % no basta.

### Qué sigue fallando: la huella 3

| | Comienzo de renglón A / B | Unión entre palabras A / B |
|---|---|---|
| Voynich | 0,08 / 0,12 | 0,11 / 0,22 |
| Piezas, sección 19 | 0,02 / 0,04 | 0,37 / 0,29 |
| **Piezas, dos márgenes** | 0,05 / 0,09 | 0,24 / 0,17 |
| Naibbe, todas las tablas | 0,07 / 0,05 | 0,23 / 0,20 |

- **La regla izquierda explica cerca de la mitad del efecto en B y poco más de un tercio en A** (exploratorio): puesta sobre palabras reales del interior da 0,058 de 0,123 bits y 0,030 de 0,076.
- **Lo que queda son los mismos signos ante otras palabras:** suben `yk-`, `yt-`, `so-` y `to-`; bajan `ok-` y `ot-` en B, y `qo-` en Recetas (19 a 7 %).
- **La unión entre palabras en A** sigue siendo demasiado fuerte.
- **La regla aporta poco al total:** sin ella, Piezas saca 7,75 (4 textos). Lo decisivo son los pesos por bloque.

### Siguiente experimento (sección 21)

1. **Regla izquierda ampliada y sellada:** ¿`y-` sustituye a `o-` ante galaza (`okeedy` → `ykeedy`) y `s-`/`t-` se antepone a `o-`? Predicción que puede fallar: a igual resto, lo que gana `yk-`/`yt-` es lo que pierde `ok-`/`ot-`.
2. **Dos clases de marcas:** `y-`, `t-` y `-m`, solo de página; `d-`, `s-` y `-ly`, de cualquier corte. Se encontró aquí en parte mirando los datos. Hay que probarla en textos que no se han usado: Zodíaco, Cosmológica y las etiquetas, donde hay márgenes curvos y cortos.
3. **Piezas contra su verdadero rival:** repetir el duelo frente al barajado con reglas. Si las piezas inventan palabras tan buenas como las reales, deben acertar qué palabras nuevas salen en hojas no vistas.

### Qué cambia en las hipótesis

- **H15 gana:** la regla izquierda vale en las tres manos y se separa en dos clases de marcas. Pierde la versión simple «signo añadido a cualquier palabra».
- **H5 se refuerza:** `-m` depende del borde de la página, no de cualquier corte. Eso encaja con una abreviatura por falta de sitio.
- **H2 aguanta con más coste:** la Naibbe necesita tablas casi nuevas en cada bloque.
- **H7 sigue abierta:** gana un modelo sin mensaje, pero hecho con cientos de números del propio texto.

### Desviaciones y límites

- **El sello se rehízo segundos después** del primero, porque un fallo del comando dejó fuera casi todos los archivos. No se había mirado ningún resultado.
- **La barra de `regla_cierre.png` no se conserva en todas las zonas:** sí en Balnearia, O–S y A–G; en Botánica B sube 9 puntos, en Recetas 8, y en f58 baja 5.
- **La suma del margen izquierdo tampoco es constante:** sube 15 puntos en Recetas y 11 en Q2, y baja 10 en A–G.
- **Sensibilidad de la prueba izquierda:** con otros repartos de hojas, otro suavizado o sin espacios dudosos, el índice va de 0,43 a 0,70 y nunca llega al criterio. En la mano 2 queda entre 0,71 y 1,08, salvo usando solo las palabras en `a-`, que ahí no tienen potencia.
- **Sensibilidad del duelo:** con tolerancias de 0,10 y 0,20 y con los dudosos unidos, Piezas sigue primera (7,85 a 8,22).
- **La regla izquierda sale del mismo fenómeno que mide la huella 3:** cumplirla no es una predicción independiente.
- **El dibujo:** 603 palabras, más de la mitad de A–G. Un renglón que empieza ya desplazado por un dibujo no se distingue en la transcripción.

## 21. ¿`y-` ocupa el sitio de `o-`, hay dos clases de marcas, y quién predice las palabras nuevas?

**`okeedy` → `ykeedy` no es una regla general.** Al empezar renglón, `y-` ante `k`, `t`, `p`, `f` gana en todas las zonas, y `o-` pierde en todas menos en A–G. Pero `o-` pierde el doble de lo que gana `y-`. Tras un dibujo suben las dos.

**La división en dos clases se confirma a medias.** `y-` y `t-` ante `ch-`/`sh-` son marcas de página: suben en párrafos nuevos y no en las etiquetas. **`-m` no lo es:** cierra también etiquetas, radios y círculos. Mi predicción falló ahí, y el veredicto sellado para las etiquetas es SIN DECIDIR.

**En las palabras nuevas ganan las piezas, con claridad.** Aciertan 855 formas nunca vistas, frente a 426 de la mejor Naibbe y 244 del barajado con reglas. La versión parca acierta 801. La ventaja viene sobre todo de la cadena de signos, no de los pesos de las piezas.

El [protocolo](protocolos/protocolo_seccion21.md) se selló antes de contar marcas en las zonas vírgenes, comparar raíces o puntuar modelos. El balance por zona no era ciego: las tasas ya se habían visto en la sección 20.

### ¿Lo que gana `y-` lo pierde `o-`?

![Balance de y- y o- ante horca](figuras/y_por_o.png)

Puntos de cambio frente al interior del renglón (IC 90 %):

| Dónde | Gana `y-` | Pierde `o-` | Gana / pierde | Veredicto sellado |
|---|---|---|---|---|
| Currier B | 4,9 (4,1 a 5,7) | 9,7 (8,2 a 11,2) | 0,50 | Cuadra en parte |
| Currier A | 3,5 (2,2 a 4,8) | 0,7 (−0,6 a 2,1) | — | `y-` sube sin que baje `o-` |
| Mano 1 | 3,3 | 0,0 (−1,5 a 1,5) | — | `y-` sube sin que baje `o-` |
| Mano 2 | 4,9 | 8,8 | 0,56 | Cuadra en parte |
| Mano 3 | 4,9 | 11,0 | 0,45 | Cuadra en parte |
| Tras un dibujo | 7,7 (6,1 a 9,6) | −6,4: **sube** | — | `y-` sube sin que baje `o-` |

- **No separa A de B, sino A–G de todo lo demás.** Farmacéutica O–S es Currier A y mano 1, y ahí `o-` cae 8,6 puntos, como en B. En A–G sube 2,8. La media de la mano 1 (0,0) esconde esos dos comportamientos.
- **Solo cuadra en dos zonas:** Botánica B (13,0 frente a 10,9) y las hojas de solo texto de la mano 2 (6,4 frente a 8,3).
- **Tus dos ejemplos van en la dirección esperada, sin cuadrar.** Con la raíz `keedy` hay 5 `y-` donde se esperaban 2, y 4 `o-` donde se esperaban 11. Con `taiin`, 5 frente a 3 y 4 frente a 15.
- **En B, el resto del hueco lo llenan otras palabras:** `so-`, `do-`, `to-` ganan 6,2 puntos y las que empiezan directamente por la horca, 3,3. `qo-` ante horca también pierde, 4,8.
- **De qué raíces vienen las `y-`: sin decidir.** Quedan a medio camino (0,46; 0,05 a 0,88) entre las raíces de `o-` y las de palabras sin prefijo. La prueba no podía separar las raíces de `o-` de las de `qo-` ni de las `y-` que ya había, porque comparten vocabulario.

### Las dos clases de marcas en zonas vírgenes

![Marcas de corte y de página por tipo de tramo](figuras/zonas_virgenes.png)

Veces lo esperado según el interior del texto de su sección (IC 90 %):

| Marca | Párrafos nuevos | Etiquetas | Radios | Círculos |
|---|---|---|---|---|
| Inicio, de corte: `d-`, `s-`, `y-` + horca | 3,2 (3,0 a 3,6) ✓ | 1,7 (1,4 a 2,0) ✓ | 1,7 (1,3 a 2,3) ✓ | 1,3 (0,7 a 1,9) ? |
| Inicio, de página: `y-`, `t-` + `ch`, `sh` | 7,0 (5,0 a 9,6) ✓ | 0,7 (0,1 a 1,3) ✓ | 2,2 (0,4 a 4,7) ? | 2,9 (0,6 a 5,4) ? |
| Final, de corte: `-ly`, `-ldy` | 2,9 (1,5 a 5,5) ✓ | 3,5 (2,6 a 4,4) ✓ | 5,0 (2,7 a 8,4) ✓ | 2,8 (1,5 a 4,4) ✓ |
| Final, de página: `-m` | 21,4 (16,0 a 29,1) ✓ | **4,9 (3,5 a 7,5) ✗** | **8,2 ✗** | **4,9 ✗** |
| **Veredicto** | **CONFIRMA** | **SIN DECIDIR** | SIN DECIDIR | SIN DECIDIR |

✓ predicción acertada, ✗ fallada, ? sin decidir.

- **Los párrafos nuevos confirman las cuatro.** Son 171 renglones que no se habían usado, buena parte de la mano 5. Ahí `ch-`/`sh-` toman `d-` o `s-` 13 veces más que en el interior.
- **`y-`/`t-` ante `ch-`/`sh-` aguanta la objeción más seria.** Las etiquetas casi nunca empiezan por `ch-` o `sh-`, así que podría faltar materia. Contando solo esas palabras, llevan `y-` o `t-` 3 de 81; con la tasa del margen serían 29.
- **`-m` cierra unidades, no solo renglones de página** (precisado en la sección 22: a fin de párrafo baja a la mitad). Entre las palabras que podrían llevarla, la tienen el 26 % a final de renglón, el 12 % en etiquetas, el 15 % en círculos y radios y el 6 % ante un dibujo (interior, 2 %). No depende de repetir formas ni de una sola sección. En las etiquetas de Balnearia no aparece ninguna (0 de 107).
- **Lectura nueva, propuesta después de ver los datos:** un dibujo que corta el renglón es una pausa, no un final. `-m` marcaría el final y `-ly`/`-ldy`, cualquier parada. Hay que probarla aparte.
- **La marca de corte al inicio de las etiquetas es desigual.** Sube con `y-` ante horca (2,6) y con `d-`, `s-` ante `ch`, `sh` (2,5), pero no con `d-`, `s-` ante `a` (1,1; `daiin`, `sar`).

### Quién predice las palabras nunca vistas

![Palabras nuevas por modelo](figuras/palabras_nuevas.png)

De 29 240 palabras en hojas no vistas, 4874 (16,7 %) no aparecen en el ajuste: 4560 formas.

| Modelo | Bits por palabra nueva | Aciertos en 6 listas de 1000 | Perplejidad, todas las palabras | Nuevas que puede formar |
|---|---|---|---|---|
| Piezas, todos los pares (691) | **17,56** | **855** | **1974** | 92 % |
| Piezas parca (124) | 17,67 | 801 | 2067 | 92 % |
| Piezas sin pesos | 17,92 | 709 | 2574 | 92 % |
| Barajado, un signo cambiado | 21,85 | 292 | 4184 | 70 % |
| Naibbe, todas las tablas | 24,50 | 426 | 13 192 | 26 % |
| Naibbe, 20 cambios | 24,57 | 372 | 14 934 | 25 % |
| Barajado + reglas | 26,18 | 244 | 5797 | 3 % |

- **Las dos versiones de Piezas GANAN los cuatro duelos sellados,** en las dos medidas. En bits, la ventaja sobre el signo cambiado y la Naibbe se repite en las seis pruebas por separado. Frente al barajado con reglas, +8,6 bits (8,2 a 9,0) y +611 aciertos (558 a 664). Frente a la mejor Naibbe, +6,9 bits (6,6 a 7,2) y +429 (366 a 492).
- **Ganar al barajado era casi obligado:** no sabe inventar palabras. Por eso se selló un rival justo, que cambia un signo. Pierde por 4,3 bits.
- **Un rival aún más fuerte, añadido después, también pierde.** Copia palabras conocidas y elige el cambio más verosímil, como una autocopia cuidadosa. Queda en 20,90 bits y 703 aciertos.
- **A la Naibbe le falta alcance.** Solo puede formar una de cada cuatro palabras nuevas. En las 970 que todos los inventores pueden formar pierde por menos: 14,07 frente a 12,78 bits.
- **De dónde sale la ventaja:** la cadena de signos sin pesos ya está en 17,92 bits. Los 619 pesos añaden 0,35 (0,24 a 0,48); los 100 de la versión parca, 0,25. **Lo que se confirma es que las palabras siguen una gramática de signos vecinos, más que las piezas concretas.**
- **Parecerse a una palabra conocida ayuda un poco.** Mezclar Piezas con el cambio de un signo baja a 17,36 bits, con un peso del 11 %.
- **No dice si hay mensaje.** Mide si un modelo conoce la forma de las palabras.

### Las 9 pruebas con la regla ampliada

![Duelo con la regla ampliada](figuras/duelo_regla_ampliada.png)

La **ampliada** cambia parte de las `o-` ante horca por `y-`. La **doble** añade `d-`, `s-` o `t-` a parte de las demás palabras en `o-`.

| Modelo | Sección 20 | Ampliada | Doble |
|---|---|---|---|
| Piezas, todos los pares | 7,97 | 8,22 | **8,31** |
| Piezas parca | 7,12 | 7,17 | — |
| Barajado + reglas | 7,64 | 7,81 | 7,97 |
| Naibbe, todas las tablas | 7,69 | 7,69 | — |
| Naibbe, 20 cambios | 6,17 | 6,17 | — |

- **Ninguna mejora pasa el listón del 95 %.** La mayor, Piezas con la doble, sube en el 86 % de los remuestreos.
- **Estas 9 pruebas ya no separan Piezas del barajado con reglas:** gana en el 72 % (8,31 frente a 7,97). Lo que decide entre ellos son las palabras nuevas.

### Qué sigue fallando en la huella 3

Con la regla doble, Piezas pasa de 0,50 a 0,83. **El efecto de comienzo ya casi está** (0,07 y 0,11; Voynich, 0,08 y 0,12). Quedan dos fallos:

1. **En A las palabras se enlazan demasiado** (corregido en la sección 22: esta medida no puntúa; la que falla es el enlace en B): 0,24 frente a 0,11 del Voynich. En parte es del ajuste, que solo probaba cuatro fuerzas de unión. Con 0,6 en A el enlace baja a 0,10, pero entonces se debilita el comienzo y la huella se queda en 0,67.
2. **En B el modelo acierta el tamaño del efecto por motivos equivocados.** Al empezar renglón pone 9 puntos **más** de `qo-` ante horca; el Voynich tiene 5 **menos**. También baja `o-` solo 2 puntos, y el Voynich casi 10.

### Siguiente experimento (sección 22)
**Probar si en B el comienzo de renglón rechaza `qo-` y `o-`, y qué se pone en su lugar.** En el modelo, la primera palabra no tiene otra a la izquierda a la que enlazarse. La prueba sería:
- si la última palabra de un renglón influye en la primera del siguiente, dentro del párrafo;
- si lo que pierden `qokeedy` y `okeedy` reaparece como `keedy`, `ykeedy` o palabras en `s-`, `d-` + `o-`, con A–G como control;
- rehacer el ajuste con una rejilla fina de la fuerza de unión y una huella 3 que mire **qué** palabras cambian, no solo cuánto.

Aparte, con criterio sellado: si `-m` es «final» y `-ly` «parada», `-m` debería crecer también a final de párrafo frente a final de renglón corriente.

### Qué cambia en las hipótesis
- **H15** se afina. `y-`/`t-` ante `ch-`/`sh-` queda como marca de comienzo de renglón de página (sube a media-alta). `-m` sale de esa clase. La sustitución general `o-` → `y-` se descarta.
- **H5** se mantiene, con un cambio: `-m` no es exclusiva del margen.
- **H2** pierde algo en la versión Naibbe: no alcanza tres de cada cuatro palabras nuevas.
- **H7** sigue abierta. Pierde fuerza la copia con cambios al azar.

### Desviaciones y límites
- **Un guion sellado (`corre21b.py`) no arrancaba** porque le faltaba importar una función. Se lanzó con un envoltorio (`corre21d.py`) que solo añade ese nombre.
- **El intervalo sellado de los aciertos estaba mal construido:** al remuestrear hojas se pierden palabras y sale por debajo del valor real. Los de aquí están corregidos con mitades de hojas al azar. Ningún veredicto cambia.
- Antes de sellar se cambió la medida de la parte 2, porque la primera daba falsas subidas en textos inventados sin marcas.
- El criterio sellado comparaba A con B y las tres manos. La separación entre A–G y O–S se vio después, aunque las tasas ya apuntaban a ella.
- Son posteriores al sello: el rival verosímil, la mezcla, la cuenta solo entre palabras de `ch-`/`sh-`, la fuerza de unión intermedia y el diagnóstico de la huella 3. Con otros dos repartos de hojas, la ventaja en palabras nuevas no cambia (+8,6; +4,3 y +4,4; +6,9 y +7,0 bits).
- Círculos y radios tienen pocos casos y solo orientan. «Nueva» significa que no está en los renglones de párrafo del ajuste; puede estar en una etiqueta.

## 22. ¿Se enlazan los renglones, qué cierra `-m`, y se cierra la huella 3?

**Los renglones no se enlazan.** Dentro del renglón, el final de cada palabra influye en el comienzo de la siguiente. Al saltar de renglón, esa influencia es nula: −0,01 (−0,11 a 0,11), donde 1 es la fuerza de dentro. Veredicto sellado: SIN ENLACE.

**`-m` no es un «cierre total».** A final de párrafo sale la mitad que a final de renglón (17 % frente a 28 %). Encaja con una marca de margen con un resto de final. En la mano 1 no baja.

**En B, `qo-` y `o-` faltan por causas distintas.** `qo-` depende en buena parte de llevar delante una palabra en `-y`. `o-` ante horca tiene un rechazo propio. El hueco lo llenan `daiin`, `saiin`, `sain`, `sol` y palabras con un signo delante.

**La huella 3 sigue abierta.** Las reglas selladas arreglan el enlace en B, pero dejan corto el comienzo: 8,24 de 9, por debajo de los 8,31 de la sección 21. Una versión exploratoria llega a 8,41.

El [protocolo](protocolos/protocolo_seccion22.md) se selló antes de emparejar finales y comienzos de renglón. La caída de `-m` en la última línea ya se conocía (sección 19).

### El enlace se corta al acabar el renglón

![Fuerza del enlace según la vecindad](figuras/enlace_renglones.png)

Se aprende dentro del renglón qué comienzos prefiere cada final, y se comprueba en otras hojas si las parejas casan mejor como están que intercambiadas dentro del mismo párrafo.

| Vecindad | Todo | Currier A | Currier B |
|---|---|---|---|
| Dentro del renglón | 1,01 (0,94 a 1,08) | 0,95 | 1,03 |
| Con espacio dudoso | 1,41 (1,30 a 1,56) | 1,50 | 1,37 |
| A dos palabras | −0,03 (−0,07 a 0,01) | 0,01 | −0,04 |
| A través de un dibujo | 0,28 (0,09 a 0,49) | 0,32 | 0,18 |
| **De un renglón al siguiente** | **0,01 (−0,08 a 0,10)** | 0,11 (−0,05 a 0,30) | −0,03 (−0,14 a 0,07) |
| Lo mismo, sin marcas de margen (decide) | −0,01 (−0,11 a 0,12) | 0,11 (−0,11 a 0,32) | −0,05 (−0,18 a 0,08) |

- **La prueba sí podía verlo.** Con un enlace inventado de un cuarto de la fuerza normal, lo detecta 9 de cada 10 veces.
- **No es cosa de los bordes.** La primera palabra se enlaza con la segunda (1,05) y la penúltima con la última (1,03).
- **El barajado de renglones dice lo mismo.** Cambiar qué renglón sigue a cuál no quita información entre signos (p = 0,72 en A y 0,56 en B). Con el mismo número de parejas dentro del renglón, p = 0,002.
- **En A hay menos seguridad.** El criterio lo llama ENLACE DÉBIL porque el intervalo llega a 0,37, pero tampoco se distingue de cero.
- **El vocabulario sí se comparte un poco más entre renglones contiguos** en B (p = 0,003), y la última y la primera palabra se parecen algo más de lo esperado (p = 0,03 y 0,04). El renglón es independiente en el enlace, no en el tema.

**Qué significa.** Una prosa copiada con cortes de renglón arbitrarios conservaría el enlace al saltar. Aquí caben dos explicaciones, y estos datos no las separan:
- **Cada renglón se compuso por su cuenta.**
- **El enlace es un ajuste de la escritura entre palabras pegadas.** A favor: la fuerza baja con la separación, de 1,4 con espacio dudoso a 1,0 con espacio firme, 0,3 con un dibujo en medio y 0 al cambiar de renglón.

### Por qué B rechaza `qo-` y `o-` al empezar

![Clases que ganan y pierden al empezar renglón](figuras/hueco_comienzo_b.png)

% de palabras en cada sitio:

| | Abre párrafo | Otro comienzo | Tras `-y` | Tras `l`, `r`, `n`, `m` | Índice de `qo-` (0 = sin `-y`, 1 = tras `-y`) |
|---|---|---|---|---|---|
| `qo-`, B | 4,7 | 14,9 | 34,0 | 7,5 | 0,28 (0,19 a 0,36): sin decidir, por poco |
| `qo-`, mano 3 | 2,8 | 7,2 | 33,0 | 8,6 | −0,06 (−0,24 a 0,11): **como sin `-y` delante** |
| `qo-`, mano 2 | 6,6 | 20,8 | 35,4 | 6,6 | 0,49 (0,37 a 0,61): a medio camino |
| `qo-`, A | 3,9 | 15,3 | 15,9 | 7,7 | 0,93 (0,51 a 1,38): sin decidir |
| `o-` + horca, B | 3,1 | 4,7 | 14,3 | 15,3 | no aplicable |
| `o-` + horca, A | 1,9 | 9,4 | 10,1 | 10,3 | no aplicable |

- **`qo-` es en gran parte una forma de enlace:** sale 4,5 veces más tras `-y` que tras consonante. En la mano 3, no tener palabra delante basta para explicar su caída. En la mano 2, solo la mitad.
- **`o-` ante horca es otra cosa.** Dentro del renglón le da igual lo que haya delante, y al empezar cae a un tercio. Solo pasa en B.

**Qué ocupa el hueco en B** (formas confirmadas en dos mitades de hojas; vistas / esperadas):
- **Ganan:** `daiin` 91/21, `saiin` 48/4, `y` suelta 50/10, `sain` 32/2, `dshedy` 29/0, `sol` 28/2, `dain` 33/7, `sar` 26/2, `sor` 21/1, `dair` 20/2, `dchedy` 17/1, `tchedy` 15/1, `ykaiin` 11/2.
- **Pierden:** `chedy` 7/52, `shedy` 7/47, `aiin` 0/37, `ar` 2/25, `chey` 5/25, `al` 0/16.
- **Las cuentas:** `ch-`/`sh-` pierden 19,6 puntos y sus formas con signo ganan 17,3, casi lo mismo. `a-` pierde 5,7 y `da-`/`sa-` ganan 13,2. **Ese exceso de 7,5 puntos ocupa la mitad del hueco de `qo-` y `o-` ante horca (14,6);** casi todo lo demás son `so-` (5,6) y `y-` ante horca (4,9). Es un balance entre clases: no prueba que una palabra sustituya a otra.

**Los renglones que abren párrafo son otro mundo.** En B, `p-` y `f-` suben 58 puntos, `t-` con `ch`/`sh` 12 y las demás `t-` 8. Desaparecen `ch-`, `sh-` y `a-`, y no aparecen `d-`, `s-`, `y-`. Las marcas de margen son de los demás renglones.

### Qué cierra `-m`

![Qué cierran -m y -ly](figuras/que_cierra_m.png)

De las palabras que podrían llevar la marca, cuántas la llevan:

| Posición | `-m` | `-ly`/`-ldy` |
|---|---|---|
| Interior del renglón | 1,8 % | 2,6 % |
| (c) Antes de un dibujo | 6,1 % | 13,3 % |
| (d) Etiqueta / radio / círculo | 11,8 / 14,6 / 14,9 % | 17,9 / 20,8 / 17,0 % |
| (b) Fin de párrafo | 16,7 % | 7,8 % |
| (a) Fin de renglón que no acaba párrafo | **28,3 %** | 9,4 % |
| Párrafo / renglón | **0,51 (0,39 a 0,66)** | 0,90 (0,61 a 1,34) |

- **Veredicto sellado para `-m`: MARCA DE MARGEN CON UN RESTO DE FINAL.** Para `-ly`/`-ldy`, SIN DECIDIR.
- **Un malentendido que aclarar:** el ×21,4 de «párrafos» de la sección 21 eran finales de **renglón** en párrafos nuevos, no finales de párrafo.
- **Las secciones 19 y 21 no se contradicen.** Fin de párrafo, etiquetas, radios y círculos quedan todos entre el 12 y el 17 %. Lo que sobresale es el fin de renglón corriente.
- **Y sobresale solo fuera de la mano 1.** En la mano 1 hay 18 % a fin de renglón y 19 % a fin de párrafo. En las demás, 34 % y 16 %. Parece haber un nivel de «final» común, de un 15 %, que las manos de B duplican al llegar al margen. Este desglose es posterior al sello.
- **No es solo que la última línea sea corta.** Con renglones igual de llenos, en las demás manos sigue por debajo: 0,62 (0,34 a 0,98). Con todas juntas ya no se distingue (0,90; 0,50 a 1,59).
- **`-ly`/`-ldy` como pausa aguanta a medias.** Sale más ante un dibujo que a fin de renglón (1,80; 1,29 a 2,37), pero donde más sale es en etiquetas.

**¿Tiene el párrafo un cierre propio?** No aparece una marca exclusiva. Lo que cambia es la palabra: a fin de párrafo se parece más a una palabra corriente del interior que a una de fin de renglón.

| | Interior | Fin de renglón | Fin de párrafo |
|---|---|---|---|
| Empieza por `ch-`, `sh-` | 28,9 % | 14,3 % | 32,2 % |
| De 1 a 3 signos | 28,9 % | 34,6 % | 17,8 % |
| Acaba en `i`…`n` | 16,5 % | 12,9 % | 21,3 % |

A fin de renglón hay palabras más cortas, con `-m` y sin `ch-`. Eso es lo que se esperaría si el espacio que queda influyera en la última palabra. Es una lectura posterior a los datos.

### ¿Se cierra la huella 3?

![Duelo con enlace y comienzo nuevos](figuras/duelo_enlace.png)

**Corrección de la sección 21:** dije que en A el modelo enlaza demasiado y que eso hacía fallar la huella 3. El exceso existe, pero esa medida no puntúa. Fallaba el enlace en B, por defecto.

| Modelo | Enlace en B (0,22) | Comienzo en A (0,076) | Comienzo en B (0,123) | Huella 3 | Total de 9 |
|---|---|---|---|---|---|
| Piezas, sección 21 | 0,16 ✗ | 0,067 ✓ | 0,114 ✓ | 0,83 | 8,31 |
| Piezas, reglas selladas | **0,22 ✓** | 0,049 ✗ | 0,096 ✗ | 0,67 | 8,24 |
| Piezas, exploratoria | 0,23 ✓ | 0,052 ✗ | 0,102 ✓ | 0,83 | **8,41** |
| Barajado, sección 21 | 0,22 ✓ | 0,066 ✓ | 0,118 ✓ | 1,00 | 7,97 |
| Barajado, reglas selladas | 0,22 ✓ | 0,051 ✗ | 0,093 ✗ | 0,67 | 7,79 |

- **Veredicto sellado: ABIERTA en los seis modelos nuevos,** en número y en motivos. «Sin palabra delante» quita demasiado `qo-` (−10 puntos; Voynich, −5) y poco `o-` (−3; Voynich, −10).
- **En la sección 21 parte del acierto era casual.** El modelo daba el tamaño justo con 9 puntos de más de `qo-`. Las reglas nuevas aciertan menos en número, pero van en la dirección correcta.
- **Encontré un fallo de construcción que arrastraba desde la sección 19.** El vocabulario «interior» incluía la primera palabra de cada renglón, y eso rebajaba el contraste. Al limpiarlo y usar dos números por bloque (cuánto se evitan `qo-` y `o-` + horca al empezar), B queda bien y por los motivos correctos: −3,9 y −8,9 puntos.
- **Eso es exploratorio y poco estable:** con otros dos repartos de hojas, el total es 8,28 y 7,99.
- **Las 9 pruebas siguen sin separar Piezas del barajado** con lo mismo (gana en el 77 % de los remuestreos). Sí separan a los dos de la Naibbe (100 %), que no se rehízo.

**Qué falta para llegar a 9:**
1. **Comienzo en A** (0,05 frente a 0,076). En A, `qo-` ante horca y otras palabras en `o-` suben al empezar 5 puntos cada una, y el modelo no lo recoge.
2. **Cierre en A** (0,015 frente a 0,043). En A, las finales en `-l` y `-r` pierden 19 puntos a fin de renglón, y no van solo a `-m` (+6,5): también suben `-n` (+6,7), `-y` (+4,6) y `-d` (+2,9) (corregido en la sección 23: en el margen real `-y` no sube). La regla del modelo solo pone `-m` y `-ly`.
3. **Correlación de los espacios en A,** que baja al aprender el enlace (0,57 frente a 0,71; la sección 23 sitúa el fallo sobre todo dentro de las palabras).

**Los tres fallos que quedan están en Currier A.**

### Siguiente experimento (sección 23)
**¿Por qué se corta el enlace: escritura o composición?** Si es un ajuste de la pluma, su fuerza debe bajar poco a poco con el ancho real del hueco, dentro del mismo renglón. Si es una regla de composición, debe dar igual el ancho. Los huecos ya están medidos en los 20 folios de las secciones 10 a 12: no hace falta descargar nada.

Después, las reglas de margen de A: qué ganan `-n` e `-y` a fin de renglón, y si la última palabra se elige según el espacio que queda.

### Qué cambia en las hipótesis
- **H16 (nueva):** el renglón es una unidad en el enlace entre palabras. Alta en B, media en A.
- **H5** se precisa: `-m` marca sobre todo el margen en las manos de B, con un nivel de final común.
- **H15:** `-m` deja de ser «cierre de unidades» sin más.
- **H7** sigue abierta. Componer renglón a renglón encaja con un generador, pero también con un ajuste de escritura.

### Desviaciones y límites
- **El modelo «tope» sellado no sirve como tope:** al sortear clases muy raras pone 19 puntos de `y-` + `ch`/`sh`, donde hay 7. Su 8,41 no se usa.
- El criterio de enlace llama DÉBIL a un intervalo ancho aunque incluya el cero. Afecta a A y a las manos 1 y 3.
- Son posteriores al sello: las parejas de los bordes, el desglose de `-m` por mano y por largo, la comparación de la última palabra del párrafo y todas las versiones exploratorias del modelo.
- El largo del renglón se cuenta en signos, no se mide en la página. Hay pocas últimas líneas llenas (33).

## 23. ¿Depende el enlace del ancho físico del hueco?

**Sí: varía con el ancho, no solo con los cortes.** Entre espacios seguros, el enlace se mantiene hasta un hueco de unos 1,4 anchos de signo y baja a cerca de la mitad en el cuarto más ancho: 0,54 veces el valor del más estrecho (0,43 a 0,70). Veredicto sellado: CAÍDA CON EL HUECO.

**No se puede decir por qué.** Puede ser que la distancia debilite el enlace, o que las parejas habituales se escriban más juntas. Veredicto sellado: CAUSA SIN DECIDIR.

**`qo-` y `o-` ante horca se separan otra vez.** En B, la preferencia de `qo-` por ir tras `-y` se debilita con el hueco. El rechazo de `o-` ante horca es solo del comienzo de renglón.

**Es un resultado de Currier B.** En A (1212 espacios) la caída apunta igual, pero no es concluyente.

El [protocolo](protocolos/protocolo_seccion23.md) se selló antes de cruzar ninguna fuerza con ningún ancho. Se usan los 20 folios ya medidos: 5012 espacios, 4582 de ellos seguros. No se ha descargado nada.

### El enlace por tramos de ancho

![Enlace, qo- y o- ante horca según el hueco](figuras/enlace_y_hueco.png)

Los tramos son cuartiles dentro de cada folio, y cada pareja se compara solo con otras del mismo folio y tramo. El ancho «limpio» descuenta el folio, la letra anterior y la siguiente.

| Espacios seguros | Estrecho | Medio | Ancho | Muy ancho | Muy ancho / estrecho |
|---|---|---|---|---|---|
| Ancho medio, en anchos de signo | 0,94 | 1,20 | 1,43 | 1,80 | |
| **Todo, limpio (decide)** | 1,10 | 1,16 | 0,98 | **0,61** | **0,54 (0,43 a 0,70)** |
| Todo, bruto | 1,15 | 1,06 | 0,89 | 0,56 | |
| Currier B, limpio | 1,15 | 1,18 | 1,05 | 0,59 | 0,50 (0,38 a 0,68) |
| Currier A, limpio | 1,10 | 0,86 | 0,80 | 0,73 | 0,67 (0,45 a 2,26) |

El cociente sale de una recta ajustada a los cuatro tramos, por eso no coincide exactamente con dividir las casillas.

- **No es una bajada uniforme.** Con ocho tramos, los seis primeros quedan entre 0,9 y 1,3, y los dos más anchos bajan a 0,64 y 0,59.
- **El ancho no sustituye al corte.** En los huecos más anchos (unos 2 anchos de signo) aún queda un 0,59. A través de un dibujo queda 0,28 y al cambiar de renglón, 0,01.
- **Espacio dudoso o seguro:** con anchos parecidos (0,73 y 0,86), los dudosos enlazan más: 1,40 frente a 1,08. Pasa el criterio por muy poco (diferencia 0,32; 0,004 a 0,78), y un texto inventado sin diferencia ya daba 0,16. Lo tomo como indicio.

**Lo he intentado tumbar** (posterior al sello):
- Barajando los anchos dentro de cada folio 500 veces, ninguna iguala la caída (p = 0,002).
- Con otras tres formas de medir el hueco, el cociente queda entre 0,57 y 0,60.
- Solo con folios de texto corrido, 0,49. Sin huecos de más de 2 anchos, 0,57.
- Sin `q-`, sin palabras tras `-y` o sin los bordes del renglón, la pendiente sigue por debajo de cero.

### La pareja de signos: `y|k` frente a `y|o`

| En B, tras `-y` | Casos | Ancho bruto | Ancho limpio | Preferencia en la tabla |
|---|---|---|---|---|
| `y\|k` | 43 | 0,90 | −0,15 | +0,04 |
| `y\|q` | 503 | 1,16 | −0,05 | +0,50 |
| `y\|l` | 179 | 1,21 | −0,04 | +0,31 |
| `y\|ch` | 198 | 1,39 | +0,03 | −0,39 |
| `y\|o` | 353 | 1,53 | +0,07 | −0,21 |

- **Las letras no explican la caída.** Se han descontado una a una, y sigue ahí.
- **Las parejas preferidas van algo más juntas** de lo que toca por sus letras (−0,07 anchos por unidad de preferencia; −0,10 a −0,05). `y|k` es una excepción: es la más estrecha, pero apenas es preferida.
- **La pareja exacta no se puede controlar del todo,** porque el enlace consiste precisamente en qué parejas salen. Si se descuenta también el ancho propio de cada pareja, aprendido en otros pliegos, la caída casi desaparece (0,88; 0,75 a 1,15).
- **Ese control no decide la causa.** En textos inventados deja casi lo mismo si la distancia actúa (0,85) que si solo hay parejas más juntas (0,81).
- **La vía independiente tampoco decide.** En renglones más sueltos el enlace no baja (0,94 / 0,92 / 1,00), pero el intervalo es enorme. El protocolo ya avisaba de que era casi seguro que no alcanzaría.

### `qo-` tras `-y` y `o-` ante horca

| Currier B | Estrecho | Medio | Ancho | Muy ancho | Al empezar renglón |
|---|---|---|---|---|---|
| `qo-` tras `-y` | 34 % | 35 % | 28 % | 24 % | 15 % |
| `qo-` tras `l`, `r`, `n`, `m` | 5 % | 4 % | 6 % | 12 % | 15 % |
| De las palabras en `o-`, con horca | 67 % | 74 % | 74 % | 79 % | **41 %** |

- **`qo-`: CAÍDA CON EL HUECO.** Lo que se debilita es la dependencia de `-y`, no `qo-` en sí: baja tras `-y` y sube tras consonante. En los huecos muy anchos se acerca a lo que ocurre al empezar renglón, donde no hay palabra delante.
- **`o-` ante horca: NO DEPENDE DEL HUECO.** Con el hueco más ancho incluso sube 12 puntos (5 a 21), mientras que al empezar renglón baja 19. Tras un dibujo tampoco baja (77 % de 70). Es una regla del margen izquierdo de la página.
- **En A no se puede decidir** ninguna de las dos.

### Los tres fallos en Currier A
Repaso sin criterio sellado, con el mejor modelo de la sección 22.

| Fallo | Voynich | Modelo | En qué falla |
|---|---|---|---|
| **Comienzo** | 0,076 | 0,052 | Al empezar suben `qo-` ante horca (+5,2 puntos) y las `o-` sin horca (+5,1); el modelo baja las dos (−1,6). También quita pocas `ch-`/`sh-` (−15 frente a −20) y casi ninguna `k-` |
| **Cierre** | 0,043 | 0,015 | El modelo solo cambia el final por `-m` o `-ly`. En A cambia **la palabra entera**: las que empiezan por `d-` pasan del 12 % al 26 % (`daiin`, `dy`, `dar`, `dal`, `dam`), y las `ch-`/`sh-` acabadas en `-l`, `-r` caen del 14 % al 3 % |
| **Correlación de los espacios** | 0,71 | 0,58 | El fallo está **dentro** de las palabras. Entre palabras, el modelo casi clava la tabla (0,97), pero fabrica por dentro uniones que A evita, como `sd`, `rk` y `rt` (**exagerado:** son unas pocas palabras; ver la sección 24) |

- **La correlación de los espacios** mide si las parejas raras entre palabras lo son también dentro. Con interiores reales, el modelo sube de 0,58 a 0,67; con espacios reales, solo a 0,60.
- **Corrección de la sección 22:** achaqué ese fallo a aprender el enlace, y pesa más el fabricante de palabras (la sección 24 lo corrige otra vez: lo que faltaba era apoyar el enlace en las uniones internas). También dije que en A sube `-y` a fin de renglón (+4,6). Esa cuenta partía el renglón en cada dibujo; en el margen real no cambia (+0,3; −2,6 a +3,2), y `-m` sube más (+9,5).

### Siguiente experimento (sección 24)
**Corregir esos tres fallos en el modelo y sellarlo antes de puntuar.** Harían falta un comienzo propio de A, un cierre que elija la palabra entera y un fabricante que respete las uniones prohibidas. No requiere descargas.

La causa de la caída necesitaría folios nuevos con renglones de soltura muy distinta. Los 20 actuales no bastan.

### Qué cambia en las hipótesis
- **H17 (nueva):** dentro del renglón, el enlace se debilita en los huecos más anchos. Media-alta en B, sin decidir en A.
- **H16** se mantiene, con un matiz: el corte de renglón es el extremo de algo que ya empieza con el ancho del hueco. No distingue entre distancia y regla del renglón.
- **H15** se amplía: en A, el margen derecho atrae palabras en `d-`, no solo `-m`. El rechazo de `o-` ante horca en B queda como regla del margen.
- **H10** gana un indicio débil: los espacios dudosos enlazan más incluso con ancho parecido.
- **H7** no cambia: tanto un escriba que ajusta la pluma como un generador podrían producir esta caída.

### Desviaciones y límites
- El protocolo y las medidas selladas son de una pasada anterior de esta misma sección, que se interrumpió. Al retomarla ya había resultados a la vista, así que no se ha vuelto a sellar ni se ha cambiado ningún criterio. Las salidas se han repetido y coinciden.
- El protocolo menciona un repaso de «las condiciones de la cifra». No forma parte de esta petición y no se ha hecho.
- `corre23.py`, sellado, no importaba dos funciones. `corre23b.py` lo lanza sin cambiar ninguna medida.
- Son posteriores al sello las pruebas para tumbar la caída, el control del ancho propio de la pareja, los porcentajes de `qo-` por tramo y todo el repaso de A.
- Son 20 folios de 14 pliegos, y A solo aporta una cuarta parte de los espacios. Nada mide espacios normales de más de 2 anchos con detalle.

## 24. Tres reglas para Currier A, desempate de H17 y balance

**El modelo sube de 8,35 a 8,80 de 9 y es estable.** Mejora en los 10 repartos de hojas nuevos, con totales entre 8,71 y 8,83. Cumple 8 de las 9 pruebas. Veredicto sellado: **MEJORA SIN FIRMEZA**, porque gana en el 93 % de los remuestreos del Voynich y el criterio pedía el 95 %.

**Queda un solo hueco: el comienzo de renglón en Currier A** (0,059 frente a 0,076; el límite era 0,064).

**H17: indicio de parejas habituales, no de distancia.** En los sitios donde el renglón va apretado, el enlace no es más fuerte que donde va holgado. Es un indicio, no una prueba: el intervalo aún incluye el efecto de distancia.

El [protocolo](protocolos/protocolo_seccion24.md) se selló antes de puntuar los repartos nuevos y de cruzar el enlace con la compresión del renglón. No se ha descargado nada.

![Total por reparto y desempate](figuras/tres_reglas_y_desempate.png)

### Las tres reglas, y una cuarta
- **Comienzo:** la clase de la primera palabra sale de su frecuencia, aparte en el margen de la página y tras un dibujo.
- **Cierre:** la última palabra se elige entera, según cómo empieza y cómo acaba.
- **Uniones evitadas:** se rechazan las parejas de signos que el modelo fabrica de más.
- **Añadida por mí:** cuando hay pocos datos de una pareja entre palabras, el modelo se apoya en lo que hace esa pareja dentro de palabra.

Las reglas se aprenden en unas hojas y se aplican en otras, igual para A y para B. En A reproducen bien lo pedido (media de tres repartos):

| Currier A | Voynich | Modelo |
|---|---|---|
| `qo-` ante horca al empezar | +6,0 puntos | +4,8 |
| `o-` sin horca al empezar | +5,1 puntos | +5,5 |
| Palabras en `d-`, interior → fin de renglón | 12 % → 27 % | 12 % → 28 % |
| `ch-`/`sh-` acabadas en `-l`, `-r`, interior → fin | 14 % → 3 % | 14 % → 3 % |
| Acaban en `-m` a fin de renglón | 10 % | 10 % |

### Puntuación en diez repartos nuevos

| Modelo | Media de 9 | Mínimo a máximo | Pruebas que no cumple |
|---|---|---|---|
| Sección 22 | 8,35 | 8,28 a 8,43 | 2, 3, 5, 9 |
| Solo las tres reglas pedidas | 8,63 | 8,43 a 8,75 | 2, 3, 9 |
| **Las tres y la añadida (decide)** | **8,80** | 8,71 a 8,83 | **3** |
| La misma, sin uniones evitadas | 8,79 | 8,68 a 8,83 | 3 |
| Palabras reales barajadas, mismas reglas | 7,99 | 7,83 a 8,21 | 2, 3, 8 |

«No cumple» quiere decir que no llega a la nota entera en 8 de los 10 repartos.

- **El cierre queda resuelto:** 0,042 frente a 0,043 del Voynich, en los 10 repartos. Antes, 0,015.
- **La correlación de los espacios se cumple en 8 de 10** (0,64 frente a 0,71). La arregla la regla añadida, no la de uniones evitadas.
- **La regla de uniones evitadas no aporta nada** (+0,01).
- **El comienzo en A mejora poco** (de 0,051 a 0,059). Con palabras reales barajadas sale lo mismo (0,058), así que el fallo no está en cómo se fabrican las palabras. Si las reglas se aprenden en las mismas hojas que se puntúan, llega a 0,070. Lo leo como que la regla de comienzo de A cambia algo de unas hojas a otras.

**Corrección de la sección 23.** Dije que el modelo fallaba por fabricar uniones como `sd`, `rk` y `rt`. Es exagerado: A no tiene ninguna, pero el modelo solo escribe unas pocas en unas 10 000 palabras. La medida ordena parejas y daba mucho peso a esos pocos casos.

**Lo que frenaba el comienzo.** Mis textos partían el renglón en cada dibujo y trataban igual los dos comienzos. Mezclados, ni las palabras reales llegaban al objetivo (0,057).

### ¿Distancia o parejas habituales?
**El contraste.** Para cada espacio se calcula el hueco que tocaría allí **sin mirar ese hueco ni su pareja**. Se usan los 20 445 huecos de dentro de palabra, los demás espacios, el ancho de los signos y el sitio en el renglón. Si la distancia debilita el enlace, debe debilitarse también con ese hueco previsto.

| | Sitios apretados | Medios | Holgados |
|---|---|---|---|
| Hueco real medio, en anchos de signo | 1,23 | 1,35 | 1,45 |
| **Fuerza del enlace** | **0,99** | 0,89 | **0,97** |
| Parejas preferidas | 38 % | 37 % | 38 % |
| `y\|q`, B: hueco | 1,04 | 1,18 | 1,25 |
| `y\|q`, B: de las palabras tras `-y` | 28 % | 32 % | 32 % |

- **La misma pareja se estira con el renglón, pero no sale menos.** `y|q` pasa de 1,04 a 1,25 anchos de signo y su frecuencia no baja.
- **Pendiente con el hueco previsto: 0,02** (−0,67 a 0,61). Con el hueco real es −0,60.
- **Veredicto sellado: INDICIO DE PAREJAS HABITUALES.** Los datos son unas 6 veces más probables con esa explicación que con la de la distancia.
- **Aguanta, con matices.** La medida sellada sorteaba intercambios y su razón variaba con el sorteo. Con todos los intercambios es de 4 a 7 veces, y en 36 de 40 sorteos se mantiene el indicio. Pero al quitar algún folio suelto baja a «sin decidir».
- **En A no se puede decidir,** y una mezcla de las dos causas tampoco se reconocería.

**No parece un hábito general de la mano.** Dentro de las palabras, las parejas preferidas no van más juntas que las demás (0,000; −0,004 a 0,004). El efecto es propio de los espacios: ciertas parejas de palabras se escriben como más unidas. Encaja con H10, que propone espacios firmes y débiles. Es una lectura posterior a los datos.

### Balance tras 24 secciones

| Firmes | Qué las sostiene |
|---|---|
| **H1.** No es una sustitución letra a letra de las lenguas probadas | Secciones 3, 4 y 13 |
| **H8.** La `d-` de `daiin`/`aiin` depende del signo anterior | Sección 7 |
| **H12.** El ancho del espacio depende de las letras vecinas | Confirmada en folios nuevos (sección 11) |
| **H16.** El enlace entre palabras se corta al cambiar de renglón | Alta en B, media en A |
| **H3, H14, H15.** A y B, un sistema con hábitos distintos; `e`+`d` como interruptor; reglas en los márgenes | Media-alta |

| Descartadas o muy debilitadas | Por qué |
|---|---|
| **H3b.** B es A reescrito palabra por palabra | Refutada para las reglas probadas |
| **H11.** Los espacios están puestos al azar | Refutada (sección 8) |
| **H9.** `-ol`/`-edy` son terminaciones con concordancia | Baja: lo explica mejor el contexto |
| **H6.** Los rótulos de recipientes son nombres específicos | Baja: no son más raros que los de plantas |
| Rejilla de piezas independientes | No da el orden interno (sección 14) |
| La cifra Naibbe publicada | 7,69 de 9, y no alcanza muchas palabras nuevas (sección 21) |

| Abiertas | Estado |
|---|---|
| **H7.** ¿Tiene mensaje el texto? | **Sin decidir** |
| **H2, H4, H5, H10, H13** | Media, con matices |
| **H17.** El enlace se debilita en los huecos anchos | El hecho, media-alta en B; la causa, indicio de parejas habituales |

**Lo que no prueba el 8,80.** Que un modelo sin mensaje cumpla casi todas las pruebas muestra que esas pruebas no exigen un mensaje. No muestra que no lo haya: están hechas de regularidades de palabra y de renglón, y un texto cifrado podría tener las mismas.

### Siguiente experimento (sección 25)
**Una prueba ciega: ¿en qué se distingue aún el Voynich del modelo?** Se sellarían medidas que el modelo nunca ha visto, sobre todo de largo alcance: repetición de palabras entre párrafos, agrupación por tema, orden de las palabras y vocabulario compartido entre páginas. Lo que el modelo no logre imitar es donde podría esconderse un mensaje. Es el camino más directo hacia H7 y no necesita descargas.

Queda como tarea menor ver si la regla de comienzo de A cambia por pliegos.

### Desviaciones y límites
- Los repartos son nuevos, pero el texto no: las reglas nacieron de mirar el libro entero. No queda Voynich sin mirar para una prueba independiente.
- El modelo tiene muchas más frecuencias aprendidas que el de la sección 22, y usa un dato más del molde: si cada trozo empieza o acaba en el margen o en un dibujo.
- La cuarta regla y la separación entre margen y dibujo no estaban en la petición. Se decidieron antes del sello, mirando el reparto antiguo.
- Son posteriores al sello: el cálculo con todos los intercambios, quitar folios, la cuenta de `sd`, `rk`, `rt` y la tabla de reglas en A.

## 25. Prueba ciega de largo alcance: ¿hay contenido?

**Veredicto sellado, igual en A y en B: AGRUPACIÓN CON ORDEN DÉBIL.** El Voynich no se comporta como un texto escrito palabra a palabra, ni como nuestro generador, ni como la cifra de bloques cortos con tablas fijas. **H7 sigue sin decidir.**

- **Frente a un texto claro: faltan las frases.** Las parejas de palabras se repiten 1,5 veces lo esperado. En Celso y el recetario, entre 3 y 4 veces de media.
- **Frente a Piezas 8,80: sobra agrupación.** Una palabra vuelve a salir en su misma página 1,7 veces lo esperado. Piezas da 1,0. **Nuestro generador queda incompleto:** le faltan costumbres de página.
- **La agrupación no prueba un mensaje.** Al dar a Piezas las costumbres de signos de cada página, se agrupa casi lo mismo sin decir nada (con cierta ventaja; ver los límites).
- **Lo que queda de «orden» parece venir de palabras partidas,** como `s aiin` u `or aiin`. Es un hallazgo posterior al sello.

El [protocolo](protocolos/protocolo_seccion25.md) se selló antes de calcular estas medidas en el Voynich. No se ha descargado nada.

![Agrupación y orden](figuras/mapa_largo_alcance.png)

### Cómo se midió
- **Todos los textos usan el mismo molde** de páginas, párrafos y renglones, y todo se compara dentro de cada sección y mano.
- **Escala:** +1 es el doble de lo esperado y 0 es el azar. Las medidas 4a, 4b y 5 tienen escala propia.
- **Palabras raras y de frecuencia media:** de 2 apariciones al 0,5 % del bloque.
- **Las frases** descuentan las palabras de cada página y el enlace entre último y primer signo.
- **Tres tipos de competidor añadidos (\*).** Sin ellos la prueba engaña: la autocopia, que no dice nada, se agrupa más que Celso.

### Resultados

**Currier A**

| Medida | Voynich (error) | Piezas 8,80 | Celso | Recetario | Celso en bloques | Bloques, tablas por página* | Piezas, costumbres de página* | Autocopia de Timm* |
|---|---|---|---|---|---|---|---|---|
| 1. Agrupación en la página | **0,80** (0,14) | 0,00 | 1,51 | 1,94 | 0,07 | 1,01 | 0,83 | 2,98 |
| 2a. Otro párrafo de la página | **0,51** (0,13) | −0,03 | 1,26 | 1,70 | 0,09 | 0,97 | 0,72 | 2,69 |
| 2b. Otras páginas del pliego | **0,44** (0,11) | 0,02 | 0,50 | 0,67 | 0,06 | 0,04 | 0,11 | 1,23 |
| 3a. Parejas repetidas | **0,57** (0,12) | 0,00 | 1,75 | 1,66 | 0,45 | 0,47 | 0,01 | 0,55 |
| 3b. Tríos repetidos | **0,49** (0,53) | −0,24 | 2,86 | 3,01 | 0,61 | 0,56 | −0,76 | −0,13 |
| 4a. Palabras clave por 100 páginas | **1,9** (3,9) | 0,1 | 9,5 | 19,9 | 0,0 | 2,9 | 2,2 | 50,6 |
| 4b. Freno del vocabulario (%) | **0,1** (1,9) | 0,1 | 2,8 | 6,4 | 0,1 | 0,5 | −0,1 | 9,2 |
| 5. Distancia entre repeticiones | **0,24** (0,05) | 0,00 | 0,41 | 0,62 | 0,01 | 0,13 | 0,13 | 1,11 |

**Currier B**

| Medida | Voynich (error) | Piezas 8,80 | Celso | Recetario | Celso en bloques | Bloques, tablas por página* | Piezas, costumbres de página* | Autocopia de Timm* |
|---|---|---|---|---|---|---|---|---|
| 1. Agrupación en la página | **0,78** (0,09) | 0,00 | 1,24 | 1,66 | 0,07 | 1,13 | 0,73 | 2,58 |
| 2a. Otro párrafo de la página | **0,77** (0,11) | −0,01 | 1,11 | 1,48 | 0,06 | 1,13 | 0,73 | 2,34 |
| 2b. Otras páginas del pliego | **0,32** (0,09) | 0,00 | 0,18 | 0,32 | 0,01 | −0,01 | 0,23 | 0,42 |
| 3a. Parejas repetidas | **0,59** (0,10) | 0,01 | 1,99 | 1,68 | 0,60 | 0,60 | 0,02 | 0,64 |
| 3b. Tríos repetidos | **1,02** (0,41) | −0,12 | 3,17 | 3,08 | 1,06 | 1,04 | 0,02 | 0,19 |
| 4a. Palabras clave por 100 páginas | **18** (10) | −1 | 91 | 155 | 3 | 55 | 22 | 359 |
| 4b. Freno del vocabulario (%) | **0,3** (0,6) | −0,2 | 3,8 | 8,2 | 0,2 | 1,2 | 0,4 | 10,8 |
| 5. Distancia entre repeticiones | **0,23** (0,04) | 0,00 | 0,44 | 0,67 | 0,01 | 0,24 | 0,17 | 1,10 |

Los competidores son medias de 36 textos (12 en los dos últimos). El error del Voynich sale de quitar cada hoja.

**La sexta medida, iguales frente a parecidas, solo informa.** En una página del Voynich se agrupan las palabras idénticas (0,86 en A y 0,82 en B) y también las que difieren en un signo (0,65 y 0,50). En Piezas con costumbres de página pasa algo muy similar (0,92 y 0,56; 0,79 y 0,48). En el recetario, las parecidas se agrupan mucho menos que las iguales (0,70 frente a 2,07 en A).

### Qué dice cada medida
1. **Agrupación en la página: sí, media.** Más que Piezas y menos que casi todos los textos claros. Coincide con las costumbres de página.
2. **Coherencia: sí.** Llega a otros párrafos y a las otras páginas del pliego. Esto último supera a las costumbres de página, pero sale igual si se aprenden por pliego (0,51 en A y 0,46 en B).
3. **Frases: débil.** Al nivel de los bloques cortos y muy por debajo de un texto claro.
4. **Palabras propias de una página: no se ven.** En A hay 3 en 111 páginas, frente a 0,9 por azar. En B, 16 en 61, frente a 4,8. No hay rastro de una palabra por planta que se repita en su página. Las curvas de vocabulario (Heaps, 0,71 a 0,79) son parecidas en casi todos los textos y no deciden nada.
5. **Distancia: se agrupan, sobre todo muy cerca.** A 1 o 2 palabras, la misma palabra sale 3,8 veces lo esperado en A y 2,8 en B. Las costumbres de página dan 1,7 y 1,4.

![Distancia entre repeticiones](figuras/distancia_repeticiones.png)

**La cifra de bloques cortos hace lo contrario a corta distancia:** evita repetir (la mitad de lo esperado), porque saca las tablas de una baraja sin reponer cartas. Ninguno de sus 36 textos en A ni en B llega al valor del Voynich, y tampoco con tablas por página.

### ¿Son frases las parejas repetidas? (posterior al sello)
Entre las parejas que más sobran están `s aiin`, `or aiin`, `r aiin`, `d aiin` y `o l`, que juntas son palabras corrientes. Quité todas las que al unirse forman una palabra existente o llevan un trozo de un solo signo. También miré si la pareja se repite más en su orden que al revés, como hace una frase.

| Mismo orden menos orden inverso | A, todas | A, sin partidas | B, todas | B, sin partidas |
|---|---|---|---|---|
| **Voynich** (error) | 0,28 (0,15) | **−0,16** (0,13) | 0,16 (0,08) | **−0,11** (0,05) |
| Piezas, costumbres de página | −0,21 | −0,23 | −0,13 | −0,16 |
| Celso en bloques | 0,41 | 0,42 | 0,43 | 0,44 |
| Autocopia de Timm | 0,42 | 0,32 | 0,47 | 0,38 |
| Celso | 2,13 | 2,00 | 2,73 | 2,53 |

- **Sin las palabras partidas no queda orden propio.** Lo que se repite son palabras que van cerca, en cualquier orden.
- **La cifra de bloques sí conserva orden,** porque el mensaje repite letras seguidas. Al Voynich le falta esa señal.
- **Apoya H10:** algunos espacios no separan palabras.
- **Falta confirmarlo.** Lo vi después de mirar la lista de parejas.

### Qué cambia en H7

| Idea | Tras esta sección |
|---|---|
| Texto claro, o un código que cambie cada palabra siempre por la misma | **Muy debilitado.** Faltan las frases en A y en B |
| Código por palabras con varios sustitutos, o palabras desordenadas | Posible, con condiciones. Con 3 sustitutos por palabra, Celso aún repite más parejas que el Voynich en los 24 textos: harían falta más. Desordenado, las pierde |
| Bloques cortos con tablas fijas | **Debilitado.** No se agrupa por páginas |
| Bloques cortos con tablas distintas en cada página | Pasa las medidas selladas. Tiene dos problemas, vistos después del sello: repite demasiado poco a 1 o 2 palabras y conserva algo de orden (0,18 en A y 0,44 en B) |
| Piezas 8,80 sin costumbres de página | **Descartado como modelo completo** |
| Generador sin mensaje, con costumbres de página y memoria corta | **Sale reforzado, sin probar.** Hay un mecanismo para cada resto, pero no he construido un modelo que los dé todos a la vez |

**En claro:** ninguna medida de largo alcance da una señal que exija un mensaje. Eso inclina algo la balanza hacia «sin mensaje», pero no lo demuestra. Un cifrado que rompa las frases y cambie por página podría dar lo mismo.

### Siguiente experimento (sección 26)
**Un ancla fuera del texto: ¿comparten palabras las páginas que comparten dibujo?** Las estadísticas internas ya no separan bien un cifrado de un generador con costumbres. Un dibujo sí puede hacerlo: un generador sin mensaje no sabe qué planta tiene delante.

1. Tomar las plantas de Farmacéutica que se repiten en Botánica, con una lista fijada antes de mirar el texto.
2. Medir si esas páginas comparten más palabras que otras parejas del mismo tipo, con las mismas costumbres de signos.
3. Calcular antes la potencia: las parejas serán pocas, y si no bastan hay que decirlo.

**Un resultado positivo sería la primera prueba directa de contenido.** Uno negativo pesaría menos. Como tarea menor queda repetir lo de las palabras partidas con otra transcripción.

### Desviaciones y límites
- **No era ciega del todo.** La sección 13 ya había visto una repetición moderada de tríos, y las 14 y 15 cambios entre hojas.
- **Dos veredictos no estaban en la petición,** «agrupación con orden débil» y «hábitos o memoria local». Se añadieron antes del sello, porque la autocopia pasaría por texto con contenido.
- **El veredicto no decide entre bloques por página, autocopia y Celso con homófonos.** Los tres lo dan en la calibración. Esa ambigüedad estaba escrita en el protocolo.
- **La regla acierta con los textos claros** en 19 de 24 (A) y 23 de 24 (B). Ningún falso «contenido directo» en 336 textos.
- **En A, tres de las seis medidas de agrupación no se separan de Piezas.** Con una más, el veredicto habría sido «bloques cortos». Aguanta al quitar cualquier hoja, con otros topes de frecuencia, sin los extremos de renglón y en cada bloque por separado.
- **Las costumbres de página se aprenden en la misma página que se imita.** Eso les regala entre 0,2 y 0,3 de agrupación. Quitándolo se quedan algo cortas.
- **Las autocopias de memoria 200 y 800 son poco fiables:** arrancan copiando muchas veces la primera palabra. No las uso en las conclusiones.
- **Solo dos fuentes en claro.** El recetario es un único texto y Celso no es un herbario.
- **Son posteriores al sello:** las parejas partidas, el orden inverso, las costumbres de pliego y la lectura a 1 o 2 palabras.

## 26. Plantas repetidas, orden de las parejas y pico a 1–2 palabras

**H7 sigue sin decidir, pero uno de los dos candidatos cae casi del todo:** la cifra de bloques cortos con tablas distintas por página falla en el orden y en las repeticiones cercanas. El generador sin mensaje con costumbres de página sigue vivo, aunque le falta una memoria corta que actúe dentro del renglón.

| Prueba | Veredicto sellado | Lectura tras revisarlo |
|---|---|---|
| Plantas: vocabulario de las páginas | No se ve (7 firmes, p = 0,98; 27 en total, p = 0,64) | **Negativo.** Una palabra propia por planta, repetida en las dos páginas, no encaja |
| Plantas: rótulos | **Parecido de contenido** en las firmes (3 rótulos, p = 0,009; 0,037 con Holm) | **Indicio frágil, no una prueba.** Con la pareja que da la otra fuente, p = 0,051 |
| Orden de las parejas | **Confirmado** en texto no usado: sin orden propio | Firme en las tres muestras |
| Pico a 1–2 palabras | Más que las costumbres de página en 4 de 4 filas en A y 2 de 4 en B; el salto de renglón **lo corta** | El corte es claro a 1–2 palabras. Buena parte del pico son costumbres de página |

El [protocolo](protocolos/protocolo_seccion26.md) se selló antes de puntuar las parejas publicadas, de medir el orden en el texto no usado y de descomponer el pico. No se ha descargado nada.

### Parte 1. ¿Comparten palabras las páginas con la misma planta?

**De dónde salen las parejas.** Las firmes son las que voynich.nu describe como la misma planta. La última columna es quién la señaló según las notas de ZL3b; «?» indica duda de quien la propuso.

| Botánica | Farmacéutica (fragmento) | Fuente | Según ZL3b | Puesto entre 85 páginas | Palabras compartidas |
|---|---|---|---|---|---|
| f1v | f102r1 (204) | [cuaderno 1](https://www.voynich.nu/q01/index.html) | Petersen, Stolfi | 80 | ninguna |
| f18v | f102r2 (212) | [cuaderno 3](https://www.voynich.nu/q03/index.html) | FSG, Stolfi ? | 72 | ninguna |
| f19r | f102v1 (240) | [cuaderno 3](https://www.voynich.nu/q03/index.html) | Stolfi ? | 51 | `os` |
| f23r | f102r2 (213) | [cuaderno 3](https://www.voynich.nu/q03/index.html) | FSG, GL | 83 | ninguna |
| f32v | f102r2 (206) | [cuaderno 4](https://www.voynich.nu/q04/index.html) | FSG, Stolfi ? | 7 | `da`, `chckhy` |
| f37v | f102r1 (203) | [cuaderno 5](https://www.voynich.nu/q05/index.html) | Stolfi ? | 71 | `sol` |
| f47v | f102r2 (205) | [cuaderno 6](https://www.voynich.nu/q06/index.html) | Petersen | 75 | `ody` |

- **Todas son Currier A, mano 1**, con la página de Botánica en los cuadernos A–G. Se comparan solo con páginas de ese bloque y esa mano.
- **Quedan fuera f48r y f48v** (con f89v2): son variedad B y mano 5.
- **Las 20 dudosas** están en `plantas26.py`, con su cuaderno de origen.

![Plantas repetidas](figuras/plantas_repetidas.png)

**Potencia, calculada antes con parejas falsas:**

| Si hubiera… | 7 firmes | 27 |
|---|---|---|
| 1 palabra propia compartida por planta | 18 % | 49 % |
| 2 palabras | 57 % | 95 % |
| 3 palabras | 81 % | 100 % |
| Celso o recetario, con 15 palabras seguidas sobre cada planta | 5–6 % | 11–19 % |
| Rótulo igual a una palabra de la página, en la mitad de los casos | 72 % (3 rótulos) | 98 % (8 rótulos) |

- **Las páginas no se parecen más de lo normal.** Con una palabra propia por planta, el resultado saldría tan bajo como el visto en menos del 1 % de las simulaciones con las firmes y en un 2 % con todas.
- **Eso no descarta prosa normal sobre la planta.** Con tan pocas parejas, ni Celso ni el recetario se detectarían.

**Los rótulos: por qué no lo llamo prueba.** Se parecen algo a una palabra de su página, pero ninguno aparece en ella:

| Rótulo | Página | Lo más parecido en ella | Puesto entre 85 |
|---|---|---|---|
| `loralody` | f19r | `qolody` | 2 |
| `odalydary` | f23r | `dalory` | 5 |
| `koldarod` | f18v | `daror` | 9 |

- **Las dos fuentes discrepan en f23r.** voynich.nu la empareja con el fragmento 213 y ZL3b con el primero de la fila, el 212. Con el 212, p sube de 0,010 a **0,051** y f23r cae al puesto 28.
- **No se repite en las parejas dudosas** (5 rótulos, p = 0,55). Con todos los rótulos que ZL3b numera, 15 parejas, p = 0,26.
- **Depende de cómo se mida el parecido:** entre 0,012 y 0,17 con otras cuatro medidas. Con azar solo del mismo cuaderno, 0,041.
- **La asignación de rótulos a dibujos sí es correcta:** coincide con la de ZL3b en los 29 casos que se pueden cotejar.

### Parte 2. ¿Tienen orden propio las parejas repetidas?

**No, y se confirma en texto que no se había usado:** unas 4000 palabras de Currier B de f41, f48, f57, f66, f76r, f85–f86, f94, f95 y f115r. Se quitan las parejas que juntas, en cualquier orden, forman una palabra existente y las que llevan un trozo de un solo signo.

| Orden propio (0 = igual al revés) | A | B | B no usado |
|---|---|---|---|
| **Voynich** (error) | **−0,12** (0,13) | **−0,08** (0,05) | **−0,71** (0,23) |
| Piezas, costumbres de página | −0,28 (−0,41 a −0,01) | −0,17 (−0,26 a −0,06) | −0,36 (−0,84 a −0,19) |
| Celso en bloques | 0,29 (0,03 a 0,44) | 0,44 (0,29 a 0,59) | 0,34 (0,09 a 0,63) |
| Celso en bloques, tablas por página | 0,29 (0,10 a 0,46) | 0,44 (0,31 a 0,55) | 0,26 (−0,08 a 0,52) |
| Autocopia de Timm | 0,35 (0,20 a 0,58) | 0,37 (0,31 a 0,48) | 0,16 (−0,11 a 0,53) |
| Celso | 2,20 (1,62 a 2,88) | 2,56 (2,15 a 2,89) | 2,14 (1,12 a 2,83) |
| Recetario | 3,31 (3,10 a 3,63) | 3,24 (3,06 a 3,37) | 3,38 (2,91 a 3,70) |

Mediana y 95 % de 16 textos por modelo.

![Orden de las parejas](figuras/orden_parejas.png)

- **Queda por debajo de los bloques cortos, de Timm y de los textos claros en las tres muestras,** y dentro de lo que da un texto sin mensaje con costumbres de página.
- **Con las palabras partidas dentro, el «orden» reaparece** (0,28, 0,16 y 0,34). Refuerza H10: algunos espacios no separan palabras.
- **A y B ya se habían visto;** la confirmación es solo la tercera muestra. En A no quedaba texto suficiente.

### Parte 3. ¿De qué está hecho el pico?

**De casi cualquier palabra, repetida igual o cambiando un signo. El exceso solo aparece dentro del renglón.** El ×3,8 y el ×2,8 salen igual que en la sección 25.

| A 1–2 palabras, veces lo esperado | A, mismo renglón | A, al saltar | B, mismo renglón | B, al saltar |
|---|---|---|---|---|
| Iguales, seguidas | **×4,8** ✔ | ningún caso | **×3,5** ✔ | ningún caso |
| Iguales, con una en medio | **×3,0** ✔ | ningún caso | ×2,4 | casi ninguno |
| Raras (2–3 veces en el bloque) | **×5,0** ✔ | ningún caso | ×2,2 | ningún caso |
| A un signo de distancia | **×2,6** ✔ | ×1,5 | **×2,9** ✔ | ×1,1 |
| Muy frecuentes (informa) | ×1,6 | ×0,9 | ×1,7 | ×0,8 |

✔ = supera con claridad a las costumbres de página. Los valores llevan un pequeño ajuste para que los casos escasos no se disparen.

![Desglose del pico](figuras/pico_desglose.png)

**Qué palabras son:**
- **No hay una culpable.** Entre las palabras que entran en la medida, las 22 repeticiones seguidas de A son de 19 palabras distintas (`otaiin`, `okey`, `kchey`…) y las 41 de B, de 37 (`otain`, `qopchedy`, `sheol`…).
- **Las muy frecuentes estaban fuera de la medida y también se repiten.** Seguidas: en A, `chol chol` 22 veces, `daiin daiin` 8 y `chor chor` 6; en B, `qokeedy qokeedy` 19, `qokedy qokedy` 14 y `qokeey qokeey` 11. Con una en medio destacan `daiin` (27) en A y `shedy` (14) y `chedy` (12) en B.
- **Variaciones mínimas:** `okaiin otaiin`, `okar otar`, `qokar qokal`, `okeedy lkeedy`. Son unos 56 tipos distintos en 57 casos en A y 128 en 134 en B.
- **Raras:** en A sí. En B hay muy pocos casos y no se puede decir.
- **Listas largas, pocas y solo en B.** Hay 42 cadenas de tres o más palabras iguales o casi, frente a 26 al barajar; la mayor es `qokeedy qokeedy qokedy qokedy qokeedy`. En A, 10 frente a 8. Nueve de cada diez parejas en A y cinco de cada seis en B van sueltas, de dos en dos.

**¿Cuánto es costumbre de página y cuánto cercanía real?** Lo medí después del sello, barajando cada página y dejando fijos los comienzos y finales de renglón:

| Vistas / esperadas al barajar | A, mismo renglón | A, al saltar | B, mismo renglón | B, al saltar |
|---|---|---|---|---|
| Todas las iguales | 156 / 133 = ×1,2 | 19 / 23 | 329 / 242 = ×1,4 | 19 / 18 |
| Solo raras y medias | 41 / 19 = **×2,2** | 0 / 3,5 | 75 / 38 = **×2,0** | 1 / 2,6 |
| A un signo | 192 / 176 = ×1,1 | 48 / 39 | 797 / 627 = ×1,3 | 64 / 61 |

- **Queda un exceso real de cercanía:** el doble en las palabras raras y medias. Piezas con costumbres de página da alrededor de ×1.
- **Al saltar de renglón desaparece.** En raras y medias hay 1 caso en total donde se esperaban 6 (azar, cerca del 2 %). Refuerza H16: el renglón es una unidad.
- **Ningún competidor da el patrón completo.** Celso casi nunca repite una palabra seguida. Los bloques cortos lo evitan (×0,3 a ×0,5). Timm repite, pero también al saltar de renglón (×1,6 y ×1,9 en raras y medias).

### Qué cambia en H7

| Idea | Tras esta sección |
|---|---|
| Bloques cortos con tablas por página | **Muy debilitada.** Conserva un orden que el Voynich no tiene, ahora confirmado en texto no usado, y evita las repeticiones seguidas que en el Voynich sobran |
| Texto claro o código fijo por palabra | **Prácticamente descartado** para textos como los probados |
| Cifrado que rompa el orden: muchos sustitutos por palabra, o palabras desordenadas | **Vivo.** Tendría que explicar además por qué repite dentro del renglón y no al saltar |
| Generador sin mensaje, con costumbres de página y memoria de un renglón | **El mejor situado, sin probar.** Hay que construirlo y juzgarlo entero |
| La autocopia publicada de Timm | **Pierde.** Conserva orden y no respeta el renglón |
| El texto o los rótulos hablan de la planta dibujada | **Sin apoyo en los textos; indicio frágil en los rótulos** |

**En claro:** sigue sin haber ninguna señal que exija un mensaje, y ahora hay menos cifrados que encajen. No es una demostración de que no lo haya.

### Siguiente experimento (sección 27)
**Construir los dos supervivientes y enfrentarlos.** Hasta ahora el generador sin mensaje es una suma de piezas sueltas, y el cifrado que rompe el orden, solo una posibilidad.

1. **Sin mensaje:** Piezas 8,80 con costumbres de página y una memoria que repite o cambia un signo dentro del renglón.
2. **Con mensaje:** Celso y el recetario con muchos sustitutos por palabra, y desordenados dentro del renglón, con las mismas costumbres de página.
3. **Mismo número de mandos para los dos,** ajustados en una mitad de las hojas y juzgados en la otra con todo lo ya medido.
4. **Sellar antes qué resultado haría perder a cada uno.**

**En paralelo, los rótulos.** Hace falta que personas que no vean el texto emparejen de nuevo los dibujos. Con las parejas actuales no se puede avanzar más.

### Desviaciones y límites
- **La discrepancia sobre f23r la conocía antes de sellar y no la escribí en el protocolo.** Es un fallo mío, y afecta justo al único positivo de la parte 1.
- **Las siete parejas firmes no son independientes:** cuatro comparten f102r2, y varias llevan duda de quien las propuso.
- **Un ensayo del programa imprimió por descuido los rótulos de f48r y f48v.** Está anotado en el protocolo y no cuentan.
- **Que las páginas firmes salgan por debajo de lo normal** (p = 0,98) no estaba previsto y no le doy significado.
- **La parte 3 prueba muchas casillas.** Solo deciden las cuatro filas anunciadas; alguna otra puede salir por azar.
- **El corte del renglón vale a 1–2 palabras.** A 3–5, en A, las palabras parecidas también se agrupan al saltar (×2,6).
- **Las repeticiones exactas al saltar son pocas** aun por azar, así que «ningún caso» pesa menos de lo que parece.
- **Son posteriores al sello:** barajar dentro de la página, las cadenas y las comprobaciones de los rótulos.

## 27. Duelo entre los dos supervivientes, con el mismo presupuesto

**Gana el modelo sin mensaje, por poco y sin firmeza, y los dos caen.** Ninguno describe el Voynich. **H7 sigue sin decidir.**

- **S1 (sin mensaje) gana la cuenta sellada** (+2,7) y las 9 pruebas locales (8,27 frente a 6,58).
- **No es firme:** si las parejas se cuentan en bruto, con las palabras partidas dentro, gana S2 (−10,9). El protocolo exigía que ganara el mismo de las dos formas.
- **Los dos caen según la regla sellada.** El Voynich repite más parejas que S1 y menos que S2, en A y en B.
- **S2 (con mensaje) falla además en el orden,** en A y en B: su mensaje deja una huella que el Voynich no tiene.

El [protocolo](protocolos/protocolo_seccion27.md) se selló antes de medir las mitades de prueba. No se ha descargado nada.

![Las ocho cifras del duelo](figuras/duelo_claves.png)

### Los dos modelos
**Comparten todo menos una cosa.** La misma fábrica de palabras, las mismas costumbres de página, la misma memoria de renglón y las mismas reglas de margen.
- **S1** saca cada palabra de la bolsa común.
- **S2** reparte esa bolsa en una clave: cada palabra equivale a una o dos letras, con la proporción de Greshko. Celso o el recetario dictan qué toca, y el escriba elige entre los homófonos. Lo que añade la memoria son palabras nulas (un 3 %).

**S2 es una cifra de verdad.** Con la clave, 99 de 128 textos se descifran sin ningún error. En los demás se pierde alguna letra rarísima.

**No usa las tablas publicadas de Greshko.** Solo alcanzan una de cada cuatro palabras nuevas y habrían perdido por el vocabulario, no por el mensaje.

| Presupuesto | S1 | S2 |
|---|---|---|
| Mandos por variedad y mitad | 4 | los mismos 4 |
| Números aprendidos en la mitad de ajuste | unos 3500 a 4000 | los mismos |
| Intentos de ajuste | 128 candidatos, 480 textos | igual |
| Aparte | nada | una clave de unas 15 500 palabras, que no se ajusta al Voynich |

Las hojas de cada bloque se parten en dos mitades. Se aprende en una y se juzga en la otra, y luego al revés.

### Resultado por baterías

| Batería | S1, sin mensaje | S2, con mensaje | Mejor |
|---|---|---|---|
| 1. Nueve pruebas locales | **8,27** | 6,58 | **S1**, en el 100 % de los remuestreos |
| 2. Largo alcance | Agrupa bien; faltan parejas | Agrupa bien; sobran parejas | Ninguno |
| 3. Orden propio | Encaja, aunque se queda algo corto | **Falla en A y en B** | **S1** |
| 4. Repetición cercana | Acierta el pico en el renglón y su corte; falla la curva | Igual, y falla más la curva | S1 por poco |
| 5. Palabras nuevas | Falla el porcentaje en A y en B | Falla en B | Empate en aciertos y en bits |

**Las ocho cifras selladas**

| | Voynich A | S1 | S2 | Voynich B | S1 | S2 |
|---|---|---|---|---|---|---|
| 1. Agrupación en la página | **0,73** | 0,67 | 0,75 | **0,76** | 0,72 | 0,69 |
| 2. Parejas repetidas, sin partidas | **0,09** | −0,30 ✗ | 0,41 ✗ | **0,28** | −0,17 ✗ | 0,68 ✗ |
| 3. Orden propio | **−0,28** | −0,49 | 0,22 ✗ | **−0,14** | −0,36 | 0,34 ✗ |
| 4. Distancia entre repeticiones | **0,24** | 0,15 ✗ | 0,20 | **0,25** | 0,21 | 0,24 |
| 5. Iguales cerca, en el renglón | **0,30** | 0,34 | 0,37 | **0,57** | 0,60 | 0,58 |
| 6. A un signo cerca, en el renglón | **0,14** | 0,18 | 0,12 | **0,45** | 0,45 | 0,45 |
| 7. Renglón menos salto | **0,38** | 0,37 | 0,46 | **1,12** | 1,01 | 0,79 |
| 8. Palabras nuevas (%) | **26,1** | 24,5 ✗ | 26,4 | **19,3** | 23,6 ✗ | 24,1 ✗ |
| *Informa:* parejas repetidas, en bruto | **0,54** | −0,15 ✗ | 0,50 | **0,58** | −0,07 ✗ | 0,65 |

✗ = el Voynich queda fuera de la banda del 95 % del modelo (32 textos). Las cifras 1 a 7 van en potencias de dos: +1 es el doble. Los mandos solo ven agrupación y repetición cercana, así que las filas 1, 5 y 6 prueban poco: en ellas se comprueba que el ajuste vale para hojas nuevas.

![Mapa de largo alcance](figuras/duelo_mapa.png)

**Palabras nunca vistas.** Los dos escriben con la misma fábrica, así que se esperaba empate.
- **Aciertos por texto:** en A, 149 y 157 de 1975 palabras nuevas; en B, 256 y 263 de 2876. En los dos modelos aciertan 9 de cada 100 palabras nuevas que escriben.
- **Bits por palabra:** S2 baja 0,01 en A y 0,05 en B. La diferencia pasa el criterio sellado, pero no significa nada en la práctica.
- **La fábrica común sigue siendo buena:** 20,0 bits, frente a 22,2 y 22,7 de cambiar un signo a una palabra conocida (cálculo exacto, posterior al sello).

### ¿Aguanta el veredicto?

| Comprobación (posterior al sello) | Ventaja de S1, sin partidas | En bruto |
|---|---|---|
| Resultado sellado | **+2,7** | **−10,9** |
| Quitando una hoja cada vez | +0,1 a +5,2 | −13,8 a −8,7 |
| Con el error de medida del Voynich | −7,3 a +13,7 | −18,7 a −0,3 |
| Otro reparto de hojas (en B salió el mismo) | +2,5 | −9,7 |

- **La victoria de S1 es estrecha.** Los textos escritos por S1 ganan de media por +28, y los de S2 pierden por −29. El Voynich, con +2,7, no se parece a ninguno.
- **Si cada pasada cuenta por separado, se reparten:** +3,7 y −0,8.
- **Que caigan los dos sí es sólido:** ocurre en las dos pasadas y con los dos repartos.
- **S2 no pierde solo por elegir mal los homófonos.** Con un mando extra que le hace respetar más el enlace y los márgenes sube a 7,07 de 9, y aún conserva orden (0,18 en A y 0,29 en B).

### Qué le falla al ganador
**1. Las palabras vecinas del Voynich riman más de lo que sabe S1.** Es lo más informativo de la sección, aunque es posterior al sello:

| Parejas vecinas repetidas, en cualquier orden | A: Voynich | S1 | S2 | B: Voynich | S1 | S2 |
|---|---|---|---|---|---|---|
| A un signo de distancia | +0,77 | +0,13 | +0,15 | +0,63 | +0,22 | −0,10 |
| Mismo final (dos últimos signos) | **+1,10** | −0,24 | +0,32 | **+0,91** | +0,19 | +0,99 |
| Sin parecido entre sí | +0,18 | 0,00 | +0,56 | +0,30 | +0,08 | +0,64 |

Buena parte de lo que le falta a S1 son parejas de palabras parecidas, sobre todo con el mismo final. Entre palabras sin parecido el Voynich se acerca más a S1 que a S2, pero en B aún le sobra algo.

**2. No parte palabras.** Eso explica las parejas en bruto (`s aiin`, `or aiin`).

**3. Su memoria es demasiado brusca.** Entre las palabras no muy frecuentes repite de más a 1–2 palabras y de menos a 3–5:

| Veces lo esperado | A: Voynich | S1 | S2 | B: Voynich | S1 | S2 |
|---|---|---|---|---|---|---|
| A 1–2 palabras | 3,4 | 5,6 | 14,7 | 2,6 | 8,0 | 16,5 |
| A 3–5 palabras | 2,8 | 1,4 | 1,5 | 2,1 | 1,3 | 1,4 |

![Repetición por distancia](figuras/duelo_distancia.png)

**4. Inventa pocas palabras en A y demasiadas en B.**

**5. Baja de 8,80 a 8,27 en las pruebas locales.** Aprende de menos hojas, y las costumbres de página le cuestan: sin ellas llega a 8,64. Lo que peor hace es el comienzo de renglón en A (0,055 frente a 0,076).

**Le sobra también un poco de orden al Voynich.** Queda por encima de S1 en A y en B, 1,6 y 2,0 desviaciones. Por separado no pasan del límite; juntas llaman la atención. Es lo único en esta sección que podría apuntar a un mensaje, y las rimas podrían explicarlo sin él.

### Qué cambia en H7

| Idea | Tras esta sección |
|---|---|
| Sin mensaje, con costumbres de página y memoria corta (S1) | **El más cercano, pero incompleto.** Le faltan rimas entre vecinas y palabras partidas |
| Cifra de 1–2 letras por palabra, con muchos homófonos y el texto en orden (S2) | **Muy debilitada.** Deja orden de más en A y en B, y cumple peor las reglas de renglón |
| La misma cifra, con las palabras desordenadas en el renglón | **No descartada.** En parejas y orden da lo mismo que S1. Pero el lector no podría recuperar el orden del mensaje |
| Otra cifra que rompa el orden de otra manera | **Abierta** |

**En claro:** sigue sin haber una señal que exija un mensaje. Tampoco hay ya un modelo sin mensaje que lo explique todo, como parecía tras la sección 26.

### Siguiente experimento (sección 28)
**¿Queda orden cuando el modelo sin mensaje sabe rimar?** Es el paso más decisivo porque puede dar, por primera vez, un resultado a favor de un mensaje.

1. **Añadir a los dos modelos las mismas dos piezas:** palabras vecinas con el mismo final y palabras partidas, con un mando cada una, ajustados en la mitad de ajuste.
2. **Suavizar la memoria** para que se apague poco a poco hasta 5 palabras, sin mandos nuevos.
3. **Sellar una sola pregunta:** ¿el orden y las parejas entre palabras **sin parecido** del Voynich superan a S1 en A y en B?
   - **Si no superan a S1,** no hace falta ningún mensaje para explicar lo medido.
   - **Si lo superan,** sería la primera señal positiva, y habría que buscar qué palabras la llevan.

### Desviaciones y límites
- **No era ciego.** Las secciones 24 a 26 ya habían medido el libro entero, y diseñé los modelos sabiéndolo. Solo son nuevos los ajustes, hechos con la mitad de las hojas.
- **Quitar las palabras partidas de la cuenta principal favorece a S1.** Lo decidí antes del sello, está escrito en el protocolo y por eso se dan las dos cuentas.
- **Las cifras 2 y 3 están relacionadas** y pesan mucho en la suma.
- **Los bits del protocolo salían de una bolsa de palabras finita** y castigaban a los dos modelos (23,0 y 23,8) frente a cambiar un signo. El cálculo exacto lo corrige.
- **La curva por distancia y las rimas no decidían nada en la regla sellada.**
- **Rehíce el buscador de mandos antes del sello:** el primero dejaba a S2 mal ajustado.
- **Son pocas hojas:** 5 o 6 por bloque en B. S2 es una sola familia de cifras y solo hay dos fuentes de texto claro.

## 28. ¿Queda algo que el modelo sin mensaje no explique?

**No aparece una señal de contenido, pero S1 tampoco lo explica prácticamente todo. H7 sigue sin decidir.**

- **Las rimas se cortan al saltar de renglón,** en A, en B y en los cinco bloques. Apunta a eco de escritura. En el latín, que concuerda de verdad, cruzan el salto sin perder fuerza.
- **La pregunta sellada da SOLO PAREJAS.** Entre palabras sin parecido, el Voynich repite más parejas que S1 (3,4 desviaciones). El orden propio no llega al corte (1,6; hacía falta 1,96).
- **Esas parejas son de B y casi todas de las mismas familias:** `chedy`/`shedy` junto a `qok-`, en los dos sentidos y solo entre vecinas.
- **La memoria suave arregla la curva en A, no en B.**
- **El duelo general cambia de signo** respecto a la sección 27, y sigue dependiendo de cómo se cuenten las parejas.

Los dos modelos llevan las mismas tres piezas nuevas (rimas, palabras partidas y memoria hasta 5 palabras), con 6 mandos cada uno. Se ajustan en media parte de las hojas y se juzgan en la otra. No se ha descargado nada.

### 1. Las rimas se cortan al saltar de renglón
Rima: dos vecinas distintas, a más de un signo, con los mismos dos últimos signos. Lo esperado sale de la misma página, en otros renglones y en los mismos sitios. La regla se [selló](protocolos/protocolo_seccion28a.md) antes de medir.

![Rimas dentro del renglón y al saltar](figuras/rimas_salto.png)

| | Dentro: vistas / esperadas | Al saltar: vistas / esperadas | Diferencia (log2, 95 %) | Regla |
|---|---|---|---|---|
| **Currier A** | 648 / 522 (**+24 %**) | 52 / 64 (−19 %) | +0,62 (+0,36 a +0,92) | **SE CORTA** |
| Botánica, mano 1 | 383 / 309 | 37 / 48 | +0,67 (+0,39 a +0,96) | SE CORTA |
| Botánica y Farmacéutica, mano 1 | 265 / 213 | 15 / 17 | +0,47 (0,00 a +1,25) | SE CORTA, justo |
| **Currier B** | 2064 / 1719 (**+20 %**) | 117 / 125 (−7 %) | +0,36 (+0,19 a +0,55) | **SE CORTA** |
| Botánica, mano 2 | 257 / 188 (+37 %) | 15 / 17 | +0,59 (+0,42 a +0,83) | SE CORTA |
| Balnearia, mano 2 | 742 / 629 | 60 / 63 | +0,30 (+0,11 a +0,55) | SE CORTA |
| Estrellas, mano 3 | 1065 / 902 | 42 / 46 | +0,38 (0,00 a +0,74) | SE CORTA, justo |

- **Apunta a eco de escritura, no a concordancia.** En Celso y el recetario, con el mismo molde de renglones, las rimas son un 40 % más de lo esperado *dentro y también al saltar*.
- **A y B riman igual:** la diferencia es −0,05 (−0,17 a +0,08). Tampoco cambia con la mano: la 3 rima como la 2 en Balnearia.
- **La Botánica de B rima más** que la Balnearia, con la misma mano (diferencia de 0,21; 0,05 a 0,41). Es una comparación entre varias y no la doy por confirmada.
- **Se apagan en 3 o 4 palabras.** En A, +24, +17, +14 y +5 %; en B, +20, +13, +10 y +4 %.
- **Límite:** al saltar hay pocas parejas (1158 en A y 1575 en B). El corte no demuestra que no haya mensaje: una cifra escrita renglón a renglón también podría hacerlo.

### 2. La pregunta sellada: ¿queda algo entre palabras sin parecido?
**Sí quedan parejas repetidas de más; orden propio, no lo bastante.** El [protocolo](protocolos/protocolo_seccion28.md) se selló antes de medir. «Sin parecido» es: ni los dos últimos signos, ni los dos primeros, ni a uno o dos signos de distancia. A todos los textos se les resta lo que dan sus propias palabras barajadas en la página: 0 es puro azar.

![Orden y parejas entre palabras sin parecido](figuras/pregunta_sin_parecido.png)

| Potencias de dos | Voynich | S1, sin mensaje | S2, con mensaje | S2 desordenado | Celso | Recetario |
|---|---|---|---|---|---|---|
| **Orden propio**, A | +0,08 (±0,37) | 0,00 | +0,59 | −0,08 | +2,43 | +3,59 |
| **Orden propio**, B | +0,17 (±0,12) | −0,06 | +0,54 | −0,09 | +2,50 | +3,35 |
| **Parejas repetidas**, A | +0,14 (±0,43) | −0,02 | +0,75 | +0,06 | +2,06 | +3,47 |
| **Parejas repetidas**, B | +0,34 (±0,13) | −0,08 | +0,64 | +0,04 | +2,05 | +3,42 |

| A y B juntas, en desviaciones | Frente a S1 | ¿Pasa de 1,96? | Al quitar una hoja | Frente a S2 |
|---|---|---|---|---|
| Orden propio | +1,6 | **No** | +0,8 a +2,7 | −3,7 |
| Parejas repetidas | **+3,4** | **Sí** | +2,6 a +4,6 | −4,1 |

- **Las parejas de más son de B** (+3,8 desviaciones). En A no hay nada claro (+1,0), y su error es grande.
- **El orden se queda en la frontera.** En los cinco controles sellados va de +0,5 a +2,4, y pasa el corte en dos. Esos dos no restan el texto barajado, así que arrastran el sesgo del vocabulario. No lo doy por hallado ni por descartado.
- **La medida sí habría visto un mensaje como el de S2:** lo detecta en 48 de 48 textos. En S1 no da ninguna señal falsa en 48.

### 3. ¿De dónde salen esas parejas? (posterior al sello)
- **De pocas familias.** En B son sobre todo `chedy`/`shedy` junto a `qokeey`, `qokaiin`, `qokain` o `qokal`, en los dos sentidos. Diez parejas suman el 31 % de lo que sobra.
- **Solo entre vecinas inmediatas.** A 2 y a 3 palabras no sobra nada (−0,3 y +0,3 desviaciones). No es que el renglón tenga un tema.
- **La alternancia de familias explica buena parte en B.** Si lo esperado ya cuenta qué comienzos y finales van juntos, el exceso de B baja de 3,5 a 1,4 desviaciones. En A no baja, y las dos juntas quedan en 2,2.
- **Por secciones,** la que más tira es Estrellas, de la mano 3 (+3,1), y después Balnearia, de la mano 2 (+1,8).
- **Lectura:** parece más una costumbre de combinar tipos de palabra que frases repetidas. Una gramática también haría algo así.

### 4. Memoria suave: arregla A, no B

| Veces lo esperado | A: Voynich | S1 en la 27 | S1 ahora | B: Voynich | S1 en la 27 | S1 ahora |
|---|---|---|---|---|---|---|
| A 1–2 palabras | 3,4 | 5,6 | 5,3 (3,3 a 6,8) ✓ | 2,6 | 8,0 | 6,4 (4,8 a 7,9) ✗ |
| A 3–5 palabras | 2,8 | 1,4 | 3,3 (2,1 a 5,0) ✓ | 2,1 | 1,3 | 3,9 (3,0 a 4,9) ✗ |

![Curva por distancia con memoria suave](figuras/memoria_suave.png)

- **El defecto a 3–5 desaparece,** pero en B se pasa al otro lado.
- **El exceso a 1–2 casi no baja.** S1 repite demasiado las palabras poco frecuentes: copia igual una rara que una común, y el Voynich repite más bien las comunes. S2 falla en las dos variedades (×12).

### 5. El duelo general se da la vuelta
Con las mismas 8 cifras y la misma regla de la sección 27:

| Cuenta | Gana en la 27 | Gana ahora | Caen ahora |
|---|---|---|---|
| Sin palabras partidas | S1 (+2,7) | **S2 (+6,5)** | S1 |
| En bruto | S2 (+10,9) | **S1 (+4,7)** | S2 |
| 9 pruebas locales | S1 8,27; S2 6,58 | S1 **7,64**; S2 6,49 | — |

- **No hay ganador firme** en ninguna de las dos secciones. El signo depende de cómo se cuenten las parejas.
- **S1 falla ahora por las parejas** (en A y B), por el orden en B y por inventar pocas palabras en A (22,4 % frente a 26,1 %).
- **Las rimas y las partidas también cuestan:** S1 baja en las pruebas locales. Parte palabras sin mirar las letras, y sus espacios se adivinan peor por el contexto (en B, el 71 % frente al 84 %).
- **S2 falla el orden en B** y sobra en palabras nuevas.

### ¿Queda señal a favor de contenido?
**No hay una señal de contenido, pero S1 tampoco lo explica prácticamente todo.** El protocolo pedía dos cosas para decirlo: que no quedara nada y que S1 aguantara las 8 cifras. No se cumple ninguna.

| | Dice |
|---|---|
| **En contra de un mensaje en orden** | Las rimas se cortan con el renglón. El orden propio queda 3,7 desviaciones por debajo de S2, y a menos del 10 % del latín en claro |
| **Resto sin explicar** | Parejas de vecinas en B, casi todas entre familias; algo de orden en B, sin confirmar |
| **Por qué ese resto no es un mensaje** | Va en los dos sentidos, no pasa de la palabra vecina y se reduce al contar familias. La autocopia de Timm, sin mensaje, da señal en 1 de 12 textos |

### Qué cambia en H7

| Idea | Tras esta sección |
|---|---|
| Sin mensaje, con costumbres, memoria y rimas (S1) | **Sigue siendo la más sencilla, pero incompleta.** Le falta combinar familias de palabras y dosificar la memoria |
| Cifra de 1–2 letras por palabra, con el texto en orden (S2) | **Aún más debilitada en su punto propio,** el orden. Gana en otras cifras |
| La misma cifra, con el renglón desordenado | **No descartada,** pero tampoco da las parejas de B (+0,04 frente a +0,34) |
| Otra cifra, o una lengua con gramática de renglón corto | **Abierta** |

### Siguiente experimento (sección 29)
**¿Las parejas que aprende una mano predicen las de la otra?** Es la prueba más inteligente porque usa datos independientes y separa tres explicaciones.

1. **Aprender en Balnearia (mano 2) y predecir Estrellas (mano 3),** y al revés, con S1 más una sola pieza nueva: qué familias van juntas.
2. **Sellar tres preguntas en orden:**
   - ¿Predicen las **familias**? Si basta con eso, es una regla de escritura compartida.
   - ¿Predicen además las **parejas concretas**? Entonces hay expresiones comunes a las dos manos.
   - ¿Se conserva además el **sentido** (`shedy qokaiin` y no al revés)? Sería la primera señal seria de contenido.
3. **Comprobar si la alternancia cruza el renglón,** como se ha hecho con las rimas.

### Desviaciones y límites
- **No es una prueba ciega.** La sección 27 ya había visto parejas de más entre palabras sin parecido. Esto dice que el exceso sobrevive a las rimas, no que se haya descubierto dos veces.
- **Deseché tres ajustes antes del sello,** iguales para los dos modelos, por mandos en el límite o por contar mal las palabras cortas. Y cambié la cifra principal al ver en los modelos que la medida tenía un sesgo.
- **Puntué las 9 pruebas antes de sellar,** con un ajuste ya desechado. No entran en la decisión.
- **S1 imita las rimas solo a medias:** a 1 palabra rima un poco de más (+0,39 en A y +0,29 en B, frente a +0,31 y +0,26), y a 2–3 se queda corto (+0,16 y +0,07 en A, frente a +0,23 y +0,19). Al saltar de renglón da 0, como debe.
- **En A casi no hay fuerza:** el error del Voynich es de ±0,37 en orden. Que A «no muestre nada» vale poco.
- **Con otro reparto de hojas, reajustando S1, sale el mismo veredicto:** SOLO PAREJAS (orden +1,2; parejas +3,5). Pero el orden pasa el corte en cuatro de los cinco controles, no en dos. En B el reparto elegido es el mismo, así que solo es nuevo en A.
- **Lo del apartado 3 es exploratorio:** cinco variantes, sin corregir por ello.

## 29. ¿Las parejas de una mano predicen las de la otra?

**Familias: SÍ. Parejas concretas: SÍ. Sentido: NO.** Las dos manos comparten una costumbre de combinar palabras que S1 no tiene. La señal seria de contenido, que se conserve el sentido, no llega al corte. **H7 sigue sin decidir.**

El [protocolo](protocolos/protocolo_seccion29.md) se selló antes de cruzar las manos. Se aprende en Balnearia (mano 2, 5 hojas) y se predice Estrellas (mano 3, 6 hojas), y al revés. No se ha recalibrado ningún modelo ni descargado nada.

### 1. Las tres preguntas

![Una mano predice la otra](figuras/manos_cruzadas.png)

| | Bits ganados, 2→3 y 3→2 | Desviaciones | p (corte 0,0167) | Al quitar una hoja | Respuesta |
|---|---|---|---|---|---|
| **1. Familias** | +86 y +85 | +6,7 | 0,0025 | +4,7 a +7,1 | **SÍ** |
| Familias, sin `ch-/sh-…-y` con `qo-` | +70 y +65 | +6,0 | 0,0025 | | **SÍ** |
| **2. Parejas concretas**, por encima de su familia | +38 y +40 | +3,5 | 0,0005 | +2,4 a +3,8 | **SÍ** |
| **3. Sentido** | +16 y +22 | +1,7 | 0,036 | +1,0 a +2,2 | **NO** |

- **Familia** es primer signo más último. No sale de lo visto en la 28. Las otras cinco definiciones también dan SÍ, y el reparto al azar no (p 0,052).
- **No depende de `chedy`/`shedy` con `qok-`:** sin esas parejas, la respuesta es la misma.
- **La pregunta 2 es firme según el protocolo:** aguanta las dos definiciones de familia más finas que se sellaron (+2,9 y +2,2 desviaciones).

### 2. Frente a los textos de control

| Bits por 1.000 parejas | Familias | SÍ | Parejas | SÍ | Sentido | SÍ |
|---|---|---|---|---|---|---|
| **Voynich** | **17,5** | **SÍ** | **8,0** | **SÍ** | **3,9** | **NO** |
| S1, sin mensaje | 1,1 | 0/16 | −0,5 | 0/16 | −0,4 | 0/16 |
| Autocopia de Timm, sin mensaje | 1,9 | 0/8 | −0,5 | 0/8 | 0,5 | 0/8 |
| S2 con el renglón desordenado | −0,8 | 0/8 | 0,5 | 0/8 | −0,3 | 0/8 |
| S2, con mensaje | 4,9 | 5/16 | 13,5 | 16/16 | 5,5 | 13/16 |
| Celso cifrado, tablas fijas (Naibbe) | 18,9 | 8/8 | 25,4 | 8/8 | 8,6 | 8/8 |
| Celso en claro, dos libros | 53,4 | 12/12 | 37,0 | 12/12 | 12,6 | 12/12 |
| Recetario en claro, dos mitades | 270 | 8/8 | 191 | 8/8 | 34 | 8/8 |

- **Los modelos sin mensaje no lo dan nunca.** En las tres medidas, los 24 textos de S1 y de Timm quedan por debajo del Voynich.
- **Pero en parejas el Voynich también queda por debajo de los 16 textos de S2** y de todo el latín. Está en medio.
- **El «NO» del sentido no es un cero.** Es más alto que en cualquier texto sin mensaje y cae dentro de lo que da S2 (1,8 a 8,7). No está demostrado, pero tampoco descartado.

### 3. ¿Cruza el salto de renglón?

| `ch-/sh-…-y` junto a `qo-`, vistas/esperadas | Dentro | Al saltar | Regla sellada |
|---|---|---|---|
| B, las tres secciones | 1.569/1.016 (+54 %) | 29/23 | NO SE DECIDE |
| Balnearia, mano 2 | 809/518 (+56 %) | 17/15 | **SE CORTA** |
| Estrellas, mano 3 | 671/436 (+54 %) | 9/6 | NO SE DECIDE |

- **Hay muy pocos saltos con esas parejas** para decidir en el conjunto de B.
- **La afinidad general entre familias sí se corta** en B y en Balnearia: +0,018 bits por pareja dentro del renglón y 0,000 al saltar. En Estrellas esa medida, más tosca, no ve nada ni dentro.
- **Dentro del renglón predomina `chedy`/`shedy` delante** (931/489, frente a 638/527 con `qo-` delante). Esta tabla no descuenta el enlace entre el último signo y el primero, que explica parte de esa diferencia.

### 4. ¿De dónde sale? (posterior al sello)
- **No son unas pocas frases.** Ninguna pareja domina. Las que más sobran en las dos manos salen casi siempre pocas veces: `chedy qokeey` (4 y 15), `aiin chey` (2 y 8), `qotain chedy` (5 y 2).
- **Podría ser una regla de escritura más fina.** Si la familia son los dos primeros signos y los dos últimos, las parejas bajan a +2,0 desviaciones (p 0,0185) y ya no pasan el corte. S2 lo pasa con esa misma familia en 8 de 8 textos.
- **No es solo el sitio en el renglón.** Contando aparte las parejas que lo abren y lo cierran, sale lo mismo (+6,1; +3,4; +1,8).
- **Sin las dos primeras ni las dos últimas palabras** no pasa ninguna (familias p 0,0175; parejas p 0,027). En parejas encaja con tener menos texto: quitando renglones al azar solo pasan 2 de 8 veces. En familias baja más que al azar, así que los márgenes pueden aportar algo.
- **Entre las otras secciones:** Botánica B (mano 2) y Estrellas (mano 3) repiten el patrón: familias y parejas sí, sentido no. Botánica B y Balnearia, de la misma mano, no dan nada, pero con solo 1.325 parejas.
- **El sentido dentro de cada mano no es estable:** entre dos mitades de Balnearia aparece (+2,7), y entre dos de Estrellas no (−0,7).

### Qué queda vivo de H7
- **S1, sin mensaje:** tal como está, no basta. Le falta una regla que diga qué palabras van juntas, y ha de ser común a las dos manos. Añadírsela no exigiría un mensaje.
- **S2, con el mensaje en orden y una sola clave:** sigue vivo, pero predice más parejas de las que hay.
- **S2 con el renglón desordenado:** sale debilitado. No da ni las familias ni las parejas.
- **Un cifrado con otra clave en cada sección** pierde fuerza: no tendría por qué repetir las mismas parejas en las dos manos. No se ha simulado.

**Lectura:** las parejas compartidas son un indicio de algo más que S1, no de contenido. Una costumbre de taller explica lo mismo que una expresión.

### Siguiente experimento (sección 30)
**Tres palabras seguidas: ¿ayuda la primera a predecir la tercera, de una mano a la otra?** Una regla sobre qué palabra va junto a cuál se agota en cada pareja. Un mensaje encadena.

1. **Descontar todo lo que ya explican las parejas,** con la familia más fina, y sellar esa única pregunta.
2. **Medir antes la fuerza en S2 y en Naibbe.** Si no lo detectan en al menos 8 de cada 10 textos, no se ejecuta en el Voynich.
3. **Lectura:** SÍ sería la primera señal seria a favor de contenido. NO dejaría la costumbre de escritura como la explicación más sencilla, y debilitaría un mensaje en orden con una sola clave.

**Mi predicción es NO:** en la sección 28 no sobraban parejas a 2 ni a 3 palabras de distancia.

### Desviaciones y límites
- **No es del todo ciego.** Ya había visto qué parejas sobran en cada sección, aunque no si una predice a la otra.
- **Mano y sección cambian a la vez.** No se sabe a cuál de las dos sobrevive el patrón.
- **Un ajuste cambió entre los controles y el sello:** al simular las preguntas 2 y 3 pasé un suavizado de 5 a 2, y no lo anoté en el protocolo. Al repetir los controles con el programa sellado (`r168.txt`), las tres preguntas dan los mismos recuentos. La tabla usa los nuevos.
- **Antes del sello corregí dos fallos** vistos solo en los controles: Timm compartía texto entre las dos manos, y el cifrado podía usar dos veces el mismo libro.
- **Los controles tardaron unos cuatro minutos;** todo lo demás, menos de dos por paso.
- **El apartado 4 es exploratorio,** sin corregir por el número de pruebas.

## 30. ¿Se relaciona el texto con los dibujos?

**Color del agua: DESCARTADO al nivel medido. Anillo del Zodíaco: DESCARTADO al nivel medido. Escena y rasgo de la ninfa: NO MEDIBLES.** No aparece ninguna correlación visual real. **H7 sigue sin decidir.**

El [protocolo](protocolos/protocolo_seccion30.md) se selló antes de descargar las imágenes, y las [etiquetas](protocolos/nota_etiquetas_seccion30.md), antes de cruzarlas con el texto. Se han descargado 8 imágenes de Yale (25,2 MB). El diseño está en la [Fase 1](protocolos/diseno_seccion30_fase1.md).

### 1. Resultados

![Texto y dibujos](figuras/texto_y_dibujos.png)

| Prueba | Casos | p (corte 0,0125) | Al quitar un pliego o una rueda | Sin `ed`, `-ly`, `-ldy` | Otro control | Respuesta |
|---|---|---|---|---|---|---|
| **Color del agua**, verde o no | 19 páginas (12 y 7) | 0,88 | 0,51 a 0,89 | 0,86 | con márgenes, 0,71 | **DESCARTADA** |
| **Anillo**, interior o exterior | 293 rótulos (99 y 194) | 0,086 | 0,013 a 0,24 | 0,14 | a igual longitud, 0,26 | **DESCARTADA** |
| **Escena**, piscina o no | 18 páginas (12 y 6) | — | — | — | — | **NO MEDIBLE** |
| **Ninfa**, dentro de una tina | 292 rótulos (79 y 213) | — | — | — | — | **NO MEDIBLE** |
| *Exploratoria:* ninfa con tocado | 239 rótulos (51 y 188) | 0,29 | 0,18 a 0,40 | 0,31 | — | sin señal |

Se pregunta si dos páginas, o dos rótulos, con el mismo rasgo se parecen más en vocabulario que dos con rasgos distintos. Se compara siempre dentro del mismo pliego o la misma rueda.

- **El agua no roza el corte.** Las páginas del mismo color se parecen incluso algo menos que las demás.
- **El anillo se acerca, pero no aguanta.** Al comparar rótulos de igual longitud, la p sube a 0,26: parte de lo que se veía puede ser solo el largo del rótulo.
- **El tocado tampoco da nada,** aunque solo veríamos un efecto muy grande.

### 2. Qué significa «descartada»

| | Palabras propias de cada clase | Comienzos propios de cada clase |
|---|---|---|
| Color del agua | 13 % | 20 % |
| Anillo | 28 % | 38 % |
| Tocado (exploratoria) | 49 % | 61 % |

Es la parte de las palabras que tendría que depender del dibujo para verlo 8 de cada 10 veces. Por debajo de esos valores puede haber algo que no veríamos.

- **Con latín el método funciona a medias.** En el molde de Balnearia, dos libros de Celso repartidos entre las dos clases se detectan el 86 % de las veces; dos partes del mismo libro, el 59 %.
- **Lo descartado es una relación fuerte:** que el color del agua o el anillo separen el vocabulario tanto como dos libros distintos. No se descarta que el texto nombre lo dibujado con unas pocas palabras.

### 3. Por qué dos pruebas no se han podido hacer
- **Escena:** en tres de los cinco pliegos no varía entre piscina y lo demás. Hay 36 repartos posibles y hacían falta 240. Se declaró antes del cruce.
- **Ninfa:** el protocolo pedía un rasgo con al menos un 25 % en la clase menor. Tocado (21 %) y ropa (13 %) no llegan. Solo cumple la tina (27 %), pero va por ruedas enteras o por anillos enteros: solo una ninfa se aparta de su anillo. Con 12 repartos, la prueba no podía salir positiva.
- **El programa sellado escribe «descartada» para la tina** (`r173.txt`). Aquí consta como no medible, y así quedó escrito antes de cruzar.

### Qué queda vivo de H7
- **Pierde algo de fuerza** la idea de un texto que describa de cerca cada escena, con vocabulario propio según el dibujo. Coincide con la sección 26: las páginas con la misma planta tampoco comparten palabras.
- **Los modelos sin mensaje predicen esto,** pero no lo demuestra: un texto con mensaje puede hablar de otra cosa que el color del agua, y ese color pudo añadirse después.
- **Un cifrado que cambie de clave** también borraría la relación, así que sigue vivo.
- **Lo más sólido sigue siendo la sección 29:** las dos manos comparten parejas de palabras, y S1 no lo explica.

### Siguiente experimento (sección 31)
**Tres palabras seguidas: ¿ayuda la primera a predecir la tercera, de una mano a la otra?** Es la prueba que quedó aparcada en la 29. No necesita imágenes ni etiquetas, y ataca lo único que hoy distingue al Voynich de S1.

1. **Medir antes la potencia** en S2 y en Naibbe. Si no se detecta en al menos 8 de cada 10 textos, no se ejecuta en el Voynich.
2. **Descontar todo lo que ya explican las parejas,** con la familia más fina, y sellar esa única pregunta.
3. **Lectura:** SÍ sería la primera señal seria a favor de contenido. NO dejaría la costumbre de escritura como la explicación más sencilla.

**No recomiendo seguir con los dibujos** en estas dos secciones: faltan páginas, no imágenes.

### Desviaciones y límites
- **Un solo juez, y no del todo ciego.** En la segunda pasada tenía a la vista las etiquetas de la primera. Los kappa (agua 1,00; escena 0,90; tina 1,00; tocado 0,99) miden mi constancia, no el acuerdo entre dos personas. El anillo no depende de mis etiquetas.
- **El texto se ve en las imágenes del Zodíaco.** No lo usé para etiquetar. En 72r2 miré qué figura no lleva rótulo al lado, para no desplazar la cuenta.
- **Tocado:** 54 de los 293 rótulos quedan fuera, casi todos porque no distingo un tocado del peinado.
- **Agua:** en dos de los cinco pliegos, cada hoja tiene el mismo color por las dos caras. Ahí color y hoja no se separan, y con un resultado positivo habría hecho falta otro control.
- **La potencia varía unos puntos entre ejecuciones:** el orden interno de los sorteos no está fijado del todo. En las p, con 100.000 permutaciones, eso no se nota.
- **Después del cruce** solo se repitió la potencia del agua con los colores reales barajados, y se calcularon las bandas de la figura.

## 31. Tres palabras seguidas: ¿ayuda la primera a predecir la tercera?

**NO MEDIBLE con este texto. La prueba no se ha ejecutado en el Voynich.** Antes de tocarlo había que detectar el efecto en al menos 16 de 20 textos con mensaje conocido, en cada uno de los dos cifrados. Sale en 5 de 20 y en 9 de 20. **H7 no se mueve.**

El [protocolo](protocolos/protocolo_seccion31.md) se selló antes de esa comprobación. No se ha descargado nada.

### 1. Cómo se mide
- **La pregunta:** en tres palabras seguidas a b c del mismo renglón, si a ayuda a predecir c de la mano 2 a la mano 3, y al revés, por encima de lo que ya explican las parejas. Una regla de vecindad no puede dar eso; un mensaje, sí.
- **El azar:** se baraja la tercera palabra solo entre tríos de la misma hoja con la misma palabra en medio. Así todas las parejas vecinas quedan intactas.
- **Material:** en el Voynich se pueden barajar 3.544 de 4.637 tríos en Balnearia y 5.773 de 8.251 en Estrellas. Es lo único que he mirado de él.
- **La variante** se eligió entre siete, solo con textos de control.

### 2. La puerta

![Tres palabras](figuras/tres_palabras.png)

| Texto nuevo, del tamaño del Voynich | Detecta | Desviaciones, media | Hacía falta |
|---|---|---|---|
| S2, con mensaje | **5/20** | +1,3 | 16/20 |
| Celso cifrado, tablas fijas (Naibbe) | **9/20** | +1,4 | 16/20 |
| Celso en claro, dos libros | 9/10 | +4,1 | — |
| S1, sin mensaje | 1/12 | +0,1 | — |
| S2 con el renglón desordenado | 1/8 | +0,2 | — |
| Autocopia de Timm, sin mensaje | 0/8 | +1,2 | — |

- **El método funciona en un texto en claro,** pero la cifra diluye el efecto: cada palabra se escribe de varias formas y los tríos casi no se repiten.
- **Por eso un NO en el Voynich no habría dicho nada:** la mayoría de los textos cifrados con mensaje también lo dan.

### 3. ¿Cuánto texto haría falta?

| Con la misma clave | Tamaño del Voynich | 2 veces | 4 veces |
|---|---|---|---|
| S2, con mensaje | 5/20 | 14/22 | 16/16 |
| Celso cifrado (Naibbe) | 9/20 | 19/22 | 18/18 |
| S1, sin mensaje | 1/12 | 2/18 | 4/17 |

- **Haría falta más del doble de texto** para detectar S2 con seguridad. Toda la variedad B tiene 19.053 palabras, solo 1,14 veces lo que ya se usa aquí. **El manuscrito no da para esta prueba.**
- **Además habría que endurecer el corte.** S1, sin mensaje, salta en 7 de 47 textos (15 %), cuando debería hacerlo en el 5 %. Pensé que era por barajar entre páginas de la misma hoja, pero barajando dentro de cada página pasa lo mismo. No sé de dónde sale.

### Qué cambia en H7
- **Nada a favor ni en contra.** No es un NO: es una pregunta que este texto no puede contestar.
- **Se cierra una vía:** buscar el mensaje en cadenas de tres palabras, de una mano a otra, no va a dar respuesta por mucho que se afine.
- **Sigue en pie la sección 29,** la mejor pista: las dos manos comparten familias y parejas de palabras.

### Siguiente experimento (sección 32)
**¿Basta con añadir a S1 una regla de vecindad para igualar la sección 29?** Hoy el Voynich se distingue de S1 en las parejas que comparten las dos manos. Si una regla sencilla y sin mensaje lo iguala, esa pista desaparece. Si no, queda un hueco concreto que explicar.

1. **Aprender en una sola mano** qué familias van juntas, añadirlo a S1 y generar las dos.
2. **Pasar la prueba de la 29** con el programa ya sellado, y comprobar que S1 no empeora en lo que ya imitaba.
3. **Decisión sellada:** la regla basta si las familias y las parejas concretas del Voynich caen dentro de lo que dan sus textos. No basta si las parejas quedan por encima de casi todos.

**Mi predicción:** igualará las familias, pero se quedará corto en las parejas concretas. No necesita imágenes ni descargas.

### Desviaciones y límites
- **El efecto que se busca es el que deja un mensaje de Celso en estas dos cifras.** Otra cifra, con menos formas por palabra, podría detectarse antes.
- **Un SÍ sí habría sido llamativo,** aunque la mitad de las veces se escape. No lo he ejecutado porque la puerta se fijó para no mirar una prueba floja, y porque S1 ya da falsos positivos de más.
- **La comprobación por página y parte de los tamaños 2 y 4 son posteriores al sello.** No afectan a la decisión.

## Reproducir

Los programas están en `analisis/` (`a1` a `a21`, con `textos.py` para los controles) y sus salidas en los `r*.txt` del mismo número (`a9` escribe `holdout.json`). `a10` tarda unos 4 minutos. Los textos están en `datos/`.

La sección 9 usa `img_lineas.py`, `img_alinea.py`, `img_vecinos.py`, `img_mide.py`, `img_audita.py`, `img_resultado.py` (salida `r23.txt`) e `img_posterior.py` (`r24.txt`), en ese orden; tardan menos de un minuto en total. Lee las imágenes de `Descargas/manuscrito voynich/imagenes/`. `a22_muestra.py` eligió los folios.

La sección 10 usa `img_base.py` (láminas para la revisión visual), `img_parejas.py` (`r25.txt`), `img_mezcla.py` (`r26.txt`), `img_letra.py` (`r27.txt`) e `img_figura.py`, después de los anteriores. Los programas de imagen guardan archivos en `analisis/intermedios/`: hay que crear esa carpeta antes.

La sección 8 recalculada sale de ejecutar `a17` a `a21` con `SIN_CORTES=1` (`r17_sin_cortes.txt` a `r21_sin_cortes.txt`). Los `r17.txt` a `r21.txt` guardan la versión anterior.

La sección 11 usa los mismos programas de imagen con `LOTE=2` (datos de `img_lote2.py`, archivos en `analisis/intermedios/l2/`): `img_lineas.py`, `img_alinea.py`, `img_vecinos.py`, `img_vertodo.py`, `img_mide.py` e `img_audita.py`. Después, `img_contrastes.py` (`r30.txt`, lo prerregistrado), `img_explora30.py` (`r31.txt`, lo exploratorio), `img_limites.py` (`r32.txt`, efecto de los límites a mano), `img_recortes30.py` e `img_figura30.py`. `a28_muestra2.py` y `a29_lote2.py` eligieron los folios.

La sección 12 usa `img_alta.py` (una vez con `LOTE=` y otra con `LOTE=2`), `img_mapa.py` (`r33.txt`), `img_mapa2.py` (`r34.txt`), `img_figura33.py` e `img_recortes33.py` (con `1`, con `LOTE=2` y `2`, y con `une`).

La sección 13 usa `a30_reserva.py` (pliegos reservados), `huella.py` (las medidas, selladas), `modelos13.py`, `marcador13.py` (`r35.txt`; hay que ejecutarlo primero), `corre13.py` (`r36.txt`, cerca de un minuto), `inversa13.py` (`r37.txt`), `explora13.py` (`r38.txt`; con `union`, `r39.txt`), `rotulos13.py` (`r40.txt`) y `figura13.py`. Los textos están en `datos/seccion13/`. No se ejecutó ningún programa ajeno. Repetir `corre13.py` da una salida idéntica.

La sección 14 usa `piezas14.py`, `rotulos14.py` y `duelo14.py` (sellados), `calibra14.py` (`r41.txt`), `calibra14b.py` (`r42.txt`), `corre14a.py piezas` (`r43.txt`) y `rotulos` (`r44.txt`), `corre14b.py` con `ref`, `ajuste`, `final` y `capa`, en ese orden (`r45a.txt`, `r45b.txt`), `puntua14.py` (`r46.txt`), `robusto14.py` con `piezas`, `rotulos` y `duelo` (`r47.txt` a `r49.txt`) y `figura14.py`. Cada paso tarda menos de dos minutos.

La sección 15 usa `salto15.py` (sellado), `calibra15.py` (`r50.txt`), `corre15.py` (`r51.txt`), `naibbe15.py` (`r52.txt`), `robusto15.py` (`r53.txt`), `robusto15b.py` (`r54.txt`) y `figura15.py`, en ese orden. Todo tarda alrededor de un minuto.

La sección 16 usa `habitos16.py` y `calibra16.py` (sellados; `r55.txt`), `corre16.py` (`r56.txt`), `robusto16.py` y `circ16.py` (`r57.txt`), `fisico16.py` (`r58.txt`), `cambios16.py` y `nuevas16.py` (`r59.txt`) y `figura16.py`, en ese orden. Ningún paso pasa de medio minuto.

La sección 17 usa `calibra17a.py` y `calibra17b.py` (`r60.txt`), `corre17.py` (`r61.txt`), `robusto17.py` (`r62.txt`), `latin17.py` (`r63.txt`), `robusto17b.py` (`r64.txt`) y `figura17.py`, en ese orden. `escala17.py` contiene las medidas selladas. Ningún paso pasa de medio minuto.

La sección 18 usa `calibra18.py` y `calibra18b.py` (`r65.txt`), `corre18.py` (`r66.txt`), `atrib18.py` (`r67.txt`), `explora18.py` (`r68.txt`), `explora18m.py` (`r69.txt`), `robusto18.py` (`r70.txt`), `cierre18.py` (`r71.txt`), `regla18.py` (`r72.txt`), `cierre18b.py` (`r73.txt`), `regla18b.py` (`r74.txt`) y `figura18.py`, en ese orden. `termina18.py` contiene las medidas selladas. Ningún paso pasa de medio minuto.

La sección 19 usa `calibra19.py`, `ref19.py` y `calibra19b.py` (`r75.txt`), `corre19a.py` (`r76.txt`), `corre19b.py` con `ajuste N`, `ajuste PV`, `final N`, `final PV` y `tabla` (`r77.txt`), `explora19.py` (`r78.txt`), `explora19b.py` con `N` y `P` (`r79.txt`), `robusto19.py` (`r80.txt`), `inicio19.py` (`r81.txt`), `inicio19b.py` (`r82.txt`) y `figura19.py`, en ese orden. `marca19.py` y `duelo19.py` contienen las medidas selladas. Necesita `intermedios/ref14.pkl` (`corre14b.py ref`). Ningún paso pasa de un minuto.

La sección 20 usa `calibra20.py`, `prueba20.py` y `comprueba20.py` (`r83.txt`), `corre20a.py` (`r84.txt`), `explora20.py` (`r85.txt`), `explora20b.py` (`r86.txt`), `corre20b.py` con `ajuste P`, `ajuste N`, `final P`, `final N` y `tabla` (`r87.txt`), `robusto20.py` (`r88.txt`), `robusto20b.py` (`r89.txt`), `explora20c.py` con `N`, `P` y `V` (`r90.txt`) y `figura20.py` con `f1 f2 f3 f4`, en ese orden. `margen20.py` y `duelo20.py` contienen las medidas selladas. Necesita `ref14.pkl`, `ref19.pkl` y `fin19*.pkl` en `intermedios/`. Los pasos `ajuste N` y `final N` son los más largos, de uno a dos minutos.

La sección 21 usa `calibra21.py`, `calibra21b.py`, `prueba21.py` y `virgen21.py` (`r91.txt`), `corre21a.py` con `regla` (`r92.txt`) y `virgen` (`r93.txt`), `corre21d.py` con `final P`, `final N` y `tabla` (`r94.txt`), `corre21c.py` con `calcula` y `tabla` (`r95.txt`), `comprueba21.py` con `marcas` (`r96.txt`) y `palabras` (`r97.txt`), `comprueba21b.py` con `contexto`, `reparto 1` y `reparto 2` (`r98.txt`), `diag21.py` y `union21.py` (`r99.txt`) y `figura21.py` con `f1 f2 f3 f4`. `sust21.py`, `marcas21.py`, `duelo21.py` y `palabras21.py` contienen las medidas selladas. Necesita los archivos de `intermedios/` de la sección 20. En `r92.txt`, una raíz de ejemplo empatada puede cambiar de una ejecución a otra; los números no.

La sección 22 usa `lineas22.py`, `calibra22a.py`, `calibra22b.py` y `prueba22.py` (`r100.txt`), `corre22a.py` con `enlace` (`r101.txt`), `comienzo` (`r102.txt`) y `cierre` (`r103.txt`), `corre22b.py` con `ajuste`, `final 0` y `tabla` (`r104.txt`), `comprueba22.py` con `enlace` (`r105.txt`) y `cierre` (`r106.txt`), `explora22.py` (`r107.txt`), `explora22b.py` sin nada, con `1` y con `2` (`r108.txt`) y `figura22.py` con `f1 f2 f3 f4`. `enlace22.py`, `comienzo22.py`, `cierre22.py` y `duelo22.py` contienen las medidas selladas.

La sección 23 usa `calibra23.py 48` (`r109.txt`), `corre23.py enlace` (`r110.txt`), `corre23b.py` (`r111.txt`), `explora23.py` con `1`, `2` y `3` (`r112.txt`), `repasa23.py a` (`r113.txt`), `robusto23.py` con `azar`, `vara` y `pareja`, y `potencia23b.py` (`r114.txt`), `repasa23b.py` (`r115.txt`), `repasa23c.py` (`r116.txt`) y `figura23.py`. `hueco23.py` contiene las medidas selladas. Necesita los archivos `alta.pkl` de las secciones 10 a 12.

La sección 24 usa `dev24.py`, `techo24.py` y `uniones24.py` (`r117.txt`, desarrollo antes del sello), `calibra24.py 48` (`r118.txt`), `corre24.py` con `modelo 0` a `modelo 4` y `tabla` (`r119.txt`) y con `desempate` (`r120.txt`), `comprueba24.py` con `folios` y `uniones` (`r121.txt`), `exacto24.py` con `sorteo` y `exacto` (`r122.txt`), `reglas24.py` (`r123.txt`) y `figura24.py`. `modelo24.py` y `prensa24.py` contienen el modelo y las medidas sellados; `prueba24.py` es un ensayo del marcador.

La sección 25 usa `largo25.py` (medidas), `textos25.py` (competidores), `juicio25.py` (regla), `calibra25.py` con `0` a `3` y `tabla` (`r124.txt`) y `corre25.py` (`r125.txt`), todos sellados. Después del sello: `comprueba25.py` con `orden` (`r126.txt`), `lista`, `dudosos` y `pliego` (`r127.txt`), `uniones25.py` (`r128.txt`), `perfil25.py` (`r129.txt`) y `figura25.py`, que recibe los dos títulos.

La sección 26 usa `plantas26.py`, `orden26.py` y `pico26.py` (medidas), `potencia26.py` con `rotulo`, `inserta` y `reales` (`r130.txt`), `calibra26.py` (`r131.txt`) y `corre26.py` con `plantas`, `orden` y `pico` (`r132.txt` a `r134.txt`), todos sellados. Después del sello: `rotulos26.py` (`r135.txt`), `salto26.py` (`r136.txt`), `limpio26.py` (`r137.txt`), `asigna26.py` (`r138.txt`), `listas26.py` (`r139.txt`) y `figura26.py`.

La sección 27 usa `modelo27.py` (los dos modelos), `medidas27.py`, `ajusta27.py` (`r140.txt`), `calibra27.py` con `textos MODELO` y `nueve`, `juicio27.py` (regla, `r141.txt`) y `corre27.py` con `claves`, `bruto`, `nueve` y `palabras` (`r142.txt` a `r145.txt`), todos sellados. Después del sello: `cerca27.py` (`r146.txt`), `posterior27.py` con `parejas` (`r147.txt`), `fuerza` (`r150.txt`), `bits` y `hojas` (`r151.txt`), y `figura27.py`. El segundo reparto (`r148.txt`, `r149.txt`) es el mismo programa con las semillas 2000 a 3999 en `_mitades`.

La sección 28 usa `rimas28.py` con `controles` (`r152.txt`) y `voynich` (`r153.txt`), sellado aparte. Después, `modelo28.py` (los dos modelos), `medidas28.py`, `ajusta28.py` (`r154.txt`), `calibra28.py` con `textos MODELO` y `nueve`, `juicio28.py` (regla, `r155.txt`) y `corre28.py` con `pregunta`, `claves` y `nueve` (`r156.txt` a `r158.txt`), todos sellados. Después del sello: `posterior28.py` con `lista`, `bloques`, `familias` y `rimas` (`r159.txt` a `r162.txt`), y las figuras `figura28a.py` y `figura28b.py`. El segundo reparto (`r163.txt`) es el mismo programa con las semillas 2000 a 3999 en `_mitades`.

La sección 29 usa `manos29.py`, sellado, con `controles` y `finas` (`r164.txt`), `voynich` (`r165.txt`) y `salto` (`r166.txt`). Después del sello: `posterior29.py` con `todo` y `control S2` (`r167.txt`), `manos29.py controles` repetido (`r168.txt`) y `figura29.py`. Necesita los mandos de la sección 28.

La sección 30 usa `inventario30.py` (`r170.txt`), `potencia30.py` (`r169.txt`) y `cruce30.py`, sellados, con `acuerdo` (`r171.txt`) y `cruza` (`r173.txt`). Las etiquetas están en `etiquetas30.json`. `extra30.py` hace la prueba del tocado (`r172.txt` y `r174.txt`) y `post30.py`, la comprobación posterior (`r175.txt`). `tiras30.py` desenrolla las ruedas para etiquetar; lee las imágenes de `Descargas/manuscrito voynich/imagenes/`. La figura es de `figura30.py`.

La sección 31 usa `trios31.py`, con `cuenta` (`r176.txt`), `textos 2000` y `mide` (`r177.txt`), y `puerta31.py` (`r178.txt` y `r179.txt`), los dos sellados. Después del sello, `post31.py` (`r180.txt`) y `figura31.py`. Necesita los mandos de la sección 28.

## Fuentes

- Imágenes: Beinecke Rare Book & Manuscript Library, Yale, MS 408: https://collections.library.yale.edu/catalog/2002046
- Transliteración: https://www.voynich.nu/data/ZL3b-n.txt
- Greshko, «The Naibbe cipher», *Cryptologia* (2025): https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408
- Controles: Project Gutenberg, libros 218, 1000, 2000 y 2383
- Cifra Naibbe, tablas, código (solo leído) y texto cifrado: https://github.com/greshko/naibbe-cipher
- Generador de autocita de Timm, texto generado: https://github.com/TorstenTimm/SelfCitationTextgenerator
- Celso, *De medicina*: https://github.com/PerseusDL/canonical-latinLit
- *Libro della cucina del sec. XIV*: Project Gutenberg, libro 33954
- Hojas sueltas (Davis y Layfield), según Live Science: https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds
- Stolfi, nota 052, parecido entre bifolios: https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/052/Note-052.txt
- Cambio gradual al ordenar por `chedy`: https://www.lesswrong.com/posts/Adxnsud5siZTRAaT3/not-deciphering-the-voynich-manuscriptraft
- Parisel, dos regímenes A y B (prepublicación): https://arxiv.org/abs/2604.25979
- Descripciones de página y parejas de plantas (sección 26): https://www.voynich.nu/q01/index.html (y los demás cuadernos) y https://www.voynich.nu/illustr.html
