# Protocolo sellado, sección 28, parte 2: ¿queda algo que S1 no explique?

Sellado **antes** de medir el Voynich en las mitades de prueba con esta pregunta. No se descarga nada. La parte 1 (radiografía de las rimas) tiene su propio [protocolo](protocolo_seccion28a.md), sellado antes.

**Qué no es ciego.** La sección 27 ya vio, después de su sello, que las parejas *sin parecido* del Voynich se repiten algo más que en S1 (+0,18 en A y +0,30 en B, frente a 0,00 y +0,08), y que su orden propio queda 1,6 y 2,0 desviaciones por encima. Por eso un resultado positivo aquí **no sería un descubrimiento independiente**: solo diría que sobrevive a las rimas, las partidas y la memoria suave.

## Qué se añade a los dos modelos
Lo mismo en S1 y en S2, con la misma bolsa de palabras, las mismas mitades y los mismos números aprendidos que en la sección 27.
- **Rimas:** a veces la palabra se elige entre las que acaban como una anterior del mismo renglón, casi siempre la última o la penúltima. En S2 el mensaje sigue mandando: el escriba busca un homófono que rime. Se borra al saltar de renglón, porque la radiografía dio SE CORTA en los cinco bloques.
- **Palabras partidas:** una palabra que se puede partir en dos trozos que existen sueltos se escribe a veces con un espacio dentro (`s aiin`).
- **Memoria suave:** repetir o variar un signo mira hasta 5 palabras atrás, no solo 1 o 2.

## Presupuesto igual

| | S1 | S2 |
|---|---|---|
| Mandos por variedad y mitad | 6 | los mismos 6 |
| Candidatos y textos por ajuste | 192 y 640 | 192 y 640 |
| Criterio | 8 cifras de la mitad de ajuste | las mismas |
| Aparte | nada | la clave, que no se ajusta al Voynich |

**El ajuste no ve la pregunta.** Las 8 cifras son: agrupación en la página; iguales, a un signo y rimas, a 1–2 y a 3–5 palabras; y partidas. Ninguna mira el orden ni las parejas repetidas. Mandos en `r154.txt`.

**Tres ajustes desechados antes del sello,** iguales para los dos modelos. En el primero, la rima y la repetición compartían alcance, y S2 quedaba mal ajustado. En el segundo, en una mitad de B, los dos partían una de cada cuatro palabras, algo increíble si los espacios débiles son un 6–8 %; acoté ese rango. En el tercero, el criterio contaba como «a un signo» también las palabras cortas, que los modelos no varían, y les hacía variar demasiado las largas.

## La pregunta
**Palabras sin parecido:** no comparten los dos últimos signos ni los dos primeros, y no están a uno ni a dos signos de distancia. Se quitan las parejas que juntas forman una palabra del texto y los trozos de un signo.
- **Parejas repetidas:** cuántas veces se repite una pareja de vecinas, frente a lo esperado por las palabras de la página y el enlace entre signos.
- **Orden propio:** lo mismo, menos lo que se repite en el orden contrario. Es lo que más distingue un mensaje.
- **A las dos se les resta lo que da el propio texto barajado** dentro de cada página (media de 6). Al calibrar vi que la medida tiene un sesgo de −0,3 a −0,5 que depende del vocabulario. Así, 0 significa «ni más ni menos que por azar».

**Decisión.** Se compara el Voynich con 48 textos de S1, y se juntan A y B (suma de las dos desviaciones dividida entre √2). Una medida *queda por encima* si la cifra conjunta pasa de 1,96 y A y B van en el mismo sentido.

| Resultado | Condición |
|---|---|
| **SEÑAL** | orden y parejas quedan por encima de S1 |
| SOLO ORDEN / SOLO PAREJAS | solo una de las dos |
| **NADA** | ninguna |

- **Firme** si, además, las dos medidas van en el mismo sentido en A y en B y pasan de 1,64 de otras dos maneras: con la definición estricta (tampoco comparten el primer signo ni el último) y sin restar el texto barajado.
- **Tres controles más, sellados, que matizan:** sin la primera ni la última palabra del renglón, por si el orden viene de los márgenes; descontando el enlace de dos signos con dos, por si viene de la ortografía; e igualando lo esperado palabra a palabra, por si las rimas o las partidas quitan sitio.
- **SEÑAL no significa mensaje.** Significa que S1 no basta. También daría SEÑAL una costumbre sin mensaje que S1 no conoce, como fórmulas fijas.
- **NADA no significa que no haya mensaje.** Significa que estas medidas no lo necesitan.

**S1 lo explica prácticamente todo** solo si sale NADA **y** S1 aguanta la regla de caída de la sección 27 con las 8 cifras, con parejas sin partidas y en bruto.

## Memoria suave
Queda **arreglada** si la curva del Voynich, a 1–2 y a 3–5 palabras, cae dentro de la banda del 95 % del modelo, en A y en B.

## Lo que se informa sin que decida
- **Las 9 pruebas locales** con el libro entero. **Con el tercer ajuste, ya desechado, las puntué antes de sellar,** por descuido: S1 7,69 y S2 6,42. Dentro de la sección 27 daban 8,27 y 6,58. No he usado esas notas para cambiar nada: el cambio posterior del criterio salió de comparar la cifra «a un signo» de los textos de S1 con la que la sección 27 ya había publicado del Voynich.
- **Las parejas con parecido,** que las rimas y las variaciones deberían explicar.
- **S2, S2 desordenado, Celso y el recetario** en el mismo gráfico, con qué parte del camino de S1 a S2 recorre el Voynich.

## Fiabilidad de la regla
Con textos de los propios modelos (`r155.txt`; en S1, cada texto fuera de su banda):

| Textos | Orden propio A / B | Parejas A / B | Qué dice la regla |
|---|---|---|---|
| S1, sin mensaje (48) | 0,00 / −0,06 | −0,02 / −0,08 | NADA 46, solo una de las dos 2, SEÑAL 0 |
| S2, con mensaje (48) | +0,59 / +0,54 | +0,75 / +0,64 | SEÑAL 48 |
| S2 desordenado en el renglón (24) | −0,08 / −0,09 | +0,06 / +0,04 | NADA 19, SOLO PAREJAS 5 |
| Celso en claro (12) | +2,43 / +2,50 | +2,06 / +2,05 | SEÑAL 12 |
| Recetario en claro (12) | +3,59 / +3,35 | +3,47 / +3,42 | SEÑAL 12 |
| Autocopia de Timm, sin mensaje (12) | +0,22 / +0,02 | +0,10 / −0,01 | NADA 9, SEÑAL 1, solo una 2 |

- **Aviso:** la autocopia, sin mensaje, da SEÑAL en 1 de 12. Confirma que SEÑAL no equivale a mensaje.
- **S2 sigue siendo una cifra de verdad.** Si se sabe qué trozos van juntos, se descifra sin errores en 140 de 192 textos, y en los 140 donde no falta ninguna letra. Si no se sabe, se lee bien el 75 % de los renglones.
- **La memoria suave ya se ve corta en la calibración:** S1 repite de más las palabras no muy frecuentes a 1–2 palabras (×5,3 y ×6,4).

**Mi predicción:** el Voynich queda algo por encima de S1 y muy por debajo de S2. No sé si pasará el corte.
