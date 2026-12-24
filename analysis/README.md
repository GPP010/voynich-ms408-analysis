# Guide to the code

The study was carried out in Spanish, so file names, identifiers, comments and the printed outputs (`r*.txt`) are in Spanish. They are kept as they were written because many are sealed by SHA-256: translating them would break the seals. This guide gives what is needed to read them. The conclusions, in English, are in [`../REPORT.md`](../REPORT.md).

## Running

Run scripts from inside this folder, e.g. `python3 -B regla32.py igual`. Dependencies are in [`../requirements.txt`](../requirements.txt). The order of the runs for each section is given in the "Reproducing" part of the report.

## File names

A number in a name is normally the section or the run it belongs to.

| Prefix | Meaning |
|---|---|
| `a` | early analyses (first sections) |
| `corre` | main run of a section |
| `explora` | exploratory analysis, not preregistered |
| `ajusta` | parameter fitting |
| `calibra` | calibration of a test on controls |
| `potencia` | statistical power |
| `robusto` | robustness checks |
| `comprueba`, `repasa` | verification of earlier results |
| `post`, `falsas` | checks after the seal; false alarms |
| `img_` | measurements on the page images |
| `figura` | figures |
| `r…txt` | printed output of a run |

## Glossary

| Spanish | English | Spanish | English |
|---|---|---|---|
| hoja, folio | leaf, folio | mano | scribal hand |
| renglón | line of text | palabra | word |
| signo | glyph | piezas | word pieces (the generator of that name) |
| pareja | word pair | hueco | gap |
| comienzo, inicio | start | cierre | closing, ending |
| enlace | link between words | regla | rule |
| vecino | neighbor | familia | word family |
| sentido | direction | sello, sellado | seal, sealed |
| prueba | test | ajuste | fit |
| veredicto | verdict | barajado | shuffled |
| molde | page layout template | recetario | recipe book |
| Celso | Celsus | autocopia | self-copying |
| Botánica | Herbal | Farmacéutica | Pharmaceutical |
| Balnearia | Balneological | Estrellas | Stars |

## Figures

The `figura*.py` and `img_*.py` scripts draw their labels in Spanish. [`english_figures.py`](english_figures.py) runs them unchanged and translates the labels with [`figure_labels_en.json`](figure_labels_en.json); the PNG files in `../figures/` were made that way. Running a figure script directly gives the Spanish version.

