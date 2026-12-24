# Sealed protocol, section 25: blind long-range test (H7)
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion25.md`).*

Sealed **before** computing any of these measures on the Voynich. Everything beforehand was done on synthetic texts and plaintext (`r124.txt`). Nothing is downloaded.

**What was already known.** It is not completely blind. Section 13 saw that word triplets repeat 2.5–2.9 times more often than under shuffling (3.3–4.5 in Naibbe, 10–12 in Latin and Italian), without controlling for glyph linking or page. Sections 14 and 15 saw that word pieces vary across sections and leaves. Piezas was never tuned on any of the measures below.

## How it is measured
Everything is computed within each block (section and hand: E and L in A; H2, B2, and S3 in B) and summed by variety. Rare and medium-frequency words: from 2 occurrences up to 0.5% of the block. Log2 scale: +1 is twice the expected value.

1. **Page clustering:** pairs of occurrences of the same word on the same page (on different lines), versus different leaves of the block.
2. **Coherence:** (a) between distinct paragraphs on the same page; (b) between the other pages of the same bifolium.
3. **Phrases:** (a) consecutive word pairs and (b) consecutive word triplets that repeat, relative to what is expected from each page's words and the link between last and first glyph.
4. **Vocabulary:** (a) key words (3 or more times on a page and at least 60% of the block's occurrences) per 100 pages, minus chance; (b) flattening of the vocabulary curve relative to the shuffled text. Heaps' exponent and hapax legomena are reported for information only.
5. **Inter-repetition distance:** how much the mean distance (on a log scale) shrinks relative to the shuffled text.
6. **Identical versus similar** (added, for information only): whether identical words cluster more strongly on a page than words differing by one glyph.

## Competitors, all placed in the same template of pages, paragraphs, and lines
- **Piezas 8.80.** Learned from all leaves. In thirds of leaves, as in section 24, each third uses its own bag of words and that alone simulates clustering; that version is reported for information only.
- **Celsus and a 14th-century recipe book,** in plaintext, continuous passages. I do not align topics with pages: this is conservative, because a real herbal would cluster more strongly.
- **Celsus and the recipe book in short blocks:** chained Naibbe (primary), original Naibbe, and chained Naibbe with different tables on each page.
- **My own additions, needed as controls:** self-copying with a memory of 45, 200, and 800 words, and Timm's published text (they cluster **without a message**); Piezas with each page's glyph habits; Celsus with homophones, with padding, and scrambled.

Bands: 24 texts per model. Rule tested on another 12.

## Decision rule, by variety
**Clustering** (1, 2a, 2b, 4a, 4b, 5). Each measure is FLAT if it does not clearly exceed (1.96 standard errors, leave-one-leaf-out) the 97.5th percentile of Piezas; HIGH if it reaches the 2.5th percentile of plaintexts; otherwise MEDIUM. Overall: "flat" with 4 or more flat measures, "high" with 4 or more high measures, otherwise "intermediate".
**Order** (3a, 3b). "Text" if both reach the 2.5th percentile of plaintexts; "none" if 3a does not exceed Piezas; otherwise "weak".

| Clustering | Order | Verdict |
|---|---|---|
| High or intermediate | Text | **DIRECT CONTENT** |
| Flat | Weak | **SHORT BLOCKS** |
| Flat | None | **INDISTINGUISHABLE FROM THE GENERATOR** |
| High or intermediate | None | **HABITS OR LOCAL MEMORY, WITHOUT PHRASES** |
| High or intermediate | Weak | **CLUSTERING WITH WEAK ORDER** |

The last two were not in the request. They are needed because calibration shows that message-free self-copying clusters as much as or more than Celsus: **clustering alone does not prove content.**

**What it can and cannot say**
- "Direct content" did not occur in any of the 336 non-plaintext control texts (except Celsus with homophones, counted separately). Plaintexts produce it in 19 of 24 (A) and 23 of 24 (B).
- "Clustering with weak order" is compatible with short blocks using per-page tables, with self-copying, and with Celsus with homophones. **It does not decide among them.**
- "Habits or local memory" also occurs with Celsus scrambled within the page.
- A word-by-word cipher without homophones counts as direct content: none of these measures inspects how words are spelled, except 6 and the link adjustment in 3.

Reported for information: leave-one-leaf-out, frequency caps of 0.25% and 1%, removing line ends, each block separately, and the comparison with Piezas with page habits.

**My prediction:** A and B cluster more than Piezas and fall short of plaintext phrases. I expect "clustering with weak order" or "habits or local memory".
