# Sealed Protocol, Section 29: Do One Hand's Pairs Predict the Other's?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion29.md`).*

Sealed **before** crossing the two hands. Nothing is downloaded and no model is recalibrated.

**What is not blind.** In Section 28, after its seal, I saw the pairs with the largest excess in each section (`chedy`/`shedy` with `qok-`). I have never measured whether those of one hand predict those of the other. To avoid rewarding what has already been seen, Question 1 is repeated without those pairs and with alternative family definitions.

## What is compared
- **Balneological (Hand 2, 5 sheets) and Stars (Hand 3, 6 sheets),** in both directions. Hand and section change together: they cannot be separated.
- **Pairs:** each word and the next on the same line. Excluded: identical words, similar words (same first two or last two characters, or within one or two characters of each other), pairs that together form a word, and single-character fragments.
- **Expected within each hand:** its words on each page, constrained by the link between the last character and the first, matched word for word.

**Family (primary):** first character + last character. It is general: it does not come from what was observed in Section 28 and also works for Latin.
**Sweep:** first two + last; first + last two; last two only; first two only; the Section 28 definition; and a random partition.

## The three questions
For each combination, how much it is over- or underrepresented is learned on one hand, and the number of bits gained when predicting the other hand is measured. The bits expected by chance are subtracted. **YES** requires p ≤ 0.0167 summing both directions (0.05 divided across three questions) and positive gain in both directions.

| Question | YES if | Null model compared against |
|---|---|---|
| **1. Families** | satisfied by the primary definition, the primary definition without `ch-/sh-…-y` with `qo-`, and at least 3 of the other 5 definitions | the other hand without family affinities |
| **2. Specific pairs** | the pair predicts **beyond its family**, with families discounted in each hand | simulated texts with the same families in both hands and nothing else |
| **3. Direction** | the preferred order of each pair is preserved, beyond the order of its families | the same |

- **Robust** in Questions 2 and 3 if it also yields YES when discounting two finer-grained family definitions. Otherwise, it could be a more detailed family-level rule.
- **"Families suffice"** means: YES on 1 and NO on 2.
- **The random partition should not be read in isolation:** when specific pairs repeat, it predicts too.

**Pre-specified interpretation:**
- Families only: shared writing rule.
- Specific pairs: expressions or combinations common to both hands.
- Direction: the first serious signal of content. **It would not be proof:** a fixed formula without meaning also preserves order.
- None: the Section 28 excess is specific to each hand or section.

## Controls already measured (`r164.txt`)
Same template and size. Celsus using two different books; recipe book and Timm using two non-overlapping halves.

| Text | 1. Families | 2. Pairs | 3. Direction |
|---|---|---|---|
| Plaintext Celsus | 12/12 | 12/12 | 12/12 |
| Plaintext recipe book | 8/8 | 8/8 | 8/8 |
| Enciphered Celsus, fixed tables (Naibbe) | 8/8 | 8/8 | 8/8 |
| S2, with message | 5/16 | 16/16 | 13/16 |
| S2 with shuffled lines | 0/8 | 0/8 | 0/8 |
| S1, without message | 0/16 | 0/16 | 0/16 |
| Timm's self-copying, without message | 0/8 | 0/8 | 0/8 |

**So a NO on 2 and 3 carries weight:** texts with a message, even enciphered with a single key, would have yielded YES almost always. **It does not carry weight** against a cipher using a different key in each section, nor against shuffled lines. In S2 and S1 everything is written with a single training pass and a single key.

## Line-break control
`ch-/sh-…-y` adjacent to `qo-`, in either order, within the line and between the last word of one line and the first of the next (same paragraph). The expected baseline and decision rule (BREAKS, HOLDS…) are those of the rhymes in Section 28. It is also computed with general affinity, using the family table learned on the other hand.

**My prediction:** YES on families, uncertain on pairs, NO on direction.
