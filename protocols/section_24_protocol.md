# Sealed protocol, section 24: three rules for Currier A and H17 tie-breaker
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion24.md`).*

Sealed **before** scoring any new leaf split and **before** crossing the link with the predicted gap. Nothing is downloaded.

## Part 1. The model
Everything is learned on the training bifolia and scored on templates of held-out bifolia (three folds).

- **a) Line start.** The class of the first word (29 classes, including `qo-` before a gallows and `o-` without a gallows) is drawn from its frequency, **separately at the page margin and after a drawing**.
- **b) Line end.** The last word is chosen whole: opening class (`d-`, `ch-`/`sh-`, other) × last glyph. Also separately at the margin and before a drawing.
- **c) Avoided junctions.** If the model produces a glyph pair more than twice as often as in the training set, it is rejected proportionally. Applies to `sd`, `rk`, `rt`, and any other.
- **Added (not requested):** in the cross-word link, sparse cells are shrunk toward what within-word junctions predict, not toward zero.
- The rules apply identically to A and B. The link strength is 1: there is no parameter to tune.

**Developed while looking at the usual split (`r117.txt`).** There: baseline 8.28 to 8.43; a+b 8.68; a+b+added 8.83; with c, 8.68. What was learned:
- The line-start target in A (0.076) is not reached even by real words shuffled by position if margin and drawing are mixed (0.057). When separated, 0.070.
- Rule c did not help during development. It is kept in the main model because it was requested, and the model is also scored without it.
- I expect a residual gap at line start in A: 0.056 to 0.063, with the threshold at 0.064.

**Test:** 10 new bifolium splits, 5 texts per split. The main model (a + b + c + added) is judged against section 22's model.
- **SOLID IMPROVEMENT:** better on 9 or more of 10 splits and wins on 95% or more of Voynich resamples.
- **NON-ROBUST IMPROVEMENT:** better on average, without meeting the above. **NO IMPROVEMENT:** everything else.
- **9 OF 9 IN PRACTICE:** total of 8.9 or higher on 8 or more splits. Otherwise, the tests not met on 8 splits are named.
- **UNSTABLE:** more than 0.5 points between the best and worst split.

Reported for information: without c, without the added rule, and real words shuffled with the same setup.

**Limitation:** the splits are new, the text is not. The rules arose from examining the whole book.

## Part 2. Distance or habitual pairs?
**Contrast:** the gap expected at each position is predicted **without looking at that gap or its pair**, from line compression: within-word gaps (20,445), the other spaces, glyph widths, neighboring words and spaces, and position on the line. The prediction is learned on the other folios and compared within each folio.
- If distance weakens the link, it must also drop with the predicted gap.
- If there are only pairs that are written close together, the predicted gap should not matter.

Already known at sealing: the drop with the observed gap (section 23), and that simple line looseness was inconclusive. The predicted gap has a correlation of 0.30 with the actual gap; tight and loose positions differ by 0.22 glyph widths.

**Criterion** (certain spaces, all combined): likelihood ratio between the slope given by the observed gap and a slope of zero, using the standard error from bifolium resampling.
- 10 or more: **POINTS TO**. Between 3 and 10: **HINT OF**. Less than 3: **UNDECIDED**.

**Power** (48 synthetic texts per case, `r118.txt`):

| Simulated truth | Points right | Good hint | Undecided | Opposite hint or error |
|---|---|---|---|---|
| Habit only | 30 | 12 | 4 | 2 |
| Distance only (−0.7) | 24 | 13 | 8 | 3 |
| Half and half (−0.35) | — | — | 19 | splits: 15 distance, 14 habit |

**A mixture of the two causes cannot be recognized:** the verdict would state which of the two extremes fits better.

Reported for information: A and B, without position, within-word gaps only, line only, including uncertain spaces, the same pair in tight versus loose positions, and whether preferred pairs are also written closer together within words.

## Part 3. Summary
Summary of hypotheses, with no new criterion.
