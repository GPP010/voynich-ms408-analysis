# Sealed protocol, section 23: does the link depend on gap width?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion23.md`).*

Sealed **before** crossing any link strength with any gap width. No images are downloaded.

## What was already known at sealing
- The link: 1.41 with an uncertain space, 1.01 with a certain space, 0.28 across a drawing, 0.01 across line breaks (section 22).
- Gap width depends on the two neighboring glyphs, and common junctions such as `y|k`, `y|q`, and `y|l` are narrow (sections 11 and 12). **That already hints at an apparent drop**, which is why there is a separate question about its cause.
- Gap widths alone, without linking: by quartile, 0.94 / 1.20 / 1.43 / 1.80 glyph widths.

## Data
20 folios (14 bifolia), 5012 measured spaces with a clear reading, 4582 certain. The table of preferences between word ending and word start is learned from **other bifolia** of the book, just as in section 22.

## Measure
Link strength (1 = normal within-line link, 0 = none): whether pairs match better as observed than when swapped with others from the **same folio and the same width bin**. By comparing within the bin, a glyph's tendency to always appear at narrow gaps does not create a link.

Three yardsticks for width, in quartiles within each folio:
1. **Raw.**
2. **Residualized (decides):** adjusted for folio, preceding glyph, and following glyph.
3. **Line looseness:** mean width of the remaining gaps on the line, excluding the exact pair. This is the only complete control for the pair, because it does not use the gap being evaluated. **One cannot control for the exact pair at the gap itself:** the link *is* which pairs occur, and equalizing them makes it vanish by construction.

## Criteria
**Question 1, shape** (certain spaces only, all combined):
- **DECAYS WITH GAP WIDTH:** residualized slope with the entire 95% CI below zero, very-wide/narrow ratio < 0.8 and its CI < 1, negative raw slope, and preferred pairs narrower also when resampling pairs.
- **BREAK ONLY:** the very-wide/narrow ratio has its entire 95% CI above 0.6.
- **INCONCLUSIVE:** everything else.

**Question 2, cause:** a drop can come from distance weakening the link, or from common pairs being written closer together. Slope with line looseness:
- **DISTANCE ACTS:** entire 95% CI below zero.
- **DISTANCE DOES NOT ACT:** entire 95% CI above −0.45.
- **CAUSE UNDECIDED:** everything else.

**Controls**
- Uncertain versus certain spaces of similar width: there is an intrinsic difference if the 95% CI excludes zero.
- `qo-` after `-y`, in B: same shape rule, without the pair requirement (it is a single pair).
- `o-` before a gallows, in B: of the words starting with `o-`, how many carry a gallows, by width quartile. DEPENDS if it drops with gap width by at least one third of the drop at line start and the CI excludes zero; DOES NOT DEPEND if the CI excludes that drop; otherwise, INCONCLUSIVE.

A, B, and individual hands are reported for information only. Intervals: resampling of bifolia within variety.

## Power (48 synthetic texts per case, `r109.txt`)

| Simulated truth | DECAYS | BREAK ONLY | Cause correctly identified |
|---|---|---|---|
| No gap effect | 1 | 47 | — |
| Half decay (−0.35 per glyph width) | 39 | 9 | 1 of 48 |
| Decay that would explain uncertain → certain (−0.7) | 48 | 0 | 8 of 48 |
| Preferred pairs closer together, half / full | 42 / 48 | 6 / 0 | 1 / 1 of 48 |

- **The shape can be decided.** A small decay can pass for BREAK ONLY 1 out of 5 times.
- **The cause almost certainly cannot:** lines within a folio barely differ in looseness (0.09 glyph widths).
- `qo-` after `-y`: 21 of 24 correct with no effect and 22 of 24 with an effect. `o-` before a gallows: standard error of 4 percentage points. Uncertain versus certain: standard error of 0.12.
- **Scope:** normal spaces range from 0.9 to 1.8 glyph widths. A drawing measures 6 at the median. Nothing here measures normal gaps that wide.

The possible causes of the failures in Currier A and the conditions of the figure carry no decision criterion: they are a review of measures already sealed in earlier sections.
