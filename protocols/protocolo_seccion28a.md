# Protocolo sellado, sección 28, parte 1: radiografía de las rimas

Sellado **antes** de medir las rimas del Voynich con esta medida. No se descarga nada.

**Qué no es ciego.** En la sección 27 vi que las *parejas repetidas* con el mismo final sobran en el Voynich. Aquí se mide otra cosa, más general: **todas** las parejas de vecinas, se repitan o no.

- **Rima:** dos palabras distintas, a más de un signo de distancia, con los mismos dos últimos signos (transcripción compacta: `ch`, `sh` y los `t`/`k` con banco cuentan como un signo).
- **No cuentan** las parejas que juntas forman una palabra del texto, porque pueden ser palabras partidas.
- **Esperado:** lo que riman las palabras de la misma página que están en renglones distintos y en los mismos sitios (primera, media o última del renglón). Así, una página con muchas palabras en `-dy` o unos finales de renglón propios no fabrican rimas.
- **Dentro del renglón:** vecinas a 1 palabra. **Al saltar:** última de un renglón y primera del siguiente, en el mismo párrafo.
- **Intervalos:** 2000 remuestreos de hojas dentro de cada bloque.

**Regla, en A y en B por separado:**

| Resultado | Condición (intervalos del 95 %) |
|---|---|
| SIN RIMA DENTRO | dentro del renglón no supera a 0 |
| SE CORTA | dentro supera a 0, el salto no, y la diferencia supera a 0 |
| BAJA PERO AGUANTA | dentro y salto superan a 0, y la diferencia también |
| AGUANTA | dentro y salto superan a 0, y la diferencia no |
| NO SE DECIDE | dentro supera a 0, y ni el salto ni la diferencia se separan de 0 |

**Qué significaría:** SE CORTA apunta a eco o memoria de escritura; AGUANTA, a algo que no depende del renglón, como la concordancia. Ninguna de las dos lo demuestra: un copista también puede hacer eco de la última palabra al cambiar de renglón, y así lo hace la autocopia de Timm.

**Además, sin decidir nada:** por bloque (mano y sección), B menos A, misma mano con distinta sección, y las rimas a 1–6 palabras.

**Controles ya medidos** (8 textos cada uno, `r152.txt`): S1 y S2 de la sección 27 dan entre 0,00 y +0,05, como deben. El latín en claro da +0,43 a +0,52 dentro y +0,43 a +0,55 al saltar: la concordancia real cruza el renglón. Para el latín la regla dice AGUANTA en 22 de 32 textos, SE CORTA en 3 y NO SE DECIDE en 7. Para los modelos sin rimas dice SE CORTA en 2 de 32.
