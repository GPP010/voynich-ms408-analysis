# Voynich Manuscript (MS 408): Structural Analysis and Decipherment Tests

**Result:** I have not obtained any translation. The simple or homophonic substitution keys I tested do not yield readable text in Latin, Italian, Spanish, or Middle English. Measurable patterns do emerge, however, that constrain what the text can be.

## Data and Limitations

- Text: Zandbergen-Landini ZL3b transliteration (voynich.nu), roughly 39,000 words. Words containing illegible glyphs are excluded. Uncertain spaces count as spaces; joining them changes h2 from 2.24 to 2.25.
- `ch`, `sh`, `cth`, `ckh`, `cph`, and `cfh` count as a single glyph.
- Controls: Caesar (Latin), Dante (Italian), Don Quixote (Spanish), and Chaucer (Middle English), one author per language. They are not 15th-century herbals, and there are no Germanic, Slavic, Semitic, or Asian controls.
- The EVA labels (`daiin`, `chedy`) are transcription conventions, not pronunciations.

## 1. Text Structure (10,000 words per sample)

| Measure | Voynich A | Voynich B | Latin | Italian | Spanish | Middle English |
|---|---|---|---|---|---|---|
| Conditional entropy h2 (bits) | 2.33 | 2.02 | 3.28 | 3.11 | 3.02 | 3.23 |
| Glyph-position rigidity (bits) | 0.72 | 0.79 | 0.19 | 0.30 | 0.29 | 0.29 |
| Distinct words | 2,975 | 2,302 | 3,404 | 2,783 | 2,318 | 2,507 |
| Length standard deviation | 1.60 | 1.58 | 2.88 | 2.22 | 2.48 | 2.02 |
| Identical consecutive word, relative to shuffling the line | 0.93× | 0.89× | 0.13× | 0.13× | 0.09× | 0.05× |

- **Position-fixed glyphs:** `q` is initial 99% of the time, `n` final 99%, `m` final 97%, `y` final 88%.
- **The line matters:** 15.4% of line-final words end in `m`, compared to 1.0% line-internally.
- **The paragraph matters:** `p`/`f` appear in 22.2% of words on the first line and in 1.3% of the rest. 85.5% of paragraphs start with `p`, `t`, `k`, or `f`; on all other lines, 8.7%.
- **Joins between words:** the end of a word constrains the start of the next (B: 0.24 bits; Italian: 0.14; Latin: 0.03). For example, `r→a` occurs 3.7 times more often than expected.
- **Word order:** a signal exists (B: 0.15 bits, z=12.9), smaller than in the controls (0.19–0.31). In B, about 0.09 bits remain unexplained by the join rule.

## 2. Sections, Scribes, and Illustrations

| % of words | Herbal A | Pharmaceutical A | Herbal B | Balneological B | Recipes B |
|---|---|---|---|---|---|
| starts with `qo` | 8.9 | 12.2 | 9.6 | 24.3 | 16.9 |
| ends in `edy` | 0.1 | 0.5 | 13.4 | 26.0 | 14.6 |
| starts with `cho` | 10.9 | 6.9 | 2.0 | 0.3 | 2.7 |
| ends in `ol`/`or` | 24.1 | 29.8 | 8.8 | 14.9 | 9.1 |

- **There are two varieties, A and B.** Within Herbal, with the same type of illustration, A and B differ (p=0.001).
- **Topic also matters.** Holding the hand fixed and taking 40 words per page, vocabulary changes with section: Hand 2, Herbal and Balneological; Hand 3, Herbal (only 5 pages) and Recipes; Hand 1, Herbal and Pharmaceutical (p=0.001 in all three cases). In Hand 1, Section 15 attributes the shift to the block of folios rather than the illustration. Alternative not ruled out: that the copying period changes rather than the topic.
- **A vocabulary-based classifier** gets the section right on 171 of 185 pages (always picking the majority class would get 95 right). Page length is not equalized here.
- **Astronomy and Zodiac:** 46.5% of zodiac labels start with `ok`/`ot`, versus 8–14% of running text in the main sections. Out of 344 labels, initial `qo` appears in only 0.3%.
- **Container labels:** among those 5–8 glyphs long, 90% (n=29) never recur in the manuscript; among plant-part labels, 53% (n=135). This is the best candidate for proper names or specific terms.
- **Negative result:** plant labels do not appear more often on Herbal pages (38.1%) than in an equal sample of Balneological and Recipes (38.2%).
- **First word on an Herbal page:** unique 57% of the time, but in paragraphs of other sections it is also unique 50% of the time. That is not enough to claim these are plant names.

## 3. Decipherment Attempts

Trigram attack with random search, 4,000 words per trial, and four languages. Direct key, reversed key, vowel-less writing, and merging of 12 or 25 frequent pairs (verbose cipher) were tested.

| Text | Dictionary hits (words of 4+ letters) |
|---|---|
| Control: real texts encrypted with a simple key | 70–94%, same as plaintext |
| Control: homophonic cipher, with vowels | 72–94%, text recovered |
| Voynich, all variants with vowels | 1–28% |
| Voynich, without vowels | 0–39% |
| Voynich with shuffled letters (noise) | 0–37% |

- The Voynich falls in the noise range. The outputs with the most hits are degenerate, of the form `lalea la le lal e le`.
- Stability test: when deciphering two halves separately, a real cipher yields the same key on 18 of 18 glyphs. Voynich B yields 1 of 18 (Latin) and 7 of 18 (Italian).
- The vowel-less homophonic control failed on Latin, so that specific variant was not ruled out here. Section 13 rules it out by a different route.

## 4. Simulations

Mean distance to the Voynich B signature (0 = identical; Voynich A = 0.10):

| Mechanism | Distance | What fails |
|---|---|---|
| Random letters with 2-glyph memory | 0.13 | Generates no word order |
| Verbose cipher on Italian / Latin | 0.16 / 0.19 | Too few unique words; does not cluster similar words |
| Random letters with 1-glyph memory | 0.20 | Lengths vary too much |
| Table with a moving template | 0.27 | Too many distinct words |
| Self-copying with edits | 0.32 | Clusters too much and varies too little |
| Unencrypted languages | 0.46–0.57 | Entropy and rigidity very different |

The comparison is not neutral: Markov, the table, and the verbose cipher were built from pieces of Voynich B, and I did not tune the parameters. The verbose cipher is my own version inspired by Greshko's (2025) Naibbe, not the original. Distance does not pick a winner; what is useful is the failure column.

## 5. Testable Hypotheses

| | Hypothesis | Confidence | What would refute it |
|---|---|---|---|
| H1 | Not a letter-for-letter substitution of a language like those tested | High (strengthened, Section 13) | A single key that reads both halves of the text |
| H2 | Each "word" encodes little: a syllable, 1–2 letters, or a code | Medium (syllables and the published Naibbe fail, Section 13; chained Naibbe reproduces the core, Section 14, but to produce the block shift it must rebuild two-thirds of its tables, Section 20, and fails to reach three out of four new words, Section 21; with fixed tables it also fails to cluster words by page, Section 25; with per-page tables it preserves an ordering that the Voynich lacks, Section 26; and likewise with many more homophones, Section 27, or with rhymes and split words, Section 28) | A word distribution that requires full-word units |
| H3 | A and B are the same system with different habits, not two languages | Medium-high (strengthened, see Sections 6 and 15 to 17; they are not the extremes of a single scale) | The A→B rules stopping working on held-out pages; this has not happened |
| H3b | B is A rewritten with a fixed, word-for-word conversion | Very low (refuted for the rules tested) | — |
| H4 | `p`/`f` on the first line of a paragraph are variants of `t`/`k` or added ornaments | Medium | Other glyphs fitting just as well (first test below) |
| H8 | Initial `d-` in `daiin`/`aiin` depends on the preceding glyph, not on meaning | High (Section 7) | The dependency disappearing when spaces are measured on the images |
| H9 | `-ol`/`-edy` are grammatical endings with agreement, like `-o`/`-a` | Low (weakened, Sections 7, 18, and 28: rhymes break across line ends, whereas Latin agreement does not) | — |
| H10 | There are firm spaces and weak spaces; weak ones (6–8%) do not always separate words | Medium: the boost from Section 9 is withdrawn in Section 10, and Section 11 confirms this; Section 24 gives one hint in favor and Section 25 another: a large share of repeated pairs are split words; Section 26 replicates it on unused text | Weak pairs having as many uncertain spaces and joined forms as other pairs before the same following letter |
| H11 | Spaces are placed without relation to the units of the text | Very low (refuted, Section 8) | — |
| H12 | Space width depends on the following letter: narrower before `k`, `l`, `a` than before `o` | High for `k` and `l`, medium for `a` (confirmed on new folios, Section 11; Section 12 suggests the preceding letter also matters) | `y\|k` and `y\|l` measuring the same as `y\|o` on other folios using the same metric |
| H5 | `-m` at line end is an abbreviation: it replaces `-l`, `-r`, or `-aiin` after `a`/`o` | Medium-high (Sections 18 to 22: mostly at line end; half as common at paragraph ends, labels, rays, and circles; barely present before an illustration) | Not depending on the free space measured on the images |
| H6 | Container labels are specific names | Low (it edged up slightly in Section 13; in Section 14, containers are no rarer than plants) | Other labels of the same length and context being equally unique |
| H7 | The text carries no message (self-copying or table) | Open (no model, with or without a message, yields all seven signatures, Section 13; the grid of independent pieces fails, Section 14; copying with one glyph changed poorly predicts new words, Section 21; a messageless piece-based model reaches 8.80 out of 9, Section 24, which does not prove it; the long-range test finds no signal requiring a message, but a per-page cipher could produce the same result, Section 25; the short-block model with per-page tables fails on word order and nearby repetitions, and pages showing the same plant do not share vocabulary, Section 26; in the equal-budget head-to-head test, the messageless model wins narrowly, but both fail: the Voynich has too many pairs for one and too little ordering for the other, Section 27; with rhymes and split words, excess pairs remain in B between dissimilar words, almost all between the same families, and no intrinsic ordering is confirmed, Section 28; Hand 2 pairs predict Hand 3 pairs, and vice versa, which S1 does not produce, but directionality does not reach the threshold, Section 29; neither the water color in Balneological nor the Zodiac ring shows up in the vocabulary at the level measured, Section 30; the three-consecutive-words test cannot be run with so little text, Section 31; a neighbor rule without a message explains the families the two hands share, but not their specific pairs, Section 32) | No content-free generator simultaneously reproducing word order, clustering, and the topic effect |
| H13 | The weights of word pieces change by blocks of folios, not by illustration | Medium in A, low in B (Sections 15 to 17) | Another Hand 1 Herbal section next to Pharmaceutical using the pieces of A–G |
| H14 | The sequence `e`+`d` (and with it `-edy`) acts as a switch between A and B, in any position of the word | Medium-high (Sections 17 and 18) | A folio with enough text and between 2% and 8% of words containing `ed` |
| H15 | The line has margin-specific rules: at the start, `ch-`, `sh-`, and `a-` take `d-`, `y-`, `s-`, or `t-`; at the end, the final consonant becomes `-m`. `y-` and `t-` before `ch-`/`sh-` are page-specific; `d-`, `s-`, and `-ly` appear at any break; `-m` marks the margin, occurring at a lower level at any ending | Medium-high for the rule and for `y-`/`t-`, medium for `-m` (Sections 20 to 23; in A, the right margin also attracts words with initial `d-`) | Stripping that glyph not making the first words resemble the internal `ch-`, `sh-`, `a-` words |
| H16 | The line is a unit: the link between the end of one word and the start of the next breaks across line ends | High in B, medium in A (Section 22); words repeated at distance 1–2 do not cross the line break either (Section 26), nor do rhymes in A or B (Section 28), nor the affinity between word families in B (Section 29) | With another transcription, pairs across line breaks matching better than shuffled |
| H17 | Within the line, the link between words weakens across the widest gaps | Medium-high in B, undecided in A (Section 23); the cause shows a hint of habitual pairs rather than distance (Section 24) | On other folios with the same measure, the widest quartile linking as strongly as the narrowest |

### First Test of H4

In words containing `p` (n=1,203) and `f` (n=325) on the first line of a paragraph, I changed that glyph and checked how many become known words in the rest of the text:

| | Unchanged | → `t` | → `k` | → `d` | → `l` | → `r` | → `s` | → `ch` | Delete |
|---|---|---|---|---|---|---|---|---|---|
| `p` | 34% | 56% | 54% | 40% | 46% | 27% | 22% | 21% | 66% |
| `f` | 15% | 55% | 58% | 39% | 35% | 22% | 19% | 19% | 59% |

`t` and `k` fit better than any other glyph, but deleting `p`/`f` fits even better. That partly favors the ornament idea, although shorter words are easier to match. The test does not decide between the two readings.

## 6. Is There a Rule That Converts A into B?

**Result:** partial rules generalize, not a complete conversion.

### Design

- Herbal only, so that the type of illustration is the same in A and B.
- Test folios fixed before fitting (`analysis/holdout.json`), by entire quires: 39 A pages and 14 B pages held out. B only has 8 quires, so this was repeated with 11 other splits that overlap each other.
- Prefix, suffix, or glyph rules, applied to 50% or 100% of cases, up to a maximum of 12. The count was chosen via internal validation.
- Measure: what share of the distance between A and B is closed on the held-out folios. 0% means doing nothing; 100% means predicting B using other B pages.

### Generalization

| | Vocabulary distance (JSD) | Bits per word |
|---|---|---|
| Primary split | 60% | 59% |
| Mean of 12 splits [min, max] | 55% [25, 65] | 58% [34, 69] |
| Changing frequencies only, without creating forms | 4% | −7% |
| Control: A with 4 hidden rules | 85% | 84% |
| Control: Italian → Spanish | 27% | −17% |
| Control: Latin → Italian | 29% | 14% |
| Control: Middle English → Spanish | 38% | −56% |
| Pharmaceutical A → Recipes B (unused sections) | 31% | 22% |
| Pharmaceutical A → Balneological B (unused sections) | 27% | 38% |

- In the hidden-rules control, the method recovered `o→a` and `y→ar` in 4 out of 4 attempts and `ol→edy` in 3 out of 4. It did not recover `ch→qok` as such.
- There is some overfitting: on the primary split, with 12 rules, JSD is 0.40 in training and 0.47 in testing. More rules barely help (0.467 with 20).

### Most Stable Rules

| Rule | Splits (out of 12) | Example per 10,000 words |
|---|---|---|
| `-ol → -edy` | 12 | `chol` 272 → 29; `chedy` 0 → 188 |
| `d- →` (nothing) | 11 | `daiin` 486 → 211; `aiin` 48 → 205 |
| `-o → -dy` | 9 | |
| `-chy → -ar` | 8 | |
| `cho- → che-` | 7 | |

### Do They Connect Specific Words?

- **In favor:** the rules create 770 forms absent from A and from training B. 18.7% exist in other pages of B, versus 7.0% with random rules (p=0.003).
- **In favor:** in 5 of 11 prefix or suffix rules, the learned change is the one that best matches stems in A to those in unseen B.
- **Against:** the advantage is small (`-edy` 0.60; `-eey` 0.58), and in the other 6 rules there is a better substitution.
- **Against:** with an A whose stems and endings are randomly shuffled, the rules improve JSD by the same amount (0.121 on average in both cases, 6 splits). In bits per word, real A improves twice as much (1.97 versus 0.99). Much of the gain comes from redistributing endings, not from matching words.
- **Not fixed:** `chol` and `chedy` coexist in B, and `dol` does not turn into `dedy` (0 cases in Herbal B; 2 in all of B, see Section 7).

### What Changes in the Hypotheses

- **H3, strengthened:** A and B share stems and mechanism, and differ mainly in endings.
- **H3b, refuted** for this kind of rule: no fixed conversion explains B.
- **H7, remains open:** two different writing habits fit both a text with a message and one without.
- **Unresolved:** whether the difference is dialect, orthography, cipher table, or scribal evolution. A and B also coincide with different hands, so scribe cannot be separated from variety.
- **Caution regarding circularity:** Currier separated A and B in part by endings such as `-dy`. That `-edy` distinguishes them is not a new finding; that the rules succeed on unseen pages is new information.

The context test inside B is in Section 7.

## 7. Does Context Decide Between `-ol`/`-edy` and Between `d-`/No `d-`?

**Result:** initial `d-` is well predicted by the last glyph of the preceding word, only within the line. The `-ol`/`-edy` choice is barely predictable.

### Method

- The variant is predicted given the stem. The measure is the percentage of remaining uncertainty eliminated by each block on unseen quires. 0% means no help; below 0 is noise.
- Blocks: section and hand; layout (position in line and paragraph); join (final glyph of the preceding word and initial glyph of the following word); remainder of neighboring words; words at distance 2.
- Layout and neighbors are separated by using only line-internal words and adding neighbors after layout.
- Words adjacent to an uncertain space are excluded, because `or,aiin` could be a single word. The controls do not have this issue.

### Result and Controls (Line-Internal)

| Pair | n | Section + layout | Join | Rest of neighbors |
|---|---|---|---|---|
| Voynich B: `aiin`/`daiin`, `ain`/`dain` | 505 | 4% | **46%** | 1% |
| Voynich B: all words with and without `d-` | 1,216 | 9% | **34%** | −1% |
| Voynich B: `chol`/`chedy`, `shol`/`shedy` | 858 | 3% | 6% | 0% |
| Voynich B: all stems, `-ol`/`-edy` | 1,401 | 0% | 3% | −1% |
| Italian, join: e/ed, a/ad, o/od | 1,461 | −2% | 42% | −1% |
| Italian, join: amor/amore | 916 | 0% | 30% | 1% |
| Latin, join: a/ab, e/ex, ac/atque | 592 | −1% | 40% | −1% |
| Italian, grammar: -o/-a | 1,035 | 0% | 14% | **33%** |
| Italian, grammar: -o/-i | 1,114 | −1% | 19% | **19%** |
| Latin, grammar: -um/-o | 691 | 0% | 13% | **13%** |
| Simulated cipher, random homophones | 1,058 | −1% | −2% | −6% |
| Simulated cipher, cycling homophones | 1,050 | −1% | 9% | **28%** |
| Simulated cipher, homophone by next glyph | 1,063 | 1% | 41% | −1% |

The Latin pair -us/-um has only 200 cases and is unreliable (8% total). On the Voynich pairs, neighbors always beat 39 shuffles within the same page and line zone (p=0.025, the minimum possible with that test).

### Layout

- **`d-` at line start:** in B it appears in 90% of cases (n=195), versus 36% line-internally. In A, 82% and 75%.
- **The join does not cross the line break.** After `r`, in B, `d-` occurs in 6% of line-internal cases (n=452) and in 91% when `r` ended the previous line (n=22).
- Across all positions, layout and section alone explain 18% of `d-` in B, and 0% to 5% of `-ol`/`-edy`.

| % with `d-` after… | `y` | `l` | `n` | `r` | `s` |
|---|---|---|---|---|---|
| Voynich B | 70 | 48 | 24 | 6 | 1 |
| Voynich A | 93 | 88 | 78 | 50 | 22 |

The ranking is the same in A and B; the overall level shifts.

### `-ol`/`-edy`: Page and Section

- The small signal comes from the following word (4–8%), not the preceding one (0%).
- The proportion changes with section: `chedy`/`shedy` are 94% in Balneological and 79% in Recipes.
- It varies across pages more than expected by chance for the same section and hand (×1.4 for `ch`/`sh`; ×2.2 across all stems).
- It does not alternate: a cipher cycling through homophones in turn would produce less variation than chance (×0.37 in the simulation).

### The `dol`/`dedy` Gap

This is a general rule about which glyph may precede `e`, not a quirk of `d`.

| Stem | with `-ol` | with `-edy` | expected `-edy` |
|---|---|---|---|
| `d` | 43 | 2 | 141 |
| `s` | 45 | 0 | 148 |
| `l` | 35 | 0 | 115 |
| `r` | 18 | 0 | 59 |
| `p` | 16 | 0 | 53 |
| `q` | 136 | 1 | 447 |

- In B, `e` follows `ch`, `sh`, `k`, `t`, and their combinations 25–71% of the time. After `d`, `l`, `r`, `s`, `p`, `f`, `a`, `o`, or `q`, between 0% and 2.4%.
- In A this repeats (13–32% versus 0–6%), even though the rule was inferred by looking at B.
- With a `ch` or `sh` in between, the gap disappears: `dchedy` 28, `dshedy` 32, `lchedy` 115.
- It does not depend on stem shortness: `ch`, `sh`, `k`, and `t` are single-glyph stems and do take `-edy`.

### What Changes in the Hypotheses

- **Strengthened, H8:** `daiin` and `aiin` behave like variants of the same form governed by the join, just like "e/ed".
- **Strengthened, H3:** A and B share the join rule and the `e` rule.
- **Weakened, H9:** `-ol`/`-edy` does not behave like Italian or Latin agreement.
- **Weakened:** a cipher that picks homophones randomly word by word does not produce the `d-` rule. One that selects them in turn does not fit `-ol`/`-edy` either.
- **Weakened, H4 in its simple version:** `p` and `f` almost never precede `e`, while `t` and `k` do. They are not simply interchangeable.
- **Still open, H7:** a join rule can come from a language, from a cipher, or from a scribal habit.
- **Limitation:** the fact that context does not predict `-ol`/`-edy` does not prove they are equivalent. `chol` and `chedy` could be two different words.

The test on spaces is in Section 8, which refines the reading of `daiin`/`aiin` as variants.

## 8. Are Spaces Real Word Boundaries?

**Result:** most mark real units of the system, without telling us whether those are words, syllables, or cipher groups. A minority, concentrated in a few joins, behave as if there were no break.

**Recalculated figures.** The first version counted as a normal space any break left by an illustration in the middle of a line: 742 joins, 2.4% of the total, distributed unevenly (5.3% in A and 1.1% in B). Without them no conclusion changes. What shifts most is `d-` after `s` in A (from 22% to 15%) and merging of weak pairs in B (from 29.6% to 26.8%). The tables already carry the new values.

### Do Neighboring Glyphs Predict the Space?

Percentage of the uncertainty "is there a space here?" eliminated on unseen data, with about 10,000 words per text and no uncertain spaces.

| Text | 1 glyph per side | 3 glyphs per side | 1 glyph, shuffled words |
|---|---|---|---|
| **Voynich A** | **71%** | **76%** | 72% |
| **Voynich B** | **78%** | **83%** | 79% |
| Italian | 38% | 60% | 40% |
| Latin | 37% | 66% | 37% |
| Spanish | 47% | 66% | 46% |
| Middle English | 41% | 66% | 42% |
| Latin with scribal spellings | 55% | 75% | 55% |
| Italian, one space per syllable | 61% | 81% | 56% |
| Italian, blocks cut at random | −1% | −11% | 12% |
| Verbose cipher, letter → group, real spaces | 42% | 62% | 43% |
| Verbose cipher, 1–2-letter blocks | 27% | 57% | 27% |
| Naibbe-like cipher | 85% | 93% | 85% |

- Spaces in the Voynich are far more predictable than in natural languages. With more context the gap narrows and moves closer to scribal Latin and syllables.
- Shuffling words changes nothing: predictability comes from each glyph having its place inside the word, not from joins.
- **By itself this does not prove false spaces.** Distinct spellings at the start and end (long s, v/u, abbreviations) also raise the figure. I generated that Latin with my own rules.
- It does rule out randomly placed spaces, which would be unpredictable.
- The Naibbe-like cipher is built from pieces of Voynich B, so its high value is not an independent test.

### Are Joins the Same Within and Across Words?

This compares which glyph pairs are favored or avoided across a space versus within a word. Uncertain spaces and single-glyph words are excluded.

| Text | Within/across similarity (rho) | With shuffled words | Rule strength across spaces (within = 1) |
|---|---|---|---|
| **Voynich A** | **0.70** | 0.38 | 0.20 |
| **Voynich B** | **0.61** | 0.25 | 0.20 |
| Italian | 0.20 | 0.08 | 0.10 |
| Latin | 0.08 | 0.00 | 0.00 |
| Spanish | −0.01 | −0.03 | 0.00 |
| Middle English | 0.11 | 0.03 | 0.00 |
| Italian by syllables | 0.50 | 0.20 | 0.25 |
| Italian, random blocks | 0.96 | 0.53 | 1.10 |
| Verbose cipher, letter → group | 0.01 | 0.06 | 0.05 |
| Naibbe-like cipher | 0.11 | 0.11 | 0.00 |

- Similarity is high and holds across Herbal, Balneological, and Recipes in B (0.56–0.64). Comparable pairs cover slightly more than 60% of joins.
- The rule is the same, but much weaker across a space. If spaces were arbitrary cuts, the strength would be near 1.
- The shuffled column does not apply the same filter for single-glyph words. In A, part of the similarity (0.38) remains even after shuffling.

**The `d-` test** (% with `d` before `aiin`, `ain`, `air`, `ar`, `al`, `am`, `or`, `ol`):

| Preceding glyph | B, after space | B, within | A, after space | A, within |
|---|---|---|---|---|
| `y` | 63% | 52% (n=29) | 92% | 83% (n=47) |
| `l` | 44% | 10% | 85% | 35% |
| `n` | 21% | 6% (n=17) | 76% | 0% (n=2) |
| `r` | 5% | 1% | 48% | 1% |
| `s` | 1% | 0% | 15% (n=52) | 0% |

The ranking is the same within and across words: `yd` is favored, `rd` and `sd` are avoided. Within words the rule is stricter.

### Firm and Weak Spaces

- Spaces marked uncertain by the transcription average 8–9%, but reach 28–47% in `r|a`, `s|a`, `l|a`, `l|k`, and `o|l` (B). After `n` before `ch` or `sh`, and in `y|o`, they are 0–1%.
- I defined weak joins as those with 25% or more uncertain spaces in half of the quires, and measured them in the other half. They represent 8% of spaces in B and 6% in A.
- When joining the two words of a non-uncertain weak join, the result is an already-existing word 26.8% of the time in B and 15.5% in A. For firm joins, 2.7% and 2.9%.
- This depends on the join type, not on the specific word pair: other words sharing the same join give nearly the same rate (24.2% in B).
- **Limitation:** "uncertain" is the transcribers' judgment. Distances are measured in Sections 9 to 11.

### Does `chol`/`chedy` Follow a Similar Rule?

% of uncertainty eliminated in B by each neighboring glyph, controlling for section and hand:

| Variant | End of preceding word | Start of following word |
|---|---|---|
| `d-` / no `d-` | **31** | 1 |
| `l-` / no `l-` | **11** | 1 |
| `o-` before `k`, `t` / no `o-` | **15** | 0 |
| `y-` / no `y-` | **13** | 1 |
| `qo-` / `o-` | **11** | 0 |
| `ch-` / `sh-` | 0 | 2 |
| **`chol`/`chedy`, `shol`/`shedy`** | **−1** | **7** |
| `-ar` / `-al` | 0 | 7 |
| `chey`/`chedy`, `shey`/`shedy` | 3 | 3 |
| `chor` / `chol` | 0 | 0 |
| `-aiin` / `-ain`, `-eedy` / `-edy`, `chedy` / `chdy` | 0 | 0 |

- **The end of the preceding word does not affect `chol`/`chedy`:** `-edy` occurs 83–89% of the time after `y`, `l`, `n`, or `r`. Looking two glyphs back shows no clear pattern either.
- **The following word has a small effect:** `-edy` is 95% before `q` and 33% before `k` (n=21). `l|k` happens to be a weak join.
- Removing `q-` from the following word lowers the effect from 6.9 to 4.5. Part of it is that `q-` prefers to follow `y`, not that `chedy` is chosen for the next word.
- **General pattern:** word starts adjust to the end of the preceding word; word ends depend little on the next word. Fourteen variants were tested, so effects of 3 points or less are inconclusive.

### What Changes in the Hypotheses

- **Gains, H10:** there are weak spaces that do not always separate units.
- **Refined, H8:** `aiin` after `r` or `s` may partly be the end of the preceding word rather than a variant of `daiin`. This fits `d-` rising to 90% at line start, where the break is certain.
- **Gains slightly, H2:** the units resemble syllables more than words in the tested languages.
- **Gains, H3:** A and B share the same joins.
- **Loses, H9:** `chol`/`chedy` does not follow the preceding-word rule either. It is a different choice from `d-`.
- **Weakened:** a cipher that generates each word independently. None of the simulated ones reproduces the similarity across joins.
- **Refuted, H11:** spaces are not placed at random.
- **Still open, H7:** a messageless writing habit can also adjust the start of each word to the preceding one.

**Recommended next test:** measure on high-resolution images the width of `r|a`, `s|a`, and `l|k` spaces versus `y|q`, `y|o`, and `n|ch`. That is the only way to confirm weak spaces without relying on transcribers' judgment.

## 9. Are Weak Spaces Narrower on the Parchment?

**By the criterion set in advance, the result is inconclusive.** Weak spaces measure roughly half as wide as firm ones (index 0.52; 95% CI from 0.46 to 0.57). The interval crosses the 0.50 threshold, so they cannot be called "accidental" or "intermediate." It is ruled out, however, that they are as wide as firm spaces.

The method and criterion were written before downloading the images: [prerregistro_espacios.md](protocols/preregistration_spaces.md), with date and hash in `prerregistro_espacios.sha256.txt`.

### Sample and Quality Controls

Eight Yale folios (18.8 MB): 1v, 99r, and 58v (A); 39v, 76v, 105v, 113v, and 66r (B). That gives 241 lines and 10,568 glyph joins.

| Control | Result |
|---|---|
| Traced lines versus transcribed lines | 241 of 241, checked one by one on the image |
| Each transcription fits its own line better than the two above and below | 265 of 265 segments |
| Mark placed between the two correct glyphs, 72 random joins | 71 correct, 1 doubtful |
| Unmeasurable joins | 118 (1.1%) |

The glyph-placement program does not know where spaces are. The review of the 72 joins was not fully blind: the category was hidden, but the letters and gap were visible.

### Main Result

The gap is the smallest horizontal distance between ink pixels, in mean line glyph widths. The increment subtracts how far those letters already sit apart within a word. The index is weak increment / firm increment: 0 means like intra-word; 1 means like a firm space.

| Category | Cases | Mean gap | Increment (95% CI) |
|---|---|---|---|
| Intra-word | 7,955 | 0.18 | — |
| Weak | 205 | 0.95 | 0.58 (0.52–0.64) |
| Firm | 592 | 1.24 | 1.11 (1.09–1.16) |

![Crops selected by percentile, not by eye](figures/recortes_huecos.png)

| Variant | Index (95% CI) | Classification |
|---|---|---|
| **Primary** | **0.52 (0.46–0.57)** | **Inconclusive** |
| Control for curved strokes (central rows) | 0.56 (0.49–0.61) | Inconclusive |
| Completely empty columns | 0.52 (0.47–0.58) | Inconclusive |
| Normalized by height | 0.53 (0.47–0.58) | Inconclusive |
| Whole-folio resampling | 0.52 (0.40–0.61) | Inconclusive |
| Same control for weak and firm | 0.66 (0.61–0.71) | Intermediate |
| Excluding uncertain spaces | 0.62 (0.55–0.68) | Intermediate |
| Uncertain weak spaces only (59) | 0.27 (0.22–0.31) | Accidental |
| Currier A | 0.42 (0.30–0.55) | Inconclusive |
| Currier B | 0.54 (0.48–0.60) | Inconclusive |
| Using medians (not preregistered) | 0.44 (0.36–0.47) | Accidental |

- **Weak spaces are not normal intra-word gaps.** Only 7.8% fall below the threshold that best separates "intra-word" from "firm."
- **Nor are they firm.** No variant reaches 0.80, even at the upper end of its interval.
- **The label depends on the method.** Depending on the variant it comes out "accidental," "intermediate," or "inconclusive." For that reason no single label is chosen.
- **The shape of `r`, `s`, `l`, `y` does not explain it:** in the central rows, without curved tails, the index barely changes.
- **Hand 3:** 0.42 (0.31–0.66) in A and 0.60 (0.52–0.68) in B. The intervals overlap: no difference is demonstrated.

### Two Groups or a Continuous Scale?

The pairs `ra`, `sa`, `la`, `lk`, `ol` average 0.28 without a transcribed space, 0.65 with an uncertain space, and 1.07 with a definite space. In the combined histogram there is no trough between groups. That fits a continuous scale that the transcriber cuts at some point, but does not prove it: two overlapping groups would look similar.

There is also **circularity**: transcribers were already guided by width. A narrow `ra` was recorded as joined and a wide one as separated. That widens the gap between weak and intra-word, and therefore raises the index.

### `aiin` and `daiin`: Marginal Power

| | Cases | Gap | Increment |
|---|---|---|---|
| `aiin` after `r`, `s` | 43 | 1.05 | 0.63 |
| `daiin` after `y` | 19 | 1.32 | 1.19 |

