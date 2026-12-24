# Sealed protocol for Section 19: line-endings and the duel with the new rules

*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion19.md`).*

Sealed before comparing stems of `-m` and `-ly`/`-ldy`, before measuring which ending drops at line-end, and before scoring any new model.

**Previously observed (Section 18):**
- Rates of `-m` and `-ly`/`-ldy` at line-end and in the interior of each block. On f58, `-ly`/`-ldy` occurs nearly as often in the interior (10%) as at line-end (13%).
- In Balneological, the most frequent words: `oly`, `oldy`, `ldy`, `ly` vs. `dam`, `qokam`, `am`. **The prediction of matching stems is not blind there, and already appeared to fail on the vowel.**
- Final-character classes at line-end per block, and the last line of paragraphs in hand 2.
- The seven signatures of chained Naibbe and the shuffles (Section 14).

## Part 1. Same marker?
Lines of 3 words or more; eight zones: Herbal B, Balneological, text-only (hand 2), Q2, Recipes, f58, O–S, and A–G.
- **C1, line-end:** line-end/interior odds ratio ≥ 3, with 90% CI above 1.5, for both forms (pooled across zones).
- **C2, stems:** what remains after stripping `-m` or `-ly`/`-ldy`, including its vowel (`oka-`). Affinity between the two lists divided by that obtained when permuting labels within each zone. **Same:** ≥ 0.85 and p ≥ 0.01. **Different:** < 0.85 and p < 0.01. Also reported without the vowel.
- **C3, paragraph:** both avoid the last line of the paragraph (90% CI of the ratio below 1).
- **Same marker** = C1 + C2 "same" + C3. **Same function, different forms** = C1 + C3 with C2 "different". **Not the same line-end** = either form fails C1. Everything else, undecided.
- **Power of pooled C2 (`r75.txt`):** with stems from the same ending it reports "same" 62% and "different" 1%. With stems from `-aiin` or `-y` it reports "different" 100%. **Does not separate `-l` from `-r`** (38% "same"). By zone, only Balneological, Recipes, O–S, and A–G have adequate power.

## Rewrite rule
Matched by prefix (up to the last `a`/`o`), how much each tail (`-l`, `-r`, `-iin`, `-s`, `-dy`, `-y`, none, other) drops at line-end, as a share of what `-m` and `-ly` gain. **Fixed rule** if a single tail contributes ≥ 0.50 (90% CI above 0.25) and ranks first in all zones with 40 or more line-ends.

## Part 2. Duel
- **Data, splits, and scoring:** same as Section 14 (three-fold cross-validation by bifolio, 8 seeds, signatures 1–7). Blocks: Herbal A–G; Late Herbal + Pharmaceutical; Herbal B hand 2; Balneological; Recipes.
- **Pieces:** words assembled glyph by glyph from a shared A/B base. Three versions: unweighted; with 16 ending weights per block; with one weight per glyph pair and block (the one containing `e`+`d`). Linking rule from Section 14.
- **Chained Naibbe:** published tables untouched, Latin and recipe book.
  - **Line-end:** on the last word, choose, if available, a homophone that already ends in `-m` or `-l(d)y`. **The message still decodes identically** (4000 words, 0 errors).
  - **`e`+`d`:** accept or reject homophones to approach the block rate. Does not alter the message either.
  - Three versions: no layer; with line-end; with line-end and `e`+`d`.
- **Line-end in Pieces and shuffle:** overwrite the ending of the last word, either on any word or only after `a`/`o` + `l`, `r`, `n` (selected during fitting).
- **Benchmark:** Voynich words shuffled within each block, with no layer. Also tested with linking and line-end.
- **Against overfitting:** all parameters come from the training folds. The number of parameters estimated from the Voynich and the % of copied words are reported.
- **Test 8, flat:** on the two fixed-hand contrasts, pieces score between 0.5 and 1.5 times the Voynich (otherwise 0) and whole-word excess ≤ Voynich + 0.005 (1; otherwise 0.5).
- **Test 9, blocks:** `e`+`d`, `-m`, line-final `-l(d)y`, and interior `d-` across the five blocks. 1 if within tolerance (1.96 standard errors or 15% of the range), 0.5 if within double. The first three are parameters of the layered models: **only `d-` is a prediction.**
- **Winner:** highest total score (7 signatures + tests 8 and 9) in at least 95% of 200 Voynich bootstraps; otherwise a tie. **Beats the benchmark** if it does so on the 7 signatures by the same rule.
- **Ruled out:** fails signature 1, 2, or 4, or three or more of the seven.
- **Circularity:** Pieces and shuffle receive Voynich word forms, so signatures 1, 2, and 4 count little for them.
- **Known difficulty:** no model has a dedicated rule for line-starts in B, so signature 3 is expected to remain unmet.
