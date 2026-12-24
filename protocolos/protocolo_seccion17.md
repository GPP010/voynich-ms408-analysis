# Protocolo sellado de la sección 17: ¿una sola escala de A a B?

Sellado antes de relacionar las piezas con `d-`, `-m`, `-edy` u `-ol` por hoja.

**Lo que ya se había visto:**
- Las posiciones de las hojas en el eje de piezas (`r60.txt`), necesarias para la potencia: A–G en torno a 0, O–S en 0,5, f58 en 0,7 y B entre 0,7 y 1,3.
- Las tasas de `d-` y `-m` por grupo y la `d-` de cada hoja de A–G (sección 16). Por eso la prueba principal compara hojas **dentro** de cada bloque, donde solo A–G se conoce en parte.

## Datos
- Unidad: hoja × mano × variedad, párrafos, 140 palabras o más: 49 hojas (28 de A, 21 de B).
- Bloques: A–G; O–S; f58 (mano 3, A); Botánica B de manos 2, 3 y 5; Balnearia; Recetas; solo texto.
- **Partición:** en cada hoja, la mitad de los renglones al azar (X) construye el eje y la otra mitad (Y) mide los hábitos. 100 particiones con semilla 17; el resultado es la media y se informa también de la primera sola.
- **Eje:** piezas en tercios, sin la `d-` inicial y sin la primera ni la última palabra del renglón. 0 = media de la Botánica A–G, 1 = media de B. La propia hoja nunca define los polos. O–S y f58 tampoco.
- **Hábitos en Y:** `d-` (descontando final anterior y raíz) y `-m` al cierre. Secundarios: `-edy` y `-ol`, con un eje que no usa esas palabras.

## Métrica
**R** = pendiente del hábito sobre el eje dentro de los grupos, dividida por la que hay entre A–G y B. Corrige el ruido del eje. R = 1: la escala funciona igual dentro que entre variedades. R = 0: dentro no ordena nada. Valor p por permutación de hojas dentro del grupo (una cola); intervalo del 90 % por remuestreo de hojas.

## Decisión (en este orden)
1. **Varios ejes:** el segundo eje (dirección A–G → O–S sin la parte que va hacia B) predice `d-` o `-m` una vez descontada la escala, con p < 0,025.
2. **Continuo único:** `d-` dentro de bloques con p < 0,05 y R ≥ 0,5; R > 0 tanto en los bloques de A como en los de B; y `-m` no va en contra (techo del intervalo por encima de 0).
3. **Estados discretos:** `d-` dentro de bloques con p ≥ 0,05 y techo del intervalo de R por debajo de 0,5.
4. **Sin decidir:** todo lo demás.

## Potencia (`r60.txt`, sucesos simulados)
- `d-` dentro de bloques: detecta una escala única el 83 % de las veces y se equivoca el 3 % si hay estados. Si hay estados, llega a demostrarlo el 43 %.
- Solo dentro de A–G: 53 %.
- `-m`: 19 %. **No puede confirmar nada por sí sola.**
- Segundo eje: 47 % con un efecto fuerte. Da falsa alarma el 2–9 % de las veces.
- **Dentro de A o de B sin separar bloques, la prueba no distingue escala de estados:** con estados saldría significativa el 97 % y el 61 % de las veces. Se informa, pero no decide.

## Estratos que se informan
Todo; A; A–G; O–S; B; bloques de A; bloques de B; manos 1, 2 y 3; Recetas; Balnearia.

## Sensibilidades
Sin G3; sin O–S; otros cortes (mitades y rejilla EVA); sin primeras líneas de párrafo; polo B solo con Botánica B; quitar cada hoja una a una.

## Perillas (parte 2)
Además del segundo eje: componentes principales validados en la otra mitad de los renglones, y correlación parcial de `d-` y `-m`.

## Ortografía en latín (exploratorio)
Parejas y tríos de hábitos gráficos realistas con la proporción cambiada entre tandas: cuántos llegan a 0,13 bits en piezas y con qué exceso de palabra entera.
