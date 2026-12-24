# Sealed Protocol for Section 16: Writing Batch or Change of Content?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion16.md`).*

Sealed before computing any habit in O, Q, or S. For power calculations, only the sample counts and their composition there were used. The rates for A–G and B have already been seen.

**What was already known:** the pieces in O–S (section 15) and general results by variety and section from earlier sections, including Pharmaceutical in part. This is not a fully blind test.

## Groups
- **E:** Herbal A, hand 1, quires A–G (22 leaves). Baseline.
- **L:** Herbal A, hand 1, quires O and Q (f87, f90, f93, f96; 2 leaves).
- **P:** Pharmaceutical A, hand 1, quires O and S (3 leaves).
- **Reference:** Herbal B and Balneological (hand 2) and Recipes (hand 3).

## The Five Habits (paragraphs only; code `habitos16.py`)
| Habit | Case | Event | Controlled for |
|---|---|---|---|
| Uncertain spaces | space between two words, not split by an illustration | marked with a comma | final and initial glyph of the junction |
| Line-final `-m` | last word of lines with 3 or more words | ends in `m` | — |
| Gallows in first line | word on the first line of a paragraph | contains `p`, `f`, `cph`, or `cfh` | whether it opens the paragraph |
| Initial `d-` | word whose stem exists with and without `d-`, not line-initial, no adjacent uncertain spaces | carries `d-` | preceding final glyph and stem |
| Rare glyphs | word | `@` code, `{}` ligature, apostrophe, or `b g j u v x z` | — |

delta = change relative to expectation in E, in log-ratio units. The error includes sampling variance and normal leaf-to-leaf variation within A–G.

## Decision
"Block" = L and P combined, precision-weighted.

- **Distinct writing batch** (or sub-hand; this test does not separate them). All four conditions must hold:
  1. All five habits jointly differ in L (p < 0.05).
  2. At least 2 habits change in the block (Holm < 0.05), with the same sign in L and P, and |z| ≥ 1.28 in P.
  3. At least one of them changes on its own in L (|z| > 1.96).
  4. At least one of them does not depend on transcriber judgment (`-m`, gallows, or `d-`).
- **Supports change of content.** All three conditions must hold:
  1. L does not differ jointly (p ≥ 0.05) nor on any single habit.
  2. No habit changes in the block.
  3. At least 4 of 5 are equivalent in the block: the 90% interval fits between half and double (±ln 2).
- **Inconclusive:** everything else. Which condition fails is reported.

**Logical limitation, stated in advance:** unchanged habits do not prove content. They are also consistent with a change of orthography or table without a change in habits.

## Power (`r55.txt`)
- If all five habits double or halve: "batch" 90%. By a factor of 1.5: 29%. If only two change: 35%.
- If they shift as much as from A–G to Herbal B: 83%. **At half that shift, 12%.** L's pieces lie 38% of the way along that path, so an inconclusive result is very possible.
- If nothing changes: "content" 51%, "batch" 0%.
- Real control: 231 pairs of A–G leaves yield p < 0.05 6.9% of the time.

## Sensitivity Checks (if any changes the verdict, it is reported)
Dropping O1 or Q1; dropping the first word of the paragraph for gallows; `d-` only with stems in `a`; rare glyphs without ligatures; rare glyphs ligatures only; dropping foldouts from L (f90).

## Secondary, Descriptive
`-m` line-internally and before illustrations; gallows outside the first line; slope of the `d-` rule; types of rare glyph; habit distance from L to P vs. L to E; piece score without `d-` or line endings.

## High Point of Quire G
This is f51 (0.58; already seen in section 15). We check whether its habits, and those of its leaf, move in the direction of the block, giving its rank among A–G folios. With 171 words it cannot confirm anything.

## Physical Features (descriptive, no new images)
Hand 1: 1r, 1v, 8r, 21v, 56r vs. 99r, 99v. Glyph width/height ratio, mean word spacing, inter-glyph separation, and `y|k` vs. `y|o`. 99r and 99v are the two sides of a single folio and do not permit any test.

## Which Kind of Change Moves Only the Pieces (exploratory)
Changes of different types are applied to baseline texts and measured in the section 14 plane: piece weights, positional spelling rules, mixing with Currier B, whole-word replacement, topic (Celsus), and altered orthography in Celsus.
