# Sealed protocol for Section 22: line-to-line linkage, line-starts in B, what `-m` closes, and signature 3

*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion22.md`).*

Sealed before pairing any line-end with the start of the next line, before splitting `-m` by paragraph-end under this definition, and before generating any text with the new rules in the test harness.

**Previously observed:**
- Rates of `qo-` and `o-` at line-start and in the interior, per zone (Sections 20 and 21). The list of line-start classes is not completely blind; the exact forms and the split by paragraph opening are.
- **`-m` on the last line of the paragraph: ×0.50 (0.38 to 0.68); `-ly`/`-ldy`: ×0.96 (Section 19).** `-m` in labels, rays, circles, and before illustrations (Section 21). What is new is comparing them with the same yardstick and by line length.
- Within-line only, during calibration: `qo-` in B appears 34% of the time after `-y` and 7.5% after a consonant. At two words distance there is no link (−0.03), and across an illustration little remains (0.28; 0.08 to 0.48).

**Data:** 752 paragraphs with all their lines (4035), including short ones. Folio bootstrap. Tables are learned on held-out folios (5 folds).

## Part 1a. Are lines linked?
**Link strength.** Learn within-line how strongly each ending prefers each start. Then compare pairs within the same paragraph: how much better they match as observed than when swapped. **1** = link as strong as within-line; **0** = none. The same yardstick applies within-line, at two words, across an illustration, and between lines. Comparing strictly within the paragraph eliminates topic and page effects.

**Ratio = between-line / within-line**, 95% CI:
- **NO LINK:** CI below 0.25 and strength indistinguishable from 0.
- **WEAK LINK:** CI below 0.5.
- **LINK LIKE WITHIN-LINE:** CI above 0.6.
- Everything else, **UNDECIDED**.

Decided on text **without margin marks** (strip `d-`, `y-`, `s-`, `t-` before `ch-`, `sh-`, `a-`, and exclude endings in `-m`, `-ly`, `-ldy`), because those marks mask the link. Raw text is also reported.

**Power** (synthetic starts, 10 runs each): no link, NO LINK 9 of 10; strength 0.25, WEAK 9 of 10; strength 1, LIKE WITHIN-LINE 10 of 10.

**Control:** shuffle which line follows which within the paragraph (499 times) and measure mutual information between glyphs and similarity between the two words, matched to the same number of within-line pairs. Also, whether adjacent lines share more words than distant ones.

**"Semi-independent line"** only if the result is NO LINK or WEAK. This is a statement about linkage between neighboring words; shared vocabulary is reported separately.

## Part 1b. Why does B reject `qo-` and `o-` at line-start?
**Hypothesis:** `qo-` is a linking form that appears after `-y`. At line-start there is no preceding word, so its frequency should match its post-consonantal rate. Index: 0 = as after `l`, `r`, `n`, `m`; 1 = as after `-y`.
- **AS WITHOUT PRECEDING `-y`:** 95% CI below 0.35. **AS AFTER `-y`:** above 0.65. Power: 12 of 12 in both cases.
- **For `o-` before gallows the hypothesis can no longer apply:** within-line it appears equally after `-y` (14.3%) and after a consonant (15.3%). If it drops at line-start, that is a distinct rejection.

**Exact forms:** discovered on half the folio collection (|z| > 2.5) and confirmed on the other half (|z| > 1.64), in both directions. On null texts with no differences, 0 false positives in 10 tests. Separately for paragraph-opening lines and all others.

## Part 2. What does `-m` close?
**Positions:** (a) end of a line that does not end a paragraph; (b) last word of the paragraph, with a marked end in the transcription; (c) before an illustration; (d) end of a label, ray, or circle. Lines of 3 or more words. **Evaluated among words eligible to carry the mark** (`a`/`o` + `l`, `r`, `n`, `m`, `ly`, `ldy`), because labels use different words.

| Reading | Prediction |
|---|---|
| **Total closure** | paragraph-end / line-end ≥ 0.8 (entire CI), and illustration / line-end < 0.5 |
| **Margin mark with a residual final effect** | paragraph / line-end < 0.8 (entire CI), and paragraph-end like labels (CI between 0.5 and 2) |
| **Margin mark, does not close paragraphs** | paragraph / line-end < 0.8 and paragraph-end below labels |

Power: 27, 39, and 40 of 40. **Total closure starts at a disadvantage** given Section 19.

**Length:** repeated across equally full lines (less than 0.6; 0.6 to 0.9; 0.9 or more of what is typical for their paragraph). If `-m` depends on the margin, full final lines should carry it like the others.

**Other paragraph-specific closure:** endings, starts, words, and length of the last word vs. other line-ends, using the same two-half filter.

## Part 3. Does signature 3 close?
**Correction:** in Section 21 I stated that in A the model over-links and that this caused signature 3 to fail. That excess exists, but **that measure is not scored** (it is indistinguishable from its zero). Signature 3 depends on three measures: linking in B, and the start effect in A and in B. The failing one is linking in B: 0.16 vs. 0.22, **too low**.

**Changes to Pieces and shuffle:**
- Linking is learned as an ending → start table per variety, instead of merely avoiding rare joins. Its strength is selected during fitting (0; 0.5; 0.75; 1; 1.25; 1.5).
- **Start with no preceding word:** the first word is drawn as if after a consonant; on top of it, the double left rule, measured over that baseline. Control: free start. Ceiling: one weight for each of the 29 initial classes per block.
- Between-line strength: 0 if Part 1a gives NO LINK; otherwise, the value estimated without margin marks.
- Parsimonious: 20 weights per block and 20 link cells per variety.

**CLOSED:** mean 1.00 on signature 3, 0.75 or higher in 6 of 8 seeds, **and for the right reasons:** `qo-` and `o-` before gallows shift in B with the Voynich sign and between half and one-and-a-half times its magnitude. If only the first holds, **CLOSED IN NUMBER, NOT IN CAUSE**. Robust improvement: wins in ≥ 95% of 200 bootstraps. Naibbe is not rerun; it is compared against its best result from Section 21.
