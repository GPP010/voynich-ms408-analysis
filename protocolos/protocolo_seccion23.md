# Protocolo sellado, sección 23: ¿depende el enlace del ancho del hueco?

Sellado **antes** de cruzar ninguna fuerza de enlace con ningún ancho. No se descarga ninguna imagen.

## Lo que ya se sabía al sellar
- El enlace: 1,41 con espacio dudoso, 1,01 con espacio seguro, 0,28 a través de un dibujo, 0,01 entre renglones (sección 22).
- El ancho depende de las dos letras vecinas, y uniones habituales como `y|k`, `y|q` e `y|l` son estrechas (secciones 11 y 12). **Eso ya insinúa una caída aparente** y por eso hay una pregunta aparte sobre la causa.
- Los anchos solos, sin enlace: por cuartil, 0,94 / 1,20 / 1,43 / 1,80 anchos de signo.

## Datos
20 folios (14 pliegos), 5012 espacios medidos con lectura clara, 4582 seguros. La tabla de preferencias entre final y comienzo se aprende en **otros pliegos** del libro, igual que en la sección 22.

## Medida
Fuerza del enlace (1 = la normal dentro del renglón, 0 = ninguna): si las parejas casan mejor como están que intercambiadas con otras del **mismo folio y el mismo tramo de ancho**. Al comparar dentro del tramo, que una letra vaya siempre en huecos estrechos no crea enlace.

Tres varas para el ancho, en cuartiles dentro de folio:
1. **Bruto.**
2. **Limpio (decide):** sin folio, letra anterior ni letra siguiente.
3. **Soltura del renglón:** ancho medio de los demás huecos del renglón, sin la pareja exacta. Es el único control completo de la pareja, porque no usa el hueco juzgado. **No se puede controlar la pareja exacta en el propio hueco:** el enlace *es* qué parejas salen, y al igualarlas desaparece por construcción.

## Criterios
**Pregunta 1, forma** (solo espacios seguros, todo junto):
- **CAÍDA CON EL HUECO:** pendiente limpia con el IC 95 % entero bajo cero, cociente muy ancho/estrecho < 0,8 y su IC < 1, pendiente bruta negativa, y las parejas preferidas más estrechas también al remuestrear parejas.
- **SOLO CORTE:** el cociente muy ancho/estrecho tiene el IC 95 % entero por encima de 0,6.
- **NO CONCLUYENTE:** lo demás.

**Pregunta 2, causa:** una caída puede venir de que la distancia debilita el enlace, o de que las parejas habituales se escriben más juntas. Pendiente con la soltura del renglón:
- **LA DISTANCIA ACTÚA:** IC 95 % entero bajo cero.
- **LA DISTANCIA NO ACTÚA:** IC 95 % entero por encima de −0,45.
- **CAUSA SIN DECIDIR:** lo demás.

**Controles**
- Dudoso frente a seguro de ancho parecido: hay diferencia propia si el IC 95 % excluye el cero.
- `qo-` tras `-y`, en B: misma regla de forma, sin el requisito de las parejas (es una sola).
- `o-` ante horca, en B: de las palabras en `o-`, cuántas llevan horca, por cuartil de ancho. DEPENDE si baja con el hueco al menos un tercio de lo que baja al empezar renglón y el IC excluye el cero; NO DEPENDE si el IC excluye esa bajada; si no, NO CONCLUYENTE.

A, B y las manos por separado solo informan. Intervalos: remuestreo de pliegos dentro de variedad.

## Potencia (48 textos inventados por caso, `r109.txt`)

| Verdad inventada | CAÍDA | SOLO CORTE | Causa acertada |
|---|---|---|---|
| Sin efecto del hueco | 1 | 47 | — |
| Media caída (−0,35 por ancho de signo) | 39 | 9 | 1 de 48 |
| Caída que explicaría dudoso → seguro (−0,7) | 48 | 0 | 8 de 48 |
| Parejas preferidas más juntas, media / entera | 42 / 48 | 6 / 0 | 1 / 1 de 48 |

- **La forma se puede decidir.** Una caída pequeña puede pasar por SOLO CORTE 1 de cada 5 veces.
- **La causa casi seguro que no:** los renglones de un folio apenas se diferencian en soltura (0,09 anchos de signo).
- `qo-` tras `-y`: 21 de 24 aciertos sin efecto y 22 de 24 con él. `o-` ante horca: error típico de 4 puntos. Dudoso frente a seguro: error típico de 0,12.
- **Alcance:** los espacios normales van de 0,9 a 1,8 anchos de signo. Un dibujo mide 6 de mediana. Nada de aquí mide huecos normales tan anchos.

Las causas posibles de los fallos en Currier A y las condiciones de la cifra no llevan criterio: son un repaso de medidas ya selladas en secciones anteriores.
