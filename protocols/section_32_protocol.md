# Sealed Protocol, Section 32: Is a Neighbor Rule Enough?

Written in English and sealed **before** comparing the Voynich with any text produced by the rule. The Voynich's own cross-hand values are not blind: they were published in Section 29 (families +6.7, specific pairs +3.5, direction +1.7 standard deviations). What has not been seen is how far the rule gets.

## The question
S1, the generator with no message, does not reproduce the pairs that Hand 2 (Balneological) and Hand 3 (Stars) share. **Does it reproduce them once it knows which word families go together?**

## The rule
- S1 stays as sealed in Section 28. The weight of each word is multiplied by how much its family seeks or avoids the family of the previous word: ((observed + K) / (expected + K)) ^ strength. With strength 0 the program returns exactly the S1 of Section 29 (checked).
- **Learned on one hand only and applied to both.** It is learned once on Hand 2 and once on Hand 3.
- **Two definitions of family,** with the same number of attempts for each: *simple* (first and last sign) and *fine* (first two and last two signs), the one that weakened the pairs in Section 29.
- K and the strength are set using only the teaching hand, leaving out one sheet at a time (`r181.txt`). They never look at the other hand or at the cross-hand result.

## The test
The three measures of Section 29, in bits per 1,000 pairs: families, specific pairs above their families, and direction. 100 new seeds; for each definition, the 200 texts (100 learned on each hand) are pooled.

**The rule falls short** on a measure if the Voynich lies more than 1.96 standard deviations above its texts. Otherwise it matches.

## Verdicts
- **EXPLAINED WITHOUT CONTENT:** at least one of the two definitions matches families, specific pairs, and direction.
- **A CONCRETE GAP REMAINS UNEXPLAINED:** at least one definition matches families, and every definition that does falls short on specific pairs or on direction. The gap is **firm** if it is in specific pairs, and **weak** if it is only in direction.
- **Void test:** neither definition matches the families. No conclusion is drawn.

## Controls, already measured
The whole procedure, learning included, applied to texts whose answer is known:

| Text | Expected | Result |
|---|---|---|
| S2, with a message (`r182.txt`) | gap | 5/5 |
| S2 diluted until its pairs are at the Voynich's level (`r183.txt`) | gap | 7/8, always firm; one void |
| S1 with the rule itself, no message (`r182.txt`) | explained | 8/10; one void and one false gap |

The false gap came from direction alone. In no text without a message did both definitions fall short on specific pairs.

## Reading fixed in advance
- *Explained* removes the best lead there was in favor of something more than S1. It does not prove that there is no message.
- *Gap* means that neither of these two rules is enough. **It does not prove a message:** a richer habit, fixed formulas, or a rule using more than families could also leave it.

**My prediction:** it will match the families and fall short on specific pairs with the simple rule. With the fine rule I have doubts.
