# Protocolo de la sección 14: ¿cambia la tabla o cambia el texto?

Escrito y sellado después de calibrar con textos de control y antes de medir en el Voynich el exceso de palabras enteras, la puntuación de los rótulos o cualquiera de los modelos nuevos.

**Ya conocido:** secciones 1–13 enteras. En concreto, que 27 de 30 rótulos de recipientes y 79 de 128 de plantas no salen en el texto corrido, y los valores del Voynich en las siete huellas. El recuento de rótulos nuevos no es, por tanto, una prueba ciega. La validación cruzada evita ajustar parámetros a los pliegos de prueba, no que las preguntas se eligieran mirando el manuscrito.

## Datos
- ZL3b sin cortes, párrafos. Cada bloque tiene una sola variedad y una sola mano: A = Botánica mano 1 (24 bifolios) y Farmacéutica mano 1 (3). B = Botánica mano 2 (5), Balnearia mano 2 (5) y Recetas mano 3 (6).
- Fuera: Botánica B de las manos 3 y 5 (1 y 2 bifolios), la página de mano dudosa y las 2 páginas de Recetas en A (1 bifolio).
- Recetas B cambia a la vez de sección y de mano, así que no sirve para separar tema y escriba.
- Validación cruzada: 3 partes por bifolio, repartidas dentro de cada bloque (semilla 14). Farmacéutica solo tiene 3 bifolios: uno por parte.

## 1. ¿Piezas o palabras enteras?
- **Contrastes decisivos, con mano y variedad fijas:** Botánica/Farmacéutica en la mano 1 y Botánica/Balnearia en la mano 2.
- Cada palabra se corta en tercios (prefijo, centro, final), igual para cualquier texto. Un modelo aditivo aprende cuánto apunta cada pieza a una sección; otro añade la palabra entera. Se mide, en bifolios no vistos, la información sobre la sección en bits por palabra: E = con palabra entera − solo piezas.
- **Nulo:** 199 rejillas por secciones del mismo tamaño, donde solo las piezas saben la sección.
- Segunda medida: % de texto en palabras exclusivas de una sección (≥ 4 casos, ≥ 2 bifolios).
- **Sobran palabras enteras** en un contraste si p < 0,025 y E ≥ 0,005. **Sobran en el manuscrito** si ocurre en los dos. Si en ninguno, el cambio es de tabla. Si en uno, queda sin decidir.
- Se repite con el corte de la rejilla EVA, con mitades y uniendo los espacios dudosos. Si el corte cambia el veredicto, se dice y baja a «sin decidir».
- **Calibración ya hecha (r41, r42):** detecta el tema en 7 de 8 pares de libros de Celso en cada molde, y en el recetario en uno de los dos moldes. Ninguna falsa alarma en 6 pruebas dentro de un mismo libro.
- **Lo que esta prueba no puede hacer:** (a) el exceso no demuestra mensaje, porque una autocita por secciones y una rejilla de pocas filas también lo dan (E 0,004–0,045); solo refuta la tabla de piezas independientes. (b) Naibbe sobre Celso da E ≈ 0: no distingue Naibbe de una rejilla.

## 2. Rótulos
- Tabla = piezas (corte EVA) de los párrafos de Farmacéutica. Se puntúan los rótulos nuevos de 5–8 signos y, como referencia, las palabras nuevas de los párrafos, siempre con la tabla de otros bifolios y descontando la longitud.
- **Rompen la tabla** si puntúan más bajo que la referencia con p < 0,0125 (dos grupos) con el corte EVA y p < 0,05 con tercios. **Compatibles** si el intervalo del 95 % de la diferencia excluye −0,57 desviaciones en recipientes o −0,36 en plantas. En otro caso, **no concluyente**.
- Se mira también cada columna por separado y sin el prefijo: si solo falla el prefijo, es una costumbre de rótulo y no nombres raros.
- Se compara el % de rótulos nuevos con el que daría la tabla para palabras de 5–8 signos (prueba no ciega).
- **Potencia ya calculada:** 27 frente a unas 250 detecta diferencias de 0,57 desviaciones; 79, de 0,36; 27 frente a 79, de 0,62. Con vocabulario real de otro tema en la misma lengua, la diferencia es de −0,5 a 0 y con n = 27 solo se detecta entre el 2 y el 70 % de las veces. **Por tanto, «compatible con la tabla» no descarta que sean nombres.**
- Recipientes frente a plantas, por recuento: si las tasas verdaderas son 90 % y 60 %, la potencia es del 91 %.

## 3. Duelo
- **Naibbe encadenada:** tablas publicadas, sin tocar, con la baraja. Regla añadida: *si la unión con el signo final anterior resulta rara dentro de palabra, saca otra carta, hasta k veces* (k = 0, 1, 2, 4); opcional: *cada renglón empieza por la primera tabla*. «Rara» se decide con las palabras de la propia cifra, no con el Voynich. Variante «puntero»: el signo final señala qué tabla toca (c = 0,3; 0,6; 1). El mensaje se descifra igual: comprobado.
- No conozco un testimonio del siglo XV de esta regla concreta. Sí son de la época los homófonos a elección; es una hipótesis verosímil, no un hecho.
- **Naibbe con baraja por sección:** la misma, con 6 pesos de tabla por sección ajustados en los pliegos de ajuste.
- Mensajes: latín (Plinio XVI, Celso II, IV, V y VII, un libro por sección) y recetario del siglo XIV en tramos seguidos.
- **Rejilla por secciones:** una tabla por bloque (300 o 1440 filas; se recoloca cada 20 o 200 palabras), con la misma regla (saltar a la fila siguiente, k = 0, 1, 2, 4) y el mismo comienzo de renglón opcional. También la rejilla de tabla única de la sección 13.
- **Listón:** palabras del Voynich barajadas en la variedad, barajadas por sección, y estas últimas con la regla de unión.
- Los parámetros se eligen dentro de cada parte de ajuste (menor desajuste medio) y el texto se genera para la parte de prueba con tablas de las otras dos. Se unen las tres partes y se miden enteras. 8 semillas.
- **Puntuación:** la del protocolo 13 (cumple ≥ 0,75; parcial ≥ 0,4; falla < 0,4), con tolerancia por remuestreo de bifolios y sin las submedidas en las que el Voynich no se distingue de su cero. Se informa con y sin capa de escriba.
- **Pasa la huella 3 o la 7** si «cumple» en la media de 8 semillas y al menos en 6 de ellas.
- **Supera al listón** si su total es mayor que el de las palabras barajadas en al menos el 95 % de 200 remuestreos del Voynich por bifolios. Se compara con las dos versiones sin regla de unión, y el resultado principal es sin capa.
- **Descartado:** el modelo que, con su mejor versión, falla alguna de las huellas 1, 2 o 4, o tres o más de las siete con la capa. Cada modelo se juzga por separado.
- **Circularidad:** rejilla y palabras barajadas reciben las formas del Voynich, y las tablas de Naibbe se diseñaron imitándolo. Las huellas 1, 2 y 4 cuentan poco para los tres; 3, 5 y 7 son las que informan. En la 7, una tabla por sección recibe hecho el cambio: que lo reproduzca muestra que basta con piezas, no que sea la explicación.