| Section | Figure | Drawn by |
|---|---|---|
| 9 | [`recortes_huecos.png`](../figures/recortes_huecos.png) | `img_posterior.py` |
| 10 | [`huecos_por_pareja.png`](../figures/huecos_por_pareja.png) | `img_figura.py` |
| 11 | [`contrastes_letra_siguiente.png`](../figures/contrastes_letra_siguiente.png) | `img_figura30.py` |
| 11 | [`recortes_letra_siguiente.png`](../figures/recortes_letra_siguiente.png) | `img_recortes30.py` |
| 12 | [`mapa_y_letra_siguiente.png`](../figures/mapa_y_letra_siguiente.png) | `img_figura33.py` |
| 12 | [`recortes_horcas_lk.png`](../figures/recortes_horcas_lk.png) | `img_recortes33.py` |
| 13 | [`huellas_modelos.png`](../figures/huellas_modelos.png) | `figura13.py` |
| 14 | [`duelo_huellas.png`](../figures/duelo_huellas.png) | `figura14.py` |
| 14 | [`piezas_o_palabras.png`](../figures/piezas_o_palabras.png) | `figura14.py` |
| 15 | [`deriva_o_salto.png`](../figures/deriva_o_salto.png) | `figura15.py` |
| 15 | [`piezas_o_palabras_15.png`](../figures/piezas_o_palabras_15.png) | `figura15.py` |
| 16 | [`habitos_tanda.png`](../figures/habitos_tanda.png) | `figura16.py` |
| 16 | [`que_mueve_piezas.png`](../figures/que_mueve_piezas.png) | `figura16.py` |
| 17 | [`escala_ab.png`](../figures/escala_ab.png) | `figura17.py` |
| 17 | [`escala_habitos.png`](../figures/escala_habitos.png) | `figura17.py` |
| 18 | [`cierre_balnearia.png`](../figures/cierre_balnearia.png) | `figura18.py` |
| 18 | [`terminaciones_f58.png`](../figures/terminaciones_f58.png) | `figura18.py` |
| 19 | [`duelo_reglas.png`](../figures/duelo_reglas.png) | `figura19.py` |
| 19 | [`plano_reglas.png`](../figures/plano_reglas.png) | `figura19.py` |
| 19 | [`regla_cierre.png`](../figures/regla_cierre.png) | `figura19.py` |
| 20 | [`duelo_margenes.png`](../figures/duelo_margenes.png) | `figura20.py` |
| 20 | [`margen_y_dibujo.png`](../figures/margen_y_dibujo.png) | `figura20.py` |
| 20 | [`puntos_y_parametros.png`](../figures/puntos_y_parametros.png) | `figura20.py` |
| 20 | [`regla_inicio.png`](../figures/regla_inicio.png) | `figura20.py` |
| 21 | [`duelo_regla_ampliada.png`](../figures/duelo_regla_ampliada.png) | `figura21.py` |
| 21 | [`palabras_nuevas.png`](../figures/palabras_nuevas.png) | `figura21.py` |
| 21 | [`y_por_o.png`](../figures/y_por_o.png) | `figura21.py` |
| 21 | [`zonas_virgenes.png`](../figures/zonas_virgenes.png) | `figura21.py` |
| 22 | [`duelo_enlace.png`](../figures/duelo_enlace.png) | `figura22.py` |
| 22 | [`enlace_renglones.png`](../figures/enlace_renglones.png) | `figura22.py` |
| 22 | [`hueco_comienzo_b.png`](../figures/hueco_comienzo_b.png) | `figura22.py` |
| 22 | [`que_cierra_m.png`](../figures/que_cierra_m.png) | `figura22.py` |
| 23 | [`enlace_y_hueco.png`](../figures/enlace_y_hueco.png) | `figura23.py` |
| 24 | [`tres_reglas_y_desempate.png`](../figures/tres_reglas_y_desempate.png) | `figura24.py` |
| 25 | [`distancia_repeticiones.png`](../figures/distancia_repeticiones.png) | `figura25.py` |
| 25 | [`mapa_largo_alcance.png`](../figures/mapa_largo_alcance.png) | `figura25.py` |
| 26 | [`orden_parejas.png`](../figures/orden_parejas.png) | `figura26.py` |
| 26 | [`pico_desglose.png`](../figures/pico_desglose.png) | `figura26.py` |
| 26 | [`plantas_repetidas.png`](../figures/plantas_repetidas.png) | `figura26.py` |
| 27 | [`duelo_claves.png`](../figures/duelo_claves.png) | `figura27.py` |
| 27 | [`duelo_distancia.png`](../figures/duelo_distancia.png) | `figura27.py` |
| 27 | [`duelo_mapa.png`](../figures/duelo_mapa.png) | `figura27.py` |
| 28 | [`memoria_suave.png`](../figures/memoria_suave.png) | `figura28b.py` |
| 28 | [`pregunta_sin_parecido.png`](../figures/pregunta_sin_parecido.png) | `figura28b.py` |
| 28 | [`rimas_salto.png`](../figures/rimas_salto.png) | `figura28a.py` |
| 29 | [`manos_cruzadas.png`](../figures/manos_cruzadas.png) | `figura29.py` |
| 30 | [`texto_y_dibujos.png`](../figures/texto_y_dibujos.png) | `figura30.py` |
| 31 | [`tres_palabras.png`](../figures/tres_palabras.png) | `figura31.py` |

The four `en_*.png` files are the summary figures shown in the main README.
