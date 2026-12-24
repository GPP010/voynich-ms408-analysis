# Preregistration 2: Does Space Width Depend on the Following Letter?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/prerregistro_letra_siguiente.md`).*

Written before downloading or opening the images of the 12 new folios. I already knew the full transcription, its counts, and the results from the 8 previously measured folios (sections 9 and 10), from which this hypothesis derives. This file is not modified afterwards: any changes are recorded as "Deviations" in the report.

## 1. Hypothesis

**H12:** before `a`, `k`, and `l`, the space is narrower than before `o`, given the same preceding letter, and not merely because of stroke shape.

Prediction from the 8 already-measured folios (certain spaces, mean glyph widths; not new data):

| Difference | Full body (D_min) | Central band (D_nuc) |
|---|---|---|
| `y\|k` − `y\|o` | −0.52 | −0.56 |
| `y\|l` − `y\|o` | −0.31 | −0.24 |
| `y\|a` − `y\|o` | −0.40 | −0.21 |
| `n\|a` − `n\|o` | −0.28 | −0.27 |
| `o\|l` − `y,r,l\|l` | −0.34 | −0.40 |

## 2. Sample

| Var. | Folios (hand) and Yale ID |
|---|---|
| A | 58r (3) 1006188; 1r (1) 1006076; 56r (1) 1006184; 8r (1) 1006090; 21v (1) 1006115; 99v (1) 1006247 |
| B | 76r (2) 1006210; 75r (2) 1006208; 104r (3) 1006256; 108r (3) 1006264; 111r (3) 1006266; 48v (5) 1006169 |

Paragraph text from ZL3b. No folios are added, replaced, or substituted. The 8 earlier folios do not enter any primary contrast.

### Exclusion of 1r (and of any other folio)

A folio is excluded in full if it meets **at least one** of the following conditions, checked before computing any gap by category:

1. Fewer than 80% of its lines can be traced and matched to the transcription (on 1r, fewer than 23 of 28).
2. In a review of 24 randomly sampled junctions from that folio, without the category label shown, more than 15% (4 or more) have a misplaced mark or indistinguishable strokes.
3. More than one-third of its line segments fall in the worst-fitting 5% of the entire batch.

Condition 2 is always checked on 1r; on the remaining folios, it is checked if the general audit finds 2 or more failures on the same folio. A single illegible line is excluded on its own, and this is reported. If 1r is excluded, it is not replaced, and the `y|k` contrast in A becomes descriptive.

## 3. Segmentation

The same program and the same parameters as in section 9, frozen:

- **Ink:** Sauvola with k = 0.06, ink-free background estimate, minimum contrast 22 in the first pass and 1.1 × page Otsu in the final pass, hysteresis at 0.6, specks smaller than 30 pixels removed, pigment removed.
- **Lines:** starting height of each line and text block read manually; tracking is automatic. Lateral bounds are set manually only where an illustration touches the text. The position of a gap is never set manually.
- **Glyphs:** blind forced alignment, trained only on the 12 new folios. It does not receive spaces.
- Illegible glyphs, illustration breaks (`<->`), and the worst-fitting 5% of segments are excluded.

## 4. Measures

With the separating column fixed in the body zone:

- **D_nuc (decisive):** median horizontal distance between ink left and right across the central half of the body. The ascenders of `k`, `t`, the tall stroke of `q`, and the tail of `y` do not reach it.
- **D_min:** smallest row-by-row distance across the entire body (the primary measure of section 9).
- **D_total:** smallest row-by-row distance across the full line height, from 1.2 body heights above to 0.8 below. If a stroke crosses the separating column, it equals 0.

All measures are divided by the mean glyph width of the line, adjusted for composition.

## 5. Contrasts

Both certain and uncertain spaces are included. Sensitivity check: certain spaces only.

| | Contrast | Role |
|---|---|---|
| C1 | `y\|k` − `y\|o` | Primary |
| C2 | `y\|l` − `y\|o` | Primary |
| C3 | `y\|a` − `y\|o` | Primary, moderate power |
| C4 | `n\|a` − `n\|o` | Replication with a different fixed preceding letter, low power |
| C5 | `o\|l` − `y,r,l\|l` | Replication of `o\|l`, moderate power |
| S1 | `y\|q` − `y\|o` | Secondary: `q` behaves separately |
| S2 | `y\|ch,sh` − `y\|o` | Secondary |

`n|k` and `n|l` have 2 and 3 cases and are not analyzed.

