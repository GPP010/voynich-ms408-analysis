# Preregistration: Physical Width of Spaces in MS 408
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/prerregistro_espacios.md`).*

Written before downloading or opening the high-resolution images. I had already seen the compressed PDF, the transcription, and the results of sections 1–8. Any subsequent change is recorded under "Deviations" at the end of the results report, without modifying this file.

## 1. Sample

Folios 1v, 99r, 58v (Currier A); 39v, 76v, 105v, 113v, 66r (Currier B). Paragraph text from the ZL3b transliteration. No folios are added or removed after seeing results. A folio is excluded only if line verification fails, and this is reported.

## 2. Categories

- **Weak:** transcribed space (certain or uncertain) in `r|a`, `s|a`, `l|a`, `l|k`, `o|l`.
- **Firm:** transcribed space in `y|o`, `y|q`, `n|ch`, `n|sh`, `n|o`, `n|q`.
- **Intra-word:** two adjacent glyphs within the same word.
- `ch`, `sh`, `cth`, `ckh`, `cph`, `cfh` each count as a single glyph. Junctions involving an illegible glyph and those interrupted by an illustration (`<->` in the transcription) are excluded.

## 3. Segmentation

1. **Ink:** Sauvola local thresholding on luminance (window of about 1.5 times line height). Specks smaller than 12 pixels and pixels with pigment color (saturated green, blue, red) are removed.
2. **Lines:** horizontal ink profile computed in vertical strips, tracked from left to right to accommodate curved lines. The line count must match the transcription. If it fails, manually specifying the starting height of a line is allowed, never the position of a gap.
3. **Glyphs:** forced alignment using a per-glyph state model trained on these same lines. **The aligner is blind:** it receives the glyph string without spaces, and between any two glyphs it allows the same optional blank. It does not know where a space is or of what type.

## 4. Gap Measurement

Between the center of one glyph and the center of the next, the separating column is located: the midpoint of the longest ink-free run within the x-height (body) zone, or the column with the least ink if they touch. With that column fixed:

- **D_min (primary):** the smallest horizontal distance between left and right ink, row by row, within the body zone.
- **D_nucleo (control for finials/ascenders):** median of that distance across the central rows of the body, where the tall finials of `r`, `s`, `n` and the tail of `y` do not reach.
- **G (secondary):** width of the run of completely empty columns (vertical profile).

**Normalization:** each gap is divided by the mean glyph width of its line, adjusted for glyph composition: median of (glyph width / median width of that glyph type) multiplied by the global mean width. Sensitivity check: divide by the body height of the line.

## 5. Glyph-Shape Control

The size of a space is measured as an **increment** over the gap that those same letters leave within a word:

- Δ weak = weak-space gap − intra-word gap of the same pair (`ra`, `sa`, `la`, `lk`, `ol`), weighted by each pair's proportion among weak spaces.
- Δ firm = firm-space gap − intra-word gap before the same right-hand glyph, because `yo` or `nch` scarcely occur within words.
- **Index I = Δ weak / Δ firm.** 0 = like within a word; 1 = as wide as a firm space.

## 6. Statistics

- 95% intervals via bootstrap resampling of lines within each folio (2000 replicates). Sensitivity checks: resampling whole folios and leave-one-folio-out.
- Distributions are also reported, along with the percentage of weak spaces falling below the threshold that best separates intra-word and firm spaces.

## 7. Decision Criterion (on I with D_min)

| Outcome | Condition |
|---|---|
| **Weak spaces are accidental / intra-word breaks** | Upper bound of 95% CI for I < 0.50 |
| **Weak spaces are as real as firm spaces** | Entire 95% CI for I above 0.80 |
| **They form an intermediate category** | Entire 95% CI between 0.50 and 0.80 |
| **Inconclusive** | Any other case |

- A conclusion is considered robust only if D_nucleo falls in the same cell. Otherwise, it is declared measure-dependent.
- Transcribers already used gap width to decide what counts as a space and what is uncertain. Therefore, the calculation is repeated without uncertain spaces, and the distribution of **all** `r·a`, `s·a`, `l·a`, `l·k`, and `o·l` pairs (with and without a transcribed space) is inspected: two separated groups support a real break in some cases and not others; a single continuous cloud supports that the transcribed space is an arbitrary partition.

## 8. `aiin` / `daiin`

- (a) gap before `aiin` (and `ain`, `aiiin`) after `r` or `s`; (b) gap before `daiin` (and `dain`, `daiiin`) after `y`. Difference of increments with 95% CI.
- (c) line-initial `daiin` has no preceding gap. Its distance from the fitted left margin of the page versus other line-initial words is reported purely descriptively.
- Expected power: 48, 22, and 17 cases; minimum detectable difference, about 0.7 standard deviations between (a) and (b). If the CI includes both 0 and a difference of that size, the comparison is declared underpowered.

## 9. Quality Control

1. Visual verification of every transcription line against the actual line on the folio.
2. Blind audit of at least 48 randomly chosen junctions, without seeing the category: is the mark placed between the two correct glyphs? If more than 15% fail, the results are declared exploratory.
3. Lines with the poorest aligner fit (worst 5%) are excluded by an automated rule.
4. Localization adjustments are made by inspecting only lines and glyphs, without computing results by category.
