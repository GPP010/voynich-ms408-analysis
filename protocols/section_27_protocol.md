# Sealed protocol, section 27: duel between the two survivors on H7
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion27.md`).*

Sealed **before** measuring the Voynich on the test halves. Nothing is downloaded.

**What is not blind.** Sections 24 through 26 already measured the entire book, so I roughly know the Voynich's values. The models were designed knowing them. What is new: the tuning parameters and tables come solely from one half of the leaves.

## Halves
- **Each block** (Herbal A–G; Herbal O–S and Pharmaceutical; Herbal B; Balneological; Stars) is split by leaves into two halves. The split that best balances the word count (maximum deviation 3%) is chosen without looking at the text.
- **Two passes:** train on half 0 and evaluate on half 1, and vice versa. A and B are handled separately. Each value is the mean of the two passes.
- **Few leaves:** 22 and 5 in A; 5, 5, and 6 in B.

## The two models
**Common to both, with the same numbers:**
- **The word generator from section 24:** glyph chain, per-block weights, avoided junctions, cross-word link, and margin rules. It produces a bag of 20,000 words per block.
- **Page habits:** each new page inherits those of a randomly drawn training page; pages on the same leaf inherit from the same training leaf.
- **Line memory:** at distance 1 or 2 words, repeat the word or alter one of its glyphs. Resets at a line break.

**S1, without a message:** draws each word from the bag.

**S2, with a message:** the bag is partitioned into a key. Each word belongs to a single group of 1 or 2 letters, with Greshko's ratio (17 out of 36 times, one letter). Celsus or the recipe book dictates the group, and the scribe chooses among its homophones using the same weights as S1. What memory adds are null words: a word identical to or one glyph away from either of the two preceding words is not read, and the scribe avoids letting that happen to a message-bearing word.

**S2 is a true cipher.** With the key, the plaintext is recovered error-free in 99 of 128 texts. In the other 29, some extremely rare letter that had no word in that section is lost (0.3 per text, out of about 10,800). 3% of the words are nulls.

**It does not use Greshko's published tables.** Those tables cover only one in four new words (section 21) and were designed looking at the whole book. With them, S2 would lose on vocabulary rather than on the message. The published cipher enters as a reference.

## Budget

| | S1 | S2 |
|---|---|---|
| Tuning parameters per variety and half | 4 | 4, the same ones |
| Numbers learned from the training half | about 3500 to 4000 | the same ones, one to one |
| Candidates tested and texts per fit | 128 and 480 | 128 and 480 |
| Fitting criterion | 5 metrics: page clustering; identical and similar at 1 and at 2 words on the line | the same |
| Separate | nothing | a key of about 15,500 words and about 310 groups, which **is not tuned** to the Voynich |

The tuning parameters: strength of page habits, repetition rate, single-glyph variation rate, and share of memory looking at the immediately preceding word. Values in `r140.txt`. **The key is a real cost of S2** that does not count as tuning but must be stated.

## Test battery
1. **The 9 local tests,** with the whole book written in pieces: each half by the model that did not see it.
2. **Long range:** page clustering (1) and repeated pairs (2).
3. **Intrinsic order** of pairs (3).
4. **Near repetition:** inter-repetition distance (4), identical (5) and one-glyph-away (6) at 1–2 words on the line, and same-line minus across-break (7).
5. **Unseen words:** percentage (8), accuracy, and bits per word.

**Repeated pairs without split words.** Sections 25 and 26 showed that the Voynich has excess pairs due to split words, such as `s aiin`. Neither model produces them. In raw form, S2 would score points for a reason unrelated to the message. **The main tally removes them; the same rule is repeated with them kept in.** I decided this during calibration, knowing that raw counts would favor S2.

## Decision
- **Bands:** 32 texts from each model (S2: 16 from Celsus and 16 from the recipe book).
- **Advantage:** for each of the 8 metrics, how much more likely the Voynich value is under S1 than under S2 (Student's t-density, so a single mismatch does not decide it). The 8 are summed across A and B.
- A model **WINS** if the advantage favors it and fewer than 5% of the other model's texts go that far. Otherwise, **TIE**.
- **ROBUST** only if the winner is the same with raw pairs. If it changes, it will be stated that the result depends on that.
- **A model FAILS,** even if it wins the duel, if it misses the same metric in the same direction in both A and B, or 3 of the 8 in one variety. Missing means the Voynich falls outside its 95% band.

**What would make each one lose:**
- **S1 loses** if the Voynich's pairs repeat, or preserve their order, more than a message-free text yields, in both A and B.
- **S2 loses** if the Voynich has less order or fewer repeated pairs than its message leaves behind, in both A and B.
- **Both lose** if both fail: then neither describes the Voynich.
- **The 9 tests, accuracy, and bits** do not enter the sum. A tie is expected on them because both use the same generator: one wins only if it beats the other in 95% of resamples.

**Rule reliability,** using texts from the models themselves (`r141.txt`): identifies the winner correctly in 32 of 32 S1 texts and 32 of 32 S2 texts. Falsely fails the true model in 2 of 32 and 1 of 32. Metrics 2 and 3 are correlated and carry heavy weight in the sum.

**Caveat already visible in calibration:** S2 with words scrambled within each line matches S1 on pairs and order. If S1 wins, that variant is not ruled out. It is reported, but it does not compete: the reader could not recover word order.

**My predictions:** S1 wins on order; tie on the 9 tests and on bits; S1 fails raw pairs; the Voynich may land between the two on order.

**Limitations.** S2 is a cipher from one specific family. Its loss does not rule out others that disrupt order more strongly. The template of pages and lines is the Voynich's for both.
