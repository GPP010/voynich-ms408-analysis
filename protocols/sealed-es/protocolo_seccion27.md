# Protocolo sellado, sección 27: duelo entre los dos supervivientes sobre H7

Sellado **antes** de medir el Voynich en las mitades de prueba. No se descarga nada.

**Qué no es ciego.** Las secciones 24 a 26 ya midieron el libro entero, así que conozco aproximadamente los valores del Voynich. Los modelos se diseñaron sabiéndolo. Lo que sí es nuevo: los mandos y las tablas salen solo de una mitad de las hojas.

## Mitades
- **Cada bloque** (Botánica A–G; Botánica O–S y Farmacéutica; Botánica B; Balnearia; Estrellas) se parte por hojas en dos mitades. Se elige el reparto que mejor iguala el número de palabras (desvío máximo 3 %), sin mirar el texto.
- **Dos pasadas:** se aprende en la mitad 0 y se juzga en la 1, y al revés. A y B van por separado. Cada valor es la media de las dos pasadas.
- **Son pocas hojas:** 22 y 5 en A; 5, 5 y 6 en B.

## Los dos modelos
**Común a los dos, con los mismos números:**
- **La fábrica de palabras de la sección 24:** cadena de signos, pesos por bloque, uniones evitadas, enlace entre palabras y reglas de margen. Da una bolsa de 20 000 palabras por bloque.
- **Costumbres de página:** cada página nueva hereda las de una página de ajuste sacada al azar; las páginas de una misma hoja, de una misma hoja de ajuste.
- **Memoria de renglón:** a 1 o 2 palabras, repetir la palabra o cambiarle un signo. Se borra al saltar de renglón.

**S1, sin mensaje:** saca cada palabra de la bolsa.

**S2, con mensaje:** la bolsa se reparte en una clave. Cada palabra pertenece a un solo grupo de 1 o 2 letras, con la proporción de Greshko (17 de 36 veces, una letra). Celso o el recetario dictan el grupo y el escriba elige entre sus homófonos con los mismos pesos que S1. Lo que añade la memoria son palabras nulas: una palabra igual o a un signo de alguna de las dos anteriores no se lee, y el escriba evita que eso pase con una palabra con mensaje.

**S2 es una cifra de verdad.** Con la clave se recupera el texto claro sin errores en 99 de 128 textos. En los otros 29 se pierde alguna letra rarísima que no tenía palabra en esa sección (0,3 por texto, de unas 10 800). El 3 % de las palabras son nulas.

**No usa las tablas publicadas de Greshko.** Esas tablas solo alcanzan una de cada cuatro palabras nuevas (sección 21) y se diseñaron mirando el libro entero. Con ellas, S2 perdería por el vocabulario y no por el mensaje. La cifra publicada entra como referencia.

## Presupuesto

| | S1 | S2 |
|---|---|---|
| Mandos por variedad y mitad | 4 | 4, los mismos |
| Números aprendidos de la mitad de ajuste | unos 3500 a 4000 | los mismos, uno a uno |
| Candidatos probados y textos por ajuste | 128 y 480 | 128 y 480 |
| Criterio de ajuste | 5 cifras: agrupación en la página; iguales y parecidas a 1 y a 2 palabras en el renglón | el mismo |
| Aparte | nada | una clave de unas 15 500 palabras y unos 310 grupos, que **no se ajusta** al Voynich |

Los mandos: fuerza de las costumbres de página, frecuencia de repetir, frecuencia de variar un signo y parte de la memoria que mira a la palabra anterior. Valores en `r140.txt`. **La clave es un coste real de S2** que no cuenta como ajuste pero hay que decirlo.

## Batería
1. **Las 9 pruebas locales,** con el libro entero escrito por partes: cada mitad, por el modelo que no la vio.
2. **Largo alcance:** agrupación en la página (1) y parejas repetidas (2).
3. **Orden propio** de las parejas (3).
4. **Repetición cercana:** distancia entre repeticiones (4), iguales (5) y a un signo (6) a 1–2 palabras en el renglón, y renglón menos salto (7).
5. **Palabras nunca vistas:** porcentaje (8), aciertos y bits por palabra.

**Parejas repetidas sin palabras partidas.** Las secciones 25 y 26 mostraron que el Voynich tiene parejas de más por palabras partidas, como `s aiin`. Ninguno de los dos modelos las fabrica. En bruto, S2 ganaría puntos por un motivo ajeno al mensaje. **La cuenta principal las quita; la misma regla se repite con ellas dentro.** Lo decidí al calibrar, sabiendo que en bruto favorecería a S2.

## Decisión
- **Bandas:** 32 textos de cada modelo (S2: 16 de Celso y 16 del recetario).
- **Ventaja:** para cada una de las 8 cifras, cuánto más probable es el valor del Voynich con S1 que con S2 (densidad de Student, para que un solo desajuste no lo decida). Se suman las 8 en A y en B.
- **GANA** un modelo si la ventaja le favorece y menos del 5 % de los textos del otro llegan tan lejos. Si no, **EMPATE**.
- **FIRME** solo si el ganador es el mismo con las parejas en bruto. Si cambia, se dirá que depende de eso.
- **Un modelo CAE,** aunque gane el duelo, si falla la misma cifra en el mismo sentido en A y en B, o 3 de las 8 en una variedad. Fallar es que el Voynich quede fuera de su banda del 95 %.

**Qué haría perder a cada uno:**
- **S1 pierde** si las parejas del Voynich se repiten, o conservan su orden, más de lo que da un texto sin mensaje, en A y en B.
- **S2 pierde** si el Voynich tiene menos orden o menos parejas repetidas de las que deja su mensaje, en A y en B.
- **Pierden los dos** si caen los dos: entonces ninguno describe el Voynich.
- **Las 9 pruebas, los aciertos y los bits** no entran en la suma. En ellos se espera empate, porque los dos usan la misma fábrica: gana uno solo si lo hace en el 95 % de los remuestreos.

**Fiabilidad de la regla,** con textos de los propios modelos (`r141.txt`): acierta el ganador en 32 de 32 textos de S1 y en 32 de 32 de S2. Da por caído al modelo verdadero en 2 de 32 y 1 de 32. Las cifras 2 y 3 están relacionadas y pesan mucho en la suma.

**Aviso ya visible en la calibración:** S2 con las palabras desordenadas dentro del renglón da lo mismo que S1 en parejas y orden. Si gana S1, esa variante no queda descartada. Se informa, pero no compite: el lector no podría recuperar el orden.

**Mis predicciones:** gana S1 por el orden; empate en las 9 pruebas y en bits; S1 falla las parejas en bruto; puede que el Voynich quede entre los dos en el orden.

**Límites.** S2 es una cifra de una familia concreta. Que pierda no descarta otras que rompan más el orden. El molde de páginas y renglones es el del Voynich para los dos.
