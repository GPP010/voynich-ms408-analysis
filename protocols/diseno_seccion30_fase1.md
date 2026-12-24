# Sección 30, Fase 1: ¿se relaciona el texto con los dibujos?

**Propuesta, sin sellar.** No se ha descargado ninguna imagen ni se ha cruzado ninguna etiqueta visual con el texto. Se sellará, con lo que apruebes, antes de etiquetar.

## 1. Inventario

| | Balnearia (75r–84v) | Zodíaco (70v2–73v) |
|---|---|---|
| Páginas | 20; **con dibujo útil, 19** (76r es solo texto) | 12, con 10 signos |
| Mano | 2 en todas, variedad B | **4 en todas, también en todos los anillos**; la transliteración no le asigna A ni B |
| Pliegos | 5, en un solo cuaderno | folios 70 a 73, en 3 cuadernos y con desplegables |
| Texto | 90 párrafos, 6.821 palabras, 110 rótulos | 36 anillos (966 palabras) y 299 rótulos |
| Imágenes de Yale | 20 | 8 |
| Peso a tamaño completo | 48,1 MB; faltan 17 de 20 (40,8 MB) | 27,2 MB |

**Balnearia no necesita descargas.** Tu PDF trae todas las páginas en color a unos 694 píxeles de alto. En 75r, ya conocida, se ven bien el color del agua, la escena y las figuras, y el texto casi no se lee. Eso ayuda a etiquetar a ciegas.

| Zodíaco | ID de Yale | MB | | Balnearia | ID de Yale | MB |
|---|---|---|---|---|---|---|
| 70v (parte) | 1006200 | 3,4 | | 75r, 75v | 1006208 ✓, 1006209 | 2,5 y 2,5 |
| 70v (parte) | 1006201 | 2,5 | | 76r, 76v | 1006210 ✓, 1006211 ✓ | 2,4 y 2,4 |
| 71r | 1006202 | 2,4 | | 77r, 77v | 1006212, 1006213 | 2,4 y 2,4 |
| 71v y 72r (cuatro ruedas) | 1006203 | 6,1 | | 78r, 78v | 1006214, 1006215 | 2,4 y 2,4 |
| 72v (parte, dos ruedas) | 1006204 | 5,2 | | 79r, 79v | 1006216, 1006217 | 2,4 y 2,4 |
| 72v (parte, una rueda) | 1006205 | 2,5 | | 80r, 80v | 1006218, 1006219 | 2,4 y 2,4 |
| 73r | 1006206 | 2,4 | | 81r, 81v | 1006220, 1006221 | 2,4 y 2,4 |
| 73v | 1006207 | 2,5 | | 82r, 82v | 1006222, 1006223 | 2,4 y 2,4 |
| | | | | 83r, 83v | 1006224, 1006225 | 2,4 y 2,4 |
| | | | | 84r, 84v | 1006226, 1006227 | 2,4 y 2,4 |

✓ = ya descargada. El peso es una estimación con los 20 JPEG que ya tenemos (error de ±7 %). Qué rueda está en cada imagen de 70v y 72v se comprobará al abrirlas.

**Propuesta: solo las 8 del Zodíaco, 27,2 MB, con un tope de 35 MB.** Si una descarga lo supera, se para.

## 2. Rasgos

**Cuatro pruebas principales, y ninguna más.**

| Prueba | Unidad | Etiqueta | Casos |
|---|---|---|---|
| **1. Color del agua** | página | verde / azul / sin color o marrón | 19 |
| **2. Escena** | página | piscina colectiva / tina individual / tubos y conductos (la que ocupe más superficie) | 19 |
| **3. Anillo** | rótulo | interior / exterior, dentro de cada rueda | 293 útiles (99 y 194) |
| **4. Un rasgo de la ninfa** | rótulo | uno solo de: vestida o desnuda; con tocado o sin él; en tina o sin ella | hasta 293 |

- **Colores y escenas pasan a dos clases** sin mirar el texto: la categoría que quede más cerca de la mitad de las páginas, frente al resto.
- **El rasgo de la ninfa se elige por recuento,** sin mirar el texto: el que más varíe dentro de una misma rueda y anillo. Necesita al menos un 25 % de casos en la clase menor. Si ninguno llega, la prueba no se hace y el corte no cambia.
- **«Estrella en la mano» no sirve:** según las notas de la transliteración, en varias ruedas la llevan todas.

**Fuera de las pruebas principales,** y solo descriptivas:
- **Calendario.** El orden de los meses es casi el orden de las páginas, así que parecerse al mes vecino puede ser solo haberse escrito seguido. Descontándolo, haría falta que dependiera del mes entre el 46 y el 61 % de las palabras. Además faltan Capricornio y Acuario (hoja 74, perdida).
- **Rótulos de ninfa frente a los de tubo** en Balnearia: 109, pero casi todos en páginas con mayoría de un tipo. No llega al 80 % de potencia.
- **Corona u objeto en Balnearia:** se anota, pero no se prueba. Sería una quinta prueba con las mismas 19 páginas.