- **With the planned control** the difference is −0.56 (−0.80 to −0.29): the gap before `aiin` is smaller.
- **That control is not symmetric:** `yd` appears only 4 times within words. Using the same control on both sides drops it to −0.34 (−0.55 to −0.15), and in the central rows to −0.16 (−0.37 to 0.06), which includes zero.
- **Reading:** there is a hint that `aiin` sits tighter, without a firm conclusion. With 19 cases only differences of about 0.8 standard deviations are detectable, and 12 of the 19 come from two folios (105v and 76v). In A there are 6 and 4 cases: nothing can be said.
- **`aiin` is not special:** it measures the same as other `r|a` and `s|a` joins (1.05 and 1.03).
- **`daiin` at line start** (17 cases) has no preceding gap. It starts 0.3 glyph widths farther in than other words (0.05 to 0.53). This is descriptive only.

### What Changes in the Hypotheses

- **H10, somewhat strengthened (corrected in Section 10):** it passed the test that could have refuted it, because weak spaces do not measure the same as firm ones. It remains to be known whether they are accidental breaks or an intentional smaller separation.
- **Weakens the idea that all transcribed spaces are equivalent.** It is advisable to treat uncertain spaces in weak pairs as joins: they measure much less (index 0.27).
- **`aiin`/`daiin` as context-driven variants (Section 7):** neither gains nor loses.

**Next test:** expand to folios with many `y daiin`. With about 60 cases per group a half-standard-deviation difference would be detectable. An independent second transcription would help address circularity.

### Deviations from the Preregistration

All were decided before computing results by category, except the last.

1. **Ink threshold:** the initial one missed faint ink. The Sauvola parameter was lowered, a minimum per-page contrast was added, and specks smaller than 30 pixels rather than 12 were removed.
2. **Lines:** automatic tracing skipped lines. The starting height of every line was set manually, along with lateral bounds where an illustration touches the text. No gap position was adjusted manually.
3. **Hole on 99r:** its first line was measured in two segments.
4. **Control for `q`:** there is only one `q` within a word. Without firm spaces before `q`, the index is 0.50 (0.45–0.56) (post hoc).

## 10. Weak Spaces by Pair, Mixture, and Baseline

**Neither pairs that are real spaces versus joins, nor two mixed populations, appear.** Much of the narrowness of weak spaces is due to the following letter: before `a` and `k`, spaces of other pairs are narrow too. For that reason, the boost Section 9 gave to H10 is withdrawn.

Everything in this section is exploratory: it uses the same 8 folios and was decided after seeing the results.

### Breakdown by Pair

![Gap of each join by pair](figures/huecos_por_pareja.png)

| Pair | Spaces (uncertain) | Raw gap (95% CI) | Baseline cases | Intra-word baseline (95% CI) | Increment (95% CI) |
|---|---|---|---|---|---|
| `o\|l` | 21 (11) | 0.73 (0.64–0.83) | 305 | 0.22 (0.20–0.24) | 0.51 (0.41–0.61) |
| `l\|k` | 36 (12) | 0.82 (0.76–0.88) | 82 | 0.33 (0.29–0.36) | 0.49 (0.43–0.56) |
| `l\|a` | 16 (5) | 0.84 (0.66–1.03) | 42 | 0.24 (0.19–0.29) | 0.60 (0.42–0.78) |
| `s\|a` | 19 (4) | 1.00 (0.80–1.20) | 34 | 0.53 (0.44–0.64) | 0.47 (0.26–0.69) |
| `r\|a` | 113 (27) | 1.04 (0.98–1.11) | 39 | 0.39 (0.33–0.46) | 0.65 (0.56–0.74) |

- **Pair ordering exists in the raw gap** (p < 0.001, permuting within folio), but explains only 10% of the variance and the pairs overlap heavily.
- **After subtracting each pair's baseline, the differences are not demonstrated** (p = 0.06; 4% of the variance).

### By Scribe and Variety

Mean gap of weak spaces and case counts:

| Pair | Hand 1, A | Hand 3, A (58v) | Hand 2, B | Hand 3, B (105v, 113v) | Hand 5, B |
|---|---|---|---|---|---|
| `o\|l` | 0.80 (5) | 0.47 (1) | — | 0.70 (14) | 1.11 (1) |
| `l\|k` | 0.80 (7) | 1.04 (2) | 0.69 (3) | 0.82 (20) | 0.84 (4) |
| `l\|a` | — | 0.59 (7) | — | 1.12 (7) | 0.69 (2) |
| `s\|a` | 1.09 (1) | 0.90 (6) | 0.80 (4) | 1.16 (8) | — |
| `r\|a` | 0.99 (5) | 0.90 (21) | 1.04 (20) | 1.11 (61) | 0.93 (6) |
| Firm | 1.11 | 1.23 | 1.34 | 1.23 | 1.09 |

- **Hand 3:** for the same pair, weak spaces are 0.23 narrower in A than in B (CI 0.05 to 0.39), whereas firm spaces measure the same (1.23). This is only a hint: the entire A side is a single folio, and its baselines sometimes have only 2 cases.
- The other cells are too small to compare pairs within each scribe.

### One Bell Curve or Two Populations?

