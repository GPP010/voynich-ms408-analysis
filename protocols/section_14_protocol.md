# Section 14 Protocol: Does the Table Change or Does the Text Change?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion14.md`).*

Written and sealed after calibrating with control texts and before measuring whole-word excess, label scores, or any of the new models on the Voynich manuscript.

**Already known:** all of sections 1–13. In particular, that 27 of 30 jar labels and 79 of 128 plant labels do not appear in running text, as well as the Voynich values on the seven signatures. The count of novel labels is therefore not a blind test. Cross-validation prevents fitting parameters to test bifolia, not choosing the questions after inspecting the manuscript.

## Data
- ZL3b without breaks, paragraphs. Each block has a single variety and a single hand: A = Herbal hand 1 (24 bifolia) and Pharmaceutical hand 1 (3). B = Herbal hand 2 (5), Balneological hand 2 (5), and Recipes hand 3 (6).
- Excluded: Herbal B by hands 3 and 5 (1 and 2 bifolia), the page of uncertain hand, and the 2 pages of Recipes in A (1 bifolium).
- Recipes B changes both section and hand simultaneously, so it cannot separate topic from scribe.
- Cross-validation: 3 folds by bifolium, assigned within each block (seed 14). Pharmaceutical has only 3 bifolia: one per fold.

## 1. Pieces or Whole Words?
- **Decisive contrasts, with hand and variety held fixed:** Herbal/Pharmaceutical in hand 1 and Herbal/Balneological in hand 2.
- Each word is split into thirds (prefix, middle, ending), identically for any text. An additive model learns how strongly each piece points to a section; a second model adds the whole word. On unseen bifolia, information about the section is measured in bits per word: E = with whole word − pieces only.
- **Null:** 199 section-specific grids of the same size, where only the pieces carry section identity.
- Secondary measure: % of text made up of words exclusive to one section (≥ 4 occurrences, ≥ 2 bifolia).
- **Whole words are in excess** in a contrast if p < 0.025 and E ≥ 0.005. **In excess across the manuscript** if this holds in both contrasts. If in neither, the shift is a table change. If in one, it remains undecided.
- Repeated using the EVA slot split, halves, and joining uncertain spaces. If the split changes the verdict, this is reported and the verdict drops to "undecided".
- **Calibration already performed (r41, r42):** detects topic in 7 of 8 pairs of Celsus books under each template, and in the recipe book under one of the two templates. Zero false alarms in 6 within-book tests.
- **What this test cannot do:** (a) excess does not prove a meaningful message, because section-wise self-citation and a small-row grid also produce it (E 0.004–0.045); it only refutes an independent-pieces table. (b) Naibbe on Celsus gives E ≈ 0: it does not distinguish Naibbe from a grid.

## 2. Labels
- Table = pieces (EVA slot split) from the Pharmaceutical paragraphs. Novel 5–8-glyph labels are scored and, as a reference, novel words from the paragraphs, always using the table from other bifolia and adjusting for length.
- **They break the table** if they score lower than the reference at p < 0.0125 (two groups) with the EVA split and p < 0.05 with thirds. **Compatible** if the 95% CI of the difference excludes −0.57 SD for jars or −0.36 SD for plants. Otherwise, **inconclusive**.
- Each column is also examined separately and without the prefix: if only the prefix fails, it is a labeling convention rather than unusual names.
- The % of novel labels is compared against what the table would yield for 5–8-glyph words (non-blind test).
- **Power already computed:** 27 vs. about 250 detects differences of 0.57 SD; 79, 0.36 SD; 27 vs. 79, 0.62 SD. With real vocabulary from another topic in the same language, the difference is −0.5 to 0, and with n = 27 it is detected only 2% to 70% of the time. **Therefore, "compatible with the table" does not rule out that they are names.**
- Jars vs. plants, by count: if the true rates are 90% and 60%, power is 91%.

## 3. Duel
- **Chained Naibbe:** published tables, untouched, with the deck. Added rule: *if the junction with the previous final glyph is rare within words, draw another card, up to k times* (k = 0, 1, 2, 4); optional: *each line begins with the first table*. "Rare" is determined from the cipher's own words, not from Voynich. "Pointer" variant: the final glyph indicates which table to use (c = 0.3; 0.6; 1). The message remains decryptable: verified.
- I know of no 15th-century attestation of this specific rule. Discretionary homophones are attested for the period; this is a plausible hypothesis, not a fact.
- **Naibbe with section-specific deck:** the same, with 6 table weights per section fitted on the fitting bifolia.
- Plaintexts: Latin (Pliny XVI, Celsus II, IV, V, and VII, one book per section) and the 14th-century recipe book in continuous passages.
- **Section-specific grid:** one table per block (300 or 1440 rows; re-ordered every 20 or 200 words), with the same rule (skip to next row, k = 0, 1, 2, 4) and the same optional line start. Also the single-table grid from section 13.
- **Benchmark:** Voynich words shuffled within variety, shuffled within section, and the latter with the junction rule.
- Parameters are chosen within each fitting fold (lowest mean mismatch) and text is generated for the test fold using tables from the other two. The three folds are concatenated and measured as a whole. 8 seeds.
- **Scoring:** as in protocol 13 (pass ≥ 0.75; partial ≥ 0.4; fail < 0.4), with tolerances from bifolium resampling and excluding submeasures where Voynich is indistinguishable from its zero point. Reported with and without the scribe layer.
- **Passes signature 3 or 7** if it scores "pass" on the mean of 8 seeds and on at least 6 of them.
- **Beats the benchmark** if its total exceeds that of the shuffled words in at least 95% of 200 bifolium resamples of Voynich. Compared against both versions without the junction rule; the primary result is without the scribe layer.
- **Discarded:** a model whose best version fails any of signatures 1, 2, or 4, or three or more of the seven with the scribe layer. Each model is judged separately.
- **Circularity:** the grid and shuffled words receive Voynich word forms, and Naibbe's tables were designed by imitating Voynich. Signatures 1, 2, and 4 carry little weight for all three; 3, 5, and 7 are the informative ones. For signature 7, a per-section table is handed the shift ready-made: reproducing it shows that pieces suffice, not that they are the explanation.
