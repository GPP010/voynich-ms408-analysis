# Sealed protocol for Section 20: the left margin and the two-margin duel

*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion20.md`).*

Sealed before comparing line-initial word remainders with the interior, before measuring what governs the glyph, before examining what happens after an illustration or across paragraph lines, and before scoring any new model.

**Previously observed (Section 19, exploratory):**
- At line-start, words in `ch-`, `sh-`, and `a-` drop while those prefixed with `d-`, `y-`, `s-`, or `t-` rise, across zones. The sum of the two classes is conserved in Herbal B, Balneological, text-only, and O–S. **It is not conserved in Recipes (+13), Q2 (+11), A–G (−10), or f58 (−8).** Conservation therefore does not count as a test.
- Which glyph is most frequent in each zone.
- Pieces with line-start weights per block: signature 3 goes from 0.17 to 0.50 (total 7.60). Naibbe with pair and start weights: 6.22.
- `-m` and `-ly` rise slightly before an illustration.

## Part 1. Added glyph or distinct words?
**Data.** First words of lines of 3 words or more, excluding paragraph-initial lines; eight zones, three hands. **Validation:** 5 folds by bifolio within each zone. Text-only, Q2, and f58 are each a single bifolio: they are split by folio (f58, by side), so their control is weaker.

**Main test.** Strip the initial glyph and inspect the remainder, matched by glyph and class (`ch`, `sh`, `a`). Three sources, size-matched and learned on held-out folios:
- **P:** ordinary interior words (`chedy`, `aiin`…).
- **N:** interior words that already carry that glyph (`dchedy`, `daiin`…).
- **O:** remainders left after stripping any other initial glyph (`o-`, `k-`, `l-`…).

Compared against synthetic texts with the same glyph and class counts:
- **kW:** 0 = only words that already carried the glyph rise; 1 = it is added to ordinary words.
- **kO:** 0 = remainders of other glyphs; 1 = ordinary words.
- **Similarity:** affinity between word frequencies at line-start (with the glyph stripped, if present) and in the interior of held-out folios, divided by that of a size-matched interior sample.

**Criteria (90% CI by folio bootstrap):**
- **PREFIX:** kW ≥ 0.75 and kO ≥ 0.75, with both CIs above 0.5, and similarity ≥ 0.92.
- **DISTINCT WORDS:** kW ≤ 0.25 with CI below 0.5.
- **GLYPH BEFORE AN ARBITRARY REMAINDER:** kW as in PREFIX and kO ≤ 0.25 with CI below 0.5.
- Everything else, **UNDECIDED**.

**Power (`r83.txt`, 20 texts per case):** genuinely added glyph, PREFIX in 19 of 20. Words that already carried the glyph, DISTINCT WORDS in half and never PREFIX. Half and half, always UNDECIDED. By zone, only Balneological, Recipes, Herbal B, and Q2 have adequate power.

**What governs the glyph.** Multinomial regression with predictors: class, full stem, zone, paragraph, last glyph of the previous line, and initial glyph of the previous line. Measure how much uncertainty is reduced on unseen folios. A predictor **counts** if it reduces ≥ 5% with CI above 0. **Largely free choice** if all together reduce < 20%; **determined** if they reduce ≥ 50%. Calibration: with random glyphs it gives −2 to 0%; with a predictor explaining 20%, it recovers 10 to 20%.

**Illustration.** Index = (rate after illustration − interior) / (margin − interior), weighted by zone. **Also after illustration** if ≥ 0.5 with CI above 0.25. **Margin only** if the CI lies below 0.25. The same index for `-m` and `-ly` before an illustration.

**Paragraph.** Odds ratio of the first and last lines vs. middle lines, with CI. A shift exists if the CI excludes 1.

## Part 2. Duel
- **Data, splits, scoring, and benchmark:** same as Section 19, with the same five blocks, 3 folds per folio, and 8 seeds. None of the 9 tests is changed.
- **Left rule (both models):** on a non-paragraph-initial line start, a word in `ch-`, `sh-`, or `a-` takes a glyph with a probability depending on its class. 12 parameters; shared across the manuscript or per block.
- **Right rule:** same as Section 19, only after `a`/`o` + `l`, `r`, `n` in Pieces and shuffle.
- **Pieces:** all pairs (691 parameters, rule per block); 40, 20, 10, and 0 weights per block with shared rule (224, 124, 74, and 24). **Official parsimonious version: 20 per block.** Weights are chosen by the deviance they reduce during fitting. One parameter per variety scales how strongly rare joins are avoided.
- **Naibbe:** the margin glyph is a null; the reader always strips it, because any homophone already starting with it is avoided. Homophones tuned to `e`+`d`, line-end, and interior `-m`.
  - **Tables per block:** swap strings between cells of the same table. The strings are the published ones; only which letter they represent changes. 0, 20, or all useful swaps (about 230 per block).
  - **At maximum:** all swaps plus pair weights to select homophones. This is the ceiling, not a plausible version.
  - **Verified decoding:** 0 errors and 0 ambiguities in 2000 words per block and version.
- **Shuffle with rules:** block words, linking, and both margins.
- **Winner:** highest score out of 9 in ≥ 95% of 200 bootstraps; otherwise a tie.
- **Beats the benchmark** (Voynich shuffled by block) if it does so on the 7 signatures in ≥ 95%. Also reported across the 9 tests and against shuffle with rules.
- **Ruled out:** fails signature 1, 2, or 4, or three or more of the seven.
- **Parameter advantage:** each version's score is reported alongside its number of parameters taken from the Voynich. If the parsimonious version does not beat Naibbe, the win is attributed to parameters.
- **Circularity:** the left rule comes from the same phenomenon measured by signature 3, albeit on different folds. Meeting it is not an independent prediction. Interior `d-` and the flat test partially are.
