# Sealed Protocol, Section 31: Three Consecutive Words
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion31.md`).*

Sealed **before** the final detection test and without having looked at the result on the Voynich. On the Voynich I have only counted how many triples are usable (`r176.txt`).

## The question
In three consecutive words a b c on the same line, does a help predict c—from Hand 2 (Balneological) to Hand 3 (Stars) and vice versa—**beyond what pairs already explain**?

- **Null:** the third word is shuffled among triples on the same sheet that share the second word. Pairs a-b and b-c remain intact. Only triples whose second word repeats on its sheet count.
- **Excluded:** triples in which a and c are similar, as in Section 29.
- **Metric:** how much each complete triple is overrepresented is learned on one hand, and the number of bits gained when predicting the other is counted.
- **Detects** if p ≤ 0.05 summing both directions and the gain is positive in both.

## How it was chosen
Using 62 control texts I tested seven variants (`r177.txt`). This one is among those with the highest detection rate on both enciphered texts, with zero false positives across 26 texts with no order to find. The selection did not use the Voynich.

## The gate
Fresh texts, without repeated Latin and of the Voynich's size: 20 of S2 and 20 of enciphered Celsus (Naibbe).

- **Opens** if it detects at least 16 of 20 **in each**. Then it is run once on the Voynich.
- **Does not open** in any other case. Then **it is not run on the Voynich**, and the question is recorded as not measurable with this text.

Separately, and without affecting the decision, it is repeated with 2 and 4 times as much text and the same key, to see how much would be needed.

**My prediction:** it will not open. In the trials it detects 5 of 10 in S2 and 4 of 10 in Naibbe.
