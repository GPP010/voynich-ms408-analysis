# Sealed protocol for Section 21: `y-` for `o-`, the two classes of marks in unseen zones, and new words

*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion21.md`).*

Sealed before counting marks in Zodiac, Astronomical/Cosmological, or labels, before comparing stems of `y-` and `o-`, and before scoring any model.

**Previously observed:**
- Rates of `ok-`, `ot-`, and `y-` before gallows at line-start and in the interior, per zone (Section 20). In hand 2, especially in Herbal B and text-only, they already appeared to balance. **In A–G `o-` did not drop, and in Balneological and Recipes it dropped far more than `y-` rose.** The per-zone balance is not blind; the stems, the post-illustration calculation, and the intervals are.
- `y-` before gallows after an illustration: 10.8% vs. 3.1%.
- It is known that many Zodiac labels start with `ot-` and `ok-`. This goes against the prediction of `d-`, `s-`, and `y-` in labels.

## Part 1. `y-` in place of `o-` before gallows?
**Data:** the eight zones from Section 20, excluding paragraph-initial lines; plus words after an illustration. Each zone is weighted by its counts. 90% CI by folio bootstrap.

**Balance:** percentage points gained by `y-` and lost by `o-` before `k`, `t`, `p`, `f` (and their `c-h` forms), across all, A, B, and the three hands.
- **BALANCES:** both shifts are robust, the CI of the difference includes 0, and the gain/loss ratio lies between 0.67 and 1.5.
- **PARTIALLY BALANCES:** both are robust, but they do not balance.
- **`y-` RISES WITHOUT `o-` FALLING**, or **NO `y-` GAIN**, if one is missing.

**Stems (unseen folios):** whether the stems of `y-` + gallows at line-start match those of `o-` (`o-keedy`) or those of words starting directly with the gallows (`keedy`). 0–1 scale between the two simulated worlds. **`o-` stem** if ≥ 0.75 with CI above 0.5; **bare gallows** if ≤ 0.25 with CI below 0.5.
- **Power:** cleanly separates bare gallows (3.7 standard deviations). **Does not separate `o-` stems from pre-existing `y-` (1.2) or `qo-` (1.5):** they share vocabulary. When true, it hits 58% of the time; when false, it never misfires.

**General rule** only if BALANCES in both A and B. **Specific to B** if it balances in B and not in A.

## Part 2. Two classes of marks in unseen zones
**Spans:** 83 circles, 101 rays, and 972 labels of 1 to 3 words; plus 171 previously unused paragraph lines with a real margin (hand 5, unassigned Recipes, Astronomical/Cosmological). Labels are compared against the interior of the running text in their section; the others, against their own interior. Ratio = observed / expected. 90% CI by page bootstrap.

| Test | Marks | Labels, circles, and rays | Paragraphs with margin |
|---|---|---|---|
| Initial, break | `d-`, `s-` before `ch`, `sh`, `a`; `y-` before gallows | rise | rise |
| Initial, page | `y-`, `t-` before `ch`, `sh` | **do not rise** | rise |
| Final, break | `-ly`, `-ldy` | rise | rise |
| Final, page | `-m` | **do not rise** | rise |

- **Rises:** CI above 1. **Does not rise, confirmed:** CI below half (on the log scale) of the rise observed at the known margin.
- **CONFIRMS:** all four. **CONTRADICTS:** a break mark clearly fails to rise, or two fail. Everything else, **UNDECIDED**.
- **Power at actual sample sizes:** if labels behaved like an illustration edge, CONFIRMS 39 of 40 times; if they showed no effect, CONTRADICTS 40 of 40. Paragraphs, 40 of 40. Circles and rays, 17 and 10 of 40: indicative only.
- **The two classes are confirmed** if both labels and paragraphs confirm.

## Part 3a. The 9 tests with the extended rule
Models, parameters, and scoring are those of Section 20. Added to the left rule:
- **Extended:** a fraction of `o-` + gallows becomes `y-` (one parameter per block).
- **Double extended:** in addition, a fraction of the remaining `o-` words take `d-`, `s-`, or `t-` (four parameters per block).

Pieces with all pairs, parsimonious Pieces, shuffle with rules, and Naibbe (all tables and 20 swaps). In Naibbe the reader always reverses `yk-` → `ok-`: 0 errors in 2000 words. 8 seeds. **Improves** if it beats its Section 20 version in ≥ 95% of 200 bootstraps.

## Part 3b. New words
- **New word:** does not appear in any paragraph line of the training folds, in either A or B. Same three folds per folio.
- **Exact probability** of each word under each model, per block and line position, with the margin rules (simple extended). Verified: matches generated output and sums to 1 or less.
- **Models:** Pieces (all pairs and parsimonious); shuffle + rules; Naibbe (all tables and 20 swaps). Added as references: unweighted Pieces, published Naibbe, and **a shuffle that swaps one glyph:** ordinary shuffle cannot invent words, so beating it is nearly guaranteed. The one-glyph-swap shuffle is the fair rival, equivalent to self-copying.
- **Measure 1:** bits per new word, given that it is new. All models share the same escape (single glyphs), with a weight estimated on the other folds.
- **Measure 2:** how many real new words appear among the 1000 ranked most probable by each model.
- **WINS** if ahead on both measures with 95% CI (folio bootstrap); **TIE** or **MIXED** otherwise. Perplexity over all words is also reported, without a decision.
- **Limitation:** predicting new word forms better does not tell whether the text carries a message.
