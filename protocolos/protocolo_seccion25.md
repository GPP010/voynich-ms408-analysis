# Protocolo sellado, sección 25: prueba ciega de largo alcance (H7)

Sellado **antes** de calcular ninguna de estas medidas en el Voynich. Todo lo anterior se ha hecho con textos inventados y claros (`r124.txt`). No se descarga nada.

**Qué se sabía ya.** No es ciego del todo. La sección 13 vio que los tríos de palabras se repiten 2,5–2,9 veces más que al barajar (3,3–4,5 en la Naibbe, 10–12 en latín e italiano), sin descontar el enlace de letras ni la página. Las secciones 14 y 15 vieron que las piezas de las palabras cambian entre secciones y hojas. Piezas nunca se ajustó con ninguna de las medidas de abajo.

## Cómo se mide
Todo se calcula dentro de cada bloque (sección y mano: E y L en A; H2, B2 y S3 en B) y se suma por variedad. Palabras raras y de frecuencia media: de 2 apariciones al 0,5 % del bloque. Escala log2: +1 es el doble de lo esperado.

1. **Agrupación en la página:** parejas de apariciones de la misma palabra en la misma página (en renglones distintos), frente a hojas distintas del bloque.
2. **Coherencia:** (a) entre párrafos distintos de la misma página; (b) entre las otras páginas del mismo pliego.
3. **Frases:** (a) parejas y (b) tríos de palabras seguidas que se repiten, frente a lo esperado por las palabras de cada página y el enlace entre último y primer signo.
4. **Vocabulario:** (a) palabras clave (3 o más veces en una página y al menos el 60 % de las del bloque) por 100 páginas, menos las del azar; (b) freno de la curva de vocabulario frente al texto barajado. Exponente de Heaps y palabras únicas, solo informan.
5. **Distancia entre repeticiones:** cuánto se acorta la distancia media (en logaritmo) frente al texto barajado.
6. **Iguales frente a parecidas** (añadida, solo informa): si en una página se agrupan más las palabras idénticas que las que difieren en un signo.

## Competidores, todos en el mismo molde de páginas, párrafos y renglones
- **Piezas 8,80.** Aprende de todas las hojas. Por tercios de hojas, como en la sección 24, cada tercio usa su propio saco de palabras y eso ya simula agrupación; esa versión solo informa.
- **Celso y recetario del siglo XIV,** en claro, trozos seguidos. No hago coincidir temas con páginas: es prudente, porque un herbario real agruparía más.
- **Celso y recetario en bloques cortos:** Naibbe encadenada (principal), Naibbe original, y encadenada con tablas distintas en cada página.
- **Añadidos míos, necesarios:** autocopia con memoria de 45, 200 y 800 palabras, y el texto publicado de Timm (se agrupan **sin mensaje**); Piezas con las costumbres de signos de cada página; Celso con homófonos, con relleno y desordenado.

Bandas: 24 textos por modelo. Regla probada en otros 12.

## Regla de decisión, por variedad
**Agrupación** (1, 2a, 2b, 4a, 4b, 5). Cada una es PLANA si no supera con claridad (1,96 errores, quitando hojas) el 97,5 % de Piezas; ALTA si llega al 2,5 % inferior de los textos claros; si no, MEDIA. Conjunto: «plana» con 4 o más planas, «alta» con 4 o más altas, si no «intermedia».
**Orden** (3a, 3b). «Texto» si ambas llegan al 2,5 % inferior de los textos claros; «nada» si 3a no supera a Piezas; si no, «débil».

| Agrupación | Orden | Veredicto |
|---|---|---|
| Alta o intermedia | Texto | **CONTENIDO DIRECTO** |
| Plana | Débil | **BLOQUES CORTOS** |
| Plana | Nada | **INDISTINGUIBLE DEL GENERADOR** |
| Alta o intermedia | Nada | **HÁBITOS O MEMORIA LOCAL, SIN FRASES** |
| Alta o intermedia | Débil | **AGRUPACIÓN CON ORDEN DÉBIL** |

Las dos últimas no estaban en la petición. Hacen falta porque la calibración muestra que la autocopia sin mensaje se agrupa tanto o más que Celso: **la agrupación sola no prueba contenido.**

**Qué puede y qué no puede decir**
- «Contenido directo» no salió en ninguno de 336 textos de control que no son texto claro (salvo Celso con homófonos, contado aparte). Los textos claros lo dan en 19 de 24 (A) y 23 de 24 (B).
- «Agrupación con orden débil» es compatible con bloques cortos con tablas por página, con autocopia y con Celso con homófonos. **No decide entre ellos.**
- «Hábitos o memoria local» también sale con Celso desordenado dentro de la página.
- Un código palabra por palabra, sin homófonos, cuenta como contenido directo: ninguna de estas medidas mira cómo se escriben las palabras, salvo la 6 y el descuento del enlace en la 3.

Informan: quitar cada hoja, topes de frecuencia de 0,25 % y 1 %, quitar los extremos de renglón, cada bloque aparte, y la comparación con Piezas con costumbres de página.

**Predicción mía:** A y B se agrupan más que Piezas y no llegan a las frases de un texto claro. Espero «agrupación con orden débil» o «hábitos o memoria local».
