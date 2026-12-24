# Section 30, Phase 1: Does the Text Relate to the Drawings?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/diseno_seccion30_fase1.md`).*

**Proposal, unsealed.** No image has been downloaded and no visual label has been crossed with the text. It will be sealed, with whatever you approve, before labeling.

## 1. Inventory

| | Balneological (75r–84v) | Zodiac (70v2–73v) |
|---|---|---|
| Pages | 20; **with usable drawing, 19** (76r is text only) | 12, with 10 signs |
| Hand | 2 on all, variety B | **4 on all, including all rings**; the transliteration assigns neither A nor B |
| Bifolia | 5, in a single quire | folios 70 to 73, in 3 quires and with foldouts |
| Text | 90 paragraphs, 6,821 words, 110 labels | 36 rings (966 words) and 299 labels |
| Yale images | 20 | 8 |
| Full-size size | 48.1 MB; 17 of 20 missing (40.8 MB) | 27.2 MB |

**Balneological requires no downloads.** Your PDF contains all pages in color at about 694 pixels high. On 75r, already known, the water color, scene, and figures are clearly visible, while the text is barely legible. That helps with blind labeling.

| Zodiac | Yale ID | MB | | Balneological | Yale ID | MB |
|---|---|---|---|---|---|---|
| 70v (part) | 1006200 | 3.4 | | 75r, 75v | 1006208 ✓, 1006209 | 2.5 and 2.5 |
| 70v (part) | 1006201 | 2.5 | | 76r, 76v | 1006210 ✓, 1006211 ✓ | 2.4 and 2.4 |
| 71r | 1006202 | 2.4 | | 77r, 77v | 1006212, 1006213 | 2.4 and 2.4 |
| 71v and 72r (four wheels) | 1006203 | 6.1 | | 78r, 78v | 1006214, 1006215 | 2.4 and 2.4 |
| 72v (part, two wheels) | 1006204 | 5.2 | | 79r, 79v | 1006216, 1006217 | 2.4 and 2.4 |
| 72v (part, one wheel) | 1006205 | 2.5 | | 80r, 80v | 1006218, 1006219 | 2.4 and 2.4 |
| 73r | 1006206 | 2.4 | | 81r, 81v | 1006220, 1006221 | 2.4 and 2.4 |
| 73v | 1006207 | 2.5 | | 82r, 82v | 1006222, 1006223 | 2.4 and 2.4 |
| | | | | 83r, 83v | 1006224, 1006225 | 2.4 and 2.4 |
| | | | | 84r, 84v | 1006226, 1006227 | 2.4 and 2.4 |

✓ = already downloaded. File size is estimated from the 20 JPEGs we already have (±7% error). Which wheel appears in each image of 70v and 72v will be checked when opening them.

**Proposal: only the 8 Zodiac images, 27.2 MB, with a 35 MB cap.** If a download exceeds it, it stops.

## 2. Features

**Four primary tests, and no more.**

| Test | Unit | Label | Cases |
|---|---|---|---|
| **1. Water color** | page | green / blue / uncolored or brown | 19 |
| **2. Scene** | page | collective pool / individual tub / pipes and conduits (whichever occupies the largest area) | 19 |
| **3. Ring** | label | inner / outer, within each wheel | 293 usable (99 and 194) |
| **4. One nymph feature** | label | just one of: clothed or nude; with or without headdress; in tub or not | up to 293 |

- **Colors and scenes are collapsed to two classes** without looking at the text: whichever category is closest to half of the pages versus the rest.
- **The nymph feature is chosen by count,** without looking at the text: whichever varies most within the same wheel and ring. It needs at least 25% of cases in the minority class. If none reaches this, the test is not run and the threshold does not change.
- **"Star in hand" is unusable:** according to the transliteration notes, in several wheels all figures carry one.

**Outside the primary tests,** and descriptive only:
- **Calendar.** Month order is almost identical to page order, so resembling the neighboring month could simply reflect being written consecutively. Discounting that, between 46% and 61% of the words would need to depend on the month. In addition, Capricorn and Aquarius are missing (folio 74, lost).
- **Nymph labels versus pipe labels** in Balneological: 109, but nearly all on pages dominated by a single type. Does not reach 80% power.
- **Crown or object in Balneological:** recorded, but not tested. It would be a fifth test on the same 19 pages.