- **A mixture of "joins" and "firm spaces" is ruled out.** Without subtracting the baseline, joins sit at 0 and firm spaces at 1.15; weak spaces cluster between them (mean 0.59). That model fits much worse than a single population (ΔBIC > 300) and fails to reproduce the distribution (p < 0.002).
- **There is a single peak** (Silverman's test, p = 0.68), including in `r|a` alone (p = 0.72).
- **The method would have spotted the mixture:** on simulated mixtures of 205 cases it detects it almost always (98–100%), even with only 10% joins.
- **The shape is not a symmetric bell curve:** it is right-skewed. Two heavily overlapping bell curves (0.41 and 0.72) fit almost as well as a single skewed population (ΔBIC 2.3), and neither lies near the extremes.
- **Limitation:** the narrowest gaps were already transcribed as joins and are absent from this sample. When including them, `ra` and `sa` still lack a trough. In `la` and `lk`, two bell curves fit better (0.28 and 0.74), though there are still no two clear peaks.

### Audit of the Intra-Word Baseline

- **Visual review:** 196 cases, all of `ra` (39), `sa` (35), and `la` (42), plus 40 of `lk` and 40 of `ol`. There are 2 bad cases: one misaligned `lk` on 113v and one doubtful reading of `s` on 99r. Without them the index moves from 0.52 to 0.53.
- **Joins with a visible gap:** 15 cases transcribed as joined appear to have a space (6 `ra`, 4 `sa`, 5 `lk`). This is a judgment by a single reader, blind to the measurement. Removing them raises the index to 0.54, and it is an extreme correction because it removes only wide cases.
- **`sa` is the least reliable baseline:** 34 cases, and 41% exceed 0.51. Almost always it is an initial `s`, separated from the rest of the word.
- **The asymmetry did matter.** Weak spaces had the exact pair subtracted (0.37) while firm spaces only had the right letter subtracted (0.13). Using the same baseline for both (left letter plus right letter) yields 0.32 and 0.25, and the index rises to **0.63 (0.57–0.69)**.

The preregistered verdict does not change, because the method was fixed beforehand. But 0.52 underestimates weak spaces; 0.63 is a better estimate and would fall into "intermediate."

### The Missing Control: The Following Letter

Firm spaces are followed by `o`, `q`, `ch`, `sh`, and weak spaces by `a`, `k`, `l`. Different letters were being compared.

| Space | Increment with same baseline (95% CI) | Relative to firm |
|---|---|---|
| Firm | 1.00 (0.95–1.04) | 1 |
| Other pairs before `a`, `k`, `l` (188) | 0.75 (0.69–0.81) | 0.75 (0.68–0.81) |
| Weak (205) | 0.63 (0.58–0.68) | 0.63 (0.57–0.69) |

- **After the same letter, the space changes with the next:** `n,y|a` measures 0.98 and `n,y|o`, 1.33; `y|k` measures 0.85 and `y|o`, 1.39.
- **Before the same letter, weak spaces nearly match:** `r,s,l|a` measures 1.01 and `n,y,d|a`, 0.99; `l|k` measures 0.82 and `y,r,n|k`, 0.89.
- **A small difference remains:** −0.12 (−0.21 to −0.03). Using definite spaces only, it is −0.05 (−0.14 to 0.04), which includes zero.
- **The exception is `o|l`:** 0.73 versus 1.07 for other spaces before `l`. That is 21 cases, 11 uncertain. It is the clearest candidate for a partial join, but after `o` other spaces are also narrow, so it is not proven.

### What Changes in the Hypotheses

- **H10 returns to "medium."** Section 9 strengthened it because weak spaces measured less than firm ones, but other spaces before `a`, `k`, `l` also measure less. It retains the statistical support of Section 8 and the uncertain spaces: 24% in `r,s,l|a` versus 5% in `n,y,d|a`.
- **The two-class version loses force** (real space versus join). A gradual scale fits better.
- **Weak spaces transcribed as definite** behave like other spaces before the same letter. Caution should focus on the **uncertain** ones.
- **A new idea gains ground (tested in Section 11):** space width depends on the following letter. It is refuted if, on new folios and under a prespecified criterion, `y|a` and `y|k` measure the same as `y|o`.

## 11. Does Space Width Depend on the Following Letter?

**Yes. On 12 new folios, under the criterion sealed before downloading them, the space is narrower before `k`, `l`, and `a` than before `o` (H12 confirmed).** It is not due solely to stroke shape. It does not appear inside words either, nor does it vary with which word follows, so the cause remains undecided.

`n|a` stays suggestive. `o|l` meets the criterion, but with a serious caveat (below).

### Sample and Controls

- **Folios:** A: 58r, 1r, 56r, 8r, 21v, 99v. B: 76r, 75r, 104r, 108r, 111r, 48v. That gives 382 lines, 3,135 spaces (267 uncertain), and 12,659 intra-word joins, excluding the worst-fitting 5% of segments.
- **1r stays.** It is faint, but all 28 of its lines were traced, no segment falls in the worst 5%, and only 1 of 24 checked marks was misplaced (the limit was 4).
- **Alignment:** I visually checked every line against the transcription. Out of 474 segments, only one short label on 75r fits neighboring text better.
- **Audit:** no misplaced mark in 72 random joins. I performed it myself: the crop did not show the category, but the letters are visible.

### Preregistered Contrasts

![Prediction and result of the five contrasts](figures/contrastes_letra_siguiente.png)

Differences in mean glyph widths, comparing within each folio, in the central band of the letter body (where ascenders and descenders do not reach).

| Contrast | Cases | Predicted | Observed (95% CI) | 99% CI | Verdict |
|---|---|---|---|---|---|
| `y\|k` − `y\|o` | 60 / 295 | −0.56 | **−0.63** (−0.72 to −0.54) | −0.75 to −0.50 | Confirmed |
| `y\|l` − `y\|o` | 129 / 295 | −0.24 | **−0.32** (−0.39 to −0.24) | −0.42 to −0.22 | Confirmed |
| `y\|a` − `y\|o` | 22 / 295 | −0.21 | **−0.23** (−0.38 to −0.10) | −0.43 to −0.05 | Confirmed, narrowly |
| `n\|a` − `n\|o` | 34 / 134 | −0.27 | **−0.21** (−0.37 to −0.04) | −0.41 to 0.00 | Suggestive |
| `o\|l` − `y,r,l\|l` | 31 / 161 | −0.40 | **−0.53** (−0.67 to −0.40) | −0.71 to −0.37 | Confirmed, with caveat |
| `y\|q` − `y\|o` (secondary) | 395 / 295 | — | −0.35 (−0.40 to −0.30) | −0.42 to −0.28 | Confirmed |
| `y\|ch,sh` − `y\|o` (secondary) | 253 / 295 | — | −0.17 (−0.23 to −0.11) | −0.24 to −0.09 | Confirmed |

### The Three Medium-Power Contrasts

- **`y|a`: confirmed, but fragile.** There are 22 cases. The 99% interval remains below zero when dropping any single folio, though in the worst case by only 0.01. At full height the difference is not visible (−0.10; −0.29 to 0.08), and without the lines with manually set bounds it drops to suggestive.
- **`n|a`: suggestive, not confirmed.** The 99% interval touches zero. The direction matches the prediction; the magnitude is not pinned down. On 111r, the folio with the most cases (11), there is no difference (+0.06).
- **`o|l`: replicated under the sealed rule, but the sample does not allow interpreting it as a narrower space.**
  - Using only the 14 definite cases, the difference is −0.41 (−0.58 to −0.24): same sign and more than half, as required.
  - Out of 520 `o-l` joins, 489 have no space. There is a single group of widths with a long tail, not two.
  - Only 9 of the 31 "spaces" exceed 0.8 widths. Counting those transcribed as joined, 2.3% of `o-l` joins exceed 0.8; that is the longest tail reached by pairs that almost never carry a space (0.4% average, maximum 2.3%).
  - Many of those spaces may be normal intra-word variation that the transcriber marked as a break.
  - The comparable cases are all from B, and 129 of the 161 reference spaces are `y|l`.

### Is It Only Stroke Shape?

| Contrast | Central band | Full body | Full height | Central band, subtracting the letter's intra-word gap |
|---|---|---|---|---|
| `y\|k` | −0.63 | −0.56 | −0.45 | −0.58 (−0.67 to −0.48) |
| `y\|l` | −0.32 | −0.35 | −0.49 | −0.27 (−0.35 to −0.19) |
| `y\|a` | −0.23 | −0.25 | −0.10 | −0.23 (−0.38 to −0.09) |
| `n\|a` | −0.21 | −0.19 | −0.25 | −0.21 (−0.37 to −0.04) |

- **It is not just shape** in `y|k`, `y|l`, and `y|a`: the narrowing appears in the central band and persists after subtracting each letter's baseline.
- **In `l`, shape adds something:** at full height the difference grows, because its tail tucks under the preceding letter.
- **In `o|l`, this control says little:** the right letter is the same on both sides, so the baseline cancels out.

### Calligraphic Habit or Something About the Word?

- **Within words there is no narrowing.** Relative to `o`, gaps before `k`, `a`, and `l` change by 0.00 (−0.02 to 0.03), +0.01 (−0.01 to 0.02), and +0.05 (0.03 to 0.08). There was room to see it: the mean gap before `o` is 0.38. As sealed, this null does not rule out a calligraphic component.
- **It does not depend on the specific word.** Holding folio, preceding letter, and the first two following glyphs fixed, word identity explains no more than chance (23.3% versus 21.3%; p = 0.22). The slope with frequency is −0.007 (−0.016 to 0.001), well below the 0.05 threshold.
- **Prespecified interpretation for "no" and "no":** it is a space-specific rule, with no settled explanation. There is no support for a linguistic pause varying with each word. A pause tied to the initial letter or class cannot be separated from calligraphy with these data.

### Attempts to Knock It Down (Exploratory)

- **Permuting within folio:** p < 0.001 for `y|k`, `y|l`, and `o|l`; 0.007 for `y|a`; 0.015 for `n|a`.
- **Within the same line,** adjusting for position, preceding letter, and word length, the ranking relative to `o` is: `k` −0.43, `q` −0.29, `a` −0.26, `l` −0.19, `sh` −0.15, `ch` −0.11. All intervals exclude zero.
- **Transcriber bias:** if only joins with gap greater than 0.8 are counted, whether or not a space is transcribed, `y|k` drops to −0.41 (−0.52 to −0.30) and `y|l` to −0.28. Part of the `y|k` effect may come from narrower spaces being accepted there, but not all of it.
- **By scribe:** `y|k` is narrower in all ten comparable folios and in all five hand-and-variety groups. In A it is −0.44 (−0.66 to −0.20). The other contrasts rely almost entirely on B.

![Crops selected by percentile](figures/recortes_letra_siguiente.png)

### What Changes in the Hypotheses

- **Gains, H12:** moves from exploratory idea to a result replicated on new folios. The strongest evidence is `y|k` and `y|l`.
- **H12 falls short:** it is not something special about `a`, `k`, `l`. `q`, `ch`, and `sh` also sit closer than `o`. It is better described as a scale by following letter, with `o` at the wide end.
- **H10 remains "medium."** This confirms that a narrow space does not prove a false break: one must first compare against the same following letter. `o|l` is the pair that best supports the idea that some transcribed spaces do not separate anything.
- **Weakened:** using space width as a direct measure of how strongly two words are separated.
- **H7 and H2 do not shift:** the rule fits both a text with a message and a writing habit without one.

### Deviations from the Preregistration

1. **Manual lateral bounds with no illustration nearby.** These were only planned next to illustrations. Out of the 252 bounded lines, 38 have a bound at the end of the text on folios without an illustration on that side. On short lines the program pulled the last letters onto the ascenders of the line below. In a second pass I added 33 bounds and adjusted 65 others, after inspecting the line strips and before measuring any gap.
   - Without those 38 lines, no verdict changes.
   - Without any of the 252 (2,100 spaces remaining), `y|k`, `y|l`, and `o|l` remain confirmed. `y|a` drops to suggestive (−0.17; 95% CI −0.32 to −0.03) and `n|a` to inconclusive.
2. **One line on 1r (line 10)** has its height set manually at two points, because a stain deflected the trace.
3. **Details the sealed text left unspecified:** frequency enters as ln(f + 1), to accommodate words absent outside the sample; the intra-word test uses only joins before `o`, `a`, `k`, `l`; each letter's baseline is computed across all 12 folios combined; and the word-identity test uses only groups with at least two distinct repeated words.

The sealed file has not been modified (SHA-256 `b8b4e6bb…b3b499`).

## 12. Gallows, second letter, and map of `y|` (exploratory)

**Neither the gallows nor the second letter explains the rule.** The upper parts are not equalized, and `y|l` is narrow even without `lk`. A possible secondary visual adjustment does appear: after `n` and `r`, which end in a tall stroke, the space before a gallows stops being narrow.

Everything here is exploratory. It uses the 20 folios already seen (5,139 spaces, 608 lines), both those that generated the hypothesis and those that replicated it. Many uncorrected comparisons were made, so nothing here counts as confirmed.

### New measurements

- **Upper band:** horizontal distance between the body of the previous glyph and the leftmost point of the next glyph above its body. After `y` there is no upper ink of its own to collide with, so it is measured from its body.
- **Overhang:** how far that upper part protrudes to the left of its own glyph's body.
- **Centers:** distance between the centers of the two bodies.
- **Check:** in 60 random crops, 2 have the upper band contaminated by a descender from the line above. The other measurements do not use that band.

### Is it optical kerning?

Means after `y`, in glyph widths:

| Next | Cases | Central band | Upper band | Overhang | Center-to-center |
|---|---|---|---|---|---|
| `k` | 89 | 0.92 | 0.79 | 0.02 | 1.71 |
| `t` | 51 | 1.13 | 0.50 | 0.54 | 1.86 |
| `p` | 23 | 1.25 | 0.54 | 0.56 | 1.75 |
| `f` | 8 | 1.48 | 0.98 | 0.42 | 1.98 |
| `l` | 190 | 1.19 | 1.25 | −0.16 | 1.89 |
| `q` | 581 | 1.18 | — | — | 2.07 |
| `d` | 169 | 1.29 | 1.46 | −0.34 | 2.06 |
| `a` | 31 | 1.29 | — | — | 2.14 |
| `ch` | 277 | 1.38 | — | — | 2.52 |
| `sh` | 119 | 1.36 | — | — | 2.52 |
| `o` | 456 | 1.52 | — | — | 2.32 |

In glyphs marked “—” the upper ink almost always belongs to the following glyph. The centers of `p` and `f` are misleading because their body is a single vertical stroke.

**Against it being the cause:**

- **The upper band is not equalized.** The upper gap before `k`, `t`, and `p` is between 0.55 and 0.82 smaller than the normal gap of `y|o`. For `f` it cannot be determined (8 cases).
- **The sign is opposite.** Keeping the upper parts from touching would require separating the gallows more, yet the scribe brings them closer. The tightest is `k`, which barely has any overhang.
- **Being tall is not enough.** The benched gallows (`cth`, `ckh`, `cph`, `cfh`) are just as tall and are separated almost like `ch` (−0.06; −0.20 to 0.08).
- **It is not necessary either.** `a` and `o` have almost the same shape and neither rises above the body, yet before `a` the space is 0.28 narrower (0.23 to 0.32; adjusted for preceding glyph and folio).
- **Centers are not constant.** If they were, the gap would drop by 0.5 for each extra unit of width of the next glyph; it drops by 0 (slope +0.03).

**In favor of a secondary adjustment:**

- **`t`, `p`, and `f` leave a wider gap than `k`:** +0.28 (0.20 to 0.36). This compensates for about half of their overhang. However, within each gallows type, tokens with greater overhang do not clearly leave a wider gap (+0.13; −0.09 to 0.35).
- **It depends on the preceding glyph** (difference relative to `o` in the central band):

| After | Gallows | `l` | `q` | `a` | `ch` |
|---|---|---|---|---|---|
| `y` | −0.44 | −0.32 | −0.32 | −0.24 | −0.12 |
| `n`, `r` | **+0.07** (28 cases) | **+0.14** (12) | −0.06 (82) | −0.26 (287) | −0.08 (352) |

- After `n` and `r`, the minimum distance between ink strokes before a gallows is like that before `o` (−0.07; −0.24 to 0.10); after `y` it is much smaller (−0.48). The shift (+0.48; 0.29 to 0.65) holds when dropping any single folio. This fits avoiding a collision with the tall stroke.
- **Alternative not ruled out:** `y|q`, `y|k`, and `y|l` are frequent joins and `n|k`, `r|k` are rare. The space could narrow on preferred pairs rather than because of shape. With 28 and 12 cases the two cannot be separated.

### Does the second letter matter?

- **`lk` does not dominate `y|l`.** It accounts for 64 of 190 cases (34%); `lch` and `lsh` together account for 66.
- **`y|l` does not depend on `lk`.** Without those cases the space is even narrower relative to `y|o` (−0.39; −0.46 to −0.32).
- **With a gallows behind it, the space is wider, not narrower:** 1.30 before `lk`, `lt` (71 cases) and 1.15 before `l` + `o`, `a`, `ch`, `sh` (92). The difference is +0.18 (0.07 to 0.28; p = 0.001) and does not depend on a single folio.
- **That +0.18 is only a hint.** In the 11 lines that contain both types it is not seen (−0.01; −0.23 to 0.22), and `lk` does not differ from `lsh`.
- **`o|l`: not enough cases.** There are 15 with `k`, `t` and 9 with a low glyph: −0.01 (−0.54 to 0.51).
- **Side finding in `o|l`:** half (26 of 52) are a lone `l`, as in `okeeo l`, and 16 of those are uncertain. This reinforces the idea that many `o|l` cases are an `-ol` ending split by the transcriber.

### Map of `y|`

![Map of y| by following glyph](figures/mapa_y_letra_siguiente.png)

From narrowest to widest, with means adjusted by folio:

| Join | Mean | Cases (uncertain) | Difference from `y\|o` (95% CI) |
|---|---|---|---|
| `y\|k` | 0.94 | 89 (16) | −0.58 (−0.64 to −0.51) |
| `y\|t` | 1.14 | 51 (7) | −0.37 (−0.47 to −0.28) |
| `y\|s` | 1.18 | 44 (4) | −0.33 (−0.45 to −0.22) |
| `y\|q` | 1.19 | 581 (4) | −0.33 (−0.37 to −0.28) |
| `y\|r` | 1.22 | 33 (0) | −0.30 (−0.41 to −0.18) |
| `y\|l` | 1.23 | 190 (10) | −0.29 (−0.35 to −0.23) |
| `y\|p` | 1.26 | 23 (2) | −0.26 (−0.39 to −0.13) |
| `y\|d` | 1.28 | 169 (8) | −0.24 (−0.31 to −0.17) |
| `y\|a` | 1.28 | 31 (1) | −0.24 (−0.36 to −0.11) |
| `y\|ckh` | 1.30 | 15 (0) | −0.22 (−0.40 to −0.05) |
| `y\|cph` | 1.30 | 6 (0) | −0.22 (−0.51 to 0.04) |
| `y\|cth` | 1.34 | 16 (0) | −0.18 (−0.35 to 0.01) |
| `y\|sh` | 1.35 | 119 (3) | −0.16 (−0.24 to −0.08) |
| `y\|ch` | 1.39 | 277 (5) | −0.13 (−0.18 to −0.07) |
| `y\|y` | 1.48 | 40 (1) | −0.03 (−0.17 to 0.09) |
| `y\|f` | 1.50 | 8 (0) | −0.02 (−0.37 to 0.36) |
| `y\|o` | 1.52 | 456 (3) | — |

- **Solid:** `k` is the narrowest in all resamples; `o`, along with `y`, is at the wide end; `ch` and `sh` sit close to it.
- **Cannot be ordered:** from `t` to `cth` the ranks overlap. `y|t`, for example, could rank 2nd or 7th.
- **`y|e` cannot be measured:** there is only a single case, because almost no word starts with `e`. `y|f` has 8.
- **Agreement across batches:** the ordering from the 8 earlier folios and that from the 12 new ones agree moderately (rho 0.64; 14 glyphs).
- **The scale is flatter in A:** the mean narrowing is −0.15 in A and −0.35 in B (difference 0.19; 0.10 to 0.30). Hand 1 is entirely in A, so it is unknown whether this reflects the variety or the scribe.
- **Watch for selection bias:** `y-k`, `y-t`, and `y-p` are written without a space 51%, 51%, and 34% of the time. On those joins the transcriber has to make a judgment call more often.

![Crops by percentile](figures/recortes_horcas_lk.png)

### What changes in the hypotheses

- **H12 holds and is refined:** it is a rule of pairs, not only of the following glyph. The preceding glyph also matters.
- **Kerning loses support as the main cause.** It remains as a possible secondary adjustment after `n` and `r`.
- **The `lk` explanation loses out** for `y|l`.
- **H10, only for `o|l`:** gains some support.

### What to preregister before downloading more folios

1. **Preceding glyph by tall shape:** the narrowing before `k`, `t`, `p`, `f`, `l` disappears after `n`, `r`. It is refuted if it matches the narrowing after `y`. This is the most useful test because it separates shape from pair frequency: if it is kerning, `a` and `ch` should not change.
2. **`y|lk` vs. `y|lch`:** the former should be wider.
3. **`y|k` < `y|t` < `y|ch` < `y|o`**, and a flatter scale in A.

The first test requires folios chosen for having many `n|k`, `r|k`, `n|t`, `r|t`: across 20 folios there are only 28 cases with a gallows.

## 13. Four system families against seven signatures

**No family reproduces all seven signatures at once.** Syllables (B) and vowelless text (C) are ruled out in the forms tested. The published Naibbe cipher (A) is also ruled out, due to a flaw that may be fixable. The one that holds up best is a meaningless grid (D3), but it is built from pieces of the Voynich itself and does not beat shuffling its words. This does not prove the text lacks a message.

### Setup

- **Text:** ZL3b without illustration breaks, A and B separately. Uncertain spaces count as spaces, and everything is repeated with them joined.
- **Holdout:** 16 bifolios (3,686 words of A and 7,590 of B), chosen before fitting anything. Rules, thresholds, and the measurement script were sealed before generating any model (`protocolo_seccion13.md`).
- **New controls:** in Latin, Celsus (medicine) and Pliny (Book XVI, trees), in addition to Caesar; in Italian, a 14th-century cookbook, in addition to Dante. None is a 15th-century herbal.
- **Scoring:** each metric is placed between plain text (0) and the held-out Voynich (1), with the tolerance given by resampling pages. Variants were chosen using only the tuning bifolios; each final result is the mean of 5 seeds.
- **Sanity check:** the Voynich tuning bifolios, treated as one more model, pass all seven signatures. The holdout with uncertain spaces joined does too.

| Model | Description |
|---|---|
| A1 | Naibbe cipher with its author's tables, reimplemented by me. It yields the same metrics as its published ciphertext (h2 2.17 in both) |
| A2 | Verbose 1–2 glyph cipher with invented tables, containing nothing from the Voynich (12 variants) |
| A3 | Naibbe-like cipher using pieces from the tuning bifolios |
| B | Syllables, with dedicated initial and final glyphs, optional merges and homophones (36 variants) |
| C | Vowelless text, with 1–3 homophones, optional abbreviations and initial-vowel marker (40 variants) |
| D1 | Original text published by Timm |
| D2 | Own self-citation generator, following that idea (9 variants) |
| D3 | Grid over a table of prefix, middle, and suffix (6 variants) |

The **scribal layer** is an add-on applied equally to all models: a special glyph at line end and an initial glyph that depends on the previous word's ending. Anything fixed only by this layer does not distinguish families.

### Results on the held-out bifolios

![Signature by model](figures/huellas_modelos.png)

| Signature | A1 Naibbe | A2 verbose | B syllables | C vowelless | D1 Timm | D2 self-citation | D3 grid |
|---|---|---|---|---|---|---|---|
| 1. Entropy and positions | pass | fail | partial (layer: fail) | fail | pass | partial | partial |
| 2. Spaces and joins | fail | fail | partial | fail | fail | fail | partial |
| 3. Start given previous | fail | fail | fail | fail | fail | fail | fail |
| 4. Forbidden pairs | pass | fail | fail | fail | fail | fail | pass (layer: partial) |
| 5. Line end | fail | fail (layer: pass) | fail (layer: pass) | fail (layer: pass) | pass | fail (layer: pass) | fail (layer: pass) |
| 6. Varieties A and B | pass | partial | partial | partial (layer: pass) | pass | pass | pass |
| 7. Vocabulary by section | partial → fail | partial → fail | pass | pass | partial → fail | pass | partial → fail |

A1, A2, B, and C are run on Italian, which without the layer scores as well as or better than Latin overall. In row 7, “→ fail” is a later correction: in B the held-out value (0.18) is indistinguishable from zero, so that half was giving away half a point to models with no section effect at all. Signatures 5 and 7 in D depend on how each generator is built.

Main metrics, variety A / variety B:

| | h2 | Predicted space (%) | Join similarity | Start given end (bits) | Forbidden mass | Section effect |
|---|---|---|---|---|---|---|
| **Held-out Voynich** | 2.33 / 2.07 | 73 / 83 | 0.69 / 0.46 | 0.11 / 0.21 | 0.44 / 0.48 | 0.38 / 0.18 |
| A1 Naibbe | 2.28 / 2.21 | 82 / 86 | −0.07 / −0.02 | 0.00 / 0.01 | 0.53 / 0.52 | 0.03 / 0.01 |
| B syllables | 2.82 / 2.89 | 73 / 75 | 0.32 / 0.39 | 0.62 / 0.60 | 0.13 / 0.15 | 0.52 / 0.22 |
| C vowelless | 2.80 / 2.91 | 84 / 90 | — | 0.23 / 0.14 | 0.10 / 0.09 | 0.47 / 0.22 |
| D1 Timm | 1.97 / 2.22 | 69 / 67 | −0.01 / 0.15 | 0.01 / 0.01 | 0.61 / 0.53 | −0.07 / 0.01 |
| D3 grid | 2.53 / 2.26 | 71 / 82 | −0.02 / 0.02 | 0.03 / 0.01 | 0.39 / 0.45 | 0.01 / −0.01 |
| Italian plaintext | 3.03 / 3.11 | 61 / 56 | 0.01 / 0.15 | 0.10 / 0.12 | 0.31 / 0.29 | 0.81 / 0.41 |

In `aiin`/`daiin` and related forms, `d-` appears in 76% of cases inside lines and 72% at line start in A; in B, 32% and 80%. The 46% in Section 7 is something else: the share of uncertainty about `d-` explained by the join in B. The 90% at line start was also in B, across all folios.

### Which families fall and which hold up

- **C, ruled out.** It fails all three core signatures (1, 2, and 4), and none of the 40 variants saves them on the tuning bifolios. This closes the pending control from Section 3 for Latin and Italian with up to 3 homophones: that attack could not decipher those texts, but those texts do not resemble the Voynich either.
- **B, ruled out in this form.** It captures topic and gets close on spaces. It fails badly on forbidden pairs (0.13–0.15 vs. 0.44–0.48), links words too strongly, and none of the 36 variants drops below h2 2.49.
- **A, ruled out as published.** A1 fails signature 2: in the Voynich, between-word joins resemble within-word joins, and in Naibbe they do not. It also erases topic because it splits each real word into 1–2 letter pieces. A2 indicates that its good entropy comes from the tables, designed to imitate the Voynich, rather than from the method.
- **D, only the grid holds up.** D1 and D2 fail the core. D3 fails none of the three with minimum tolerances of 0.10, 0.15, or 0.20, nor when joining uncertain spaces.

**Two caveats about the winner:**

- **Winning was easy.** Shuffled Voynich words score higher than D3 (4.00 vs. 3.25). The grid is handed ready-made word shapes, so signatures 1, 2, and 4 barely count in its favor.
- **The protocol left a gap.** It referred to “the best variant” of each family without specifying whether one was chosen per submodel. Here each submodel is judged separately. Taking only one variant per family, D would pick D2 (mismatch 0.60 vs. 0.62) and all four families would fall.

**Where D3 fails:** it does not link each word to the previous one, does not close lines without the layer, and does not shift vocabulary with the illustration.

### Can the between-word join be fixed? (exploratory)

I had A1, D2, D3, and the shuffled words pick, among six options, the one that best joins the previous word's ending according to their own internal rules.

- **Signature 2 improves:** in A1 it moves from fail to partial and join similarity rises to 0.79–0.87, even higher than in the Voynich.
- **Signature 3 still fails:** the link reaches 0.10 in B, half of what is needed, and line start still has no effect.
- **Consequence:** with that fix, Naibbe no longer fails the core in Latin; in Italian it still fails signature 4. Between a fixed Naibbe and a grid, these data cannot decide.

### Inverse test: grouping Voynich words

| Text | Unit | h2 | Length | Words from one half seen in the other |
|---|---|---|---|---|
| Voynich A / B | word | 2.33 / 2.08 | 4.2 / 4.6 | 68% / 72% |
| Voynich A / B | uncertain spaces joined | 2.35 / 2.10 | 4.5 / 5.0 | 63% / 67% |
| Voynich A / B | pairs | 2.60 / 2.32 | 8.3 / 9.3 | 7% / 9% |
| Shuffled Voynich A / B | pairs | 2.66 / 2.39 | 8.3 / 9.3 | 4% / 5% |
| Naibbe on Pliny | word | 2.18 | 4.8 | 67% |
| Naibbe on Pliny | pairs | 2.48 | 9.6 | 5% |
| Latin / Italian | word | 3.36 / 3.01 | 5.7 / 4.3 | 53% / 83% |

- **Grouping does not make it look like a language.** Entropy rises little, length doubles, and stability collapses. With triples almost nothing repeats (0.1–0.2%).
- **But the test does not rule out family A:** a real Naibbe cipher, carrying a message, behaves the same way when grouped.
- **Word order** (line interior, compared to shuffling it): repeated triples are 2.5–2.9 times expected in the Voynich, 3.3–4.5 in Naibbe, 1.5 in Timm, and 10–12 in Latin and Italian. There is some order, much less than in a language written word by word.

### Vessel labels

- Of those 5–8 glyphs long, 27 of 30 do not appear in running text (90%). In plant fragments it is 79 of 128 (62%; p = 0.002, exploratory). Section 2 counted 29 because it measured length in EVA letters (`ch` = 2), whereas here `ch` counts as one glyph.
- In running text, words of that length that occur only once make up 23%. In models A1, D1, D2, and D3 they make up 2% to 21%.
- If the labels came from the same process as the text, none of these models would produce so many unique items. They may name things or have been invented under a different habit; this does not decide it.

### Next experiment: does the table change or does the text change?

Signature 7 is the best positioned to separate message from generator:

1. **Generator:** give the grid one table per section plus join selection. If that suffices, each section's vocabulary should follow from its prefixes, middles, and suffixes. There should be no excess of whole words unique to a section.
2. **Message:** if there is content, there will be an excess of whole words concentrated in a section or page, more than its pieces predict.
3. **Controls:** plain Latin and Italian, syllables, and fixed Naibbe must give the known result. If Naibbe cannot be distinguished from the grid, the test is useless against it and that must be stated.
4. **Cross-check with labels:** the Pharmaceutical table, fit only on paragraphs, assigns a probability to each label. If the 30 vessel labels are much rarer than it predicts while plant labels are not, they do not come from that table.

Before measuring, statistical power must be calculated—since 30 labels are few—and the design must be sealed. This section's holdout is now spent: cross-validation by bifolios or the Astronomical, Cosmological, and Zodiac pages (unused here) will be needed.

### What changes in the hypotheses

- **H1 is strengthened:** neither syllables nor consonants fit either, with or without homophones.
- **H2 loses some ground:** the two concrete forms of “each word encodes little” (syllable, 1–2 letters) fail as written. A Naibbe with between-word joins keeps it alive.
- **H6 gains slightly:** vessel labels are more distinctive than plant labels and than any model.
- **H7 remains open:** no meaningless generator reproduces all seven signatures, but neither does any message-bearing system.

### Deviations and limits

- **Post-sealing corrections:** signature 7, and word order, which was restricted to line interiors because line ends have their own words and distorted the comparison.
- **Join-selected homophones, labels, and stability grouping** are exploratory.
- **The holdout protects fitting, not signature selection:** the signatures were discovered by inspecting the entire manuscript.
- **Ruling out a variant does not rule out the whole family.** Word-based codes, Germanic, Slavic, Semitic, or Asian languages, and verbose tables designed with strict internal rules have not been tested.
- **Outside the seven signatures:** immediate word repetition occurs in the Voynich as often as by chance (0.9–1.1×). Languages avoid it (0–0.1×), syllables and Naibbe fall in between (0.3–0.8×), and generators come closer (0.75–1×).

## 14. Does the table change or does the text change?

**Almost everything that changes between sections is the word pieces, as if the table were changing.** In A, with hand held fixed, there is no excess of whole words. In B there is a small excess, which a meaningless generator can also produce. Under the sealed criterion, the question remains not fully decided.

**In the head-to-head, chained Naibbe beats the grid.** It is the first model that does not fail signature 3, though it only partially passes it. It does not preserve topic (signature 7) and does not beat shuffling Voynich words within each section.

### Setup

- **Clean blocks:** one variety and one hand in each. A = Herbal (24 bifolios) and Pharmaceutical (3), hand 1. B = Herbal (5) and Balneological (5), hand 2, and Recipes (6), hand 3. Recipes changes section and hand simultaneously, so it does not count toward separating topic from scribe.
- **Cross-validation:** three folds by bifolio. Each model takes its parameters and tables from two folds and generates the third.
- **Seal:** `protocolo_seccion14.md`, sealed after calibrating on control texts and before measuring anything new on the Voynich. The 27/30 count was already known, so this is not a blind test.

### Pieces or whole words?

Each word is split into prefix, middle, and suffix. On unseen bifolios, we measure how much those pieces tell us about the section and how much extra information knowing the whole word adds.

![Pieces or words](figures/piezas_o_palabras.png)

| Contrast, fixed hand | Information in pieces (bits) | Extra from whole word | Whole-word share | p |
|---|---|---|---|---|
| Voynich A, Herbal / Pharmaceutical | 0.104 | 0.002 | 2% | 0.010 |
| Voynich B, Herbal / Balneological | 0.134 | 0.010 | 7% | 0.005 |
| Pairs of Celsus books (14 detected of 16) | 0.010–0.169 | 0.007–0.047 | 8–44% | 0.025 |
| 300-row grid by sections, meaningless | 0.035–0.154 | 0.003–0.016 | 3–31% | — |
| Chained Naibbe on Celsus or cookbook | ≈ 0 | ≈ 0 | — | — |

- **A: no excess.** The excess exists, but falls short of the sealed minimum of 0.005 bits, and vanishes when dropping one Pharmaceutical bifolio.
- **B: excess under the thirds split and the grid split** (0.010 and 0.015), and with uncertain spaces joined. With halves it drops to 0.003. Because the split changes the verdict, it becomes “undecided”. Dropping any single bifolio leaves the excess intact (0.006–0.012).
- **Which words they are:** `shey` appears 4 times in Herbal B and 86 in Balneological, and `dol`, 0 and 28, spread across all five Balneological bifolios. Conversely, `cheody` appears 8 and 0 times.
- **Compared to a language:** Celsus book pairs with a similar shift in pieces have an excess of 0.034 to 0.047. The Voynich is 3 to 20 times lower. There is one exception, Celsus III vs. VIII, with only 0.007.
- **Cookbook:** its beginning and end are distinguishable only in the B template (0.012). It is short and talks about cooking throughout.
- **An excess would not prove a message.** Self-citation and a small-row grid, built per section, also produce it. This test can only rule out an independent-pieces table.

### Pharmaceutical labels

**Result: inconclusive for vessels; plant labels break the table.** Vessel labels are no rarer than plant labels.

Each new label is scored by how probable it is under the table, relative to 287 new words from the paragraphs. Difference in standard deviations:

| New labels, 5–8 glyphs | Grid split | Thirds split | Sealed verdict |
|---|---|---|---|
| Vessels (27) | −0.73 (−1.05 to −0.42) | −0.12 (−0.50 to 0.24) | inconclusive |
| Plants (79) | −0.73 (−0.99 to −0.46) | −0.61 (−0.86 to −0.37) | break the table |
| Zodiac (124), exploratory | −0.42 | −0.33 | — |
| Astronomical (54), exploratory | −0.31 | −0.44 | — |
| New words from Herbal A (955), exploratory | −0.26 | −0.22 | — |

- **What is unusual is labeling, not naming vessels.** Labels from other sections also diverge, and part of the gap (−0.2) appears in any text outside Pharmaceutical.
- **The 27 of 30:** the table would yield 61% new words under the grid split (p = 0.0005) and 79% under thirds (p = 0.11). It depends on the split. Real paragraphs only have 27%, so the table invents too many words and is a poor yardstick.
- **They are not two fused words:** 41% of new vessel labels look like fused pairs, vs. 38% of control words.
- **Power:** with 27 labels only differences of 0.57 standard deviations are visible. Real vocabulary from another topic, in Latin and Italian, would be detected between 2% and 70% of the time. Being compatible with the table would not rule out their being names, and breaking it does not prove it.

### Head-to-head on the seven signatures

**The chained Naibbe rule:** if the join with the previous final glyph is rare within words, draw another card, up to four times; and every line starts from the first table. It only chooses among homophones, so the message deciphers identically (verified). It is plausible for the 15th century, but I know of no historical attestation of such a rule. The grid uses the same rule by jumping to the next row.

![Head-to-head on the seven signatures](figures/duelo_huellas.png)

| Signature | Chained Naibbe (Latin / cookbook) | Sectioned grid + join | Voynich shuffled within variety | Voynich shuffled within section |
|---|---|---|---|---|
| 1. Entropy and positions | pass / pass | partial | pass | pass |
| 2. Spaces and joins | pass / partial | **fail** | partial | partial |
| 3. Start given previous | **partial / partial** | fail | fail | fail |
| 4. Forbidden pairs | pass / pass | partial | pass | pass |
| 5. Line end | fail / fail | fail (layer: pass) | fail (layer: partial) | fail (layer: partial) |
| 6. Varieties A and B | pass / pass | pass | pass | pass |
| 7. Vocabulary by section | partial* / fail | pass | fail | pass |
| **Total without layer** | **4.25 / 3.79** | **3.29** | **3.50** | **4.50** |

\* That “partial” is a gift from the tolerance: in A the margin (±0.22) is nearly as large as the effect (0.25). Its actual value is 0.06 in A and 0.00 in B.

| Metric (A / B) | Voynich | Chained Naibbe, Latin | Chained Naibbe, cookbook | Sectioned grid + join |
|---|---|---|---|---|
| Start given previous end (bits) | 0.11 / 0.22 | 0.20 / 0.19 | 0.20 / 0.22 | 0.23 / 0.16 |
| Line-start effect (bits) | 0.08 / 0.12 | 0.08 / 0.04 | 0.08 / 0.05 | 0.01 / 0.00 |
| Section effect | 0.25 / 0.30 | 0.06 / 0.00 | 0.04 / 0.00 | 0.50 / 0.21 |
| h2 | 2.31 / 2.07 | 2.28 / 2.17 | 2.29 / 2.21 | 2.58 / 2.31 |

- **Signature 3: progress, not a pass.** The between-word link now appears at the right strength in B. Line start in B is still missing, reaching only one third. None of the 8 seeds passes. Nor does it reproduce the detail: in B, `d-` opens 82% of lines with `daiin` and related forms, vs. 26–33% in the cipher.
- **Signature 7: Naibbe erases topic.** The same unenciphered texts do shift vocabulary between sections (0.48 in A and 0.10 in B in Latin; 0.28 with hand 2). Changing deck weights per section does not fix it (0.01–0.09).
- **The benchmark:** chained Naibbe beats words shuffled within the variety in 96% (Latin) and 100% (cookbook) of resamples. Against words shuffled within each section, it beats them in only 8% and 18%. Shuffled by section and with the join rule applied, they reach 5.00.
- **The grid falls** on signature 2, with and without the join rule. Its independent pieces yield less rigid words than the real ones.
- **“Pointer” variant** (the final glyph selects the table): fails signature 2 and is ruled out.

### A third suspect: key change per section (exploratory)

If the key of chained Naibbe is changed in each section, vocabulary does shift, but too much: the section effect rises to 0.59–0.75 and whole-word excess to 0.059–0.070, between 7 and 34 times the Voynich value. **A brand-new key in every section does not fit.** A partial change remains untested.

### What falls, what remains alive

- **Ruled out:** the independent-pieces grid, single or sectioned; published Naibbe; the pointer variant. The idea that vessel labels are special also drops sharply.
- **Still alive:** chained Naibbe, which fails line end, line start in B, and topic. And a generator whose table shifts gradually and whose pieces are not independent.
- **What they share:** in both, the shift between sections would have to come from the table. If the Voynich were a Naibbe cipher, its section vocabulary would not reflect the message's topic.

### Next experiment: does the table jump with the illustration or drift with writing order?

1. With hand and variety fixed, measure piece similarity between bifolios against two distances: whether they share illustration type and how close they are in quire order.
2. **If it drifts with order** even inside Herbal, the shift is a scribal habit and topic loses its strongest argument.
3. **If it jumps with the illustration** and stays flat inside each section, content regains weight, and we would need to look for a cipher with a partial key change.
4. Before sealing: quire order may have been disturbed, so an alternative order is needed, along with power calculations for 24 Herbal A bifolios and 10 from hand 2.

No new images are needed.

### What changes in the hypotheses

- **H2 recovers slightly:** a 1–2 glyph-per-word cipher, with a simple join rule, reproduces the core.
- **H6 loses:** vessels are no rarer than plants, and all labels diverge from running text.
- **H7 remains open:** the simplest generator falls, but a table shift requires no message.
- **H3 holds.**

### Deviations and limits

- **Corrects Section 13:** there, the grid held up. Here it fails signature 2 with more text and clean blocks. Chained Naibbe, exploratory there, now runs under cross-validation.
- **Protocol gap:** it did not specify which split decides whether a label is “compatible”. Under thirds vessels would be, and under the grid split they would not, so they remain “inconclusive”.
- **Signature 3 in A:** the between-word link there is indistinguishable from plaintexts, so only line start is scored.
- **Signature 2:** resampling bifolios repeats pages, so the Voynich itself passes only 28% of resamples. Comparison to the benchmark is noisier for that reason; totals per seed give the same ordering.
- **Pharmaceutical has 3 bifolios.** Everything said about it is fragile.
- **Tolerances of 0.10 and 0.20, joined uncertain spaces, and a different fold split** do not change which model wins. When uncertain spaces are joined, Latin Naibbe drops to “partial” on signature 2 and “fail” on 7, and its lead over the join-ruled grid shrinks to almost nothing (3.75 vs. 3.67). The grid still fails signature 2.
- **More than four cards hurts:** with 8 or 16, the between-word link overshoots (0.34–0.60).
- Naibbe's tables were designed by imitating the Voynich, so its signatures 1 and 4 carry little evidential weight.

## 15. Do the pieces jump with the illustration or drift with order?

**In Currier A, neither: they change by blocks of sheets.** The Herbal pages bound next to Pharmaceutical use almost the same pieces as Pharmaceutical, even though their drawings are plants. Inside quires A–G there is no drift. The shift that Section 14 saw between Herbal and Pharmaceutical does not need the illustration.

**In Currier B it is unclear,** and there is a hint in the opposite direction: Herbal pages by two other hands preserve Herbal B's pieces. Under the sealed criterion, the combined verdict is **mixed**.

### Setup

- **Data:** paragraphs, by folio, with hand and variety fixed. In A, hand 1: Herbal in quires A–G (22 sheets) and also in O and Q (2 sheets), and Pharmaceutical in O and S (3 sheets). Each sheet is a bifolio.
- **The key case:** quire O contains both illustration types. If pieces track the illustration, Herbal in O and Q should resemble Herbal in A–G. If they track position in the book, it should resemble Pharmaceutical.
- **Metric:** each folio gets a score: 0 if its pieces match Herbal A–G, 1 if they match Pharmaceutical. Sampling noise does not count as distance, and a sheet is never compared against itself.
- **Power, computed with shuffled folio positions:** in A, the score of late Herbal cleanly separates the two extremes (−0.06 ± 0.20 with no drift and 1.24 ± 0.10 with full drift). **In B there is no power to measure drift** (12%).
- **Seal:** `protocolo_seccion15.md`, before looking at the real order.

### Result in A, hand 1

![Drift or jump](figures/deriva_o_salto.png)

| Sealed test | Result | Meaning |
|---|---|---|
| Score of Herbal in O and Q | **0.78** (0.53 to 1.04) | does not track the illustration |
| All 231 sheet pairs in A–G, as control | −0.01 ± 0.16, max 0.43 | none comes close |
| Slope across all of Herbal A | 0.88 (0.29 to 1.46), p = 0.001 | changes with order |
| Slope in A–G only | 0.24 ± 0.17, p = 0.18 | but not gradually |
| Halves of A–G, relative to the jump | −0.18 | no internal shift |
| Within quire, by folio separation | p = 0.42 | no drift |
| Best possible reordering of A–G, relative to the jump | 0.38 | reordering does not explain it |
| Quire O: f87, f88, f89, f90 | 0.77; 0.95; 0.61; 1.07 | no boundary between illustrations |

- **The two levels disagree.** Over the full order there is a shift; within each quire, there is not. For that reason the protocol downgrades the verdict to mixed. The shape is a step between quires A–G and O–S, not a ramp.
- **Illustration tracking is ruled out in A under every split.** The score ranges from 0.71 to 0.89 and always exceeds every pair in A–G. Whether it also clears the drift threshold (0.5) depends on the split: it passes with thirds (0.53) and line interiors only (0.58), and sits close with halves (0.48), uncertain spaces joined (0.48), and grid split (0.38).
- **It is not page layout.** Dropping first lines of paragraphs and line ends makes the result stronger (0.89).
- **They are not exact copies:** distance between late Herbal and Pharmaceutical is 0.50; between late Herbal and early Herbal, 0.89; between early Herbal and Pharmaceutical, 0.98. Folio f93 sits halfway.
- **What changes:** the `-ey` ending rises from 4% to 7% and 11% (Herbal A–G, Herbal in O and Q, Pharmaceutical); `-ol`, from 6% to 10% and 13%; `-chy` drops from 4.1% to 1.1% and 0.5%.

### Result in B

- **Herbal and Balneological, hand 2:** the jump is real (p = 0.008, the minimum possible with 10 sheets), but they never share a quire. Section and location cannot be separated.
- **Inside Balneological and inside Recipes there is no drift** (p = 0.87 and 0.15).
- **Hint in favor of section (exploratory):** Herbal B by hand 3 (in quire Q) and by hand 5 (in F and H) resemble Herbal B by hand 2. On axes toward Balneological and Recipes their scores range from 0.08 to 0.28. Hand 3's is a single sheet, and it resembles another scribe's Herbal (0.52) more than its own Recipes (0.76).

### The unit is the sheet (exploratory)

| Distance² between folios of the same quire | Same sheet | Different sheet | Adjacent, different sheets | p |
|---|---|---|---|---|
| Herbal A–G | 0.42 | 0.95 | 0.81 | 0.0007 |
| Balneological | 0.27 | 0.51 | 0.50 | 0.014 |
| Recipes | 0.33 | 0.67 | 0.60 | 0.001 |
| Celsus, laid out in reading order | 0.33 | 0.28 | 0.18 | — |

- The two folios of a sheet resemble each other even when three or more folios lie between them. Adjacent folios from different sheets barely do.
- In a continuous text the opposite holds: adjacent folios are more alike. **The Voynich behaves like sheets written one by one,** not like a text running continuously in the current binding order.
- This fits the loose-sheets idea that [Live Science](https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds) attributes to Davis and Layfield. Stolfi already used word similarity across bifolios to [reorder Balneological](https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/052/Note-052.txt).

### A is not uniform (exploratory)

On an axis from Herbal A–G (0) to Herbal B (1), Herbal in O and Q sits at 0.38 and Pharmaceutical at 0.53 (control: ±0.14). The O–S block is halfway between A and B. It may be an intermediate phase of the same habit.

### On the Section 14 plane

![Pieces or words, with Celsus and Naibbe](figures/piezas_o_palabras_15.png)

- **Herbal A–G vs. Herbal in O and Q** falls next to the other black diamonds: 0.075 bits in pieces and 0.003 in the whole word. Same type of shift, with no change in illustration.
- **Two halves of the same section** sit at zero or below. The negative value is an artifact of splitting, because it separates the two halves of each sheet.
- **Celsus, beginning vs. end of the same book:** 11 of 13 cases stay below 0.04 bits. Book II reaches 0.110, as high as two distinct books, because it switches topic midway. A real book also shows internal jumps.

### Naibbe with mild deck changes (exploratory)

| Change between sections | Pieces, A / B (bits) | Whole word, A / B | Section effect, A / B |
|---|---|---|---|
| **Voynich** | **0.104 / 0.134** | **0.002 / 0.010** | **0.25 / 0.42** |
| Moving 5–10 of the 78 cards | ≈ 0 / 0.006 | 0.001 / 0.001 | 0.06 / 0.04 |
| Moving 20 cards | 0.014 / 0.020 | 0.002 / 0.003 | 0.10 / 0.08 |
| Different main table, 36 cards | 0.072 / 0.094 | 0.017 / 0.020 | 0.13 / 0.27 |
| Different main table, 44 cards | 0.124 / 0.152 | 0.027 / 0.031 | 0.23 / 0.44 |
| Changing 5 letter pairs of the key | 0.039 / 0.038 | 0.020 / 0.023 | 0.21 / 0.16 |

- **A mild change is not enough.** Moving up to 20 cards barely registers.
- **A large deck change does reach signature 7,** without touching the key or the message. But it brings too many whole words: 3× the Voynich value in B and 15× in A. No setting lands near the black diamonds.
- **Why:** each Naibbe table carries its own ready-made words. In the Voynich, individual pieces shift.

### What is reinforced

- **Wins: habit by batches of sheets,** not gradual drift. In A, the same scribe draws plants using two sets of pieces depending on the block.
- **Loses: illustration-linked jump,** in A. In B it remains standing.
- **Content is not ruled out.** One batch could treat a different topic even if the drawings are similar.

### Next experiment: do content-independent habits shift at the same time?

1. **If the O–S block is a writing batch,** features independent of topic should also shift in its Herbal pages: uncertain spaces, `-m` at line end, gallows on the first line, `d-` given the preceding ending, and rare glyphs.
2. **If it is content,** vocabulary would shift while those habits stay as in A–G.
3. **Chain of sheets:** order the sheets by their pieces using half the words, and test whether those habits, measured on the other half, follow the same order.
4. **Cleanest case, with low power:** sheets containing two page types and a single hand. There are only about four (A1, H1, M2, and N1).

### What changes in the hypotheses

- **H13, new:** pieces change by batches of sheets, not by illustration. Medium confidence in A, low in B.
- **H3 is reinforced:** the O–S block occupies an intermediate position between A and B.
- **H7 remains open,** but the topic argument weakens in A. Section 2 supported it, in hand 1, from Herbal vs. Pharmaceutical.
- **Signature 7:** in A it measures a block shift more than a section shift.

### Deviations and limits

- **Late Herbal is only 4 folios on 2 sheets** (849 words). The result is strong against controls, but rests on them. Individually they score 0.96 (O1) and 0.57 (Q1). ZL3b classifies all four folios as herbal.
- **At that sample size, the plane cannot decide whether late Herbal equals Pharmaceutical:** it gives 0.011, inside the range of A–G pairs (−0.02 to 0.14).
- **Hand attributions are external** (ZL3b). If O, Q, and S were by another hand, the shift would be scribal.
- **Reporting change:** the sealed comparison of sheet Q2 with Recipes was misnormalized and is not interpreted. Direct distance replaces it.
- **Binding order is not writing order.** This tests location in the book, not time.

## 16. Is O–S another writing batch or a change in content?

**Sealed verdict: inconclusive.** Of the five habits, only one clearly changes: initial `d-`. Gallows, uncertain spaces, and rare glyphs remain as in A–G, and line-final `-m` is undecided.

**What we do see:** in O–S the way words are formed changes and shifts toward Currier B. Page-level habits do not visibly change.

### Setup

- **Groups:** baseline is Herbal A in quires A–G (22 sheets). Compared against Herbal in O and Q (2 sheets, 855 words) and Pharmaceutical in O and S (3 sheets, 2,339 words).
- **Metric:** how far each habit departs from what is expected in A–G. Composition is controlled for: which glyphs meet at each space, and for `d-`, the root and preceding ending. The error includes the normal sheet-to-sheet variation in A–G.
- **Batch criterion:** all five habits jointly differ in late Herbal, and at least two change across the block with the same sign.
- **Content criterion:** none changes and at least four are equal, between half and double.
- **Power, computed beforehand:** if all five habits double, the test says “batch” 90% of the time. If only two change, 35%. If nothing changes, it says “content” 51% of the time.
- **Seal:** `protocolo_seccion16.md`, before counting a single event in O, Q, or S.

### The five habits

![Habits in O–S](figures/habitos_tanda.png)

| Habit (%) | A–G | Herbal O, Q | Pharmaceutical O, S | Herbal B | Change in block (corrected p) |
|---|---|---|---|---|---|
| Uncertain spaces | 9.2 | 5.9 | 8.4 | 7.4 | equal (p = 1) |
| `-m` at line end | 9.4 | 10.1 | 14.7 | 20.9 | undecided (p = 1) |
| Gallows on first line | 22.6 | 30.0 | 18.8 | 26.7 | equal (p = 1) |
| **Initial `d-`** | **42.1** | **20.0** | **33.7** | **25.6** | **÷3 (p < 0.001)** |
| Rare glyphs and ligatures | 3.1 | 3.7 | 2.7 | 2.4 | equal (p = 1) |

Percentages are raw; the change is adjusted and measured as an odds ratio.

- **Jointly, late Herbal differs from A–G** (p = 0.020), but almost all of it comes from `d-`. The second habit required by the protocol is missing.
- **The drop in `d-` is extreme.** None of the 231 sheet pairs in A–G reaches anywhere near it in either direction. It appears on both late Herbal sheets and all three Pharmaceutical sheets.
- **The join rule is preserved:** `d-` is still more common after `y` than after `r` or `s`. The baseline level shifts, just as between A and B.
- **`d-` does not drive the Section 15 result.** Removing `d-` and line ends, the late Herbal pieces remain at 0.87.
- **Toward B:** on an axis from Herbal A–G (0) to Herbal B (1), late Herbal's habits sit at 0.62 ± 0.22 and Pharmaceutical's at 0.47 ± 0.15. This is driven mainly by `d-`.
- **Sensitivity checks:** the verdict is inconclusive in all seven. With only one of the two late Herbal sheets, the joint test stops being significant (p = 0.10 and 0.15).

### The high point in quire G

- **It is f51** (0.58), which shares a sheet with f54. The full sheet is called G3.
- **f51 alone does not stand out on habits:** ranked 16th of 43 folios. The outlier is its mate, f54.
- **Sheet G3 ranks first of the 22 in A–G on both measures:** on pieces (0.47) and on habits (1.20 ± 0.50). It has less `d-` (÷2.8) and more `-m` at line end (14 of 56 lines, 4.8 expected).
- **It does not belong to O–S:** its pieces sit at distance 0.82 from late Herbal and 0.89 from the rest of A–G. It is a candidate intermediate sheet, not a misplaced one.
- **Caveat:** it was singled out for being the highest. Across the 22 sheets, pieces and habits correlate weakly (r = 0.35; p = 0.056, without `d-` or line ends in the pieces), and even less without G3 (r = 0.17).

### Physical traits of hand 1 (descriptive)

| Trait | 1r | 1v | 8r | 21v | 56r | **99r** | **99v** |
|---|---|---|---|---|---|---|---|
| Glyph width/height | 1.67 | 1.58 | 1.73 | 1.75 | 1.50 | **1.58** | **1.36** |
| Space between words (glyph widths) | 1.29 | 1.34 | 1.22 | 1.14 | 1.17 | **1.38** | **1.38** |
| Within-word gap | 0.45 | 0.50 | 0.45 | 0.37 | 0.48 | **0.35** | **0.34** |
| `y\|k` (cases) | 1.24 (10) | 1.29 (1) | 0.99 (6) | — | 1.05 (8) | **1.02 (1)** | — |
| `y\|o` (cases) | 1.54 (11) | 1.20 (2) | 1.33 (2) | — | 1.28 (1) | **1.39 (9)** | **1.60 (9)** |

- **Words are slightly more compact and further apart** on 99r and 99v. Both values fall just outside the range of the five A–G folios.
- **Glyph shape does not separate the groups:** 99r sits inside the range and 99v below it.
- **`y|k` vs. `y|o` cannot be compared:** there is only a single `y|k` on 99r and none on 99v.
- **99r and 99v are only two pages, and from the same folio.** It could be that day's pen, Pharmaceutical layout, or chance. It neither confirms nor rules out another hand.

### What change moves the pieces while leaving whole words still? (exploratory)

![What moves the pieces](figures/que_mueve_piezas.png)

I applied seven types of change to part of the A–G sheets, or to Celsus, matched to the sizes of the real comparison:

| Change | Whole word when pieces move as in O–S |
|---|---|
| **Real Voynich** | **+0.002** (0.001 to 0.004) |
| **Different weights for the same pieces** | **−0.001** |
| Mixing in Currier B words | +0.016 |
| Rewriting with rules, randomly or like O–S | +0.021 |
| Changing whole words | shoots up without moving the pieces |
| Latin, different spelling proportions | at the floor, but only gets halfway on pieces |

- **The answer is a change in weights.** The system builds each word from the same pieces, and in another block prefers different ones: more `-ey` and `-ol`, less `d-` and `-chy`.
- **It is not a rewrite rule** applied to ready-made words. Frequent words would shift en bloc and show up in the whole-word term.
- **It is not a mix of A and B pages:** ready-made B words would enter. O–S shifts toward B, but with its own words.
- **Language orthography is not ruled out.** In Latin, a scribe shifting spelling proportions also stays at the floor. It lacks strength: seven spellings changed at once move the pieces only half as far as in O–S.
- **Why Naibbe rises diagonally:** each table carries ready-made words. It would need a table of pieces whose weights change.
- **Fits a system that keeps composing:** 32% of Pharmaceutical words and 42% of late Herbal words do not appear in A–G. Between A–G sheets the rate is 25%.
- **Caveat:** the weight simulation satisfies the condition by construction. It shows that class suffices, not that it is unique.

### What is reinforced

- **Wins: a single system with weights shifting** from A toward B. O–S is an intermediate point, and G3 perhaps another.
- **Loses: the strong version of “batch”,** in which the entire way of writing changes. Three habits remain equal.
- **Content change does not win.** The protocol required no habit to change, and `d-` shifts dramatically.
- **Post-hoc nuance:** `d-` is the habit closest to word pieces. That only it changes points to the word-composition system, not to the writing session.

### Next experiment: is there a single scale from A to B?

1. **Order all sheets of A and B** by their pieces, without `d-` or line ends, using half the lines.
2. **Predict on the other half** `d-` and `-m`. If there is a single scale, the ordering should also predict within A and within B, under any hand.
3. **Refutation:** if it only separates A from B and orders nothing inside, they are two states and O–S is a third.
4. **If images are ever downloaded:** f87r, f90r, f93r, and f96r would tell whether the compact script of f99 belongs to the block or just to that folio.

### What changes in the hypotheses

- **H3 is reinforced:** O–S also falls between A and B on `d-`, and preserves the join rule.
- **H13 is refined:** it is the weights of the pieces that change by block, not the page habits. Confidence stays medium for A.
- **H8 holds:** the ordering of the `d-` rule is the same in O–S.
- **H7 remains open.** A repertoire with shifting weights fits both a meaningless text and a piece-based cipher.

### Deviations and limits

- **Small sample:** 105 cases of `d-` and 129 line ends in late Herbal. With two habits changed, the test would fail two out of three times.
- **“Equal” means** between half and double the A–G rate. A smaller shift would go unnoticed.
- **Uncertain spaces and rare glyphs** depend on transcriber judgment.
- **Not fully blind:** I already knew the O–S pieces and some general Pharmaceutical results.
- **The change simulation was redone once:** the first version used more words than the real comparison and repeated rare words in only one half.

## 17. A single scale from A to B, or separate states?

**Sealed verdict: inconclusive.** The main test, `d-` within each block, leans in the direction of a single scale, but is also compatible with there being none.

**Subsequent exploration does tip the balance: a single dial is not enough.** Three behaviors occur at once:

- **The pieces** fill the path between A and B without leaving a gap.
- **`-edy` is a switch:** at most 1.2% across the 28 sheets of A and at least 8.6% across the 21 sheets of B.
- **`d-` and `-m` shift by block,** and not always in the direction of the scale.

### Setup

- **Sheets:** 49 with 140 or more words, 28 from A and 21 from B, including f58 and the text-only pages.
- **Split:** on each sheet, half of the lines build the axis and the other half measure the habits. Results are averaged over 100 splits.
- **Axis:** pieces excluding initial `d-` and line ends. 0 is the mean of Herbal A–G and 1 is that of Currier B. No sheet defines its own poles, and neither do O–S or f58.
- **Metric, R:** how much a habit shifts along the axis within a group, compared with the jump from A–G to B. R = 1 is the same scale; R = 0 is none.
- **The deciding test compares sheets within each block.** Mixing blocks yields a significant result even if only separate states exist.
- **Power:** 83% for `d-` within blocks; 19% for `-m`.
- **Seal:** `protocolo_seccion17.md`. Axis positions and block rates had already been seen.

### All sheets along the axis

![Sheets between A and B](figures/escala_ab.png)

- **There is no gap between A and B.** The largest jump between neighboring sheets is 0.12, and it lies within Balneological.
- **O–S runs from 0.32 to 0.66,** and **G3 (f51, f54) sits at 0.39,** among the O–S sheets.
- **f58 (A, Hand 3) sits at 0.70,** level with Herbal B.
- **Being halfway does not mean lying on the straight line.** O–S departs from A–G in a direction that only partially coincides with that of B (cosine 0.58; 0.39 to 0.66). Between the blocks of B, the cosine is 0.73 to 0.82.

### Does the axis predict habits on the other half?

| Where | Sheets | `d-`: R (90% CI) | p | `-m`: R (90% CI) | p |
|---|---|---|---|---|---|
| Entire manuscript | 49 | 0.93 (0.74 to 1.12) | 0.001 | 0.88 (0.31 to 1.39) | 0.005 |
| **Within blocks (deciding)** | 43 | **0.36 (−0.23 to 0.98)** | **0.17** | 2.06 (0.44 to 3.80) | 0.015 |
| All of A | 28 | 0.99 (0.61 to 1.38) | 0.001 | 2.18 (1.27 to 3.09) | 0.001 |
| A–G only | 22 | 0.71 (−0.17 to 1.45) | 0.13 | 4.38 (2.82 to 6.05) | 0.004 |
| O–S only | 5 | −0.64 (−2.10 to 2.05) | 0.73 | 2.98 (−0.82 to 10.1) | 0.07 |
| All of B | 21 | 0.16 (−0.45 to 0.88) | 0.36 | −2.48 (−5.30 to −0.49) | 0.98 |
| Hand 1 (A only) | 27 | 0.84 (0.56 to 1.28) | 0.001 | 1.85 (1.13 to 3.06) | 0.005 |
| **Hand 2 (B only)** | 11 | **−0.42 (−0.66 to −0.11)** | 0.98 | **−4.97 (−6.79 to −3.62)** | 0.998 |
| Hand 3 (A and B) | 8 | 1.24 (0.60 to 4.34) | 0.03 | 0.49 (−1.68 to 2.02) | 0.32 |

The p-value is one-tailed: values close to 1 mean the habit moves in the opposite direction.

- **Across the whole manuscript the scale succeeds,** but that only says A and B are different.
- **In Hand 1, `d-` drops when moving from A–G to O–S.** Within each block, it is not demonstrated to keep dropping.
- **In Hand 2, the scale fails.** Balneological is the most B-like by its pieces, yet it carries more `d-` and far less `-m` than Herbal B by the same scribe. This is not a change of hand.
- **In A–G, `-m` does track the axis,** and with four times the slope of the jump between A and B. It is not the same scale. Without G3 it weakens (p ≈ 0.04), and it holds up after controlling for line length and position in the book.
- **`-edy` and `-ol`,** using an axis that excludes those words: neither orders itself within blocks (R = −0.13 and −0.66).

### How many dials?

![Three habits on the same scale](figures/escala_habitos.png)

The second sealed axis, the direction specific to O–S, predicts neither `d-` nor `-m` (p = 0.34 and 0.22). Power was low, at 47%.

Exploratory: what fraction of between-sheet variation each model predicts on unseen sheets.

| Model | `d-` | `-m` | `-edy` |
|---|---|---|---|
| Knowing only A vs. B | 59% | 13% | **98%** |
| Single scale | 67% | 15% | 88% |
| Curved single scale | 67% | 31% | 86% |
| 4 components of pieces | 70% | 56% | 91% |
| **Blocks** | **85%** | **60%** | 93% |
| Blocks plus scale | 83% | 56% | 96% |

- **Blocks beat the scale, and not by chance.** I simulated 400 manuscripts with a single scale: none matches the advantage on `d-` and one matches it on `-m` (p = 0.0025 and 0.005).
- **Adding the scale to blocks contributes nothing.**
- **The pieces have several real directions.** The first captures 42% of the variation, and the next seven between 3% and 10% each. All are confirmed on the other half of the lines.
- **Limitation:** in B, each block is simultaneously a section, a set of quires, and almost always a hand. It is unknown which one governs.

### `-edy`, the switch, and f58

- **No sheet falls between 2% and 8%.** By folio, the maximum in A is 1.5% and the minimum in B is 5.1% (f55).
- **It does not depend on the scale:** S1 (0.66) and f58 (0.70) have `-edy` near zero; E2, also at 0.70, has 12%.
- **f58 is almost B with the switch turned off** (corrected in Section 18: `-al` and `-aiin` also change). On `d-`, `-m`, and `-ol`, it aligns with B. If `-edy` words are removed from the axis, it rises to 0.99. Hand 3 writes B on all of its remaining sheets.
- **Part of this is by definition:** `-edy` is one of the features used to separate A and B. The absence of intermediate values is not.
- **It fits two published readings.** One sees a [gradual shift when ordered by `chedy`](https://www.lesswrong.com/posts/Adxnsud5siZTRAaT3/not-deciphering-the-voynich-manuscriptraft), and another sees [two separate regimes](https://arxiv.org/abs/2604.25979). Here both appear, in different features.

### Latin: are two or three spelling habits enough? (exploratory)

I tested 13 graphic habits across all pairs and triples, at the sample sizes of the real comparison. Target: 0.13 bits in pieces with the whole word at the floor.

| Simultaneous habits | Proportion in one batch vs. another | Pieces (bits) | Whole word |
|---|---|---|---|
| Voynich, Herbal A–G / Pharmaceutical | — | 0.133 | +0.002 |
| Two (`-s` and `-t`) | 10% → 90% | 0.082 | 0.000 |
| **Three (`-m`, `-s`, and `-t`)** | **10% → 90%** | **0.136** | **0.000** |
| The same three | 20% → 80% | 0.059 | 0.000 |
| The same three | 30% → 70% | 0.018 | −0.001 |

- **It does reach the target, barely,** but only with the three most frequent endings, which touch 44% of words, and by nearly reversing the habit.
- **It is rare:** only 2 of the 286 triples reach 0.115 bits, and none of the 78 pairs do.
- **The Voynich achieves it differently:** many moderate changes at once. `d-` goes from 42% to 34% and `-ey` from 4% to 11%.
- **Consequence:** a spelling change within a single language remains possible. Signature 7 alone does not rule it out.

### What comes out stronger

- **Wins: blocks with their own mix of habits,** plus an `-edy` switch.
- **Loses: a single dial from A to B.** It fails most clearly in Balneological.
- **Also loses: three clean states.** O–S, G3, and f58 do not share a single mix, and A–G has internal ordering in `-m`.

### Next experiment: what takes the place of `-edy`?

1. **The best comparison is Hand 3:** f58 (without `-edy`) versus Recipes and Q2 (with `-edy`). Same scribe and, otherwise, nearly the same habits.
2. **If `-edy` replaces another ending,** some ending should be in excess on f58 in the same contexts and with the same stems.
3. **If it is an addition,** the remaining endings should keep the same proportions relative to one another.
4. **Replication:** repeat with S1 and O2 against the Herbal B sheets closest on the scale.

### What changes in the hypotheses

- **H3 stands and is refined:** a single system, but A and B are not the endpoints of one scale.
- **H13 is strengthened:** blocks predict better than either the scale or the variety.
- **H14, new:** `-edy` operates as a switch, apart from the rest of the pieces. Medium-high confidence.
- **H7 remains open.** An orthography shift within a single language regains some ground.

### Deviations and limitations

- **The sealed program crashed at startup,** before producing any results. A technical detail was fixed and the protocol was re-sealed; protocol and metrics did not change.
- **The decisive findings are exploratory.** The advantage of blocks, the switch, and the Hand 2 case were analyzed after opening the data.
- **Sensitivities:** for `d-` within blocks, none of the six reaches p < 0.05. Dropping sheets one by one, p ranges from 0.11 to 0.37. The result for `-m` within blocks depends on G3 (p = 0.14 without it).
- **The first split alone** gives R = 0.59 and p = 0.055 for `d-`: near the threshold, without changing the verdict.
- **f58 is a single sheet.**

## 18. What takes the place of `-edy`, and what happened to `-m` in Balneological?

**Sealed verdict for f58: "addition," but fragile.** No ending fills half of the gap left by `-edy`. The one that absorbs the most is `-al`, at 37%. There is no fixed replacement: each step from B to A fills the gap differently.

**Correction to Section 17: f58 is not merely missing `-edy`.** It is missing every `e`+`d` sequence, including mid-word, and it also has twice as much `-al` and half as much `-aiin` as Hand 3 in B.

**`-m` in Balneological: it is not layout, it is another closing.** It drops 11.6 points, and `-ly`/`-ldy` rises 11.6 points. This handoff is exploratory, but it repeats on the Balneological sheets not used to discover it.

### Setup

- **Data:** f58 (750 words, 80 lines), Q2 and T1–T6 by Hand 3, and as controls A–G, O–S, Herbal B, and Balneological.
- **Metric:** each word is split into stem and ending. Matching by stem and line position, we compute what share of the `-edy` gap each ending occupies (θ). γ indicates whether the stems stay in place (0, substitution) or disappear along with their `-edy` (1, addition).
- **Power of a single sheet** (`r65.txt`), removing `-edy` from B sheets the size of f58:

| If what happened were… | f58 would detect it |
|---|---|
| A specific ending substitutes for `-edy` | 84–99% (`-ey`, 71%) |
| Only the `d` is lost (`-edy` → `-ey`) | 37% |
| Different vocabulary, like A–G / O–S | 100% / 80% |
| **Independent addition** | **14%** |

- **Seal:** `protocolo_seccion18.md`, before opening the endings of f58 and the line ends of Balneological.

### Who does f58 belong to?

| Closest match (excluding `-edy`) | Stems | Endings given the same stem |
|---|---|---|
| Hand 3 in B (Q2 and Recipes) | −0.08 | **0.00** |
| Herbal B, Hand 2 | **0.00** | −0.01 |
| O–S | −0.01 | −0.46 |
| Balneological | −0.26 | −0.27 |
| A–G | −0.27 | −0.35 |

Bits per word relative to the best reference; 0 is the closest match.

- **Its structure is B, not A–G.** Yet it does not single out Hand 3 over Hand 2: they tie. The attribution to Hand 3 still rests on the handwriting, not on the text.
- **On stems, O–S ties** with Herbal B.
- **f58r and f58v are not two different things where it matters.** Both sides lack `-edy` (0.5% and 1.1%) and are rich in `-al` (15% and 16%).
- **They do shift vocabulary:** the stems `qok-` and `ok-` appear 17 times on the recto and 78 on the verso. It is the most divergent pair of sides among the 30 compared.

### What fills the gap left by `-edy`?

![Endings of f58](figures/terminaciones_f58.png)

| Step | Gap (% of words) | Who fills it (θ, 90% CI) | Substitution ≥ 0.50 |
|---|---|---|---|
| **f58 vs. Hand 3 in B** | 11.9 | `-al` 0.37 (0.25 to 0.46); `-ar` 0.13; `-or` 0.12 | No |
| A–G vs. Herbal B | 16.5 | `-ol` 0.27 (0.22 to 0.30); `-or` 0.23; `-y` 0.17 | No |
| O–S vs. Herbal B | 14.7 | `-ol`/`-eol` 0.43 (0.35 to 0.48); `-or` 0.18 | No |
| Herbal B vs. Balneological, Hand 2 | 8.3 | `-ody` 0.24 (0.15 to 0.32); `-y` 0.15; `-dy` 0.12 | No |

- **`-ey` and `-eey` are not in excess on f58** (0.07). The idea that only `d` is dropped is not seen.
- **The excess of `-al` is real and concentrates where `-edy` would go:** 76 observed cases vs. 23 expected on stems that accept `-edy`, and 38 vs. 28 on those that do not. In 1,400 simulated sheets with no specific substitution, none reaches 0.37.
- **The cross-check fails:** the fastest-growing ending differs at every step. It is not the same replacement.
- **What the three A cases share (exploratory):** between 52% and 68% of the gap is filled by vowel + `l` or `r`. A–G and O–S do it with `o`; f58, with `a`. Within Hand 2 it is only 11%.
- **γ = 2.15 (1.35 to 2.80):** f58 is missing even more stems than deleting `-edy` can explain. It looks more like a vocabulary shift than a simple addition.

### The switch is `e`+`d`, not the ending (exploratory)

| | Final `-edy` | `ed` elsewhere | `-al` | `-aiin`/`-ain` |
|---|---|---|---|---|
| f58 | 0.8% | **0.1%** | 15.3% | 10.3% |
| Q2 | 8.8% | 3.6% | 5.1% | 23.1% |
| Recipes | 14.5% | 4.5% | 6.4% | 19.7% |
| Herbal B, Hand 2 | 13.4% | 2.4% | 3.5% | 14.6% |
| Balneological | 25.6% | 2.4% | 6.1% | 13.8% |
| O–S | 0.4% | 0.1% | 3.7% | 12.3% |
| A–G | 0.1% | 0.0% | 2.6% | 17.3% |

- **Words like `chedaiin` or `chedal` also disappear in A.** It is not a grammatical ending: it is a sequence the system either uses or does not.
- **`ed` cleanly separates the sheets of A and B:** at most 1.2% in A and at least 9.1% in B. Initial `cth-` and `dy` do so as well.
- **f58 is a mixture.** Of the 16 glyph pairs that best separate A and B, it falls with A on 5 (`ed`, `dy`, `sho`, `chd`, and initial `l-`), with B on 6, and in shared ground on 5.

### `-m` in Balneological

![Line closings](figures/cierre_balnearia.png)

- **Layout explains nothing:** −4% of the jump (−25 to 13). Words and glyphs per line, mid-line illustrations, and first and last paragraph lines are controlled for.
- **The sealed rule yields "substitution,"** but splits the lost `-m` across two glyphs, `-r` (0.90) and `-y` (0.71). `-r` is misleading: at line end it barely changes (7.2% to 8.8%); it drops in the interior instead.
- **The specific form is `-ly`/`-ldy`** (`oly`, `oldy`, `ldy`, `ly`). In Balneological it appears in 12.9% of closings and 1.1% of the interior. In Herbal B, 2.4% and 2.2%.

| Hand 2: closing excess over interior | `-m` | `-ly`/`-ldy` | Sum |
|---|---|---|---|
| Herbal B | 19.3 | 0.2 | 19.5 |
| Balneological | 7.7 | 11.8 | 19.5 |
| **Difference (90% CI)** | −11.6 (−16.5 to −6.7) | +11.6 (9.3 to 14.3) | 0.0 (−4.8 to 5.4) |

- **Verification:** `-ly` was sought in M1, M3, and M5. In M2 and M4 there are 32 closings in `-ly`/`-ldy`, while chance gives 8 (maximum 17 in 2,000 random draws). It appears on all 20 pages.
- **Both forms avoid the last line of the paragraph,** which usually does not reach the margin: `-m`, 1% vs. 9% in Balneological; `-ly`/`-ldy`, 6% vs. 14%.
- **Limitation:** the sum is not a manuscript-wide constant. On the text-only pages by the same hand, it is 31.

### What rule would need to be added (for Section 19)

**Rule 1, word-level and by block: the weight of `d` after `e`.** Taking B (Herbal B and Hand 3) as 1, it equals 0.01 in A–G, 0.02 in O–S, 0.08 in f58, and 2 in Balneological.

**Rule 2, line-level: a closing slot.** In Hand 2, one in five lines ends with a margin-specific form. The block decides which one: `-m` in Herbal B, and mostly `-ly`/`-ldy` in Balneological.

Test with a model that builds words glyph by glyph, learned on B. 100% would mean learning the entire block:

| Block | `e`+`d` only | Weights for 16 endings | Weights for all glyph pairs |
|---|---|---|---|
| f58 | 16% | 58% | 87% |
| O–S | 22% | 43% | 88% |
| A–G | 5% | 26% | 80% |
| Balneological | 9% | 38% | 93% |

- **Rule 1 alone is not enough.** It turns off `-edy`, but does not produce the `-al` of f58: the model yields 6.0%, whereas f58 has 15.4%. With all weights, it rises to 13.7%.
- **Both rules plus the weights mimic Balneological's features:** `-edy` 29.5% (real, 25.7%), `-m` at line end 8.5% (7.3%), and `-ly`/`-ldy` 14.0% (12.9%). The closings come out partly by construction, because their rates are parameters.
- **For chained Naibbe:** Rule 2 is an added layer that does not touch the message, and it targets the failing signature, line closing. Rule 1 would require decks with different weights in each block. This remains untested.

**Cipher, grammar, or habit?**

| | Grammar | Personal scribal habit | Cipher, spelling, or abbreviation variant by block |
|---|---|---|---|
| `e`+`d` | Against: affects all positions and tracks whole sheets | Against: Hand 3 writes with and without it | **Best fit,** but with no fixed substitute |
| `-m` and `-ly`/`-ldy` | Against: depends on the margin | Against: Hand 2 uses both closings | **Best fit:** same place, same function |

The fact that `e`+`d` has no fixed substitute argues against a simple homophone swap. It fits a general shift in weights better.

### Next experiment (Section 19)

1. **Sealed duel** between the pieces model and chained Naibbe, both equipped with Rules 1 and 2 and the same per-block parameters, on the seven signatures and on held-out sheets.
2. **Falsifiable prediction:** if `-m` and `-ly` are the same closing, they should appear after the same stems (`okam`/`okaly`) at the same rate as in other closings.
3. **Another transcription:** repeat `-ly` and `e`+`d` on an independent reading of the manuscript.

### What changes in the hypotheses

- **H14 is reformulated:** the switch is the sequence `e`+`d`, not the ending `-edy`.
- **H5 gains ground:** `-m` has a replacement in Balneological, as expected for a closing form rather than a message letter.
- **H9 loses further:** `-edy` does not behave like an inflectional ending.
- **H13 and H3 hold:** the same scribe changes habits by block, using the same system.

### Deviations and limitations

- **The f58 verdict sits right on the edge.** D is 5.60, and from 5.63 onward it would have been "different vocabulary." When resampling f58 and the reference sheets, 53% yield different vocabulary, 33% addition, and 14% inconclusive.
- **Sensitivities:** 12 of 14 yield addition and 2 yield different vocabulary. None yields substitution.
- **"Addition" carries little weight:** with a single sheet, the test recognizes it only 14% of the time, and misclassifies substitution that way up to 5% of the time.
- **Stem and ending are my own split.** `okaly` counts as `okal` + `y`, which inflates rare stems on f58.
- **Exploratory:** the `e`+`d` sequence, vowels with `l`/`r`, `-ly`/`-ldy`, and the simulated rules.

## 19. What do `-m` and `-ly` do at the margin, and who wins the duel with the new rules?

**`-m` and `-ly`/`-ldy` are not the same marker in two spellings.** The sealed verdict is inconclusive: both concentrate at line end, yet they follow different stems, and only `-m` avoids the last line of the paragraph.

**At line end, it is not a single ending that drops, but an entire class.** `-l`, `-r`, and `-aiin`/`-ain` after `a` or `o` drop together, and `-m` takes their place. This is not a rule that always replaces the same letter.

**The duel goes to pieces with per-block weights:** 7.49 out of 9 vs. 5.29 for the best chained Naibbe. It does not beat the baseline by the sealed margin (77% of resamples; 95% was required). And it does not prove there is no message: it takes about 600 weights from the Voynich text, compared with 15 for Naibbe.

### Setup

- **Closing zones:** Herbal B, Balneological, and text-only (Hand 2); Q2, Recipes, and f58 (Hand 3); O–S and A–G (Hand 1).
- **Power:** the stem comparison says "different" 100% of the time if they come from `-aiin` vs. `-y`, and 1% if they come from the same ending. It does not separate `-l` from `-r`.
- **Seal:** `protocolo_seccion19.md`, before comparing stems or scoring models. In Balneological the prediction was not blind: I had already seen `oly` and `dam` among the most frequent words.

### Are they the same marker?

| Test | `-m` | `-ly`/`-ldy` |
|---|---|---|
| Closing concentration, closing/interior | ×14.9 (12.3 to 18.5) | ×5.7 (5.0 to 6.6) |
| Last paragraph line vs. the rest | ×0.50 (0.38 to 0.68) | ×0.96 (0.73 to 1.30) |
| Shared stems (1 = the same) | 0.70, p = 0.001: **different** | |

| Zone | `-m`: closing / interior | `-ly`/`-ldy`: closing / interior | Shared stems |
|---|---|---|---|
| Herbal B | 20.9 / 1.6% | 2.4 / 2.2% | underpowered |
| **Balneological** | 7.7 / 0.0% | **12.9 / 1.1%** | **0.40** (p = 0.001) |
| Text-only | 29.4 / 1.1% | 2.8 / 0.3% | underpowered |
| Q2 | 19.7 / 0.0% | 8.2 / 1.0% | underpowered |
| Recipes | 23.7 / 0.6% | 5.0 / 0.4% | 1.01 (p = 0.54) |
| f58 | 27.8 / 3.7% | 12.7 / **10.5**% | underpowered |
| O–S | 13.0 / 1.4% | 5.8 / 1.8% | 0.95 (p = 0.41) |
| A–G | 9.3 / 1.8% | 3.2 / 1.4% | 0.74 (p = 0.008) |

- **`-ly` is not a closing throughout the manuscript.** On f58 it appears almost as often mid-line, and in Herbal B as well. Lumping f58 into the phenomenon was misleading.
- **The `okam`/`okaly` prediction fails in Balneological and A–G, and holds in Recipes and O–S.** It fails mainly because of the vowel: `-m` almost always follows `a`; `-ly` follows `o`.
- **In Balneological, `-ly` consists mainly of short words:** `oly`, `oldy`, `ldy`, `ly`, `aly`, and `aldy` account for 56 of the 99 closings. In the interior they are 0.2% of words.
- **The stems of `-ly` are those of `-l` and `-r`** (0.96 and 0.94). It is an `-l` with `y` added.
- **Mid-line,** both rise before an illustration. In Balneological, `-ly`/`-ldy` reaches 19% there (n = 57), higher than at the margin. That fits a form marking a break in the text.

### What drops at line end?

![Closing rule](figures/regla_cierre.png)

Matching by prefix, observed cases relative to those expected from line interiors:

| `-l` | `-r` | `-aiin`/`-ain` | `-s` | `-dy` | `-m` |
|---|---|---|---|---|---|
| **0.65** (0.59–0.70) | **0.50** (0.45–0.54) | **0.62** (0.58–0.66) | 1.19 | 1.60 | 10.5 |

- **The sealed rule asked for one fixed ending, and there is none.** Whichever drops most varies by zone: `-r` in Herbal B, `-aiin` in Balneological and Recipes, `-l` in O–S and A–G.
- **What stays constant is the class (exploratory).** All three lose between a third and a half, and `-s` does not drop. The sum of the class plus `-m` is conserved almost exactly from interior to closing in Balneological (40% and 40%), O–S (50% and 49%), and A–G (50% and 49%). In Herbal B and Recipes it rises by 9 and 8 points.
- **The explicit rule:** at the margin, a final consonant after `a` or `o` can be written `-m`. Herbal B, text-only, and Hand 3 apply it to 37–53% of those words; O–S, to 27%; A–G and Balneological, to 19%.
- **Consequence:** `-m` erases the distinction between `-al`, `-ar`, and `-aiin`. That is how an abbreviation behaves. If it were a letter of the message, the reader would have to guess it.

### The duel

- **Naibbe:** the layer picks homophones that already end in `-m` or `-ly`. The message deciphers just the same (4,000 words, zero errors).
- **Pieces:** words built glyph by glyph, with a shared base and per-block weights.
- **Everything is learned on some gatherings and scored on others,** with 8 texts per model.

![Duel with the new rules](figures/duelo_reglas.png)

| Model | Signatures 1–7 | Plane | Blocks | **Total** | Beats the baseline | Taken from Voynich |
|---|---|---|---|---|---|---|
| Chained Naibbe, recipe book | 4.42 | 0 | 0.43 | 4.84 | 18% | — |
| Naibbe + closing + `e`+`d`, Latin | 4.42 | 0 | 0.88 | **5.29** | 46% | 15 rates |
| Pieces, 16 endings | 5.33 | 0 | 0.80 | 6.13 | 71% | base + 90 weights |
| **Pieces, all pairs** | 5.54 | 1 | 0.95 | **7.49** | 77% | base + 619 weights |
| Baseline: Voynich shuffled by block | 4.50 | 0.50 | 0.62 | 5.62 | — | all words |
| Shuffled + linking + closing | 5.67 | 0.50 | 0.97 | 7.14 | 100% | all words |

- **Pieces beats Naibbe in 100% of resamples,** by a margin of 1.4 points. With only 16 weights per block, the advantage is not firm (72%).
- **Credit belongs to the per-block weights.** Without them, Pieces scores 4.83, the same as Naibbe.
- **The closing rule helps Naibbe little:** Signature 5 moves from 0 to 0.25. In both A and B it reaches only about half of the effect.
- **`e`+`d` fixes Signature 6** (A and B): it rises to 1.
- **A result not given for free:** interior `d-` in each block. Voynich: 80%, 57%, 33%, 40%, and 19%; Pieces: 74%, 57%, 27%, 27%, and 12%; Naibbe stays between 43% and 51% in all of them.

![Plane with the new rules](figures/plano_reglas.png)

### What still fails

| | Pieces, all pairs | Naibbe + closing + `e`+`d` |
|---|---|---|
| **3. Line start** (Voynich: A 0.08; B 0.12 bits) | **Fails:** 0.02 and 0.04. It also over-links words in A (0.37; Voynich 0.11) | **Partial:** 0.06 and 0.04. A works because lines start in the first table; B reaches one third |
| **5. Closing** | Passes | Fails |
| **7. Vocabulary by section** (0.25 and 0.30) | Passes: 0.18 and 0.20 | **Fails:** 0.04 and 0.02 |
| **8. Plane** | Passes | **Fails:** the pieces do not shift with the section |

**Naibbe's failure on 7 and 8 appears fundamental (exploratory).** I gave it the weights for all glyph pairs in each block, always choosing among homophones. It rises to 5.83, and to 6.22 if line starts are also guided, yet the plane stays at 0. Choosing among six fixed tables does not move the pieces enough.

### The missing rule: line start (exploratory)

Excluding the first lines of paragraphs:

| Zone | Starts with `ch-`, `sh-`, or `a-`: line start / interior | Same words preceded by `d-`, `y-`, `s-`, or `t-` |
|---|---|---|
| Herbal B | 6 / 37% | 36 / 8% |
| Balneological | 6 / 29% | 30 / 7% |
| Text-only | 6 / 30% | 35 / 8% |
| Q2 | 8 / 33% | 42 / 6% |
| Recipes | 9 / 37% | 45 / 4% |
| f58 | 7 / 38% | 34 / 11% |
| O–S | 8 / 33% | 38 / 10% |
| A–G | 15 / 33% | 24 / 16% |

- **It is the other half of the margin rule.** At line start, `ch-`, `sh-`, and `a-` nearly vanish and take a glyph in front. This happens in all eight zones, across all three hands and both varieties.
- **The line is a unit:** the end of one line does not influence the start of the next (0.00 bits, p = 0.65).
- **Quick test:** with per-block line-start weights, Pieces raises Signature 3 from 0.17 to 0.50. In B it overshoots (0.18 bits; Voynich, 0.12).

### Next experiment (Section 20)

1. **Sealed margin rule:** at line start, `ch-`/`sh-`/`a-` takes `d-`, `y-`, `s-`, or `t-`; at line end, `a`/`o` + `l`, `r`, `-in` turns into `-m`.
2. **Falsifiable prediction:** when that glyph is stripped off, line-initial words should have the same frequencies as `ch-`, `sh-`, and `a-` words inside their block.
3. **What decides the added glyph?** The stem, the block, or chance. If the stem decides it, it is part of the word; if not, it is a margin marker.
4. **Repeat the duel** with the rule in both models. For Naibbe, also test tables that partially change in each block: that is the only thing that could rescue Signatures 7 and 8.

### What changes in the hypotheses

- **H5 gains ground and is refined:** at the margin, `-m` replaces any final consonant after `a`/`o`. Moves to medium-high confidence.
- **H15, new:** the line has its own rules at both margins.
- **H2 loses slightly:** even with the new rules, Naibbe still fails to shift vocabulary by block.
- **H7 remains open:** a model with no message wins, but it is built from pieces of the Voynich text.
- **Section 18 is qualified:** the numerical swap of `-m` for `-ly` in Balneological still holds, but they are not two spellings of the same form.

### Deviations and limitations

- **No changes to the protocol.** The Naibbe generator had a naming bug that was fixed before sealing.
- **Tolerances of 0.10 and 0.20, uncertain spaces merged, and individual seeds** do not change the winner. The margin of Pieces over shuffled-with-rules is small (7.49 vs. 7.14).
- **Signatures 1, 2, and 4 come nearly for free to Pieces,** as do `e`+`d` and the closings. Without Signatures 1, 2, 4, and 6, it still wins: 3.87 vs. 1.79.
- **85% of the words generated by Pieces exist in the Voynich text;** in the real test gatherings, 81% already appeared in the fitting ones.
- **The consonant class and the line-start rule** were discovered by looking at the data.
- **A single transcription.** `-m` could be a final stroke that the transcriber reads as a different glyph.

## 20. Is there also a rule at the left margin, and who wins the duel with both?

**The left-margin rule holds across all eight zones and all three hands, but it is not simply "add a glyph."** When `d-`, `y-`, `s-`, or `t-` is stripped, line-initial words have the same frequencies as interior words (similarity 1.00). The sealed verdict is inconclusive: Hand 2 behaves like a glyph added to ordinary words; Hand 3 does not.

**There are two kinds of margin markers.** `d-` and `s-` also rise after an illustration; `y-` and `t-` before `ch-`/`sh-`, almost only at the actual margin. The opposite side behaves the same way: `-ly`/`-ldy` rises before an illustration, while `-m` barely does.

**In the duel, Pieces reaches 7.97 out of 9 and beats the baseline in 99% of resamples.** It beats the best Naibbe (7.69) in 98%. Naibbe saves Signature 7, but only by swapping about 230 pairs of cells per block: seven out of every ten cells in the tables.

### Setup

- **Data:** line-initial words across all eight zones and all three hands, excluding paragraph-opening lines (3,119 lines; 1,045 begin with glyph + `ch-`, `sh-`, `a-`).
- **Unseen sheets:** each word is compared against the interior of other bifolia. Text-only, Q2, and f58 are each a single bifolium, so folios or sides are split there.
- **Two contrast worlds:** synthetic texts with the same counts. In one, the glyph is genuinely added to ordinary words. In the other, only words that already carried it rise.
- **Power:** if the glyph is added, the test says so 19 out of 20 times; if they are different words, it never says "prefix."
- **Seal:** `protocolo_seccion20.md`, before comparing remainders, illustrations, or paragraph lines and before scoring models.

### Added glyph or different words?

![Line-start rule](figures/regla_inicio.png)

| At line start | Words that already carried it rise (0) vs. ordinary words with glyph (1) | Remainders of other glyphs (0) vs. ordinary words (1) | Frequency similarity after stripping glyph |
|---|---|---|---|
| **All** | **0.52** (0.25 to 0.80) | 0.48 (0.19 to 0.78) | 1.00 |
| **Hand 2** (Herbal B, Balneological, text-only) | **0.97** (0.66 to 1.23) | 0.76 (0.30 to 1.26) | 0.98 to 1.09 |
| Hand 3 (Q2, Recipes, f58) | 0.31 (0.04 to 0.62) | 0.02 (−0.50 to 0.53) | 0.88 to 1.21 |
| Hand 1 (O–S, A–G) | −0.13 (−0.90 to 0.68) | 0.77 (0.34 to 1.19) | 0.97 to 1.03 |

- **The frequencies do match.** After stripping the glyph, line-initial words resemble the interior of other sheets as closely as a sample from the interior itself (1.00). If only words already carrying the glyph rose, the score would be 0.87.
- **Yet the specific word is not just any word,** which is why it falls short of "prefix." It holds in Hand 2; in Hand 3 it does not; in Hand 1 there is no power.
- **By glyph:** `s-` (0.88) and `y-` (0.68) behave more like additions than `d-` (0.14), which is already abundant in the interior (`daiin`).

### What bypasses the rule (exploratory)

Percentage of words, line start / interior:

| Remainder | Hand 2: without glyph | With glyph | Sum | Recipes and Q2: sum | Hand 1: sum |
|---|---|---|---|---|---|
| `ch-`, `sh-` without gallows | 5.3 / 18.6 | 14.4 / 0.7 | **19.7 / 19.4** | 26.4 / 19.6 | 24.8 / 28.3 |
| **`ch-`, `sh-` with gallows** (`chckhy`, `chkaiin`) | 0.6 / 8.0 | 1.4 / 0.1 | **2.0 / 8.1** | 2.0 / 7.4 | 6.0 / 7.6 |
| `aiin`, `ain` | **0.0** / 2.0 | 8.3 / 2.2 | 8.3 / 4.2 | **15.5 / 4.3** | 6.4 / 6.4 |

- **An `a-` word almost never opens a line without a glyph,** in any hand. That is the strictest part of the rule.
- **Those with a gallows do not take a glyph: they disappear** from line starts. All three hands behave the same way.
- **In Recipes, `daiin`, `dain`, `saiin`, and `sain` are in excess.** There, the glyph also replaces other line starts that drop (`qo-`, `ok-`, `ot-`, `lk-`).
- **Excluding words with a gallows,** the indices rise to 0.91 (0.57 to 1.23) and 0.89 (0.48 to 1.28). That brushes the "prefix" criterion, but I checked it after seeing the data.

### What decides the glyph?

| Cause | Share of uncertainty removed on unseen sheets |
|---|---|
| **Class** (`ch-`, `sh-`, `a-`) | **13.4%** (11.0 to 15.7) |
| Full stem | 10.9% (9.1 to 12.4) |
| Zone and hand | 1.6% (0.0 to 3.6) |
| Initial glyph of the previous line | 1.4% (0.4 to 2.7) |
| Paragraph line (middle or last) | 0.2% (−0.1 to 0.5) |
| End of the previous line | −1.5% |
| **All together** | **18.1%** (15.8 to 20.4) |

- **Sealed verdict: largely free choice,** narrowly—the threshold was 20%.
- **The class governs one thing:** before `a-` come `d-` (57%) and `s-` (33%), and almost never `y-` (2%). Before `ch-` and `sh-` come `d-` and `y-`.
- **The full stem adds nothing beyond the class.** And all three hands distribute the glyphs similarly.

### Does it also happen after an illustration?

![Margin and illustration](figures/margen_y_dibujo.png)

Index: 0 = like mid-line, 1 = like the margin.

| Glyph | Index after an illustration |
|---|---|
| All four together (sealed) | 0.48 (0.30 to 0.70): **inconclusive** |
| `s-` | 1.11 (0.56 to 1.83) |
| `d-` | 0.90 (0.53 to 1.54) |
| **`y-`** | **0.11** (0.03 to 0.20) |
| **`t-`** | **−0.46** (−1.11 to −0.26) |
| `-ly`/`-ldy`, before the illustration | 1.41 (0.92 to 2.13) |
| **`-m`**, before the illustration | **0.12** (0.04 to 0.20) |

- **There are two classes of markers.** `d-`, `s-`, and `-ly`/`-ldy` appear at any break in the text. `y-` and `t-` before `ch-`/`sh-`, and `-m`, appear almost exclusively at the actual page margin.
- **A correction to the request:** `-m` barely rises before an illustration (2.6% vs. 11.7% at the margin). What rises is `-ly`/`-ldy`.
- **`y-` before a gallows** (`ykeedy`, `ytaiin`) does rise after an illustration (10.8%), more than at the margin (8.0%) and in the interior (3.1%; exploratory).

### Does it change within the paragraph?

| Line | With glyph | Without glyph |
|---|---|---|
| First | 17.3% (×0.42; 0.33 to 0.55) | 0.3% (×0.14; 0.10 to 0.24) |
| Middle | 32.3% | 9.6% |
| Last | 38.2% (×1.13; 1.00 to 1.33) | 9.4% (×1.06; 0.82 to 1.49) |

- **On the first line, gallows glyphs rule:** `p-`, `t-`, `k-`, and `f-` open 578 of 654 paragraphs. This is not the same rule with a different glyph: stripping the gallows leaves a known word 59% of the time; stripping `d-`, `y-`, `s-`, `t-` at the margin does so 90% of the time.
- **On the last line, the left rule does not change.** It resembles `-ly`, not `-m`, which drops by half there.

### The duel with both margins

- **Left rule:** at line start, a word in `ch-`, `sh-`, or `a-` takes a glyph with a probability depending on its class. In Naibbe, it is a null glyph that the reader can always remove.
- **Naibbe with per-block tables:** strings are swapped between cells. The strings are the published ones; the letter they represent changes. It deciphers without errors or ambiguity over 2,000 words per block and version.
- **Nothing is learned on the test gatherings.** Eight texts per model.

![Duel with both margins](figures/duelo_margenes.png)

| Model | Numbers from Voynich | Signatures 1–7 | Plane | Blocks | **Total of 9** | Beats the baseline (7 signatures / 9) | Fails or falls short |
|---|---|---|---|---|---|---|---|
| **Pieces, all pairs** | 691 + base | 6.00 | 1 | 0.97 | **7.97** | **99% / 100%** | 3 partial |
| Pieces, 20 weights per block (parsimonious) | 124 + base | 5.62 | 0.50 | 1.00 | 7.12 | 98% / 100% | 3, 7, and plane partial |
| Pieces, no weights | 24 + base | 4.46 | 0 | 0.72 | 5.18 | 32% / 6% | 3, 7, and plane |
| Naibbe, published tables | 84 | 4.96 | 0 | 0.90 | 5.86 | 80% / 60% | 7 and plane; 5 partial |
| Naibbe, 20 swaps per block | 184 | 5.25 | 0 | 0.93 | 6.17 | 84% / 76% | plane; 3, 5, and 7 partial |
| **Naibbe, all tables** | 1,243 | 6.29 | 0.50 | 0.90 | **7.69** | 95% / 100% | 3, 5, and plane partial |
| Naibbe, maxed out (with pair weights) | 1,862 | 5.71 | 0.50 | 0.95 | 7.16 | 100% / 100% | 3; 5 and plane partial |
| Shuffled + linking + both margins | all words | 6.42 | 0.25 | 0.97 | 7.64 | 100% / 100% | plane; 3 partial |
| Baseline: shuffled Voynich | all words | 4.50 | 0.50 | 0.62 | 5.62 | — | 3 and 5 |

(Naibbe with recipe-book plaintext; with Latin it scores 5.50, 6.17, 7.49, and 7.23.)

- **Pieces beats the best Naibbe** in 98% of resamples (+0.72): the sealed criterion is met.
- **The baseline is no longer demanding.** Nearly every model beats it, including Naibbe. **Nobody beats shuffled-with-the-same-rules on the 7 signatures** (0–4%), and Pieces beats it only in 68% across the 9 tests.

### Model merit or parameter count?

![Scores and parameters](figures/puntos_y_parametros.png)

- **Sealed verdict: the victory is attributed to the parameters.** The parsimonious version does not beat the best Naibbe (60%).
- **That Naibbe uses ten times more numbers than the parsimonious version.** At equal budget (outside the protocol), Pieces with 124 numbers beats Naibbe with 184 in 98% to 100% of resamples.
- **Without per-block weights, Pieces loses** (5.18 vs. 5.86).
- **The base of Pieces is not counted:** its glyph-to-glyph transitions come from the Voynich text. Likewise, Naibbe's tables were designed to resemble it.

### Can Naibbe be saved?

| Table swaps per block | Signature 7 | Plane: pieces in A (Voynich 0.116) | Plane: pieces in B (0.141) | Whole word, A / B (0.002 / 0.011) |
|---|---|---|---|---|
| 0 | 0 | −0.006 | 0.002 | −0.001 / −0.001 |
| 20 (10% of cells) | 0.50 | 0.018 | 0.030 | 0.013 / 0.005 |
| 120 (exploratory) | 1 | 0.022 | 0.073 | 0.005 / 0.007 |
| All (62% to 82%) | 1 | 0.021 | 0.076 | 0.005 / 0.008 |

- **Signature 7 is saved** with many swaps, without overshooting on whole words.
- **The plane is saved only in B.** Between Herbal and Pharmaceutical in Hand 1, it reaches only a fifth of the target.
- **Plausibility is doubtful:** redoing two-thirds of the tables in each block is nearly equivalent to a new codebook. 10% is not enough.

### What still fails: Signature 3

| | Line start A / B | Word-to-word linking A / B |
|---|---|---|
| Voynich | 0.08 / 0.12 | 0.11 / 0.22 |
| Pieces, Section 19 | 0.02 / 0.04 | 0.37 / 0.29 |
| **Pieces, both margins** | 0.05 / 0.09 | 0.24 / 0.17 |
| Naibbe, all tables | 0.07 / 0.05 | 0.23 / 0.20 |

- **The left rule explains about half of the effect in B and just over a third in A** (exploratory): applied to real interior words, it yields 0.058 of 0.123 bits and 0.030 of 0.076 bits.
- **What remains are the same glyphs before other words:** `yk-`, `yt-`, `so-`, and `to-` rise; `ok-` and `ot-` drop in B, and `qo-` drops in Recipes (19% to 7%).
- **Word-to-word linking in A** remains too strong.
- **The rule adds little to the total:** without it, Pieces scores 7.75 (4 texts). What decides the outcome are the per-block weights.

### Next experiment (Section 21)

1. **Expanded, sealed left rule:** does `y-` replace `o-` before a gallows (`okeedy` → `ykeedy`), and are `s-`/`t-` placed before `o-`? Falsifiable prediction: matching by remainder, what `yk-`/`yt-` gain equals what `ok-`/`ot-` lose.
2. **Two classes of markers:** `y-`, `t-`, and `-m` are page-margin only; `d-`, `s-`, and `-ly` occur at any break. This was found here partly by looking at the data. It must be tested on unused texts: Zodiac, Cosmological, and the labels, where margins are curved and short.
3. **Pieces against its real rival:** repeat the duel against shuffled-with-rules. If the pieces invent words as good as the real ones, they should predict which new words appear on unseen sheets.

### What changes in the hypotheses

- **H15 gains ground:** the left rule holds across all three hands and splits into two classes of markers. The simple version—"a glyph added to any word"—loses.
- **H5 is strengthened:** `-m` depends on the page edge, not just any break. That fits an abbreviation driven by lack of space.
- **H2 holds at higher cost:** Naibbe requires nearly new tables in each block.
- **H7 remains open:** a model with no message wins, but it is built from hundreds of numbers taken from the text itself.

### Deviations and limitations

- **The seal was redone seconds after** the first one, because a command error left out nearly all the files. No results had been viewed.
- **The bar in `regla_cierre.png` is not conserved in every zone:** it holds in Balneological, O–S, and A–G; in Herbal B it rises by 9 points, in Recipes by 8, and on f58 it drops by 5.
- **The left-margin sum is not constant either:** it rises by 15 points in Recipes and 11 in Q2, and drops by 10 in A–G.
- **Sensitivity of the left-margin test:** across other sheet splits, different smoothing, or without uncertain spaces, the index ranges from 0.43 to 0.70 and never meets the criterion. In Hand 2 it stays between 0.71 and 1.08, except when using only `a-` words, which lack power there.
- **Sensitivity of the duel:** at tolerances of 0.10 and 0.20 and with uncertain spaces merged, Pieces remains first (7.85 to 8.22).
- **The left rule comes from the same phenomenon measured by Signature 3:** satisfying it is not an independent prediction.
- **The illustration:** 603 words, more than half from A–G. A line that starts already offset by an illustration cannot be distinguished in the transcription.

## 21. Does `y-` take the place of `o-`, are there two classes of marks, and what predicts new words?

**`okeedy` → `ykeedy` is not a general rule.** At the start of a line, `y-` before `k`, `t`, `p`, `f` gains in every zone, and `o-` loses in every zone except A–G. However, `o-` loses twice as much as `y-` gains. After a drawing, both rise.

**The split into two classes is only half confirmed.** `y-` and `t-` before `ch-`/`sh-` are page marks: they rise in new paragraphs and not in labels. **`-m` is not:** it also closes labels, radials, and circles. My prediction failed there, and the sealed verdict for labels is UNDECIDED.

**On new words, Pieces wins clearly.** It gets 855 unseen forms right, compared with 426 for the best Naibbe and 244 for shuffling with rules. The parsimonious version gets 801 right. The advantage comes mainly from the sign chain, not from the piece weights.

The [protocol](protocols/section_21_protocol.md) was sealed before counting marks in the untouched zones, comparing roots, or scoring models. The breakdown by zone was not blind: the rates had already been seen in Section 20.

### Does `y-` gain what `o-` loses?

![Balance of y- and o- before gallows](figures/y_por_o.png)

Percentage-point change relative to the interior of the line (90% CI):

| Where | `y-` gains | `o-` loses | Gain / loss | Sealed verdict |
|---|---|---|---|---|
| Currier B | 4.9 (4.1 to 5.7) | 9.7 (8.2 to 11.2) | 0.50 | Partially matches |
| Currier A | 3.5 (2.2 to 4.8) | 0.7 (−0.6 to 2.1) | — | `y-` rises without `o-` falling |
| Hand 1 | 3.3 | 0.0 (−1.5 to 1.5) | — | `y-` rises without `o-` falling |
| Hand 2 | 4.9 | 8.8 | 0.56 | Partially matches |
| Hand 3 | 4.9 | 11.0 | 0.45 | Partially matches |
| After a drawing | 7.7 (6.1 to 9.6) | −6.4: **rises** | — | `y-` rises without `o-` falling |

- **It does not separate A from B, but A–G from everything else.** Pharmaceutical O–S is Currier A and Hand 1, and there `o-` drops 8.6 points, just like in B. In A–G it rises 2.8. The Hand 1 average (0.0) hides those two behaviors.
- **It only matches in two zones:** Herbal B (13.0 vs. 10.9) and the text-only leaves of Hand 2 (6.4 vs. 8.3).
- **Your two examples go in the expected direction, without matching.** With the root `keedy` there are 5 `y-` where 2 were expected, and 4 `o-` where 11 were expected. With `taiin`, 5 vs. 3 and 4 vs. 15.
- **In B, the rest of the gap is filled by other words:** `so-`, `do-`, `to-` gain 6.2 points and those starting directly with a gallows gain 3.3. `qo-` before gallows also loses 4.8.
- **Which roots the `y-` words come from: undecided.** They fall halfway (0.46; 0.05 to 0.88) between the roots of `o-` and those of unprefixed words. The test could not separate the roots of `o-` from those of `qo-` or from the `y-` that were already present, because they share vocabulary.

### The two classes of marks in untouched zones

![Break marks and page marks by segment type](figures/zonas_virgenes.png)

Times expected relative to the text interior of its section (90% CI):

| Mark | New paragraphs | Labels | Radials | Circles |
|---|---|---|---|---|
| Start, break: `d-`, `s-`, `y-` + gallows | 3.2 (3.0 to 3.6) ✓ | 1.7 (1.4 to 2.0) ✓ | 1.7 (1.3 to 2.3) ✓ | 1.3 (0.7 to 1.9) ? |
| Start, page: `y-`, `t-` + `ch`, `sh` | 7.0 (5.0 to 9.6) ✓ | 0.7 (0.1 to 1.3) ✓ | 2.2 (0.4 to 4.7) ? | 2.9 (0.6 to 5.4) ? |
| End, break: `-ly`, `-ldy` | 2.9 (1.5 to 5.5) ✓ | 3.5 (2.6 to 4.4) ✓ | 5.0 (2.7 to 8.4) ✓ | 2.8 (1.5 to 4.4) ✓ |
| End, page: `-m` | 21.4 (16.0 to 29.1) ✓ | **4.9 (3.5 to 7.5) ✗** | **8.2 ✗** | **4.9 ✗** |
| **Verdict** | **CONFIRMS** | **UNDECIDED** | UNDECIDED | UNDECIDED |

✓ prediction confirmed, ✗ failed, ? undecided.

- **New paragraphs confirm all four.** These are 171 lines that had not been used before, a large part from Hand 5. There `ch-`/`sh-` take `d-` or `s-` 13 times more than in the interior.
- **`y-`/`t-` before `ch-`/`sh-` withstands the most serious objection.** Labels almost never start with `ch-` or `sh-`, so there could be a lack of material. Counting only those words, 3 of 81 carry `y-` or `t-`; at the margin rate it would be 29.
- **`-m` closes units, not only page lines** (refined in Section 22: at the end of a paragraph it drops by half). Among words that could carry it, 26% have it at the end of a line, 12% in labels, 15% in circles and radials, and 6% before a drawing (interior, 2%). It does not depend on repeating forms or on a single section. In the Balneological labels, none appears (0 of 107).
- **New reading, proposed after seeing the data:** a drawing that breaks a line is a pause, not an ending. `-m` would mark the end and `-ly`/`-ldy` any stop. This must be tested separately.
- **The break mark at the start of labels is uneven.** It rises with `y-` before gallows (2.6) and with `d-`, `s-` before `ch`, `sh` (2.5), but not with `d-`, `s-` before `a` (1.1; `daiin`, `sar`).

### What predicts never-before-seen words

![New words by model](figures/palabras_nuevas.png)

Of 29,240 words on unseen leaves, 4,874 (16.7%) do not appear in the fit: 4,560 forms.

| Model | Bits per new word | Hits in 6 lists of 1,000 | Perplexity, all words | New words it can form |
|---|---|---|---|---|
| Pieces, all pairs (691) | **17.56** | **855** | **1,974** | 92% |
| Pieces, parsimonious (124) | 17.67 | 801 | 2,067 | 92% |
| Pieces without weights | 17.92 | 709 | 2,574 | 92% |
| Shuffled, one sign changed | 21.85 | 292 | 4,184 | 70% |
| Naibbe, all tables | 24.50 | 426 | 13,192 | 26% |
| Naibbe, 20 changes | 24.57 | 372 | 14,934 | 25% |
| Shuffled + rules | 26.18 | 244 | 5,797 | 3% |

- **Both versions of Pieces WIN all four sealed matchups,** on both measures. In bits, the advantage over one sign changed and Naibbe repeats in all six tests separately. Against shuffled with rules, +8.6 bits (8.2 to 9.0) and +611 hits (558 to 664). Against the best Naibbe, +6.9 bits (6.6 to 7.2) and +429 (366 to 492).
- **Beating shuffling was almost guaranteed:** it cannot invent words. That is why a fair rival was sealed, changing one sign. It loses by 4.3 bits.
- **An even stronger rival, added afterward, also loses.** It copies known words and picks the most plausible change, like careful self-citation. It lands at 20.90 bits and 703 hits.
- **Naibbe lacks reach.** It can only form one in four new words. On the 970 that all inventors can form, it loses by less: 14.07 vs. 12.78 bits.
- **Where the advantage comes from:** the unweighted sign chain is already at 17.92 bits. The 619 weights add 0.35 (0.24 to 0.48); the 100 weights of the parsimonious version add 0.25. **What is confirmed is that words follow a grammar of neighboring signs, more than the specific pieces.**
- **Resembling a known word helps a little.** Mixing Pieces with the one-sign change lowers it to 17.36 bits, with an 11% weight.
- **This does not say whether there is a message.** It measures whether a model knows the shape of the words.

### The 9 tests with the expanded rule

![Matchup with the expanded rule](figures/duelo_regla_ampliada.png)

The **expanded** rule turns part of the `o-` before gallows into `y-`. The **double** rule adds `d-`, `s-`, or `t-` to part of the remaining words in `o-`.

| Model | Section 20 | Expanded | Double |
|---|---|---|---|
| Pieces, all pairs | 7.97 | 8.22 | **8.31** |
| Pieces, parsimonious | 7.12 | 7.17 | — |
| Shuffled + rules | 7.64 | 7.81 | 7.97 |
| Naibbe, all tables | 7.69 | 7.69 | — |
| Naibbe, 20 changes | 6.17 | 6.17 | — |

- **No improvement clears the 95% threshold.** The largest, Pieces with the double rule, rises in 86% of resamples.
- **These 9 tests no longer separate Pieces from shuffled with rules:** it wins in 72% (8.31 vs. 7.97). What decides between them is new words.

### What is still failing in fingerprint 3

With the double rule, Pieces rises from 0.50 to 0.83. **The line-start effect is nearly there** (0.07 and 0.11; Voynich, 0.08 and 0.12). Two failures remain:

1. **In A the words link too strongly** (corrected in Section 22: this measure is not scored; the one that fails is linking in B): 0.24 vs. 0.11 in Voynich. Partly this is from the fit, which only tested four joining strengths. At 0.6 in A the link drops to 0.10, but then the start weakens and the fingerprint stays at 0.67.
2. **In B the model hits the effect size for the wrong reasons.** At the start of a line it puts 9 points **more** `qo-` before gallows; Voynich has 5 **fewer**. It also lowers `o-` by only 2 points, versus almost 10 in Voynich.

### Next experiment (Section 22)
**Test whether in B the start of a line rejects `qo-` and `o-`, and what takes their place.** In the model, the first word has no word to its left to link to. The test would be:
- whether the last word of a line influences the first of the next, within the paragraph;
- whether what `qokeedy` and `okeedy` lose reappears as `keedy`, `ykeedy`, or words in `s-`, `d-` + `o-`, with A–G as control;
- redo the fit with a fine grid of joining strength and a fingerprint 3 that checks **which** words change, not only by how much.

Separately, with a sealed criterion: if `-m` is "end" and `-ly` is "stop," `-m` should also grow at the end of a paragraph relative to the end of an ordinary line.

### What changes in the hypotheses
- **H15** is refined. `y-`/`t-` before `ch-`/`sh-` remains a page-line start mark (rises to medium-high). `-m` leaves that class. The general substitution `o-` → `y-` is discarded.
- **H5** stands, with one change: `-m` is not exclusive to the margin.
- **H2** loses some ground in the Naibbe version: it cannot reach three out of four new words.
- **H7** remains open. Copying with random changes loses strength.

### Deviations and limits
- **A sealed script (`corre21b.py`) failed to start** because it was missing a function import. It was launched with a wrapper (`corre21d.py`) that only adds that name.
- **The sealed interval for hits was poorly constructed:** resampling leaves drops words and yields values below the true one. The ones shown here are corrected using random halves of leaves. No verdict changes.
- Before sealing, the measure in part 2 was changed, because the first one produced false rises in invented texts without marks.
- The sealed criterion compared A with B and the three hands. The separation between A–G and O–S was noticed afterward, although the rates already pointed to it.
- Post-seal analyses: the plausible rival, the mixture, the count restricted to `ch-`/`sh-` words, the intermediate joining strength, and the fingerprint 3 diagnosis. On two other leaf splits, the advantage on new words does not change (+8.6; +4.3 and +4.4; +6.9 and +7.0 bits).
- Circles and radials have few cases and are only indicative. "New" means absent from the paragraph lines of the fit; it may appear in a label.

## 22. Do lines link, what does `-m` close, and does fingerprint 3 close?

**Lines do not link.** Within a line, the end of each word influences the start of the next. Across a line break, that influence is zero: −0.01 (−0.11 to 0.11), where 1 is the within-line strength. Sealed verdict: NO LINK.

**`-m` is not a "full stop."** At the end of a paragraph it appears half as often as at the end of a line (17% vs. 28%). This fits a margin mark with an ending remnant. In Hand 1 it does not drop.

**In B, `qo-` and `o-` are missing for different reasons.** `qo-` depends largely on following a word ending in `-y`. `o-` before gallows is rejected on its own. The gap is filled by `daiin`, `saiin`, `sain`, `sol`, and words with a leading sign.

**Fingerprint 3 remains open.** The sealed rules fix linking in B, but leave the line start short: 8.24 out of 9, below the 8.31 of Section 21. An exploratory version reaches 8.41.

The [protocol](protocols/section_22_protocol.md) was sealed before pairing line endings and line starts. The drop of `-m` on the last line was already known (Section 19).

### The link breaks at the end of the line

![Link strength by adjacency](figures/enlace_renglones.png)

Within lines, the model learns which starts each ending prefers, and checks on other leaves whether pairs match better as they are than swapped within the same paragraph.

| Adjacency | All | Currier A | Currier B |
|---|---|---|---|
| Within the line | 1.01 (0.94 to 1.08) | 0.95 | 1.03 |
| With uncertain space | 1.41 (1.30 to 1.56) | 1.50 | 1.37 |
| Two words apart | −0.03 (−0.07 to 0.01) | 0.01 | −0.04 |
| Across a drawing | 0.28 (0.09 to 0.49) | 0.32 | 0.18 |
| **From one line to the next** | **0.01 (−0.08 to 0.10)** | 0.11 (−0.05 to 0.30) | −0.03 (−0.14 to 0.07) |
| Same, without margin marks (decides) | −0.01 (−0.11 to 0.12) | 0.11 (−0.11 to 0.32) | −0.05 (−0.18 to 0.08) |

- **The test could detect it.** With an invented link at one quarter of normal strength, it detects it 9 out of 10 times.
- **It is not an edge effect.** The first word links to the second (1.05) and the second-to-last to the last (1.03).
- **Line shuffling says the same thing.** Changing which line follows which does not remove information between signs (p = 0.72 in A and 0.56 in B). With the same number of within-line pairs, p = 0.002.
- **In A there is less certainty.** The criterion labels it WEAK LINK because the interval reaches 0.37, but it is still indistinguishable from zero.
- **Vocabulary is shared slightly more between adjacent lines** in B (p = 0.003), and the last and first words resemble each other slightly more than expected (p = 0.03 and 0.04). The line is independent in linking, not in topic.

**What it means.** Copied prose with arbitrary line breaks would preserve the link across the break. Two explanations fit here, and these data do not separate them:
- **Each line was composed on its own.**
- **The link is a writing adjustment between words placed close together.** In favor: strength drops with separation, from 1.4 with an uncertain space to 1.0 with a firm space, 0.3 across a drawing, and 0 across a line break.

### Why B rejects `qo-` and `o-` at the start

![Classes that gain and lose at the start of a line](figures/hueco_comienzo_b.png)

% of words in each position:

| | Opens paragraph | Other start | After `-y` | After `l`, `r`, `n`, `m` | `qo-` index (0 = no `-y`, 1 = after `-y`) |
|---|---|---|---|---|---|
| `qo-`, B | 4.7 | 14.9 | 34.0 | 7.5 | 0.28 (0.19 to 0.36): barely undecided |
| `qo-`, Hand 3 | 2.8 | 7.2 | 33.0 | 8.6 | −0.06 (−0.24 to 0.11): **like no preceding `-y`** |
| `qo-`, Hand 2 | 6.6 | 20.8 | 35.4 | 6.6 | 0.49 (0.37 to 0.61): halfway |
| `qo-`, A | 3.9 | 15.3 | 15.9 | 7.7 | 0.93 (0.51 to 1.38): undecided |
| `o-` + gallows, B | 3.1 | 4.7 | 14.3 | 15.3 | not applicable |
| `o-` + gallows, A | 1.9 | 9.4 | 10.1 | 10.3 | not applicable |

- **`qo-` is largely a linking form:** it appears 4.5 times more often after `-y` than after a consonant. In Hand 3, having no preceding word suffices to explain its drop. In Hand 2, only half.
- **`o-` before gallows is something else.** Inside the line it does not care what precedes it, and at the start it drops to one third. This happens only in B.

**What fills the gap in B** (forms confirmed in two halves of leaves; observed / expected):
- **Gain:** `daiin` 91/21, `saiin` 48/4, standalone `y` 50/10, `sain` 32/2, `dshedy` 29/0, `sol` 28/2, `dain` 33/7, `sar` 26/2, `sor` 21/1, `dair` 20/2, `dchedy` 17/1, `tchedy` 15/1, `ykaiin` 11/2.
- **Lose:** `chedy` 7/52, `shedy` 7/47, `aiin` 0/37, `ar` 2/25, `chey` 5/25, `al` 0/16.
- **The accounting:** `ch-`/`sh-` lose 19.6 points and their sign-prefixed forms gain 17.3, nearly the same. `a-` loses 5.7 and `da-`/`sa-` gain 13.2. **That excess of 7.5 points fills half of the gap left by `qo-` and `o-` before gallows (14.6);** almost all the rest is `so-` (5.6) and `y-` before gallows (4.9). This is a balance across classes: it does not prove that one word substitutes for another.

**Lines that open a paragraph are another world.** In B, `p-` and `f-` rise 58 points, `t-` with `ch`/`sh` 12, and other `t-` words 8. `ch-`, `sh-`, and `a-` disappear, and `d-`, `s-`, `y-` do not appear. The margin marks belong to the other lines.

### What `-m` closes

![What -m and -ly close](figures/que_cierra_m.png)

Of words that could carry the mark, how many carry it:

| Position | `-m` | `-ly`/`-ldy` |
|---|---|---|
| Line interior | 1.8% | 2.6% |
| (c) Before a drawing | 6.1% | 13.3% |
| (d) Label / radial / circle | 11.8 / 14.6 / 14.9% | 17.9 / 20.8 / 17.0% |
| (b) Paragraph end | 16.7% | 7.8% |
| (a) Line end not ending a paragraph | **28.3%** | 9.4% |
| Paragraph / line | **0.51 (0.39 to 0.66)** | 0.90 (0.61 to 1.34) |

- **Sealed verdict for `-m`: MARGIN MARK WITH AN ENDING REMNANT.** For `-ly`/`-ldy`, UNDECIDED.
- **A misunderstanding to clarify:** the ×21.4 for "paragraphs" in Section 21 referred to **line** ends in new paragraphs, not paragraph ends.
- **Sections 19 and 21 do not contradict each other.** Paragraph end, labels, radials, and circles all sit between 12 and 17%. What stands out is the ordinary line end.
- **And it stands out only outside Hand 1.** In Hand 1 there is 18% at line end and 19% at paragraph end. In the other hands, 34% and 16%. There seems to be a common "ending" level, around 15%, which the B hands double upon reaching the margin. This breakdown is post-seal.
- **It is not just that the last line is short.** For lines equally filled, in the other hands it remains lower: 0.62 (0.34 to 0.98). With all hands together it can no longer be distinguished (0.90; 0.50 to 1.59).
- **`-ly`/`-ldy` as a pause holds up only halfway.** It appears more often before a drawing than at line end (1.80; 1.29 to 2.37), but it appears most often in labels.

**Does the paragraph have its own closing?** No exclusive mark appears. What changes is the word: at paragraph end it looks more like an ordinary interior word than like a line-end word.

| | Interior | Line end | Paragraph end |
|---|---|---|---|
| Starts with `ch-`, `sh-` | 28.9% | 14.3% | 32.2% |
| 1 to 3 signs | 28.9% | 34.6% | 17.8% |
| Ends in `i`…`n` | 16.5% | 12.9% | 21.3% |

At line end there are shorter words, with `-m` and without `ch-`. That is what would be expected if the remaining space influenced the last word. This is a post-hoc reading of the data.

### Does fingerprint 3 close?

![Matchup with new link and line start](figures/duelo_enlace.png)

**Correction to Section 21:** I said that in A the model links too strongly and that this made fingerprint 3 fail. The excess exists, but that measure is not scored. What failed was linking in B, for being too low.

| Model | Link in B (0.22) | Start in A (0.076) | Start in B (0.123) | Fingerprint 3 | Total of 9 |
|---|---|---|---|---|---|
| Pieces, Section 21 | 0.16 ✗ | 0.067 ✓ | 0.114 ✓ | 0.83 | 8.31 |
| Pieces, sealed rules | **0.22 ✓** | 0.049 ✗ | 0.096 ✗ | 0.67 | 8.24 |
| Pieces, exploratory | 0.23 ✓ | 0.052 ✗ | 0.102 ✓ | 0.83 | **8.41** |
| Shuffled, Section 21 | 0.22 ✓ | 0.066 ✓ | 0.118 ✓ | 1.00 | 7.97 |
| Shuffled, sealed rules | 0.22 ✓ | 0.051 ✗ | 0.093 ✗ | 0.67 | 7.79 |

- **Sealed verdict: OPEN in all six new models,** both in number and in reasons. "No preceding word" removes too much `qo-` (−10 points; Voynich, −5) and too little `o-` (−3; Voynich, −10).
- **In Section 21, part of the hit was coincidence.** The model produced the right size with 9 points too much `qo-`. The new rules are less accurate numerically, but go in the right direction.
- **I found a construction flaw carried over since Section 19.** The "interior" vocabulary included the first word of each line, which muted the contrast. After cleaning it and using two numbers per block (how strongly `qo-` and `o-` + gallows are avoided at the start), B comes out right and for the right reasons: −3.9 and −8.9 points.
- **That is exploratory and unstable:** on two other leaf splits, the total is 8.28 and 7.99.
- **The 9 tests still do not separate Pieces from shuffling** with the same rules (it wins in 77% of resamples). They do separate both from Naibbe (100%), which was not rerun.

**What remains to reach 9:**
1. **Start in A** (0.05 vs. 0.076). In A, `qo-` before gallows and other `o-` words rise 5 points each at the start, and the model does not capture this.
2. **End in A** (0.015 vs. 0.043). In A, endings in `-l` and `-r` lose 19 points at line end, and do not go only to `-m` (+6.5): `-n` (+6.7), `-y` (+4.6), and `-d` (+2.9) also rise (corrected in Section 23: at the real margin `-y` does not rise). The model rule only inserts `-m` and `-ly`.
3. **Space correlation in A,** which drops when learning the link (0.57 vs. 0.71; Section 23 locates the flaw mainly inside words).

**All three remaining failures are in Currier A.**

### Next experiment (Section 23)
**Why does the link break: writing or composition?** If it is a pen adjustment, its strength should fall gradually with the real width of the gap, within the same line. If it is a composition rule, width should not matter. The gaps are already measured on the 20 folios from Sections 10 to 12: nothing needs to be downloaded.

Afterward, the margin rules in A: what `-n` and `-y` gain at line end, and whether the last word is chosen according to remaining space.

### What changes in the hypotheses
- **H16 (new):** the line is a unit in word-to-word linking. High in B, medium in A.
- **H5** is refined: `-m` marks mainly the margin in the B hands, with a common ending level.
- **H15:** `-m` ceases to be simply a "unit closer."
- **H7** remains open. Composing line by line fits a generator, but also a writing adjustment.

### Deviations and limits
- **The sealed "ceiling" model does not serve as a ceiling:** when sampling very rare classes it puts 19 points of `y-` + `ch`/`sh`, where there are 7. Its 8.41 is not used.
- The link criterion labels a wide interval WEAK even if it includes zero. This affects A and Hands 1 and 3.
- Post-seal analyses: edge pairs, breakdown of `-m` by hand and by length, comparison of the paragraph-final word, and all exploratory versions of the model.
- Line length is counted in signs, not measured on the page. There are few full last lines (33).

## 23. Does the link depend on the physical width of the gap?

**Yes: it varies with width, not only with breaks.** Among firm spaces, the link holds up to a gap of about 1.4 sign widths and drops to roughly half in the widest quartile: 0.54 times the value of the narrowest (0.43 to 0.70). Sealed verdict: DROP WITH GAP.

**It cannot be said why.** Either distance weakens the link, or habitual pairs are written closer together. Sealed verdict: CAUSE UNDECIDED.

**`qo-` and `o-` before gallows separate again.** In B, `qo-`'s preference for following `-y` weakens with gap width. The rejection of `o-` before gallows belongs solely to the start of the line.

**This is a Currier B result.** In A (1,212 spaces) the drop points the same way, but is inconclusive.

The [protocol](protocols/section_23_protocol.md) was sealed before crossing any strength with any width. It uses the 20 already-measured folios: 5,012 spaces, 4,582 of them firm. Nothing was downloaded.

### The link by width bins

![Link, qo-, and o- before gallows by gap](figures/enlace_y_hueco.png)

The bins are quartiles within each folio, and each pair is compared only with others from the same folio and bin. The "clean" width controls for the folio, the preceding letter, and the following letter.

| Firm spaces | Narrow | Medium | Wide | Very wide | Very wide / narrow |
|---|---|---|---|---|---|
| Mean width, in sign widths | 0.94 | 1.20 | 1.43 | 1.80 | |
| **All, clean (decides)** | 1.10 | 1.16 | 0.98 | **0.61** | **0.54 (0.43 to 0.70)** |
| All, raw | 1.15 | 1.06 | 0.89 | 0.56 | |
| Currier B, clean | 1.15 | 1.18 | 1.05 | 0.59 | 0.50 (0.38 to 0.68) |
| Currier A, clean | 1.10 | 0.86 | 0.80 | 0.73 | 0.67 (0.45 to 2.26) |

The ratio comes from a line fitted across the four bins, so it does not match dividing the cells directly.

- **It is not a uniform drop.** With eight bins, the first six stay between 0.9 and 1.3, and the two widest drop to 0.64 and 0.59.
- **Width does not replace the break.** In the widest gaps (about 2 sign widths), 0.59 still remains. Across a drawing 0.28 remains, and across a line break 0.01.
- **Uncertain vs. firm space:** at similar widths (0.73 and 0.86), uncertain spaces link more strongly: 1.40 vs. 1.08. It barely clears the criterion (difference 0.32; 0.004 to 0.78), and an invented text with no difference already gave 0.16. I take it as a hint.

**I tried to knock it down** (post-seal):
- Shuffling widths within each folio 500 times, none matches the drop (p = 0.002).
- With three other ways of measuring the gap, the ratio stays between 0.57 and 0.60.
- Using only running-text folios, 0.49. Excluding gaps wider than 2 widths, 0.57.
- Without `q-`, without words after `-y`, or without line edges, the slope remains below zero.

### The sign pair: `y|k` vs. `y|o`

| In B, after `-y` | Cases | Raw width | Clean width | Preference in the table |
|---|---|---|---|---|
| `y\|k` | 43 | 0.90 | −0.15 | +0.04 |
| `y\|q` | 503 | 1.16 | −0.05 | +0.50 |
| `y\|l` | 179 | 1.21 | −0.04 | +0.31 |
| `y\|ch` | 198 | 1.39 | +0.03 | −0.39 |
| `y\|o` | 353 | 1.53 | +0.07 | −0.21 |

- **Letters do not explain the drop.** They were controlled for one by one, and it remains.
- **Preferred pairs sit slightly closer together** than expected from their letters (−0.07 widths per unit of preference; −0.10 to −0.05). `y|k` is an exception: it is the narrowest, yet barely preferred.
- **The exact pair cannot be fully controlled,** because the link consists precisely of which pairs occur. If each pair's own width, learned in other quires, is also subtracted, the drop nearly vanishes (0.88; 0.75 to 1.15).
- **That control does not decide the cause.** In invented texts it leaves nearly the same result if distance acts (0.85) as if pairs are simply closer (0.81).
- **The independent path does not decide either.** On looser lines the link does not drop (0.94 / 0.92 / 1.00), but the interval is huge. The protocol already warned that it would almost certainly fall short.

### `qo-` after `-y` and `o-` before gallows

| Currier B | Narrow | Medium | Wide | Very wide | At line start |
|---|---|---|---|---|---|
| `qo-` after `-y` | 34% | 35% | 28% | 24% | 15% |
| `qo-` after `l`, `r`, `n`, `m` | 5% | 4% | 6% | 12% | 15% |
| Of words in `o-`, with gallows | 67% | 74% | 74% | 79% | **41%** |

- **`qo-`: DROP WITH GAP.** What weakens is the dependence on `-y`, not `qo-` itself: it drops after `-y` and rises after a consonant. At very wide gaps it approaches what happens at line start, where there is no preceding word.
- **`o-` before gallows: INDEPENDENT OF GAP.** At the widest gap it even rises 12 points (5 to 21), whereas at line start it drops 19. After a drawing it does not drop either (77% of 70). It is a rule of the left margin of the page.
- **In A neither can be decided.**

### The three failures in Currier A
Review without a sealed criterion, using the best model from Section 22.

| Failure | Voynich | Model | Where it fails |
|---|---|---|---|
| **Start** | 0.076 | 0.052 | At the start, `qo-` before gallows (+5.2 points) and `o-` without gallows (+5.1) rise; the model lowers both (−1.6). It also removes too little `ch-`/`sh-` (−15 vs. −20) and almost no `k-` |
| **End** | 0.043 | 0.015 | The model only replaces the ending with `-m` or `-ly`. In A **the whole word** changes: words starting with `d-` go from 12% to 26% (`daiin`, `dy`, `dar`, `dal`, `dam`), and `ch-`/`sh-` ending in `-l`, `-r` fall from 14% to 3% |
| **Space correlation** | 0.71 | 0.58 | The failure is **inside** words. Between words, the model nearly nails the table (0.97), but internally fabricates junctions that A avoids, such as `sd`, `rk`, and `rt` (**overstated:** only a few words; see Section 24) |

- **Space correlation** measures whether rare pairs between words are also rare inside words. With real interiors, the model rises from 0.58 to 0.67; with real spaces, only to 0.60.
- **Correction to Section 22:** I blamed that failure on learning the link, when the word generator weighs more heavily (Section 24 corrects this again: what was missing was grounding the link in internal junctions). I also said that in A `-y` rises at line end (+4.6). That count split the line at every drawing; at the real margin it does not change (+0.3; −2.6 to +3.2), and `-m` rises more (+9.5).

### Next experiment (Section 24)
**Fix those three failures in the model and seal it before scoring.** It would need a line start specific to A, an ending that picks the whole word, and a generator that respects forbidden junctions. No downloads required.

Determining the cause of the drop would require new folios with lines of very different looseness. The current 20 are not enough.

### What changes in the hypotheses
- **H17 (new):** within the line, the link weakens at the widest gaps. Medium-high in B, undecided in A.
- **H16** stands, with a nuance: the line break is the extreme end of something that already begins with gap width. It does not distinguish between distance and a line rule.
- **H15** expands: in A, the right margin attracts `d-` words, not only `-m`. The rejection of `o-` before gallows in B remains a margin rule.
- **H10** gains a weak hint: uncertain spaces link more strongly even at similar width.
- **H7** does not change: both a scribe adjusting the pen and a generator could produce this drop.

### Deviations and limits
- The protocol and sealed measures come from an earlier pass of this same section that was interrupted. When it was resumed, results were already visible, so nothing was re-sealed and no criterion was changed. The outputs were rerun and match.
- The protocol mentions a review of "the conditions of the cipher." That is not part of this request and was not performed.
- `corre23.py`, sealed, failed to import two functions. `corre23b.py` launches it without changing any measure.
- Post-seal analyses: the tests to knock down the drop, the control for each pair's own width, the `qo-` percentages by bin, and the entire review of A.
- These are 20 folios from 14 quires, and A contributes only a quarter of the spaces. Nothing measures normal spaces wider than 2 widths in detail.

## 24. Three rules for Currier A, tie-breaker for H17, and stocktaking

**The model rises from 8.35 to 8.80 out of 9 and is stable.** It improves across all 10 new leaf splits, with totals between 8.71 and 8.83. It passes 8 of the 9 tests. Sealed verdict: **IMPROVEMENT, NOT FIRM**, because it wins in 93% of Voynich resamples and the criterion required 95%.

**Only one gap remains: line start in Currier A** (0.059 vs. 0.076; the threshold was 0.064).

**H17: hint of habitual pairs, not distance.** In positions where the line is tight, the link is no stronger than where it is loose. It is a hint, not proof: the interval still includes the distance effect.

The [protocol](protocols/section_24_protocol.md) was sealed before scoring the new splits and before crossing the link with line compression. Nothing was downloaded.

![Total by split and tie-breaker](figures/tres_reglas_y_desempate.png)

### The three rules, and a fourth
- **Start:** the class of the first word is drawn from its frequency, separately at the page margin and after a drawing.
- **End:** the last word is chosen whole, according to how it starts and ends.
- **Avoided junctions:** sign pairs that the model over-produces are rejected.
- **Added by me:** when data on a pair between words are scarce, the model falls back on what that pair does inside a word.

The rules are learned on some leaves and applied on others, identically for A and B. In A they reproduce the target well (average of three splits):

| Currier A | Voynich | Model |
|---|---|---|
| `qo-` before gallows at start | +6.0 points | +4.8 |
| `o-` without gallows at start | +5.1 points | +5.5 |
| Words in `d-`, interior → line end | 12% → 27% | 12% → 28% |
| `ch-`/`sh-` ending in `-l`, `-r`, interior → end | 14% → 3% | 14% → 3% |
| Ending in `-m` at line end | 10% | 10% |

### Scores on ten new splits

| Model | Mean of 9 | Min to max | Tests not met |
|---|---|---|---|
| Section 22 | 8.35 | 8.28 to 8.43 | 2, 3, 5, 9 |
| Only the three requested rules | 8.63 | 8.43 to 8.75 | 2, 3, 9 |
| **All three plus the added one (decides)** | **8.80** | 8.71 to 8.83 | **3** |
| Same, without avoided junctions | 8.79 | 8.68 to 8.83 | 3 |
| Shuffled real words, same rules | 7.99 | 7.83 to 8.21 | 2, 3, 8 |

"Not met" means it does not reach the full score in 8 of the 10 splits.

- **The ending is resolved:** 0.042 vs. 0.043 in Voynich, across all 10 splits. Previously, 0.015.
- **Space correlation passes in 8 of 10** (0.64 vs. 0.71). It is fixed by the added rule, not by avoided junctions.
- **The avoided-junctions rule adds nothing** (+0.01).
- **Start in A improves little** (from 0.051 to 0.059). With shuffled real words the same result appears (0.058), so the flaw is not in how words are generated. If the rules are learned on the same leaves that are scored, it reaches 0.070. I read this as A's starting rule shifting somewhat from leaf to leaf.

**Correction to Section 23.** I said the model failed by fabricating junctions like `sd`, `rk`, and `rt`. That is overstated: A has none of them, but the model only writes a few in about 10,000 words. The measure ranks pairs and gave heavy weight to those few cases.

**What was holding back the start.** My texts split the line at every drawing and treated both starts alike. Mixed together, not even real words reached the target (0.057).

### Distance or habitual pairs?
**The test.** For each space, the gap expected there is computed **without looking at that gap or its pair**. It uses the 20,445 within-word gaps, the other spaces, the sign widths, and the position on the line. If distance weakens the link, it should also weaken with that predicted gap.

| | Tight positions | Medium | Loose |
|---|---|---|---|
| Mean real gap, in sign widths | 1.23 | 1.35 | 1.45 |
| **Link strength** | **0.99** | 0.89 | **0.97** |
| Preferred pairs | 38% | 37% | 38% |
| `y\|q`, B: gap | 1.04 | 1.18 | 1.25 |
| `y\|q`, B: of words after `-y` | 28% | 32% | 32% |

- **The same pair stretches with the line, yet does not become less frequent.** `y|q` goes from 1.04 to 1.25 sign widths and its frequency does not drop.
- **Slope with predicted gap: 0.02** (−0.67 to 0.61). With real gap it is −0.60.
- **Sealed verdict: HINT OF HABITUAL PAIRS.** The data are about 6 times more likely under that explanation than under distance.
- **It holds, with caveats.** The sealed measure sampled swaps and its ratio varied with the draw. With all swaps it is 4 to 7 times, and in 36 of 40 draws the hint holds. However, removing certain single folios drops it to "undecided."
- **In A it cannot be decided,** and a mixture of the two causes would not be recognizable either.

**It does not look like a general habit of the hand.** Within words, preferred pairs do not sit closer together than others (0.000; −0.004 to 0.004). The effect is specific to spaces: certain word pairs are written as more closely joined. This fits H10, which proposes firm and weak spaces. It is a post-hoc reading of the data.

### Stocktaking after 24 sections

| Firm | What supports them |
|---|---|
| **H1.** Not a letter-for-letter substitution of the tested languages | Sections 3, 4, and 13 |
| **H8.** The `d-` in `daiin`/`aiin` depends on the preceding sign | Section 7 |
| **H12.** Space width depends on neighboring letters | Confirmed on new folios (Section 11) |
| **H16.** Word-to-word linking breaks at line breaks | High in B, medium in A |
| **H3, H14, H15.** A and B, one system with different habits; `e`+`d` as a switch; rules at margins | Medium-high |

| Discarded or greatly weakened | Why |
|---|---|
| **H3b.** B is A rewritten word for word | Refuted for the tested rules |
| **H11.** Spaces are placed at random | Refuted (Section 8) |
| **H9.** `-ol`/`-edy` are endings with agreement | Low: better explained by context |
| **H6.** Vessel labels are specific names | Low: no rarer than plant labels |
| Grid of independent pieces | Fails to yield internal order (Section 14) |
| The published Naibbe cipher | 7.69 of 9, and cannot reach many new words (Section 21) |

| Open | Status |
|---|---|
| **H7.** Does the text carry a message? | **Undecided** |
| **H2, H4, H5, H10, H13** | Medium, with caveats |
| **H17.** Linking weakens in wide gaps | The fact, medium-high in B; the cause, hint of habitual pairs |

**What the 8.80 does not prove.** That a model without a message passes almost all the tests shows that those tests do not require a message. It does not show there is none: they are built from word- and line-level regularities, and an enciphered text could have the same ones.

### Next experiment (Section 25)
**A blind test: in what ways does Voynich still differ from the model?** Measures the model has never seen would be sealed, mainly long-range ones: word repetition across paragraphs, clustering by topic, word order, and vocabulary shared between pages. Whatever the model fails to imitate is where a message could hide. It is the most direct path to H7 and requires no downloads.

A minor task remains: checking whether A's starting rule varies by quire.

### Deviations and limits
- The splits are new, but the text is not: the rules were born from looking at the entire book. No unexamined Voynich remains for an independent test.
- The model has many more learned frequencies than Section 22's, and uses one more datum from the template: whether each segment starts or ends at the margin or at a drawing.
- The fourth rule and the separation between margin and drawing were not in the request. They were decided before sealing, by looking at the old split.
- Post-seal analyses: the calculation with all swaps, dropping folios, the count of `sd`, `rk`, `rt`, and the rule table in A.

## 25. Blind long-range test: is there content?

**Sealed verdict, identical in A and B: CLUSTERING WITH WEAK ORDER.** Voynich does not behave like text written word by word, nor like our generator, nor like the short-block cipher with fixed tables. **H7 remains undecided.**

- **Compared with plaintext: phrases are missing.** Word pairs repeat 1.5 times expected. In Celsus and the recipe book, between 3 and 4 times on average.
- **Compared with Pieces 8.80: there is excess clustering.** A word reappears on its own page 1.7 times expected. Pieces gives 1.0. **Our generator remains incomplete:** it lacks page habits.
- **Clustering does not prove a message.** Giving Pieces each page's sign habits makes it cluster nearly as much without saying anything (with some advantage; see limits).
- **What remains of "order" seems to come from split words,** such as `s aiin` or `or aiin`. This is a post-seal finding.

The [protocol](protocols/section_25_protocol.md) was sealed before computing these measures on Voynich. Nothing was downloaded.

![Clustering and order](figures/mapa_largo_alcance.png)

### How it was measured
- **All texts use the same template** of pages, paragraphs, and lines, and everything is compared within each section and hand.
- **Scale:** +1 is twice expected and 0 is chance. Measures 4a, 4b, and 5 have their own scale.
- **Rare and medium-frequency words:** from 2 occurrences up to 0.5% of the block.
- **Phrases** control for each page's words and the link between the last and first sign.
- **Three types of competitor added (\*).** Without them the test misleads: self-citation, which says nothing, clusters more than Celsus.

### Results

**Currier A**

| Measure | Voynich (error) | Pieces 8.80 | Celsus | Recipe book | Celsus in blocks | Blocks, tables per page* | Pieces, page habits* | Timm's self-citation* |
|---|---|---|---|---|---|---|---|---|
| 1. Clustering on the page | **0.80** (0.14) | 0.00 | 1.51 | 1.94 | 0.07 | 1.01 | 0.83 | 2.98 |
| 2a. Another paragraph on the page | **0.51** (0.13) | −0.03 | 1.26 | 1.70 | 0.09 | 0.97 | 0.72 | 2.69 |
| 2b. Other pages in the quire | **0.44** (0.11) | 0.02 | 0.50 | 0.67 | 0.06 | 0.04 | 0.11 | 1.23 |
| 3a. Repeated pairs | **0.57** (0.12) | 0.00 | 1.75 | 1.66 | 0.45 | 0.47 | 0.01 | 0.55 |
| 3b. Repeated triples | **0.49** (0.53) | −0.24 | 2.86 | 3.01 | 0.61 | 0.56 | −0.76 | −0.13 |
| 4a. Keywords per 100 pages | **1.9** (3.9) | 0.1 | 9.5 | 19.9 | 0.0 | 2.9 | 2.2 | 50.6 |
| 4b. Vocabulary slowdown (%) | **0.1** (1.9) | 0.1 | 2.8 | 6.4 | 0.1 | 0.5 | −0.1 | 9.2 |
| 5. Distance between repetitions | **0.24** (0.05) | 0.00 | 0.41 | 0.62 | 0.01 | 0.13 | 0.13 | 1.11 |

**Currier B**

| Measure | Voynich (error) | Pieces 8.80 | Celsus | Recipe book | Celsus in blocks | Blocks, tables per page* | Pieces, page habits* | Timm's self-citation* |
|---|---|---|---|---|---|---|---|---|
| 1. Clustering on the page | **0.78** (0.09) | 0.00 | 1.24 | 1.66 | 0.07 | 1.13 | 0.73 | 2.58 |
| 2a. Another paragraph on the page | **0.77** (0.11) | −0.01 | 1.11 | 1.48 | 0.06 | 1.13 | 0.73 | 2.34 |
| 2b. Other pages in the quire | **0.32** (0.09) | 0.00 | 0.18 | 0.32 | 0.01 | −0.01 | 0.23 | 0.42 |
| 3a. Repeated pairs | **0.59** (0.10) | 0.01 | 1.99 | 1.68 | 0.60 | 0.60 | 0.02 | 0.64 |
| 3b. Repeated triples | **1.02** (0.41) | −0.12 | 3.17 | 3.08 | 1.06 | 1.04 | 0.02 | 0.19 |
| 4a. Keywords per 100 pages | **18** (10) | −1 | 91 | 155 | 3 | 55 | 22 | 359 |
| 4b. Vocabulary slowdown (%) | **0.3** (0.6) | −0.2 | 3.8 | 8.2 | 0.2 | 1.2 | 0.4 | 10.8 |
| 5. Distance between repetitions | **0.23** (0.04) | 0.00 | 0.44 | 0.67 | 0.01 | 0.24 | 0.17 | 1.10 |

The competitors are averages of 36 texts (12 in the last two). The Voynich error comes from leaving out each leaf.

**The sixth measure, identical vs. similar, is informational only.** On a Voynich page, identical words cluster (0.86 in A and 0.82 in B) and so do words differing by one sign (0.65 and 0.50). In Pieces with page habits something very similar happens (0.92 and 0.56; 0.79 and 0.48). In the recipe book, similar words cluster much less than identical ones (0.70 vs. 2.07 in A).

### What each measure says
1. **Clustering on the page: yes, medium.** Higher than Pieces and lower than almost all plaintexts. Matches page habits.
2. **Coherence: yes.** It reaches other paragraphs and other pages in the quire. The latter exceeds page habits, but matches when learned per quire (0.51 in A and 0.46 in B).
3. **Phrases: weak.** At the level of short blocks and well below a plaintext.
4. **Words specific to a page: not seen.** In A there are 3 in 111 pages, vs. 0.9 by chance. In B, 16 in 61, vs. 4.8. There is no trace of one word per plant repeating on its page. The vocabulary curves (Heaps, 0.71 to 0.79) are similar across almost all texts and decide nothing.
5. **Distance: they cluster, especially very close together.** At 1 or 2 words apart, the same word appears 3.8 times expected in A and 2.8 in B. Page habits give 1.7 and 1.4.

![Distance between repetitions](figures/distancia_repeticiones.png)

**The short-block cipher does the opposite at short distance:** it avoids repeating (half of expected), because it draws tables from a deck without replacement. None of its 36 texts in A or B reaches the Voynich value, nor with tables per page.

### Are repeated pairs phrases? (post-seal)
Among the most over-represented pairs are `s aiin`, `or aiin`, `r aiin`, `d aiin`, and `o l`, which joined together are ordinary words. I removed all pairs that form an existing word when joined or contain a single-sign fragment. I also checked whether the pair repeats more in its own order than reversed, as a phrase does.

| Same order minus reverse order | A, all | A, no splits | B, all | B, no splits |
|---|---|---|---|---|
| **Voynich** (error) | 0.28 (0.15) | **−0.16** (0.13) | 0.16 (0.08) | **−0.11** (0.05) |
| Pieces, page habits | −0.21 | −0.23 | −0.13 | −0.16 |
| Celsus in blocks | 0.41 | 0.42 | 0.43 | 0.44 |
| Timm's self-citation | 0.42 | 0.32 | 0.47 | 0.38 |
| Celsus | 2.13 | 2.00 | 2.73 | 2.53 |

- **Without split words, no order of its own remains.** What repeats are words placed near each other, in any order.
- **The block cipher does preserve order,** because the message repeats consecutive letters. Voynich lacks that signal.
- **Supports H10:** some spaces do not separate words.
- **Still needs confirmation.** I noticed this after looking at the pair list.

### What changes in H7

| Idea | After this section |
|---|---|
| Plaintext, or a code that always maps each word to the same substitute | **Greatly weakened.** Phrases are missing in A and B |
| Word-level code with multiple substitutes, or scrambled words | Possible, with conditions. With 3 substitutes per word, Celsus still repeats more pairs than Voynich in all 24 texts: more would be needed. Scrambled, it loses them |
| Short blocks with fixed tables | **Weakened.** Does not cluster by page |
| Short blocks with different tables on each page | Passes the sealed measures. Has two problems, noticed post-seal: repeats too little at 1 or 2 words and preserves some order (0.18 in A and 0.44 in B) |
| Pieces 8.80 without page habits | **Discarded as a complete model** |
| Generator without a message, with page habits and short memory | **Strengthened, untested.** There is a mechanism for each residual, but I have not built a model that produces all of them at once |

**In short:** no long-range measure yields a signal that requires a message. That tips the balance slightly toward "no message," but does not prove it. A cipher that breaks phrases and changes by page could yield the same result.

### Next experiment (Section 26)
**An anchor outside the text: do pages that share a drawing share words?** Internal statistics no longer separate a cipher well from a generator with habits. A drawing can: a generator without a message does not know which plant is in front of it.

1. Take the plants from Pharmaceutical that repeat in Herbal, with a list fixed before looking at the text.
2. Measure whether those pages share more words than other pairs of the same type, with the same sign habits.
3. Compute statistical power beforehand: pairs will be few, and if they are insufficient that must be stated.

**A positive result would be the first direct proof of content.** A negative one would weigh less. A minor task remains: repeating the split-word check with another transcription.

### Deviations and limits
- **It was not completely blind.** Section 13 had already seen moderate repetition of triples, and Sections 14 and 15 shifts between leaves.
- **Two verdicts were not in the request,** "clustering with weak order" and "habits or local memory." They were added before sealing, because self-citation would otherwise pass as content-bearing text.
- **The verdict does not decide between blocks per page, self-citation, and homophonic Celsus.** All three yield it in calibration. That ambiguity was written into the protocol.
- **The rule gets plaintexts right** in 19 of 24 (A) and 23 of 24 (B). No false "direct content" in 336 texts.
- **In A, three of the six clustering measures do not separate from Pieces.** With one more, the verdict would have been "short blocks." It holds when leaving out any leaf, with other frequency cutoffs, without line edges, and in each block separately.
- **Page habits are learned on the same page being imitated.** That gives them between 0.2 and 0.3 of free clustering. Removing it leaves them somewhat short.
- **The self-citation models with memory 200 and 800 are unreliable:** they start by copying the first word many times. I do not use them in the conclusions.
- **Only two plaintext sources.** The recipe book is a single text and Celsus is not a herbal.
- **Post-seal analyses:** split pairs, reverse order, quire habits, and the reading at 1 or 2 words.

## 26. Repeated plants, pair order, and the peak at 1–2 words

**H7 remains undecided, but one of the two candidates almost completely falls:** the short-block cipher with different tables per page fails on order and on nearby repetitions. The no-message generator with page habits remains alive, although it lacks a short memory operating within the line.

| Test | Sealed verdict | Reading after review |
|---|---|---|
| Plants: page vocabulary | Not seen (7 firm, p = 0.98; 27 total, p = 0.64) | **Negative.** One dedicated word per plant, repeated on both pages, does not fit |
| Plants: labels | **Content similarity** in firm pairs (3 labels, p = 0.009; 0.037 with Holm) | **Fragile hint, not proof.** With the pair given by the other source, p = 0.051 |
| Pair order | **Confirmed** on unused text: no preferred order | Solid across all three samples |
| Peak at 1–2 words | Higher than page habits in 4 of 4 rows in A and 2 of 4 in B; the line break **cuts it off** | The cutoff is clear at 1–2 words. Much of the peak is due to page habits |

The [protocol](protocols/section_26_protocol.md) was sealed before scoring the published pairs, measuring order on the unused text, and decomposing the peak. Nothing was downloaded.

### Part 1. Do pages with the same plant share words?

**Where the pairs come from.** The firm ones are those that voynich.nu describes as the same plant. The last column shows who noted the match according to the ZL3b notes; "?" indicates doubt by the proposer.

| Herbal | Pharmaceutical (fragment) | Source | According to ZL3b | Rank among 85 pages | Shared words |
|---|---|---|---|---|---|
| f1v | f102r1 (204) | [quire 1](https://www.voynich.nu/q01/index.html) | Petersen, Stolfi | 80 | none |
| f18v | f102r2 (212) | [quire 3](https://www.voynich.nu/q03/index.html) | FSG, Stolfi ? | 72 | none |
| f19r | f102v1 (240) | [quire 3](https://www.voynich.nu/q03/index.html) | Stolfi ? | 51 | `os` |
| f23r | f102r2 (213) | [quire 3](https://www.voynich.nu/q03/index.html) | FSG, GL | 83 | none |
| f32v | f102r2 (206) | [quire 4](https://www.voynich.nu/q04/index.html) | FSG, Stolfi ? | 7 | `da`, `chckhy` |
| f37v | f102r1 (203) | [quire 5](https://www.voynich.nu/q05/index.html) | Stolfi ? | 71 | `sol` |
| f47v | f102r2 (205) | [quire 6](https://www.voynich.nu/q06/index.html) | Petersen | 75 | `ody` |

- **All are Currier A, hand 1**, with the Herbal page in quires A–G. They are compared only with pages from that block and hand.
- **f48r and f48v are excluded** (with f89v2): they are variety B and hand 5.
- **The 20 doubtful pairs** are in `plantas26.py`, with their source quire.

![Repeated plants](figures/plantas_repetidas.png)

**Power, calculated beforehand with fake pairs:**

| If there were… | 7 firm | 27 |
|---|---|---|
| 1 dedicated shared word per plant | 18% | 49% |
| 2 words | 57% | 95% |
| 3 words | 81% | 100% |
| Celsus or recipe book, with 15 consecutive words about each plant | 5–6% | 11–19% |
| Label identical to a word on the page, in half of the cases | 72% (3 labels) | 98% (8 labels) |

- **The pages do not resemble each other more than normal.** With one dedicated word per plant, a result as low as the observed one would occur in less than 1% of simulations with the firm pairs and in 2% with all pairs.
- **That does not rule out ordinary prose about the plant.** With so few pairs, neither Celsus nor the recipe book would be detected.

**The labels: why I do not call this proof.** They somewhat resemble a word on their page, but none of them appears on it:

| Label | Page | Closest word on it | Rank among 85 |
|---|---|---|---|
| `loralody` | f19r | `qolody` | 2 |
| `odalydary` | f23r | `dalory` | 5 |
| `koldarod` | f18v | `daror` | 9 |

- **The two sources disagree on f23r.** voynich.nu pairs it with fragment 213 and ZL3b with the first one in the row, 212. With 212, p rises from 0.010 to **0.051** and f23r drops to rank 28.
- **It does not repeat in the doubtful pairs** (5 labels, p = 0.55). With all labels numbered by ZL3b, 15 pairs, p = 0.26.
- **It depends on how similarity is measured:** between 0.012 and 0.17 with four other measures. With random draws restricted to the same quire, 0.041.
- **The assignment of labels to drawings is indeed correct:** it matches ZL3b in all 29 cases that can be cross-checked.

### Part 2. Do repeated pairs have a preferred order?

**No, and this is confirmed on text that had not been used:** about 4,000 words of Currier B from f41, f48, f57, f66, f76r, f85–f86, f94, f95, and f115r. Pairs that together, in either order, form an existing word and pairs containing a single-character fragment are removed.

| Preferred order (0 = same in reverse) | A | B | Unused B |
|---|---|---|---|
| **Voynich** (error) | **−0.12** (0.13) | **−0.08** (0.05) | **−0.71** (0.23) |
| Pieces, page habits | −0.28 (−0.41 to −0.01) | −0.17 (−0.26 to −0.06) | −0.36 (−0.84 to −0.19) |
| Celsus in blocks | 0.29 (0.03 to 0.44) | 0.44 (0.29 to 0.59) | 0.34 (0.09 to 0.63) |
| Celsus in blocks, per-page tables | 0.29 (0.10 to 0.46) | 0.44 (0.31 to 0.55) | 0.26 (−0.08 to 0.52) |
| Timm's self-copying | 0.35 (0.20 to 0.58) | 0.37 (0.31 to 0.48) | 0.16 (−0.11 to 0.53) |
| Celsus | 2.20 (1.62 to 2.88) | 2.56 (2.15 to 2.89) | 2.14 (1.12 to 2.83) |
| Recipe book | 3.31 (3.10 to 3.63) | 3.24 (3.06 to 3.37) | 3.38 (2.91 to 3.70) |

Median and 95% range of 16 texts per model.

![Pair order](figures/orden_parejas.png)

- **It falls below short blocks, Timm, and the plaintexts in all three samples,** and inside what a no-message text with page habits produces.
- **With split words included, the "order" reappears** (0.28, 0.16, and 0.34). This reinforces H10: some spaces do not separate words.
- **A and B had already been seen;** the confirmation is only the third sample. In A not enough text remained.

### Part 3. What is the peak made of?

**Almost any word, repeated identically or changing one character. The excess only appears within the line.** The ×3.8 and ×2.8 come out the same as in section 25.

| At 1–2 words, times expected | A, same line | A, across break | B, same line | B, across break |
|---|---|---|---|---|
| Identical, consecutive | **×4.8** ✔ | no cases | **×3.5** ✔ | no cases |
| Identical, with one in between | **×3.0** ✔ | no cases | ×2.4 | almost none |
| Rare (2–3 times in the block) | **×5.0** ✔ | no cases | ×2.2 | no cases |
| Differing by one character | **×2.6** ✔ | ×1.5 | **×2.9** ✔ | ×1.1 |
| Very frequent (informational) | ×1.6 | ×0.9 | ×1.7 | ×0.8 |

✔ = clearly exceeds page habits. Values include a small adjustment so that sparse counts do not spike.

![Breakdown of the peak](figures/pico_desglose.png)

**Which words are they:**
- **There is no single culprit.** Among the words included in the measure, the 22 consecutive repetitions in A come from 19 distinct words (`otaiin`, `okey`, `kchey`…) and the 41 in B from 37 (`otain`, `qopchedy`, `sheol`…).
- **The very frequent ones were excluded from the measure and also repeat.** Consecutive: in A, `chol chol` 22 times, `daiin daiin` 8, and `chor chor` 6; in B, `qokeedy qokeedy` 19, `qokedy qokedy` 14, and `qokeey qokeey` 11. With one word in between, `daiin` (27) stands out in A, and `shedy` (14) and `chedy` (12) in B.
- **Minimal variations:** `okaiin otaiin`, `okar otar`, `qokar qokal`, `okeedy lkeedy`. There are about 56 distinct types in 57 cases in A and 128 in 134 in B.
- **Rare words:** yes in A. In B there are very few cases and nothing can be said.
- **Long runs, few and only in B.** There are 42 chains of three or more identical or near-identical words, versus 26 when shuffled; the longest is `qokeedy qokeedy qokedy qokedy qokeedy`. In A, 10 versus 8. Nine out of ten pairs in A and five out of six in B occur in isolation, two at a time.

**How much is page habit and how much is genuine proximity?** I measured this after the seal, shuffling each page while keeping line beginnings and endings fixed:

| Observed / expected when shuffled | A, same line | A, across break | B, same line | B, across break |
|---|---|---|---|---|
| All identical | 156 / 133 = ×1.2 | 19 / 23 | 329 / 242 = ×1.4 | 19 / 18 |
| Rare and medium only | 41 / 19 = **×2.2** | 0 / 3.5 | 75 / 38 = **×2.0** | 1 / 2.6 |
| Differing by one character | 192 / 176 = ×1.1 | 48 / 39 | 797 / 627 = ×1.3 | 64 / 61 |

- **A real proximity excess remains:** twice expected for rare and medium-frequency words. Pieces with page habits yields around ×1.
- **Across a line break it disappears.** For rare and medium-frequency words there is 1 case in total where 6 were expected (chance, about 2%). This reinforces H16: the line is a unit.
- **No competitor produces the full pattern.** Celsus almost never repeats a word consecutively. Short blocks avoid it (×0.3 to ×0.5). Timm repeats, but also across line breaks (×1.6 and ×1.9 for rare and medium words).

### What changes in H7

| Idea | After this section |
|---|---|
| Short blocks with per-page tables | **Severely weakened.** Preserves an order that the Voynich lacks, now confirmed on unused text, and avoids the consecutive repetitions that are excessive in the Voynich |
| Plaintext or fixed code per word | **Virtually ruled out** for texts like those tested |
| Cipher that breaks order: many substitutes per word, or scrambled words | **Alive.** It would also have to explain why it repeats within the line and not across breaks |
| No-message generator, with page habits and single-line memory | **Best positioned, untested.** It must be built and evaluated as a whole |
| Timm's published self-copying generator | **Loses.** Preserves order and does not respect the line |
| Text or labels describe the drawn plant | **No support in the texts; fragile hint in the labels** |

**In plain terms:** there is still no signal that requires a message, and now fewer ciphers fit. That is not a proof that none exists.

### Next experiment (section 27)
**Build the two survivors and pit them against each other.** So far the no-message generator is a collection of loose pieces, and the order-breaking cipher is only a possibility.

1. **No message:** Pieces 8.80 with page habits and a memory that repeats or alters one character within the line.
2. **With message:** Celsus and the recipe book with many substitutes per word, scrambled within the line, using the same page habits.
3. **Same number of parameters for both,** fitted on one half of the folios and evaluated on the other with everything already measured.
4. **Seal beforehand what result would make each one fail.**

**In parallel, the labels.** People who do not see the text need to re-pair the drawings. With the current pairs it is not possible to go further.

### Deviations and limits
- **I knew about the f23r discrepancy before sealing and did not write it in the protocol.** That is my mistake, and it affects precisely the only positive result in Part 1.
- **The seven firm pairs are not independent:** four share f102r2, and several carry doubt from the proposer.
- **A test run of the program inadvertently printed the labels of f48r and f48v.** This is noted in the protocol and they do not count.
- **That the firm pages fall below normal** (p = 0.98) was not predicted and I attach no meaning to it.
- **Part 3 tests many cells.** Only the four announced rows are decisive; some other cell may turn out by chance.
- **The line-break cutoff holds at 1–2 words.** At 3–5, in A, similar words also cluster across breaks (×2.6).
- **Exact repetitions across breaks are few** even by chance, so "no cases" weighs less than it seems.
- **Post-seal analyses:** shuffling within the page, the chains, and the label checks.

## 27. Duel between the two survivors, with the same budget

**The no-message model wins, narrowly and without stability, and both fail.** Neither describes the Voynich. **H7 remains undecided.**

- **S1 (no message) wins the sealed score** (+2.7) and the 9 local tests (8.27 vs. 6.58).
- **It is not robust:** if pairs are counted raw, with split words included, S2 wins (−10.9). The protocol required the same winner under both methods.
- **Both fail under the sealed rule.** The Voynich repeats more pairs than S1 and fewer than S2, in both A and B.
- **S2 (with message) also fails on order,** in A and B: its message leaves a trace that the Voynich does not have.

The [protocol](protocols/section_27_protocol.md) was sealed before measuring the test halves. Nothing was downloaded.

![The eight duel metrics](figures/duelo_claves.png)

### The two models
**They share everything except one thing.** The same word factory, the same page habits, the same line memory, and the same margin rules.
- **S1** draws each word from the common pool.
- **S2** divides that pool into a key: each word corresponds to one or two letters, in Greshko's proportion. Celsus or the recipe book dictates what comes next, and the scribe chooses among the homophones. What memory adds are null words (about 3%).

**S2 is a real cipher.** With the key, 99 of 128 texts decrypt without a single error. In the others, some very rare letter is lost.

**It does not use Greshko's published tables.** They only reach one in four new words and would have lost on vocabulary, not on the message.

| Budget | S1 | S2 |
|---|---|---|
| Parameters per variety and half | 4 | the same 4 |
| Numbers learned on the fitting half | about 3,500 to 4,000 | the same |
| Fitting attempts | 128 candidates, 480 texts | same |
| Separate | nothing | a key of about 15,500 words, not fitted to the Voynich |

The folios of each block are split into two halves. One learns on one half and evaluates on the other, and then vice versa.

### Results by battery

| Battery | S1, no message | S2, with message | Better |
|---|---|---|---|
| 1. Nine local tests | **8.27** | 6.58 | **S1**, in 100% of resamples |
| 2. Long-range | Clusters well; too few pairs | Clusters well; too many pairs | Neither |
| 3. Preferred order | Fits, though falls slightly short | **Fails in A and B** | **S1** |
| 4. Nearby repetition | Captures the within-line peak and its cutoff; misses the curve | Same, and misses the curve more | S1 slightly |
| 5. New words | Misses the percentage in A and B | Misses in B | Tie on hits and bits |

**The eight sealed metrics**

| | Voynich A | S1 | S2 | Voynich B | S1 | S2 |
|---|---|---|---|---|---|---|
| 1. Clustering on the page | **0.73** | 0.67 | 0.75 | **0.76** | 0.72 | 0.69 |
| 2. Repeated pairs, without split words | **0.09** | −0.30 ✗ | 0.41 ✗ | **0.28** | −0.17 ✗ | 0.68 ✗ |
| 3. Preferred order | **−0.28** | −0.49 | 0.22 ✗ | **−0.14** | −0.36 | 0.34 ✗ |
| 4. Distance between repetitions | **0.24** | 0.15 ✗ | 0.20 | **0.25** | 0.21 | 0.24 |
| 5. Identical nearby, within line | **0.30** | 0.34 | 0.37 | **0.57** | 0.60 | 0.58 |
| 6. One-character difference nearby, within line | **0.14** | 0.18 | 0.12 | **0.45** | 0.45 | 0.45 |
| 7. Within line minus across break | **0.38** | 0.37 | 0.46 | **1.12** | 1.01 | 0.79 |
| 8. New words (%) | **26.1** | 24.5 ✗ | 26.4 | **19.3** | 23.6 ✗ | 24.1 ✗ |
| *Informational:* repeated pairs, raw | **0.54** | −0.15 ✗ | 0.50 | **0.58** | −0.07 ✗ | 0.65 |

✗ = Voynich falls outside the model's 95% band (32 texts). Metrics 1 to 7 are in powers of two: +1 means double. The parameters only see clustering and nearby repetition, so rows 1, 5, and 6 test little: they check that the fit carries over to new folios.

![Long-range map](figures/duelo_mapa.png)

**Never-seen words.** Both write with the same factory, so a tie was expected.
- **Hits per text:** in A, 149 and 157 of 1,975 new words; in B, 256 and 263 of 2,876. Both models hit 9 out of every 100 new words they write.
- **Bits per word:** S2 lowers this by 0.01 in A and 0.05 in B. The difference passes the sealed criterion, but means nothing in practice.
- **The common factory remains good:** 20.0 bits, versus 22.2 and 22.7 from changing one character in a known word (exact calculation, post-seal).

### Does the verdict hold up?

| Check (post-seal) | S1 advantage, without split words | Raw |
|---|---|---|
| Sealed result | **+2.7** | **−10.9** |
| Dropping one folio at a time | +0.1 to +5.2 | −13.8 to −8.7 |
| With the Voynich measurement error | −7.3 to +13.7 | −18.7 to −0.3 |
| Another folio split (in B it came out the same) | +2.5 | −9.7 |

- **S1's victory is narrow.** Texts written by S1 win on average by +28, and those by S2 lose by −29. The Voynich, at +2.7, resembles neither.
- **If each fold counts separately, they split:** +3.7 and −0.8.
- **That both fail is indeed solid:** it happens in both folds and under both splits.
- **S2 does not lose only because of poor homophone choices.** With an extra parameter that makes it better respect the word link and margins, it rises to 7.07 of 9, and still retains order (0.18 in A and 0.29 in B).

### What the winner gets wrong
**1. Neighboring words in the Voynich rhyme more than S1 knows.** This is the most informative finding of the section, even though it is post-seal:

| Repeated neighboring pairs, in either order | A: Voynich | S1 | S2 | B: Voynich | S1 | S2 |
|---|---|---|---|---|---|---|
| Differing by one character | +0.77 | +0.13 | +0.15 | +0.63 | +0.22 | −0.10 |
| Same ending (last two characters) | **+1.10** | −0.24 | +0.32 | **+0.91** | +0.19 | +0.99 |
| Dissimilar to each other | +0.18 | 0.00 | +0.56 | +0.30 | +0.08 | +0.64 |

Much of what S1 is missing consists of pairs of similar words, especially with the same ending. Among dissimilar words the Voynich is closer to S1 than to S2, though in B there is still some excess.

**2. It does not split words.** That explains the raw pairs (`s aiin`, `or aiin`).

**3. Its memory is too abrupt.** Among not-very-frequent words it repeats too much at 1–2 words and too little at 3–5:

| Times expected | A: Voynich | S1 | S2 | B: Voynich | S1 | S2 |
|---|---|---|---|---|---|---|
| At 1–2 words | 3.4 | 5.6 | 14.7 | 2.6 | 8.0 | 16.5 |
| At 3–5 words | 2.8 | 1.4 | 1.5 | 2.1 | 1.3 | 1.4 |

![Repetition by distance](figures/duelo_distancia.png)

**4. It invents too few words in A and too many in B.**

**5. It drops from 8.80 to 8.27 on the local tests.** It learns from fewer folios, and page habits cost it: without them it reaches 8.64. Its worst result is line openings in A (0.055 vs. 0.076).

**The Voynich also has slightly too much order.** It sits above S1 in A and B, by 1.6 and 2.0 standard deviations. Separately they do not cross the threshold; together they stand out. It is the only thing in this section that could point to a message, and rhymes might explain it without one.

### What changes in H7

| Idea | After this section |
|---|---|
| No message, with page habits and short memory (S1) | **The closest, but incomplete.** It lacks rhymes between neighbors and split words |
| Cipher of 1–2 letters per word, with many homophones and text in order (S2) | **Severely weakened.** Leaves excess order in A and B, and satisfies the line rules worse |
| The same cipher, with words scrambled within the line | **Not ruled out.** On pairs and order it gives the same as S1. But the reader could not recover the message order |
| Another cipher that breaks order in a different way | **Open** |

**In plain terms:** there is still no signal requiring a message. Nor is there any longer a no-message model that explains everything, as seemed the case after section 26.

### Next experiment (section 28)
**Does any order remain when the no-message model can rhyme?** This is the most decisive step because it could yield, for the first time, a result in favor of a message.

1. **Add the same two pieces to both models:** neighboring words with the same ending and split words, with one parameter each, fitted on the fitting half.
2. **Smooth the memory** so it fades gradually out to 5 words, with no new parameters.
3. **Seal a single question:** do the order and pairs among **dissimilar** words in the Voynich exceed S1 in both A and B?
   - **If they do not exceed S1,** no message is needed to explain what has been measured.
   - **If they exceed it,** that would be the first positive signal, and we would have to find which words carry it.

### Deviations and limits
- **It was not blind.** Sections 24 through 26 had already measured the whole book, and I designed the models knowing that. Only the fits, made on half the folios, are new.
- **Removing split words from the main count favors S1.** I decided this before the seal, it is written in the protocol, and that is why both counts are given.
- **Metrics 2 and 3 are related** and carry heavy weight in the sum.
- **The protocol's bits came from a finite word pool** and penalized both models (23.0 and 23.8) relative to changing one character. The exact calculation fixes this.
- **The distance curve and the rhymes did not decide anything in the sealed rule.**
- **I rebuilt the parameter search before the seal:** the first one left S2 poorly fitted.
- **There are few folios:** 5 or 6 per block in B. S2 is a single family of ciphers and there are only two plaintext sources.

## 28. Does anything remain that the no-message model does not explain?

**No content signal appears, but S1 does not explain nearly everything either. H7 remains undecided.**

- **Rhymes cut off across a line break,** in A, in B, and in all five blocks. This points to writing echo. In Latin, which genuinely agrees grammatically, they cross the break without losing strength.
- **The sealed question returns PAIRS ONLY.** Among dissimilar words, the Voynich repeats more pairs than S1 (3.4 standard deviations). Preferred order does not reach the cutoff (1.6; 1.96 was needed).
- **Those pairs are from B and almost all from the same families:** `chedy`/`shedy` next to `qok-`, in both directions and only between neighbors.
- **Smooth memory fixes the curve in A, not in B.**
- **The overall duel flips sign** relative to section 27, and still depends on how pairs are counted.

Both models carry the same three new pieces (rhymes, split words, and memory out to 5 words), with 6 parameters each. They are fitted on half the folios and evaluated on the other. Nothing was downloaded.

### 1. Rhymes cut off across a line break
Rhyme: two distinct neighbors, more than one character different, sharing the last two characters. Expected values come from the same page, on other lines and at the same positions. The rule was [sealed](protocols/section_28a_protocol.md) before measuring.

![Rhymes within the line and across breaks](figures/rimas_salto.png)

| | Within: obs. / exp. | Across break: obs. / exp. | Difference (log2, 95%) | Rule |
|---|---|---|---|---|
| **Currier A** | 648 / 522 (**+24%**) | 52 / 64 (−19%) | +0.62 (+0.36 to +0.92) | **CUTS OFF** |
| Herbal, hand 1 | 383 / 309 | 37 / 48 | +0.67 (+0.39 to +0.96) | CUTS OFF |
| Herbal and Pharmaceutical, hand 1 | 265 / 213 | 15 / 17 | +0.47 (0.00 to +1.25) | CUTS OFF, barely |
| **Currier B** | 2,064 / 1,719 (**+20%**) | 117 / 125 (−7%) | +0.36 (+0.19 to +0.55) | **CUTS OFF** |
| Herbal, hand 2 | 257 / 188 (+37%) | 15 / 17 | +0.59 (+0.42 to +0.83) | CUTS OFF |
| Balneological, hand 2 | 742 / 629 | 60 / 63 | +0.30 (+0.11 to +0.55) | CUTS OFF |
| Stars, hand 3 | 1,065 / 902 | 42 / 46 | +0.38 (0.00 to +0.74) | CUTS OFF, barely |

- **Points to writing echo, not grammatical agreement.** In Celsus and the recipe book, with the same line template, rhymes are 40% higher than expected *within and also across the break*.
- **A and B rhyme equally:** the difference is −0.05 (−0.17 to +0.08). Nor does it change with the hand: hand 3 rhymes like hand 2 in Balneological.
- **Herbal B rhymes more** than Balneological, by the same hand (difference of 0.21; 0.05 to 0.41). That is one comparison among several and I do not consider it confirmed.
- **They fade in 3 or 4 words.** In A, +24, +17, +14, and +5%; in B, +20, +13, +10, and +4%.
- **Limit:** across breaks there are few pairs (1,158 in A and 1,575 in B). The cutoff does not prove there is no message: a cipher written line by line could do it too.

### 2. The sealed question: does anything remain among dissimilar words?
**Excess repeated pairs do remain; preferred order, not strongly enough.** The [protocol](protocols/section_28_protocol.md) was sealed before measuring. "Dissimilar" means: neither the last two characters, nor the first two, nor one or two characters different. From all texts we subtract what their own words give when shuffled on the page: 0 is pure chance.

![Order and pairs among dissimilar words](figures/pregunta_sin_parecido.png)

| Powers of two | Voynich | S1, no message | S2, with message | S2 scrambled | Celsus | Recipe book |
|---|---|---|---|---|---|---|
| **Preferred order**, A | +0.08 (±0.37) | 0.00 | +0.59 | −0.08 | +2.43 | +3.59 |
| **Preferred order**, B | +0.17 (±0.12) | −0.06 | +0.54 | −0.09 | +2.50 | +3.35 |
| **Repeated pairs**, A | +0.14 (±0.43) | −0.02 | +0.75 | +0.06 | +2.06 | +3.47 |
| **Repeated pairs**, B | +0.34 (±0.13) | −0.08 | +0.64 | +0.04 | +2.05 | +3.42 |

| A and B combined, in standard deviations | vs. S1 | Passes 1.96? | Dropping one folio | vs. S2 |
|---|---|---|---|---|
| Preferred order | +1.6 | **No** | +0.8 to +2.7 | −3.7 |
| Repeated pairs | **+3.4** | **Yes** | +2.6 to +4.6 | −4.1 |

- **The excess pairs are from B** (+3.8 standard deviations). In A there is nothing clear (+1.0), and its error is large.
- **Order sits on the boundary.** In the five sealed controls it runs from +0.5 to +2.4, and crosses the cutoff in two. Those two do not subtract the shuffled text, so they carry vocabulary bias. I regard it as neither found nor ruled out.
- **The measure would indeed have spotted a message like S2's:** it detects it in 48 of 48 texts. In S1 it gives zero false signals in 48.

### 3. Where do those pairs come from? (post-seal)
- **From a few families.** In B they are mostly `chedy`/`shedy` alongside `qokeey`, `qokaiin`, `qokain`, or `qokal`, in both directions. Ten pairs account for 31% of the excess.
- **Only between immediate neighbors.** At 2 and 3 words nothing is left over (−0.3 and +0.3 standard deviations). It is not that the line has a topic.
- **Family alternation explains much of it in B.** If the expected value already accounts for which beginnings and endings go together, B's excess drops from 3.5 to 1.4 standard deviations. In A it does not drop, and both together remain at 2.2.
- **By section,** the strongest driver is Stars, by hand 3 (+3.1), followed by Balneological, by hand 2 (+1.8).
- **Reading:** it looks more like a habit of combining word types than repeated phrases. A grammar would also do something like that.

### 4. Smooth memory: fixes A, not B

| Times expected | A: Voynich | S1 in §27 | S1 now | B: Voynich | S1 in §27 | S1 now |
|---|---|---|---|---|---|---|
| At 1–2 words | 3.4 | 5.6 | 5.3 (3.3 to 6.8) ✓ | 2.6 | 8.0 | 6.4 (4.8 to 7.9) ✗ |
| At 3–5 words | 2.8 | 1.4 | 3.3 (2.1 to 5.0) ✓ | 2.1 | 1.3 | 3.9 (3.0 to 4.9) ✗ |

![Curve by distance with smooth memory](figures/memoria_suave.png)

- **The flaw at 3–5 disappears,** though in B it overshoots to the other side.
- **The excess at 1–2 barely drops.** S1 repeats infrequent words too much: it copies rare and common words equally, whereas the Voynich tends to repeat common ones. S2 fails in both varieties (×12).

### 5. The overall duel flips around
With the same 8 metrics and the same rule from section 27:

| Count | Winner in §27 | Winner now | Fail now |
|---|---|---|---|
| Without split words | S1 (+2.7) | **S2 (+6.5)** | S1 |
| Raw | S2 (+10.9) | **S1 (+4.7)** | S2 |
| 9 local tests | S1 8.27; S2 6.58 | S1 **7.64**; S2 6.49 | — |

- **There is no stable winner** in either section. The sign depends on how pairs are counted.
- **S1 now fails on pairs** (in A and B), on order in B, and on inventing too few words in A (22.4% vs. 26.1%).
- **Rhymes and split words also carry a cost:** S1 drops on the local tests. It splits words without looking at the letters, and its spaces are harder to guess from context (in B, 71% vs. 84%).
- **S2 fails order in B** and produces too many new words.

### Does any signal remain in favor of content?
**There is no content signal, but S1 does not explain nearly everything either.** The protocol required two things to say so: that nothing remain and that S1 hold up across the 8 metrics. Neither is met.

| | States |
|---|---|
| **Against a message in order** | Rhymes cut off with the line. Preferred order sits 3.7 standard deviations below S2, and at less than 10% of plaintext Latin |
| **Unexplained remainder** | Neighboring pairs in B, almost all between families; some order in B, unconfirmed |
| **Why that remainder is not a message** | It runs in both directions, does not go past the adjacent word, and shrinks when counting families. Timm's self-copying, with no message, triggers a signal in 1 of 12 texts |

### What changes in H7

| Idea | After this section |
|---|---|
| No message, with habits, memory, and rhymes (S1) | **Still the simplest, but incomplete.** It needs to combine word families and modulate the memory |
| Cipher of 1–2 letters per word, with text in order (S2) | **Even more weakened on its signature point,** order. It wins on other metrics |
| The same cipher, with the line scrambled | **Not ruled out,** but it does not produce B's pairs either (+0.04 vs. +0.34) |
| Another cipher, or a language with short-line grammar | **Open** |

### Next experiment (section 29)
**Do the pairs learned by one hand predict those of the other?** This is the smartest test because it uses independent data and separates three explanations.

1. **Learn on Balneological (hand 2) and predict Stars (hand 3),** and vice versa, with S1 plus a single new piece: which families go together.
2. **Seal three questions in order:**
   - Do **families** predict? If that suffices, it is a shared writing rule.
   - Do the **specific pairs** also predict? Then there are expressions common to both hands.
   - Is **direction** also preserved (`shedy qokaiin` and not the reverse)? That would be the first serious signal of content.
3. **Check whether the alternation crosses the line break,** as was done for rhymes.

### Deviations and limits
- **It is not a blind test.** Section 27 had already seen excess pairs among dissimilar words. This shows that the excess survives rhymes, not that it was discovered twice.
- **I discarded three fits before the seal,** identically for both models, because parameters hit their bounds or short words were miscounted. And I changed the main metric upon seeing in the models that the measure was biased.
- **I scored the 9 tests before sealing,** with an already discarded fit. They do not enter the decision.
- **S1 imitates rhymes only halfway:** at 1 word it rhymes slightly too much (+0.39 in A and +0.29 in B, vs. +0.31 and +0.26), and at 2–3 it falls short (+0.16 and +0.07 in A, vs. +0.23 and +0.19). Across a line break it gives 0, as it should.
- **In A there is almost no power:** the Voynich error is ±0.37 on order. That A "shows nothing" means little.
- **With another folio split, refitting S1, the same verdict emerges:** PAIRS ONLY (order +1.2; pairs +3.5). But order crosses the cutoff in four of the five controls, not two. In B the chosen split is the same, so it is only new in A.
- **Subsection 3 is exploratory:** five variants, uncorrected for multiple testing.

## 29. Do the pairs of one hand predict those of the other?

**Families: YES. Specific pairs: YES. Direction: NO.** The two hands share a habit of combining words that S1 lacks. The serious signal of content, that direction is preserved, does not reach the cutoff. **H7 remains undecided.**

The [protocol](protocols/section_29_protocol.md) was sealed before crossing the hands. It learns on Balneological (hand 2, 5 folios) and predicts Stars (hand 3, 6 folios), and vice versa. No model was recalibrated and nothing was downloaded.

### 1. The three questions

![One hand predicts the other](figures/manos_cruzadas.png)

| | Bits gained, 2→3 and 3→2 | Standard deviations | p (cutoff 0.0167) | Dropping one folio | Answer |
|---|---|---|---|---|---|
| **1. Families** | +86 and +85 | +6.7 | 0.0025 | +4.7 to +7.1 | **YES** |
| Families, excluding `ch-/sh-…-y` with `qo-` | +70 and +65 | +6.0 | 0.0025 | | **YES** |
| **2. Specific pairs**, above their family | +38 and +40 | +3.5 | 0.0005 | +2.4 to +3.8 | **YES** |
| **3. Direction** | +16 and +22 | +1.7 | 0.036 | +1.0 to +2.2 | **NO** |

- **Family** is first character plus last. It does not come from what was seen in Section 28. The other five definitions also give YES, and random assignment does not (p 0.052).
- **It does not depend on `chedy`/`shedy` with `qok-`:** without those pairs, the answer is the same.
- **Question 2 is robust under the protocol:** it survives the two finer-grained family definitions that were sealed (+2.9 and +2.2 standard deviations).

### 2. Against the control texts

| Bits per 1,000 pairs | Families | YES | Pairs | YES | Direction | YES |
|---|---|---|---|---|---|---|
| **Voynich** | **17.5** | **YES** | **8.0** | **YES** | **3.9** | **NO** |
| S1, no message | 1.1 | 0/16 | −0.5 | 0/16 | −0.4 | 0/16 |
| Timm's self-copying, no message | 1.9 | 0/8 | −0.5 | 0/8 | 0.5 | 0/8 |
| S2 with the line scrambled | −0.8 | 0/8 | 0.5 | 0/8 | −0.3 | 0/8 |
| S2, with message | 4.9 | 5/16 | 13.5 | 16/16 | 5.5 | 13/16 |
| Encrypted Celsus, fixed tables (Naibbe) | 18.9 | 8/8 | 25.4 | 8/8 | 8.6 | 8/8 |
| Plaintext Celsus, two books | 53.4 | 12/12 | 37.0 | 12/12 | 12.6 | 12/12 |
| Plaintext recipe book, two halves | 270 | 8/8 | 191 | 8/8 | 34 | 8/8 |

- **No-message models never produce it.** Across all three measures, all 24 texts from S1 and Timm fall below the Voynich.
- **Yet on pairs the Voynich also falls below all 16 S2 texts** and all of the Latin. It sits in the middle.
- **The "NO" on direction is not zero.** It is higher than in any no-message text and falls within what S2 gives (1.8 to 8.7). It is not proven, but not ruled out either.

### 3. Does it cross the line break?

| `ch-/sh-…-y` next to `qo-`, obs./exp. | Within | Across break | Sealed rule |
|---|---|---|---|
| B, all three sections | 1,569/1,016 (+54%) | 29/23 | UNDECIDED |
| Balneological, hand 2 | 809/518 (+56%) | 17/15 | **CUTS OFF** |
| Stars, hand 3 | 671/436 (+54%) | 9/6 | UNDECIDED |

- **There are too few breaks with those pairs** to decide across B as a whole.
- **General affinity between families does cut off** in B and in Balneological: +0.018 bits per pair within the line and 0.000 across the break. In Stars, that coarser measure sees nothing even within the line.
- **Within the line, `chedy`/`shedy` first predominates** (931/489, vs. 638/527 with `qo-` first). This table does not subtract the link between the last character and the first, which explains part of that difference.

### 4. Where does it come from? (post-seal)
- **It is not a few phrases.** No single pair dominates. Those with the largest excess in both hands almost always occur only a few times: `chedy qokeey` (4 and 15), `aiin chey` (2 and 8), `qotain chedy` (5 and 2).
- **It could be a finer writing rule.** If family is defined as the first two and last two characters, pairs drop to +2.0 standard deviations (p 0.0185) and no longer pass the cutoff. S2 passes with that same family in 8 of 8 texts.
- **It is not just position within the line.** Counting pairs that open and close the line separately gives the same result (+6.1; +3.4; +1.8).
- **Without the first two and last two words** none passes (families p 0.0175; pairs p 0.027). For pairs this fits having less text: dropping lines at random passes only 2 of 8 times. For families it drops more than at random, so the margins may contribute something.
- **Between the other sections:** Herbal B (hand 2) and Stars (hand 3) repeat the pattern: families and pairs yes, direction no. Herbal B and Balneological, by the same hand, yield nothing, though with only 1,325 pairs.
- **Direction within each hand is not stable:** between two halves of Balneological it appears (+2.7), and between two halves of Stars it does not (−0.7).

### What remains alive of H7
- **S1, no message:** as it stands, it is not enough. It lacks a rule saying which words go together, and it must be shared by both hands. Adding it would not require a message.
- **S2, with the message in order and a single key:** remains alive, but predicts more pairs than exist.
- **S2 with the line scrambled:** comes out weakened. It produces neither the families nor the pairs.
- **A cipher with a different key in each section** loses strength: it would have no reason to repeat the same pairs in both hands. It has not been simulated.

**Reading:** the shared pairs are a clue pointing to something beyond S1, not to content. A workshop habit explains the same thing as an expression.

### Next experiment (section 30)
**Three consecutive words: does the first help predict the third, from one hand to the other?** A rule about which word goes next to which is exhausted within each pair. A message chains across them.

1. **Subtract everything already explained by pairs,** using the finest family, and seal that single question.
2. **Measure power beforehand in S2 and Naibbe.** If they do not detect it in at least 8 out of 10 texts, it is not run on the Voynich.
3. **Reading:** YES would be the first serious signal in favor of content. NO would leave the writing habit as the simplest explanation, and weaken a message in order with a single key.

**My prediction is NO:** in section 28 there were no excess pairs at 2 or 3 words' distance.

### Deviations and limits
- **It is not entirely blind.** I had already seen which pairs are in excess in each section, though not whether one predicts the other.
- **Hand and section change together.** It is unknown which of the two the pattern survives.
- **One setting changed between the controls and the seal:** when simulating questions 2 and 3, I changed a smoothing parameter from 5 to 2 and did not note it in the protocol. When rerunning the controls with the sealed program (`r168.txt`), all three questions yield the same counts. The table uses the new ones.
- **Before the seal I fixed two bugs** spotted only in the controls: Timm shared text between both hands, and the cipher could use the same book twice.
- **The controls took about four minutes;** everything else, under two per step.
- **Subsection 4 is exploratory,** uncorrected for the number of tests.

## 30. Does the text relate to the drawings?

**Water color: RULED OUT at the measured level. Zodiac ring: RULED OUT at the measured level. Scene and nymph feature: NOT MEASURABLE.** No real visual correlation appears. **H7 remains undecided.**

The [protocol](protocols/section_30_protocol.md) was sealed before downloading the images, and the [labels](protocols/section_30_labels_note.md) before cross-referencing them with the text. Eight images from Yale were downloaded (25.2 MB). The design is in [Phase 1](protocols/section_30_phase1_design.md).

### 1. Results

![Text and drawings](figures/texto_y_dibujos.png)

| Test | Cases | p (cutoff 0.0125) | Dropping one bifolium or wheel | Without `ed`, `-ly`, `-ldy` | Other control | Answer |
|---|---|---|---|---|---|---|
| **Water color**, green or not | 19 pages (12 and 7) | 0.88 | 0.51 to 0.89 | 0.86 | with margins, 0.71 | **RULED OUT** |
| **Ring**, inner or outer | 293 labels (99 and 194) | 0.086 | 0.013 to 0.24 | 0.14 | matched for length, 0.26 | **RULED OUT** |
| **Scene**, pool or not | 18 pages (12 and 6) | — | — | — | — | **NOT MEASURABLE** |
| **Nymph**, inside a tub | 292 labels (79 and 213) | — | — | — | — | **NOT MEASURABLE** |
| *Exploratory:* nymph with headdress | 239 labels (51 and 188) | 0.29 | 0.18 to 0.40 | 0.31 | — | no signal |

The question is whether two pages, or two labels, sharing the same feature resemble each other more in vocabulary than two with different features. Comparisons are always made within the same bifolium or the same wheel.

- **Water does not come close to the cutoff.** Pages of the same color even resemble each other slightly less than the others.
- **The ring comes closer, but does not hold up.** When comparing labels of equal length, p rises to 0.26: part of what appeared may simply be label length.
- **Headdress gives nothing either,** though we would only see a very large effect.

### 2. What "ruled out" means

| | Words specific to each class | Openings specific to each class |
|---|---|---|
| Water color | 13% | 20% |
| Ring | 28% | 38% |
| Headdress (exploratory) | 49% | 61% |

This is the share of words that would have to depend on the drawing to be seen 8 out of 10 times. Below those values there could be something we would not see.

- **With Latin the method works halfway.** In the Balneological template, two books of Celsus split between the two classes are detected 86% of the time; two parts of the same book, 59%.
- **What is ruled out is a strong relationship:** that water color or ring separates vocabulary as much as two different books. It is not ruled out that the text names what is drawn with a few words.

### 3. Why two tests could not be run
- **Scene:** in three of the five bifolia it does not vary between pool and other. There are 36 possible assignments and 240 were needed. This was declared before cross-referencing.
- **Nymph:** the protocol required a feature with at least 25% in the smaller class. Headdress (21%) and clothing (13%) fall short. Only the tub qualifies (27%), but it runs by entire wheels or entire rings: only one nymph departs from her ring. With 12 assignments, the test could not come out positive.
- **The sealed program prints "descartada" (ruled out) for the tub** (`r173.txt`). Here it is recorded as not measurable, and that was written down before cross-referencing.

### What remains alive of H7
- **Loses some strength:** the idea of a text that closely describes each scene, with dedicated vocabulary according to the drawing. This matches section 26: pages with the same plant do not share words either.
- **No-message models predict this,** but it does not prove them: a text with a message may talk about something other than water color, and that color could have been added later.
- **A cipher that changes keys** would also erase the relationship, so it remains alive.
- **The most solid finding remains section 29:** the two hands share word pairs, and S1 does not explain it.

### Next experiment (section 31)
**Three consecutive words: does the first help predict the third, from one hand to the other?** This is the test that was parked in Section 29. It needs no images or labels, and targets the only thing that currently distinguishes the Voynich from S1.

1. **Measure power beforehand** in S2 and Naibbe. If it is not detected in at least 8 out of 10 texts, it is not run on the Voynich.
2. **Subtract everything already explained by pairs,** using the finest family, and seal that single question.
3. **Reading:** YES would be the first serious signal in favor of content. NO would leave the writing habit as the simplest explanation.

**I do not recommend continuing with the drawings** in these two sections: pages are lacking, not images.

### Deviations and limits
- **A single judge, and not entirely blind.** On the second pass the labels from the first were visible. The kappa values (water 1.00; scene 0.90; tub 1.00; headdress 0.99) measure my consistency, not agreement between two people. The ring does not depend on my labels.
- **Text is visible in the Zodiac images.** I did not use it to label. On 72r2 I looked at which figure has no adjacent label, so as not to shift the count.
- **Headdress:** 54 of the 293 labels are excluded, almost all because I cannot distinguish a headdress from hair.
- **Water:** in two of the five bifolia, each folio has the same color on both sides. There color and folio cannot be separated, and a positive result would have required another control.
- **Power varies by a few points between runs:** the internal order of the random draws is not completely fixed. In the p-values, with 100,000 permutations, that is not noticeable.
- **After cross-referencing**, only water power with the real shuffled colors was repeated, and the bands for the figure were calculated.

## 31. Three consecutive words: does the first help predict the third?

**NOT MEASURABLE with this text. The test was not run on the Voynich.** Before touching it, the effect had to be detected in at least 16 of 20 texts with a known message, in each of the two ciphers. It comes out in 5 of 20 and in 9 of 20. **H7 does not move.**

The [protocol](protocols/section_31_protocol.md) was sealed before that check. Nothing was downloaded.

### 1. How it is measured
- **The question:** in three consecutive words a b c on the same line, whether a helps predict c from hand 2 to hand 3, and vice versa, above what pairs already explain. A neighbor rule cannot produce that; a message can.
- **Chance baseline:** the third word is shuffled only among triplets on the same folio sharing the same middle word. Thus all neighboring pairs remain intact.
- **Material:** in the Voynich, 3,544 of 4,637 triplets can be shuffled in Balneological and 5,773 of 8,251 in Stars. That is the only thing I looked at in it.
- **The variant** was chosen from seven, using control texts only.

### 2. The gate

![Three words](figures/tres_palabras.png)

| New text, Voynich size | Detects | Standard deviations, mean | Needed |
|---|---|---|---|
| S2, with message | **5/20** | +1.3 | 16/20 |
| Encrypted Celsus, fixed tables (Naibbe) | **9/20** | +1.4 | 16/20 |
| Plaintext Celsus, two books | 9/10 | +4.1 | — |
| S1, no message | 1/12 | +0.1 | — |
| S2 with the line scrambled | 1/8 | +0.2 | — |
| Timm's self-copying, no message | 0/8 | +1.2 | — |

- **The method works on a plaintext,** but the cipher dilutes the effect: each word is written in several ways and triplets hardly repeat.
- **Therefore a NO on the Voynich would have meant nothing:** most encrypted texts with a message also give NO.

### 3. How much text would be needed?

| With the same key | Voynich size | 2 times | 4 times |
|---|---|---|---|
| S2, with message | 5/20 | 14/22 | 16/16 |
| Encrypted Celsus (Naibbe) | 9/20 | 19/22 | 18/18 |
| S1, no message | 1/12 | 2/18 | 4/17 |

- **More than double the text would be needed** to detect S2 reliably. All of variety B has 19,053 words, only 1.14 times what is already used here. **The manuscript does not have enough text for this test.**
- **Moreover, the cutoff would have to be tightened.** S1, with no message, triggers in 7 of 47 texts (15%), when it should do so in 5%. I thought it was from shuffling between pages of the same folio, but shuffling within each page gives the same result. I do not know where it comes from.

### What changes in H7
- **Nothing for or against.** It is not a NO: it is a question this text cannot answer.
- **One avenue closes:** searching for the message in three-word chains, from one hand to the other, will not yield an answer no matter how finely it is tuned.
- **Section 29 still stands,** the best lead: the two hands share word families and pairs.

### Next experiment (section 32)
**Is adding a neighbor rule to S1 enough to match section 29?** Today the Voynich differs from S1 in the pairs shared by both hands. If a simple no-message rule matches it, that lead disappears. If not, a concrete gap remains to be explained.

1. **Learn on a single hand** which families go together, add it to S1, and generate both.
2. **Run the Section 29 test** with the already sealed program, and verify that S1 does not worsen on what it already imitated.
3. **Sealed decision:** the rule suffices if the Voynich's families and specific pairs fall inside what its texts produce. It does not suffice if the pairs stay above almost all of them.

**My prediction:** it will match the families, but fall short on the specific pairs. It needs no images or downloads.

### Deviations and limits
- **The effect sought is the one left by a Celsus message in these two ciphers.** Another cipher, with fewer forms per word, could be detected sooner.
- **A YES would indeed have been striking,** even if it escapes half the time. I did not run it because the gate was set so as not to look at a weak test, and because S1 already produces too many false positives.
- **The per-page check and part of sizes 2 and 4 are post-seal.** They do not affect the decision.

## 32. Is a neighbor rule without a message enough to explain Section 29?

**Sealed verdict: A CONCRETE GAP REMAINS UNEXPLAINED, and it is firm.** Once S1 is told which word families go together, it reproduces the families that the two hands share. It does not reproduce their specific pairs: none of its 200 texts reaches the Voynich. **This does not prove a message, and H7 remains undecided.**

The [protocol](protocols/section_32_protocol.md) was sealed before comparing the Voynich with any text made by the rule. Nothing was downloaded.

### 1. The rule
- **S1 stays as it was.** The weight of each word is multiplied by how much its family seeks or avoids the family of the previous word. With strength 0, the program returns exactly the S1 of Section 29.
- **It is learned on one hand only and applied to both,** once from Balneological (hand 2) and once from Stars (hand 3). Its strength is set inside the teaching hand, leaving out one sheet at a time.
- **Two definitions of family, with the same number of attempts:** *simple* (first and last sign) and *fine* (first two and last two signs). The fine one is the definition that weakened the pairs in Section 29.

### 2. The result

![Neighbor rule](figures/en_neighbor_rule.png)

| Bits per 1,000 pairs | Families | Specific pairs | Direction |
|---|---|---|---|
| **Voynich** | **17.5** | **7.9** | **3.8** |
| S1, no rule | 0.7 | 0.5 | −0.1 |
| S1 + simple rule | 20.5 | 0.2 | 0.0 |
| S1 + fine rule | 6.1 | 2.4 | 0.9 |

| Voynich against each rule | Families | Specific pairs | Direction |
|---|---|---|---|
| Simple rule | −0.4 sd, reached by 122/200: **matches** | +4.7 sd, reached by 0/200: **falls short** | +2.4 sd, reached by 2/200: **falls short** |
| Fine rule | +3.3 sd, reached by 0/200: **falls short** | +2.7 sd, reached by 0/200: **falls short** | +1.9 sd, reached by 4/200: matches |

- **The simple rule settles the families.** A habit of the kind "after a word like this, a word like that" is enough. That part of Section 29 no longer points to anything beyond S1.
- **It adds nothing to the specific pairs.** `chedy qokeey` recurs in both hands more than the habit of joining those two families explains.
- **The fine rule does not reach the families,** so by the protocol it cannot explain the text. It recovers less than a third of the pairs.
- **It does not matter which hand teaches:** with either one, 0 of 100 texts reach the pairs, for both rules.

### 3. Would the test have noticed?

The whole procedure, learning included, was applied to texts whose answer is known, before the seal.

| Text | Expected | Result |
|---|---|---|
| S2, with a message | gap | 5/5 |
| S2 diluted until its pairs match the Voynich's level | gap | 7/8, one void |
| S1 with the rule itself, no message | explained | 8/10, one void, one false gap |

The false gap came from direction alone. In no text without a message did both rules fall short on specific pairs, which is what happens in the Voynich.

### 4. Attempts to close the gap (post-seal)

| Attempt | Pairs (Voynich 8.0) | Reach the Voynich |
|---|---|---|
| Both rules at once | 3.2 | 0/48 |
| Fine rule, 1.5 times stronger | 6.3 | 18/48 |
| Fine rule, 2 times stronger | 12.3 | 40/48 |

- **A stronger fine rule does close it, but at a price.** At 1.5 times, it also matches families and direction. To get there it needs about twice the affinity seen inside the hand that taught it: 17.9 against 8.3 in hand 2, and 37.1 against 17.2 in hand 3. All 24 texts overshoot in each hand. A scribe following that rule would have left a stronger trace inside each section than the one we see.
- **At 1.25 times it is no longer enough:** 2 of 48 texts reach the pairs, and most already overshoot their own hand.
- **No single sheet carries the gap.** Leaving out each of the 11 sheets in turn, the pairs stay between +2.3 and +5.2 standard deviations above the simple rule, and 0 of 40 texts reach them each time. The weakest case is without sheet T1, in Stars.
- **The rule does not spoil S1.** The eight figures it already imitated in Section 28 stay the same.

### 5. Note: the 15% false alarms of Section 31
S1, with no message, triggered in 7 of 47 texts when 5% was expected.

- **Most of it was bad luck.** With 52 new texts, it triggers in 1. Over all 99, that is 8%.
- **A small real bias remains.** The mean lies about 0.3 standard deviations above zero at all three sizes.
- **Position in the line may account for part of it.** If the chance baseline also keeps triplets that open or close a line apart, the mean drops by 0.12 to 0.25. That is a consistent direction, not a proven cause.
- **It is not the memory within the line:** without it, the bias does not go away.
- **Section 31 does not change.** Its gate failed for lack of power, not because of false alarms.

### What changes in H7
- **The lead from Section 29 becomes narrower and stronger.** Shared families no longer count: a habit explains them. What remains is a preference for **particular words** next to each other, common to two hands and two sections.
- **It is compatible with a message, and also without one.** Fixed formulas, a shared model text, or memorized combinations would leave the same trace.
- **Direction remains unsettled.** It exceeds the simple rule, but did not reach the cutoff in Section 29, and it is the measure that gives false gaps.

### Proposal for a new front (section 33)
**Plant morphology against text, before trying other language families.** Trying Turkish, Hebrew, or Czech would need a cipher hypothesis for each one, and simple substitution already fails. A drawing is a reference outside the text.

- **Material:** 104 herbal pages in 27 sheets, with a median of 42 usable words. The 694-pixel page images in a public PDF are enough to see flower color, root type, and leaf margin, and the text is almost unreadable in them, which helps to label blind.
- **Phase 1, with no cross:** fix three features (flower color, root type, toothed or smooth margin), label them twice without looking at the text, and keep only those with agreement (kappa) of at least 0.80 and at least 25% of pages in the smaller class.
- **Phase 2:** compare vocabulary within each sheet, with a cutoff of 0.05/3.
- **Power, simulated with random labels:** if a feature splits the pages in half, 99% detection when 8% of the words depend on it, and 27% when only 4% do. If it only shifts word families, it takes 16% of the words to reach 94%.
- **What a NO would be worth:** it would rule out that the text describes these features with words of their own on that scale. It would not rule out rarer mentions.

### Deviations and limits
- **The Voynich's values were already known** from Section 29. What was blind is how far the rule would reach.
- **Only two rules were sealed.** A rule based on something other than the beginning and end of words has not been tested.
- **S2 controls:** the first five used 14 seeds per rule; the others used 16.
- **The clean-up of `r182.txt` came after a first seal.** The file carried error messages from interrupted processes. It was sealed again seconds later, before running the test.
- **Section 29 gives 8.0 and 3.9 for the Voynich's pairs and direction; here 7.9 and 3.8.** The chance baseline is simulated, and it varies by about a tenth.
- **Hand and section still change together.** The two cannot be separated.

## Conclusion of the study

**The Voynich has not been deciphered here, and this study does not show whether it carries a message.** What it does show, after 32 sections:

1. **It is not a letter-by-letter substitution** of Latin, Italian, Spanish, or Middle English.
2. **It follows consistent writing rules:** the line works as a unit (more clearly in variety B than in A), its margins have signs of their own, and the width of a space depends on the letter that follows.
3. **Much of its local pattern can be imitated without a message.** A generator that draws on the Voynich's own words and local habits comes close on the repetitions and, in part, on the rhymes. With a neighbor rule it also reproduces the families that go together.
4. **One thing resists:** the two hands share specific word pairs that none of the no-message models tested reproduces without breaking something else.
5. **No drawing tested has left a firm mark on the vocabulary,** at the level that could be measured. The only hint, similar labels on repeated plants, is fragile (Section 26).

The fourth point is the best place to continue. The plant front is the best way to do it from outside the text.

## Reproducing

A guide to file names and a Spanish–English glossary for the code are in [`analysis/README.md`](analysis/README.md). The figures in this report were drawn with `analysis/english_figures.py`, which runs the figure scripts unchanged and translates their labels.

The programs are in `analysis/` (`a1` to `a21`, with `textos.py` for the controls) and their outputs in the `r*.txt` files of the same number (`a9` writes `holdout.json`). `a10` takes about 4 minutes. The texts are in `data/`.

Section 9 uses `img_lineas.py`, `img_alinea.py`, `img_vecinos.py`, `img_mide.py`, `img_audita.py`, `img_resultado.py` (output `r23.txt`), and `img_posterior.py` (`r24.txt`), in that order; they take less than a minute in total. It reads the images from `~/Downloads/manuscrito voynich/imagenes/`. `a22_muestra.py` chose the folios.

Section 10 uses `img_base.py` (plates for visual review), `img_parejas.py` (`r25.txt`), `img_mezcla.py` (`r26.txt`), `img_letra.py` (`r27.txt`), and `img_figura.py`, after the previous ones. The image programs save files in `analysis/intermedios/`: that folder must be created beforehand.

The recalculated Section 8 comes from running `a17` to `a21` with `SIN_CORTES=1` (`r17_sin_cortes.txt` to `r21_sin_cortes.txt`). `r17.txt` to `r21.txt` keep the previous version.

Section 11 uses the same image programs with `LOTE=2` (data from `img_lote2.py`, files in `analysis/intermedios/l2/`): `img_lineas.py`, `img_alinea.py`, `img_vecinos.py`, `img_vertodo.py`, `img_mide.py`, and `img_audita.py`. Afterward, `img_contrastes.py` (`r30.txt`, preregistered), `img_explora30.py` (`r31.txt`, exploratory), `img_limites.py` (`r32.txt`, effect of manual boundaries), `img_recortes30.py`, and `img_figura30.py`. `a28_muestra2.py` and `a29_lote2.py` chose the folios.

Section 12 uses `img_alta.py` (once with `LOTE=` and once with `LOTE=2`), `img_mapa.py` (`r33.txt`), `img_mapa2.py` (`r34.txt`), `img_figura33.py`, and `img_recortes33.py` (with `1`, with `LOTE=2` and `2`, and with `une`).

Section 13 uses `a30_reserva.py` (reserved bifolia), `huella.py` (the measures, sealed), `modelos13.py`, `marcador13.py` (`r35.txt`; must be run first), `corre13.py` (`r36.txt`, about a minute), `inversa13.py` (`r37.txt`), `explora13.py` (`r38.txt`; with `union`, `r39.txt`), `rotulos13.py` (`r40.txt`), and `figura13.py`. The texts are in `data/seccion13/`. No third-party program was run. Repeating `corre13.py` gives identical output.

Section 14 uses `piezas14.py`, `rotulos14.py`, and `duelo14.py` (sealed), `calibra14.py` (`r41.txt`), `calibra14b.py` (`r42.txt`), `corre14a.py piezas` (`r43.txt`) and `rotulos` (`r44.txt`), `corre14b.py` with `ref`, `ajuste`, `final`, and `capa`, in that order (`r45a.txt`, `r45b.txt`), `puntua14.py` (`r46.txt`), `robusto14.py` with `piezas`, `rotulos`, and `duelo` (`r47.txt` to `r49.txt`), and `figura14.py`. Each step takes less than two minutes.

Section 15 uses `salto15.py` (sealed), `calibra15.py` (`r50.txt`), `corre15.py` (`r51.txt`), `naibbe15.py` (`r52.txt`), `robusto15.py` (`r53.txt`), `robusto15b.py` (`r54.txt`), and `figura15.py`, in that order. Everything takes around a minute.

Section 16 uses `habitos16.py` and `calibra16.py` (sealed; `r55.txt`), `corre16.py` (`r56.txt`), `robusto16.py` and `circ16.py` (`r57.txt`), `fisico16.py` (`r58.txt`), `cambios16.py` and `nuevas16.py` (`r59.txt`), and `figura16.py`, in that order. No step takes more than half a minute.

Section 17 uses `calibra17a.py` and `calibra17b.py` (`r60.txt`), `corre17.py` (`r61.txt`), `robusto17.py` (`r62.txt`), `latin17.py` (`r63.txt`), `robusto17b.py` (`r64.txt`), and `figura17.py`, in that order. `escala17.py` contains the sealed measures. No step takes more than half a minute.

Section 18 uses `calibra18.py` and `calibra18b.py` (`r65.txt`), `corre18.py` (`r66.txt`), `atrib18.py` (`r67.txt`), `explora18.py` (`r68.txt`), `explora18m.py` (`r69.txt`), `robusto18.py` (`r70.txt`), `cierre18.py` (`r71.txt`), `regla18.py` (`r72.txt`), `cierre18b.py` (`r73.txt`), `regla18b.py` (`r74.txt`), and `figura18.py`, in that order. `termina18.py` contains the sealed measures. No step takes more than half a minute.

Section 19 uses `calibra19.py`, `ref19.py`, and `calibra19b.py` (`r75.txt`), `corre19a.py` (`r76.txt`), `corre19b.py` with `ajuste N`, `ajuste PV`, `final N`, `final PV`, and `tabla` (`r77.txt`), `explora19.py` (`r78.txt`), `explora19b.py` with `N` and `P` (`r79.txt`), `robusto19.py` (`r80.txt`), `inicio19.py` (`r81.txt`), `inicio19b.py` (`r82.txt`), and `figura19.py`, in that order. `marca19.py` and `duelo19.py` contain the sealed measures. It requires `intermedios/ref14.pkl` (`corre14b.py ref`). No step takes more than a minute.

Section 20 uses `calibra20.py`, `prueba20.py`, and `comprueba20.py` (`r83.txt`), `corre20a.py` (`r84.txt`), `explora20.py` (`r85.txt`), `explora20b.py` (`r86.txt`), `corre20b.py` with `ajuste P`, `ajuste N`, `final P`, `final N`, and `tabla` (`r87.txt`), `robusto20.py` (`r88.txt`), `robusto20b.py` (`r89.txt`), `explora20c.py` with `N`, `P`, and `V` (`r90.txt`), and `figura20.py` with `f1 f2 f3 f4`, in that order. `margen20.py` and `duelo20.py` contain the sealed measures. It requires `ref14.pkl`, `ref19.pkl`, and `fin19*.pkl` in `intermedios/`. The steps `ajuste N` and `final N` are the longest, taking one to two minutes.

Section 21 uses `calibra21.py`, `calibra21b.py`, `prueba21.py`, and `virgen21.py` (`r91.txt`), `corre21a.py` with `regla` (`r92.txt`) and `virgen` (`r93.txt`), `corre21d.py` with `final P`, `final N`, and `tabla` (`r94.txt`), `corre21c.py` with `calcula` and `tabla` (`r95.txt`), `comprueba21.py` with `marcas` (`r96.txt`) and `palabras` (`r97.txt`), `comprueba21b.py` with `contexto`, `reparto 1`, and `reparto 2` (`r98.txt`), `diag21.py` and `union21.py` (`r99.txt`), and `figura21.py` with `f1 f2 f3 f4`. `sust21.py`, `marcas21.py`, `duelo21.py`, and `palabras21.py` contain the sealed measures. It requires the files in `intermedios/` from section 20. In `r92.txt`, a tied example root may change from one run to another; the numbers do not.

Section 22 uses `lineas22.py`, `calibra22a.py`, `calibra22b.py`, and `prueba22.py` (`r100.txt`), `corre22a.py` with `enlace` (`r101.txt`), `comienzo` (`r102.txt`), and `cierre` (`r103.txt`), `corre22b.py` with `ajuste`, `final 0`, and `tabla` (`r104.txt`), `comprueba22.py` with `enlace` (`r105.txt`) and `cierre` (`r106.txt`), `explora22.py` (`r107.txt`), `explora22b.py` with no argument, with `1`, and with `2` (`r108.txt`), and `figura22.py` with `f1 f2 f3 f4`. `enlace22.py`, `comienzo22.py`, `cierre22.py`, and `duelo22.py` contain the sealed measures.

Section 23 uses `calibra23.py 48` (`r109.txt`), `corre23.py enlace` (`r110.txt`), `corre23b.py` (`r111.txt`), `explora23.py` with `1`, `2`, and `3` (`r112.txt`), `repasa23.py a` (`r113.txt`), `robusto23.py` with `azar`, `vara`, and `pareja`, and `potencia23b.py` (`r114.txt`), `repasa23b.py` (`r115.txt`), `repasa23c.py` (`r116.txt`), and `figura23.py`. `hueco23.py` contains the sealed measures. It requires the `alta.pkl` files from sections 10 to 12.

Section 24 uses `dev24.py`, `techo24.py`, and `uniones24.py` (`r117.txt`, development before the seal), `calibra24.py 48` (`r118.txt`), `corre24.py` with `modelo 0` to `modelo 4` and `tabla` (`r119.txt`) and with `desempate` (`r120.txt`), `comprueba24.py` with `folios` and `uniones` (`r121.txt`), `exacto24.py` with `sorteo` and `exacto` (`r122.txt`), `reglas24.py` (`r123.txt`), and `figura24.py`. `modelo24.py` and `prensa24.py` contain the sealed model and measures; `prueba24.py` is a test run of the scorer.

Section 25 uses `largo25.py` (measures), `textos25.py` (competitors), `juicio25.py` (rule), `calibra25.py` with `0` to `3` and `tabla` (`r124.txt`), and `corre25.py` (`r125.txt`), all sealed. After the seal: `comprueba25.py` with `orden` (`r126.txt`), `lista`, `dudosos`, and `pliego` (`r127.txt`), `uniones25.py` (`r128.txt`), `perfil25.py` (`r129.txt`), and `figura25.py`, which takes the two titles.

Section 26 uses `plantas26.py`, `orden26.py`, and `pico26.py` (measures), `potencia26.py` with `rotulo`, `inserta`, and `reales` (`r130.txt`), `calibra26.py` (`r131.txt`), and `corre26.py` with `plantas`, `orden`, and `pico` (`r132.txt` to `r134.txt`), all sealed. After the seal: `rotulos26.py` (`r135.txt`), `salto26.py` (`r136.txt`), `limpio26.py` (`r137.txt`), `asigna26.py` (`r138.txt`), `listas26.py` (`r139.txt`), and `figura26.py`.

Section 27 uses `modelo27.py` (the two models), `medidas27.py`, `ajusta27.py` (`r140.txt`), `calibra27.py` with `textos MODELO` and `nueve`, `juicio27.py` (rule, `r141.txt`), and `corre27.py` with `claves`, `bruto`, `nueve`, and `palabras` (`r142.txt` to `r145.txt`), all sealed. After the seal: `cerca27.py` (`r146.txt`), `posterior27.py` with `parejas` (`r147.txt`), `fuerza` (`r150.txt`), `bits`, and `hojas` (`r151.txt`), and `figura27.py`. The second split (`r148.txt`, `r149.txt`) is the same program with seeds 2000 to 3999 in `_mitades`.

Section 28 uses `rimas28.py` with `controles` (`r152.txt`) and `voynich` (`r153.txt`), sealed separately. Afterward, `modelo28.py` (the two models), `medidas28.py`, `ajusta28.py` (`r154.txt`), `calibra28.py` with `textos MODELO` and `nueve`, `juicio28.py` (rule, `r155.txt`), and `corre28.py` with `pregunta`, `claves`, and `nueve` (`r156.txt` to `r158.txt`), all sealed. After the seal: `posterior28.py` with `lista`, `bloques`, `familias`, and `rimas` (`r159.txt` to `r162.txt`), and the figures `figura28a.py` and `figura28b.py`. The second split (`r163.txt`) is the same program with seeds 2000 to 3999 in `_mitades`.

Section 29 uses `manos29.py`, sealed, with `controles` and `finas` (`r164.txt`), `voynich` (`r165.txt`), and `salto` (`r166.txt`). After the seal: `posterior29.py` with `todo` and `control S2` (`r167.txt`), `manos29.py controles` rerun (`r168.txt`), and `figura29.py`. It requires the parameters from section 28.

Section 30 uses `inventario30.py` (`r170.txt`), `potencia30.py` (`r169.txt`), and `cruce30.py`, sealed, with `acuerdo` (`r171.txt`) and `cruza` (`r173.txt`). The labels are in `etiquetas30.json`. `extra30.py` runs the headdress test (`r172.txt` and `r174.txt`) and `post30.py` the post-hoc check (`r175.txt`). `tiras30.py` unrolls the wheels for labeling; it reads the images from `~/Downloads/manuscrito voynich/imagenes/`. The figure is from `figura30.py`.

Section 31 uses `trios31.py`, with `cuenta` (`r176.txt`), `textos 2000` and `mide` (`r177.txt`), and `puerta31.py` (`r178.txt` and `r179.txt`), both sealed. After the seal, `post31.py` (`r180.txt`) and `figura31.py`. It requires the parameters from section 28.

Section 32 uses `regla32.py`, sealed, with `igual` (checks that strength 0 returns S1), `ajusta` (`r181.txt`; it writes `ajuste32.pkl`, which the later steps need), `controles` with `S2`, `sencilla`, and `fina` (`r182.txt`) and with `S2reb` (`r183.txt`), `voynich 70000 50 4` and `voynich 71000 50 4`, and `resumen 70000 71000` (`r185.txt`). After the seal: `post32.py` with `rules`, `sheets`, `figures`, and `cost` (`r186.txt`), `falsas32.py` (`r187.txt`), `potencia33.py` (`r184.txt`), and `figura32.py`. It requires the parameters from section 28.

## Sources

- Images: Beinecke Rare Book & Manuscript Library, Yale, MS 408: https://collections.library.yale.edu/catalog/2002046
- Transliteration: https://www.voynich.nu/data/ZL3b-n.txt
- Greshko, "The Naibbe cipher", *Cryptologia* (2025): https://tandfonline.com/doi/full/10.1080/01611194.2025.2566408
- Controls: Project Gutenberg, books 218, 1000, 2000, and 2383
- Naibbe cipher, tables, code (read only), and ciphertext: https://github.com/greshko/naibbe-cipher
- Timm's self-citation generator, generated text: https://github.com/TorstenTimm/SelfCitationTextgenerator
- Celsus, *De medicina*: https://github.com/PerseusDL/canonical-latinLit
- *Libro della cucina del sec. XIV*: Project Gutenberg, book 33954
- Loose leaves (Davis and Layfield), per Live Science: https://www.livescience.com/archaeology/undeciphered-voynich-manuscript-may-have-been-bound-out-of-order-study-finds
- Stolfi, note 052, similarity between bifolia: https://www.ic.unicamp.br/~stolfi/voynich/work/Notes/052/Note-052.txt
- Gradual change when sorting by `chedy`: https://www.lesswrong.com/posts/Adxnsud5siZTRAaT3/not-deciphering-the-voynich-manuscriptraft
- Parisel, two regimes A and B (preprint): https://arxiv.org/abs/2604.25979
- Page descriptions and plant pairs (section 26): https://www.voynich.nu/q01/index.html (and the other quires) and https://www.voynich.nu/illustr.html
