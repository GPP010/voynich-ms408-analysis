# Protocolo sellado, sección 30: ¿se relaciona el texto con los dibujos?

Sellado **antes** de descargar las 8 imágenes y de poner ninguna etiqueta. Diseño aprobado: [diseno_seccion30_fase1.md](diseno_seccion30_fase1.md). El programa del cruce es `analisis/cruce30.py`.

**Aprobado por el usuario:** descargar de Yale las imágenes 1006200 a 1006207 (tope, 35 MB) y etiquetar sin segundo juez.

## Etiquetas
Dos pasadas en distinto orden al azar. Solo cuentan las que casan. Kappa mínimo, 0,80; si no llega, el rasgo se retira.

- **Agua** (19 páginas, imágenes del PDF): color que ocupa más superficie en piscinas, chorros y tubos. `verde`, `azul` o `sin` (sin color, marrón u otro).
- **Escena** (19 páginas): lo que ocupa más superficie. `piscina` (varias figuras en la misma agua), `tina` (recipientes de una sola figura) o `tubos` (conductos, chorros y objetos, con figuras o sin ellas).
- **Ninfa** (rótulos del Zodíaco), sí o no; `null` si no se ve o no se sabe qué figura es:
  - `vestida`: lleva ropa en el torso.
  - `tocado`: lleva corona, gorro, velo o sombrero; el pelo suelto o recogido no cuenta.
  - `tina`: está dentro de un barril o tina.
- Cada ninfa se une a su rótulo por el anillo y la posición horaria de la transliteración, sin leer el rótulo.

## Pruebas
Las cuatro del diseño: agua, escena, anillo y **un** rasgo de la ninfa, el que más varíe dentro de una misma rueda y anillo con al menos un 25 % en la clase menor. En agua y escena, la clase más cercana a la mitad de las páginas frente al resto.

**No medible,** declarado antes del cruce: kappa menor de 0,80 o menos de 240 repartos posibles dentro de los pliegos. Lo he comprobado con etiquetas al azar y un efecto del 25 %: con 240 o más la potencia es del 99 %; con menos de 160, del 9 % como mucho.

## Decisión
**Correlación visual real,** si se cumple todo:
1. p ≤ 0,0125 con 100.000 permutaciones.
2. p ≤ 0,05 al quitar cualquier pliego o cualquier rueda.
3. p ≤ 0,05 sin `ed`, `-ly` ni `-ldy`; en Balnearia, también con los márgenes; en el anillo, también a igual longitud.

**Descartada al nivel medido:** todo lo demás. Límites: 25 % de las palabras en agua y escena, 40 % en el anillo y 45 % en la ninfa.

## Qué no es ciego
Había visto 75r y 76v. He leído rótulos de 70v2, 72r1 y 73v y las notas del transcriptor sobre los dibujos, que cuentan, por ejemplo, cuántas figuras van vestidas en 71v. La prueba del anillo no necesita etiquetas mías.

**Mi predicción:** anillo, posible; agua, escena y ninfa, descartadas o no medibles.
