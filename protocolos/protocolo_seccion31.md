# Protocolo sellado, sección 31: tres palabras seguidas

Sellado **antes** de la prueba de detección definitiva y sin haber mirado el resultado en el Voynich. Del Voynich solo he contado cuántos tríos se pueden usar (`r176.txt`).

## La pregunta
En tres palabras seguidas a b c del mismo renglón, ¿ayuda a a predecir c, de la mano 2 (Balnearia) a la mano 3 (Estrellas) y al revés, **por encima de lo que ya explican las parejas**?

- **Azar:** la tercera palabra se baraja entre los tríos de la misma hoja que comparten la segunda. Las parejas a-b y b-c quedan intactas. Solo cuentan los tríos cuya segunda palabra se repite en su hoja.
- **Fuera** los tríos en que a y c se parecen, como en la sección 29.
- **Medida:** se aprende en una mano cuánto sobra cada trío entero y se cuenta cuántos bits gana al predecir la otra.
- **Detecta** si p ≤ 0,05 sumando los dos sentidos y la ganancia es positiva en los dos.

## Cómo se eligió
Con 62 textos de control he probado siete variantes (`r177.txt`). Esta es de las que más detectan en los dos textos cifrados, con ningún falso positivo en 26 textos sin orden que encontrar. La elección no ha usado el Voynich.

## La puerta
Textos nuevos, sin latín repetido y del tamaño del Voynich: 20 de S2 y 20 de Celso cifrado (Naibbe).

- **Se abre** si detecta al menos 16 de 20 **en cada uno**. Entonces se ejecuta una vez en el Voynich.
- **No se abre** en cualquier otro caso. Entonces **no se ejecuta en el Voynich**, y la pregunta consta como no medible con este texto.

Aparte, y sin efecto en la decisión, se repite con 2 y 4 veces más texto y la misma clave, para saber cuánto haría falta.

**Mi predicción:** no se abre. En los ensayos detecta 5 de 10 en S2 y 4 de 10 en Naibbe.