### Blind labeling
1. Pages in random order, at a size where the text is illegible. In the Zodiac, each nymph is linked to its label by the clock position given in the transliteration, without reading it.
2. Two passes in different order. Minimum agreement: kappa of 0.80; if not reached, the feature is withdrawn.
3. The labels are sealed with their hash **before** crossing them with the text.

**I am not a fully blind labeler:** I have seen 75r and 76v, and while compiling this inventory I read labels from 70v2, 72r1, and 73v as well as the transcriber's notes about the drawings. Best would be for you to label a sample of 40 nymphs without seeing my answers.

## 3. Inherited cleaning

| Known noise | Action taken |
|---|---|
| Drawing breaks and uncertain spaces (8 to 12) | remove words touching them: 124 and 791 |
| Margins: `-m`, `y-`, `t-`, `d-`, `s-` (18 to 23) | remove first and last word of each line: 1,310 |
| `p`/`f` on the first line of a paragraph | mapped to `t`/`k` |
| `e`+`d` and `-ly`/`-ldy` (17 to 19) | repeat the test without these words |
| Hand, variety, and quire | constant within each section; labels are only permuted **within the bifolium** (Balneological) or **within the wheel** (Zodiac) |
| Label length | the outer ring has more space: repeat comparing labels of equal length |

In Balneological, **4,015 usable words** remain out of 6,260. The rest are illegible (20) or accounted for in the table.

**Measured simultaneously:** whole words and components (first two characters, last two, gallows, and first plus last). The better of the two is taken using the same permutations, so they count as a single test.

## 4. Power and decision

The effect is expressed as **what fraction of the words depends on the drawing**. The minimum detectable effect at 80% power, already accounting for the four-test threshold (p ≤ 0.0125) and the leave-one-group-out rule:

| Test | If each class has its own words | If it only prefers different families | Declared limit |
|---|---|---|---|
| Color or scene, if it varies within bifolia | 13% | 25% | **25%** |
| Color or scene, if uniform across each sheet | does not reach | does not reach | not measurable |
| Inner or outer ring | 28% | 38% | **40%** |
| Ring, matched by length | 29% | 40% | |
| Nymph feature, at 50% | 28% | 37% | **45%** |
| Nymph feature, at 25% | 33% | 45% | **45%** |
| Nymph feature, at 10% | 56% | 67% | not run |

- **False alarms with no effect:** between 0% and 1%.
- **With real Latin in the Balneological template,** p passes the threshold in 86% of cases if each class comes from a different book of Celsus, in 59% if from two parts of the same book, and in 1% if there is no topic difference.

### Rule, with only two outcomes
**Real visual correlation,** if all of the following hold:
1. p ≤ 0.0125.
2. p ≤ 0.05 upon removing any bifolium (Balneological) or any leaf or panel (Zodiac).
3. p ≤ 0.05 in the controls: without `ed` or `-ly`/`-ldy`; with margins included; and, in the ring test, matched by length.

**Ruled out at the measured level:** any other outcome. The limit from the table will be stated: "if it exists, it affects less than 25% (or 40%, or 45%) of the words." If p passes and a control fails, which control failed will be stated.

- **A "ruled out" result is wrong up to 1 in 5 times** for an effect equal to the limit, slightly more due to the point-3 controls, which are not in the simulation.
- **If color or scene does not vary within bifolia,** it will be declared not measurable **before** crossing it with the text. The requirement is at least 240 distinct possible assignments.

### What it would mean
- **Color, scene, or nymph feature, real:** the text depends on what is drawn. It would be the first signal outside the text, and evidence in favor of content.
- **Ring only, real:** weaker. Position also changes how text is written.
- **All ruled out:** the text does not coarsely track the drawing. It would not prove there is no message: the topic could be something else, or the effect smaller.

## 5. Runtime
Using `multiprocessing` with 8 processes and one thread per process. One thousand permutations cost between 0.006 and 0.017 s, so 100,000 per test and control finish in under two minutes total. Labeling will take the longest.

## Reproduce
`analisis/inventario30.py` (`r170.txt`) and `analisis/potencia30.py` with `cuenta`, `potencia`, and `latin` (`r169.txt`). Power uses 200 texts per cell.
