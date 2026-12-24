# Sealed protocol, section 26: repeated plants, order, and the 1–2 word peak
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion26.md`).*

Sealed **before** scoring any published pair, measuring order in the unused text, and decomposing the peak. No images or files are downloaded: the pairs were read from public web pages.

## Part 1. Repeated plants between Herbal and Pharmaceutical
**Source.** The page descriptions on voynich.nu (quires 1 to 8, 15, 17, and 19). The pairs and their confidence ratings are theirs; I have neither added nor removed any by looking at drawings or text. The ZL3b transliteration separately notes who identified each one. Full list in `plantas26.py`.
- **Firm (9):** "appears to be the same plant". f1v–f102r1, f18v–f102r2, f19r–f102v1, f23r–f102r2, f32v–f102r2, f37v–f102r1, f47v–f102r2 (Currier A, hand 1) and f48r–f89v2, f48v–f89v2 (Herbal B, hand 5).
- **Doubtful (27):** "shows some similarity", "somewhat similar", or "similar" (Petersen).

**Control.** Only pairs with both sides in A and hand 1 enter: **7 firm** and 27 in total. Each Herbal page is compared with others from its same block (A–G or O–S), hand, and variety. No published pair serves as a null. f48r and f48v belong to another variety and hand: reported for information only.

**Measures.** (a) Paragraph words shared by the two pages, weighted more heavily for rare words, controlling for page length and glyph similarity between the pages. (b) The fragment label versus the most similar word on the Herbal page. Only 3 firm pairs (f18v, f19r, f23r) and 8 in total have an assignable label. The two on f102r2 are assigned to the third row because they sit at the bottom of the page.

**Power, without touching the published pairs (`r130.txt`, p ≤ 0.025):**

| If there were… | 7 firm | 27 |
|---|---|---|
| 1 distinctive word shared per plant | 18% | 49% |
| 2 words | 57% | 95% |
| 3 words | 81% | 100% |
| Celsus or recipe book, with 15 consecutive words about each plant | 5–6% | 11–19% |
| Label = word from the page, in half of the cases | 72% (3) | 98% (8) |

**A "not detected" would not rule out normal prose about the plant.** It would weigh against labels that name the plant with a word from its page.

**Decision.** Four tests (pages and labels; firm and all), Holm correction. **CONTENT SIMILARITY** if any passes; **HINT** if any has uncorrected p ≤ 0.05; **NOT DETECTED** otherwise. Reported for information: words within one glyph (very low power), without adjusting for glyphs, same quire, leave-one-pair-out, rank of each pair.

**Leak.** While testing the script, the labels of f48r and f48v were printed alongside their pages (they do not match). They do not count toward the decision.

## Part 2. Do repeated pairs have their own order?
**Measure.** How many times more often a pair repeats in its observed order than in the reverse order (log2, controlling for page words and glyph linking). Pairs that, when joined in either order, form an existing word are excluded, as are those containing a single-glyph token. **Change from section 25:** there only one order was checked, which could bias the result.

**Samples.** A and B have already been seen: there this only checks that the change alters nothing. **The confirmation is U:** the Currier B paragraphs not used in sections 24 and 25 (about 4000 words: Herbal of hands 3 and 5, f66, f76r, f85–f86, f115r). Not enough unused text remains in A.

**Decision in each sample** (bands of 16 texts, `r131.txt`): **NO INTRINSIC ORDER** if it falls below the 2.5th percentile of short blocks, with and without per-page tables; **WITH INTRINSIC ORDER** if it exceeds the 97.5th percentile of Piezas with page habits; otherwise **UNDECIDED**. The finding is **CONFIRMED** only if U comes out with no intrinsic order.

## Part 3. The 1–2 word peak
**Measure 5 from section 25, broken down by:** adjacent words or separated by one word; same line or crossing a line break; rare words (2–3 occurrences), medium, frequent (above the cap); and words differing by one glyph.

**Decision** rests on four rows, per variety: identical adjacent, identical with one word in between, rare, and similar (all four on the same line; the last two at 1–2 words). **"More than habits"** if it clearly exceeds 0 (1.96 standard errors, leave-one-leaf-out) and the 97.5th percentile of Piezas with page habits.
**The line break:** LINE BREAK CUTS IT if same-line minus across-break is clearly greater than 0 and habits are not exceeded across the break; CROSSES LINE BREAK if habits are clearly exceeded across the break; otherwise UNDECIDED. Cases are sparse and I expect uncertainty.
The specific words are listed without a decision criterion.

**My predictions:** part 1, not detected on pages; part 2, confirmed; part 3, similar and frequent words matter more than rare ones.
