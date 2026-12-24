# Protocolo sellado de la sección 16: ¿tanda de escritura o cambio de contenido?

Sellado antes de calcular ningún hábito en O, Q o S. Para la potencia solo se ha usado cuántos casos hay allí y su composición. Las tasas de A–G y de B sí se han visto.

**Lo que ya se sabía:** las piezas de O–S (sección 15) y resultados generales por variedad y sección de secciones anteriores, incluida Farmacéutica en parte. No es una prueba ciega del todo.

## Grupos
- **E:** Botánica A, mano 1, cuadernos A–G (22 hojas). Es la base.
- **L:** Botánica A, mano 1, cuadernos O y Q (f87, f90, f93, f96; 2 hojas).
- **P:** Farmacéutica A, mano 1, cuadernos O y S (3 hojas).
- **Referencia:** Botánica B y Balnearia (mano 2) y Recetas (mano 3).

## Los cinco hábitos (solo párrafos; código `habitos16.py`)
| Hábito | Caso | Suceso | Se descuenta |
|---|---|---|---|
| Espacios dudosos | espacio entre dos palabras, no partido por dibujo | marcado con coma | signo final e inicial de la unión |
| `-m` al cierre | última palabra de renglones de 3 o más | acaba en `m` | — |
| Horcas en primera línea | palabra de primera línea de párrafo | contiene `p`, `f`, `cph` o `cfh` | si abre el párrafo |
| `d-` inicial | palabra cuya raíz existe con y sin `d-`, no inicial de renglón, sin espacios dudosos al lado | lleva `d-` | signo final anterior y raíz |
| Signos raros | palabra | código `@`, ligadura `{}`, apóstrofo o `b g j u v x z` | — |

delta = cambio respecto a lo esperado en E, en logaritmo de la razón. El error incluye el muestreo y la diferencia normal entre hojas de A–G.

## Decisión
«Bloque» = L y P juntos, ponderados por precisión.

- **Tanda de escritura distinta** (o submano; esta prueba no las separa). Tienen que darse las cuatro:
  1. Los cinco hábitos en conjunto difieren en L (p < 0,05).
  2. Al menos 2 hábitos cambian en el bloque (Holm < 0,05), con el mismo signo en L y P, y |z| ≥ 1,28 en P.
  3. Al menos uno de ellos cambia por sí solo en L (|z| > 1,96).
  4. Al menos uno de ellos no depende del juicio del transcriptor (`-m`, horcas o `d-`).
- **Apoya cambio de contenido.** Tienen que darse las tres:
  1. L no difiere en conjunto (p ≥ 0,05) ni en ningún hábito suelto.
  2. Ningún hábito cambia en el bloque.
  3. Al menos 4 de 5 son iguales en el bloque: el intervalo del 90 % cabe entre la mitad y el doble (±ln 2).
- **Inconcluyente:** todo lo demás. Se informa de qué condición falla.

**Límite de lógica, dicho de antemano:** que los hábitos no cambien no prueba que haya contenido. También encaja con un cambio de ortografía o de tabla sin cambio de hábitos.

## Potencia (`r55.txt`)
- Si los cinco hábitos se doblan o se quedan en la mitad: «tanda» el 90 %. Con un factor 1,5: el 29 %. Si solo cambian dos: el 35 %.
- Si cambian como de A–G a Botánica B: el 83 %. **Con la mitad de ese cambio, el 12 %.** Las piezas de L están al 38 % de ese camino, así que un resultado inconcluyente es muy posible.
- Si nada cambia: «contenido» el 51 %, «tanda» 0 %.
- Control real: 231 parejas de hojas de A–G dan p < 0,05 el 6,9 % de las veces.

## Sensibilidades (si una cambia el veredicto, se dice)
Quitar O1 o Q1; quitar la primera palabra del párrafo en horcas; `d-` solo con raíces en `a`; raros sin ligaduras; raros solo ligaduras; quitar folios desplegables de L (f90).

## Secundarias, descriptivas
`-m` en interior y ante dibujo; horcas fuera de la primera línea; pendiente de la regla de `d-`; tipos de signo raro; distancia de L a P frente a L a E en hábitos; nota de piezas sin `d-` ni finales de renglón.

## Punto alto del cuaderno G
Es f51 (0,58; ya visto en la sección 15). Se mide si sus hábitos, y los de su hoja, van en la dirección del bloque, con el puesto entre los folios de A–G. Con 171 palabras no puede confirmar nada.

## Rasgos físicos (descriptivo, sin imágenes nuevas)
Mano 1: 1r, 1v, 8r, 21v, 56r frente a 99r, 99v. Proporción ancho/alto de signo, espacio medio entre palabras, separación entre signos y `y|k` frente a `y|o`. 99r y 99v son las dos caras de un mismo folio y no permiten ninguna prueba.

## Qué tipo de cambio mueve solo las piezas (exploratorio)
Sobre textos de base se aplican cambios de distinto tipo y se miden en el plano de la sección 14: pesos de piezas, reglas de ortografía por posición, mezcla con Currier B, relevo de palabras enteras, tema (Celso) y ortografía cambiada en Celso.
