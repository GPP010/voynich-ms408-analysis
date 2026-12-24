# Protocolo de la sección 13: cuatro familias frente a las 7 huellas

Escrito antes de generar ningún modelo y antes de medir los pliegos reservados. Ya conocía todo el manuscrito por las secciones 1–12: la reserva evita ajustar parámetros a los datos de prueba, no garantiza que las huellas se eligieran a ciegas.

Lo ya visto al escribir esto: las métricas sobre los pliegos de ajuste y sobre los textos claros. Cambié una métrica en esa fase («signo optativo») porque era inestable.

## Datos
- ZL3b sin cortes por dibujo, párrafos (unidad P), secciones H, P, B y S, A y B por separado. Dudosos = espacio, pero no cuentan en las medidas de unión. Sensibilidad: dudosos unidos.
- Reserva: `analisis/reserva13.json`, 16 bifolios (semilla 1313): A 3686 palabras, B 7590.
- Cada modelo rellena el molde de renglones de los pliegos medidos (mismas páginas y palabras por renglón), para igualar tamaños. 5 semillas por modelo.
- Textos claros: latín, Plinio XVI (árboles) y Celso V para A; Celso II y VII y César para B. Italiano, Libro della cucina (s. XIV) y Dante.

## Huellas
| | Submedidas | Punto cero |
|---|---|---|
| 1 | h2 con espacio; rigidez signo-posición | mediana de los textos claros |
| 2 | % de incertidumbre del espacio eliminada (3+3 signos); rho uniones fuera/dentro | mediana de los textos claros |
| 3 | bits netos final→inicio de la siguiente; bits netos primer signo ~ comienzo de renglón | mediana de textos claros; 0 |
| 4 | masa de pares internos prohibidos (observado < 10 % de lo esperado) | mediana de los textos claros |
| 5 | bits netos signo final ~ cierre de renglón; log2 del signo más favorecido al cierre | 0; mediana de textos claros |
| 6 | rho de reglas internas A/B; log2(divergencia de terminaciones A/B ÷ entre mitades) | 0; 0 |
| 7 | exceso relativo de parecido de vocabulario entre páginas de la misma sección (bifolios distintos, 60 palabras) | 0 |

La `d-` de `daiin`/`aiin` se informa aparte y solo en los modelos que escriben en EVA.

## Veredicto
- V = valor en la reserva; p = (modelo − cero)/(V − cero). Tolerancia = máx(1,96·error típico por remuestreo de páginas de ajuste al tamaño de la reserva; 0,15·|V − cero|).
- Submedida: 1 si |modelo − V| ≤ tolerancia; 0,5 si 0,5 ≤ p ≤ 1,5; 0 en otro caso. En 5, 6 (divergencia) y 7 pasarse no penaliza: p ≥ 1 vale 1.
- Huella: media de submedidas en A y B. **Cumple** ≥ 0,75; **parcial** ≥ 0,4; **falla** < 0,4.
- Validación: el Voynich de ajuste, medido como un modelo más, debe cumplir. Si no cumple una huella, esa huella se declara poco fiable.
- **Familia eliminada:** su mejor variante falla alguna huella del núcleo (1, 2 o 4), o falla 3 o más de las 7 aun con la capa de escriba.
- **Circularidad:** los modelos hechos con trozos del Voynich reciben 1, 2 y 4 regaladas. Se marcan y se comparan por 3, 5, 6 y 7.

## Modelos y qué se ajusta (solo con pliegos de ajuste)
- **A.** A1: Naibbe con las tablas originales de Greshko (hechas mirando Voynich B; variedad A = otros pesos de baraja). A2: verbosa de 1–2 letras con tablas al azar, sin Voynich (homófonos 2, 4 o 6). A3: tipo Naibbe con trozos de los pliegos de ajuste, por variedad.
- **B.** Sílabas; reglas activables: signo inicial/final distinto, fusión de grupos frecuentes en un signo, homófonos por posición.
- **C.** Sin vocales; homófonos 1–3, libres o por posición; abreviaturas sí/no; vocal inicial marcada o no.
- **D.** D1: salida original de Timm. D2: autocita propia (distancia de copia, tasa de cambio). D3: rejilla sobre tabla de prefijo-medio-sufijo.
- Se elige la variante con menor media de mín(|p − 1|, 1).
- **Capa de escriba**, igual para todos: signo especial al cerrar renglón y signo inicial optativo según el final anterior y al abrir renglón, con las tasas de los pliegos de ajuste. Se informa con y sin ella: lo que solo arregla la capa no distingue familias.
- Anclas: texto claro, cadena de Markov de orden 2 entrenada con los pliegos de ajuste, y Voynich con las palabras barajadas dentro de la variedad.

## Prueba inversa
Agrupar palabras del Voynich en pares, tríos y por espacios dudosos. Medidas: entropía por signo, longitud media y desviación, tipos/palabras, y estabilidad entre mitades (% de palabras de una mitad ya vistas en la otra). Más dos específicas de una cifra: repetición de secuencias de 2 y 3 palabras y bits entre palabras vecinas, frente a barajar el renglón. Control positivo: Naibbe auténtica sobre Plinio, con el mismo tamaño. Control nulo: Voynich barajado.
