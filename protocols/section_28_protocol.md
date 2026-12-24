# Sealed protocol, section 28, part 2: is anything left that S1 does not explain?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion28.md`).*

Sealed **before** measuring the Voynich on the test halves with this question. Nothing is downloaded. Part 1 (rhyme analysis) has its own [protocol](section_28a_protocol.md), sealed earlier.

**What is not blind.** Section 27 already saw, after its seal, that the Voynich's *dissimilar* pairs repeat somewhat more than in S1 (+0.18 in A and +0.30 in B, versus 0.00 and +0.08), and that their intrinsic order sits 1.6 and 2.0 standard deviations higher. Therefore a positive result here **would not be an independent discovery**: it would only show that it survives rhymes, split words, and gentle memory.

## What is added to both models
The same in S1 and S2, with the same word bag, the same halves, and the same learned numbers as in section 27.
- **Rhymes:** sometimes the word is chosen from those ending like an earlier word on the same line, almost always the last or second-to-last. In S2 the message still governs: the scribe looks for a homophone that rhymes. Resets at a line break, because the rhyme analysis gave CUTS OFF in all five blocks.
- **Split words:** a word that can be split into two pieces that exist independently is sometimes written with a space inside (`s aiin`).
- **Gentle memory:** repeating or varying a glyph looks back up to 5 words, not just 1 or 2.

## Equal budget

| | S1 | S2 |
|---|---|---|
| Tuning parameters per variety and half | 6 | the same 6 |
| Candidates and texts per fit | 192 and 640 | 192 and 640 |
| Criterion | 8 metrics from the training half | the same |
| Separate | nothing | the key, which is not tuned to the Voynich |

**The fit does not see the question.** The 8 metrics are: page clustering; identical, one-glyph-away, and rhymes, at 1–2 and at 3–5 words; and split words. None looks at order or repeated pairs. Parameters in `r154.txt`.

**Three fits discarded before sealing,** the same for both models. In the first, rhyme and repetition shared a range, and S2 was poorly fitted. In the second, in one half of B, both split one in four words, which is implausible if weak spaces are 6–8%; I bounded that range. In the third, the criterion also counted short words as "one-glyph-away", which the models do not vary, causing them to vary long words too much.

## The question
**Dissimilar words:** they do not share their last two glyphs or their first two, and are not one or two glyphs apart. Pairs that together form a word in the text and single-glyph tokens are excluded.
- **Repeated pairs:** how often a pair of adjacent words repeats, relative to what is expected from the page's words and cross-word glyph linking.
- **Intrinsic order:** the same, minus what repeats in the reverse order. This is what best distinguishes a message.
- **From both we subtract what the text itself gives when shuffled** within each page (mean of 6). During calibration I saw that the measure has a bias of −0.3 to −0.5 that depends on vocabulary. Thus, 0 means "neither more nor less than chance".

**Decision.** The Voynich is compared with 48 S1 texts, combining A and B (sum of the two standard deviations divided by √2). A measure *lies above* if the combined figure exceeds 1.96 and A and B point in the same direction.

| Result | Condition |
|---|---|
| **SIGNAL** | order and pairs lie above S1 |
| ORDER ONLY / PAIRS ONLY | only one of the two |
| **NONE** | neither |

- **Robust** if, in addition, both measures go in the same direction in A and B and exceed 1.64 under two other checks: the strict definition (they also do not share their first glyph or their last glyph) and without subtracting the shuffled text.
- **Three further sealed controls that qualify the result:** removing the first and last words of each line, in case order comes from the margins; controlling for two-glyph-to-two-glyph linking, in case it comes from orthography; and matching expectations word by word, in case rhymes or split words take up slots.
- **SIGNAL does not mean message.** It means S1 is not enough. A message-free habit unknown to S1, such as fixed formulas, would also give SIGNAL.
- **NONE does not mean there is no message.** It means these measures do not require one.

**S1 explains virtually everything** only if NONE results **and** S1 survives section 27's failure rule on the 8 metrics, with split-free pairs and raw pairs.

## Gentle memory
It counts as **fixed** if the Voynich curve, at 1–2 and at 3–5 words, falls within the model's 95% band in both A and B.

## Reported without deciding
- **The 9 local tests** on the whole book. **With the third fit, now discarded, I scored them before sealing,** by oversight: S1 7.69 and S2 6.42. Within section 27 they gave 8.27 and 6.58. I did not use those scores to change anything: the subsequent change to the criterion came from comparing the "one-glyph-away" figure of S1 texts with the Voynich value that section 27 had already published.
- **Similar pairs,** which rhymes and variations should explain.
- **S2, scrambled S2, Celsus, and the recipe book** on the same chart, showing how much of the path from S1 to S2 the Voynich traverses.

## Rule reliability
With texts from the models themselves (`r155.txt`; for S1, each text evaluated outside its own band):

| Texts | Intrinsic order A / B | Pairs A / B | What the rule says |
|---|---|---|---|
| S1, no message (48) | 0.00 / −0.06 | −0.02 / −0.08 | NONE 46, only one of the two 2, SIGNAL 0 |
| S2, with message (48) | +0.59 / +0.54 | +0.75 / +0.64 | SIGNAL 48 |
| S2 scrambled within line (24) | −0.08 / −0.09 | +0.06 / +0.04 | NONE 19, PAIRS ONLY 5 |
| Celsus plaintext (12) | +2.43 / +2.50 | +2.06 / +2.05 | SIGNAL 12 |
| Recipe book plaintext (12) | +3.59 / +3.35 | +3.47 / +3.42 | SIGNAL 12 |
| Timm's self-copying, no message (12) | +0.22 / +0.02 | +0.10 / −0.01 | NONE 9, SIGNAL 1, only one 2 |

- **Warning:** self-copying, without a message, produces SIGNAL in 1 of 12. It confirms that SIGNAL does not equal a message.
- **S2 remains a true cipher.** If one knows which pieces belong together, it deciphers error-free in 140 of 192 texts, and in all 140 where no letter is missing. If not, 75% of lines are read correctly.
- **Gentle memory already looks short in calibration:** S1 over-repeats not-very-frequent words at 1–2 words (×5.3 and ×6.4).

**My prediction:** the Voynich lies slightly above S1 and far below S2. I do not know whether it will cross the cutoff.
