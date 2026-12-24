# Sealed Protocol, Section 28, Part 1: X-Ray of the Rhymes
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion28a.md`).*

Sealed **before** measuring the rhymes in the Voynich with this metric. Nothing is downloaded.

**What is not blind.** In Section 27 I saw that *repeated pairs* sharing the same ending are overrepresented in the Voynich. Here a different, more general quantity is measured: **all** neighboring pairs, whether or not they repeat.

- **Rhyme:** two distinct words, more than one character apart, sharing the same last two characters (compact transcription: `ch`, `sh`, and benched `t`/`k` count as a single character).
- **Excluded:** pairs that together form a word present in the text, because they may be split words.
- **Expected:** how often words on the same page rhyme when they appear on different lines and in the same positions (first, middle, or last word of the line). This way, a page with many `-dy` words or distinctive line endings does not artificially generate rhymes.
- **Within the line:** neighbors at a distance of 1 word. **Across the line break:** last word of one line and first word of the next, within the same paragraph.
- **Intervals:** 2000 resamplings of sheets within each block.

**Decision rule, applied separately to A and B:**

| Result | Condition (95% intervals) |
|---|---|
| NO WITHIN-LINE RHYME | within-line does not exceed 0 |
| BREAKS | within-line exceeds 0, across-break does not, and the difference exceeds 0 |
| DROPS BUT HOLDS | both within-line and across-break exceed 0, and the difference does too |
| HOLDS | both within-line and across-break exceed 0, and the difference does not |
| INCONCLUSIVE | within-line exceeds 0, and neither across-break nor the difference separates from 0 |

**What it would mean:** BREAKS points to echo or short-term writing memory; HOLDS points to something independent of the line, such as agreement. Neither proves its cause: a copyist can also echo the last word when moving to the next line, and Timm's self-copying model does precisely that.

**Also reported, without deciding anything:** per block (hand and section), B minus A, same hand in different sections, and rhymes at distances of 1–6 words.

**Controls already measured** (8 texts each, `r152.txt`): S1 and S2 from Section 27 fall between 0.00 and +0.05, as they should. Plaintext Latin gives +0.43 to +0.52 within-line and +0.43 to +0.55 across the line break: real agreement crosses the line break. For Latin the rule outputs HOLDS in 22 of 32 texts, BREAKS in 3, and INCONCLUSIVE in 7. For models without rhymes it outputs BREAKS in 2 of 32.