**Estimator:** difference of means within each folio, combined with weights n₁n₂/(n₁+n₂), so that a folio with wider glyphs is not confounded with the effect. **Intervals:** 2000 bootstrap resamples of lines within each folio. Sensitivity checks: whole folios, leave-one-folio-out, and A and B separately (in A, only C1 has power).

## 6. Decision Criterion (each contrast, using D_nuc)

Minimum relevant difference: 0.15 glyph widths. Because there are five contrasts, confirmation requires the 99% CI.

| Outcome | Condition |
|---|---|
| **Confirmed** | Entire 99% CI below 0 |
| **Suggestive** | Entire 95% CI below 0, but not the 99% CI |
| **No relevant difference** | Entire 95% CI between −0.15 and 0.15 |
| **Opposite direction** | Entire 95% CI above 0 |
| **Inconclusive** | All other cases |

If a contrast simultaneously meets "Suggestive" or "Confirmed" and "No relevant difference", it is reported as: exists, but is very small.

- **H12 confirmed:** C1 confirmed and also either C2 or C3 confirmed.
- **H12 partial:** only one of C1, C2, C3 confirmed; the specific letter is reported.
- **H12 refuted:** C1 and C3 yield "no relevant difference" or "opposite direction".
- **Inconclusive:** all other cases.
- **C5 (`o|l`):** deemed replicated only if confirmed with all spaces and, with certain spaces only, the difference retains its sign and is at least half as large. Otherwise, it is reported as suggestive or inconclusive.

## 7. Is It Just Stroke Shape?

For each contrast confirmed in D_nuc or D_min:

- **Shape only:** appears in D_total or D_min (95% CI below 0), but in D_nuc there is no relevant difference.
- **Not just shape:** D_nuc below 0 (95% CI) **and** also below 0 (95% CI) after subtracting the gap that the same right-hand letter leaves within a word (the increment).
- **Ambiguous:** any other case.

## 8. Calligraphy or Pause?

A change in the gap between glyph bodies rules out shape alone, but does not prove a linguistic pause. Two tests, both using D_nuc:

**8a. Within words.** Between adjacent glyphs of the same word, effect of the right-hand letter (`k`, `l`, `a` vs. `o`), adjusted for the left-hand letter and folio.
- If any letter also sits closer within words (95% CI below 0), there is a **calligraphic** component for that letter.
- Otherwise, this does not rule it out: within words, gaps are near 0 and have little room to narrow.

**8b. By word identity/frequency.** Spaces are compared sharing the same folio, same preceding letter, and **same first two glyphs** of the following word. Remaining variation no longer depends on adjacent strokes.
- **Identity:** does the following word (with 2 or more occurrences in the group) explain more variance than permuting gaps within each group? 5000 permutations.
- **Frequency:** slope of gap width against the natural logarithm of the following word's frequency in the rest of the manuscript of the same variety, outside the 12 folios. CI by lines.
- **Word-dependent:** p < 0.01 for identity, or 99% CI of the slope excluding 0.
- **No appreciable dependence:** p > 0.05 for identity and 95% CI of the slope between −0.05 and 0.05 per natural-log unit.
- **Inconclusive:** all other cases.

**Joint interpretation**

| 8a, within words | 8b, by word | Interpretation |
|---|---|---|
| Yes | No | Calligraphic habit |
| No | Yes | Points to a linguistic or grouping factor |
| Yes | Yes | Both components |
| No | No | Space-specific rule, explanation undecided |
| Any inconclusive case | | Undecided |

A positive result in 8b does not prove a pause either: a frequent word may simply be written more fluidly.

## 9. Quality Control

1. Visual check of every line against the transcription.
2. Each segment must fit its assigned line better than either of the two lines above or below.
3. Audit of 72 randomly sampled junctions (24 weak, 24 firm, 24 intra-word), without category labels shown. If more than 15% fail, everything is declared exploratory.
4. Localization adjustments are completed before computing gaps by category.
5. Circularity: transcribers decided spaces by looking at gap width. Very narrow spaces may be missing, especially in `o|l`; this would make true differences larger than those measured.

## 10. Expected Power

Certain-space counts: `y|a` 22, `y|k` 48, `y|l` 129, `y|o` 303, `n|a` 33, `n|o` 132, `o|l` 31 (17 uncertain), `y,r,l|l` 170. At half the prior effect size, power is 96% for C1, 80% for C2, 55% for C3, 38% for C4, and 59% for C5, before accounting for folio adjustment, which reduces it slightly further. **An inconclusive result in C3, C4, or C5 is reported as such and counts neither for nor against.**