### Etiquetado a ciegas
1. Páginas en orden al azar, a un tamaño en que el texto no se lea. En el Zodíaco, cada ninfa se une a su rótulo por la posición horaria que da la transliteración, sin leerlo.
2. Dos pasadas en distinto orden. Acuerdo mínimo, kappa de 0,80; si no se llega, el rasgo se retira.
3. Las etiquetas se sellan con su huella **antes** de cruzarlas con el texto.

**No soy un etiquetador del todo ciego:** he visto 75r y 76v, y al hacer este inventario he leído rótulos de 70v2, 72r1 y 73v y las notas del transcriptor sobre los dibujos. Lo mejor sería que tú etiquetaras una muestra de 40 ninfas sin ver mis respuestas.

## 3. Limpieza heredada

| Ruido conocido | Qué se hace |
|---|---|
| Cortes por dibujo y espacios dudosos (8 a 12) | fuera las palabras que los tocan: 124 y 791 |
| Márgenes: `-m`, `y-`, `t-`, `d-`, `s-` (18 a 23) | fuera la primera y la última palabra de cada renglón: 1.310 |
| `p`/`f` en el primer renglón de párrafo | pasan a `t`/`k` |
| `e`+`d` y `-ly`/`-ldy` (17 a 19) | la prueba se repite sin esas palabras |
| Mano, variedad y cuaderno | constantes en cada sección; las etiquetas solo se permutan **dentro del pliego** (Balnearia) o **dentro de la rueda** (Zodíaco) |
| Largo del rótulo | el anillo exterior tiene más sitio: se repite comparando rótulos de igual longitud |

En Balnearia quedan **4.015 palabras útiles** de 6.260. Las demás son ilegibles (20) o están en la tabla.

**Se miden a la vez** palabras enteras y piezas (dos primeros signos, dos últimos, horca, y primero más último). Se toma la mejor de las dos con las mismas permutaciones, así que cuentan como una sola prueba.

## 4. Potencia y decisión

El efecto se expresa como **qué parte de las palabras depende del dibujo**. Lo mínimo detectable con el 80 % de potencia, ya con el corte de cuatro pruebas (p ≤ 0,0125) y la regla de quitar grupos:

| Prueba | Si cada clase tiene palabras propias | Si solo prefiere otras familias | Límite que se declara |
|---|---|---|---|
| Color o escena, si cambia dentro de los pliegos | 13 % | 25 % | **25 %** |
| Color o escena, si es igual en toda la hoja | no llega | no llega | no medible |
| Anillo interior o exterior | 28 % | 38 % | **40 %** |
| Anillo, a igual longitud | 29 % | 40 % | |
| Rasgo de ninfa, en el 50 % | 28 % | 37 % | **45 %** |
| Rasgo de ninfa, en el 25 % | 33 % | 45 % | **45 %** |
| Rasgo de ninfa, en el 10 % | 56 % | 67 % | no se hace |

- **Falsas alarmas sin efecto:** entre el 0 y el 1 %.
- **Con latín real en el molde de Balnearia,** p pasa el corte en el 86 % de los casos si cada clase sale de un libro distinto de Celso, en el 59 % si son dos partes del mismo libro y en el 1 % si no hay tema.

### Regla, con solo dos resultados
**Correlación visual real,** si se cumple todo:
1. p ≤ 0,0125.
2. p ≤ 0,05 al quitar cualquier pliego (Balnearia) o cualquier hoja o panel (Zodíaco).
3. p ≤ 0,05 en los controles: sin `ed` ni `-ly`/`-ldy`; con los márgenes incluidos; y, en el anillo, a igual longitud.

**Descartada al nivel medido:** cualquier otro caso. Se dirá el límite de la tabla: «si existe, afecta a menos del 25 % (o 40, o 45 %) de las palabras». Si p pasa y falla un control, se dirá cuál.

- **Un «descartada» se equivoca hasta 1 de cada 5 veces** con un efecto del tamaño del límite, algo más por los controles del punto 3, que no están en la simulación.
- **Si el color o la escena no cambian dentro de los pliegos,** se declarará no medible **antes** de cruzarlos con el texto. La condición es tener al menos 240 repartos distintos posibles.

### Qué significaría
- **Color, escena o rasgo de la ninfa, real:** el texto depende de lo dibujado. Sería la primera señal fuera del texto, y a favor de contenido.
- **Solo el anillo, real:** más débil. El sitio también cambia la forma de escribir.
- **Todo descartado:** el texto no acompaña al dibujo de forma gruesa. No probaría que no haya mensaje: el tema podría ser otro, o el efecto menor.

## 5. Tiempo
Con `multiprocessing` en 8 procesos y un hilo por proceso. Mil permutaciones cuestan entre 0,006 y 0,017 s, así que 100.000 por prueba y control quedan en menos de dos minutos en total. El etiquetado será lo más largo.

## Reproducir
`analisis/inventario30.py` (`r170.txt`) y `analisis/potencia30.py` con `cuenta`, `potencia` y `latin` (`r169.txt`). La potencia usa 200 textos por casilla.
