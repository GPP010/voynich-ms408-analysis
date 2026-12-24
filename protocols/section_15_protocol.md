# Section 15 Protocol: Do the Pieces Jump with the Illustration or Drift with Order?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion15.md`).*

Sealed after calibrating with books of Celsus and with Voynich folios shuffled in position, and before inspecting how the pieces change with actual manuscript order. **Already known:** the distance between sections (section 14: 0.104 and 0.134 bits) and which leaves belong to each quire.

## Data
- Paragraphs, no breaks, folio unit (recto and verso), grouped by leaf (bifolium). Hand and variety held fixed:
  - **A, hand 1:** Herbal in quires A–G (22 leaves) and also in O and Q (leaves O1 and Q1); Pharmaceutical in O and S (O2, S1, S2). This is the key case: in quire O, both sections coexist.
  - **B, hand 2:** Herbal in D–G (5 leaves), Balneological in M (5).
  - **B, hand 3:** Recipes in T (6 leaves), for internal drift only; Herbal Q2 (1 leaf) as an additional contrast.
- Herbal B and Balneological never share a quire: there, section and order cannot be separated, and this is noted.

## Measure
- Pieces split into thirds, as in section 14. Sampling-bias-corrected distance between piece profiles, comparing only distinct leaves.
- **Score of a folio:** 0 = Herbal in quires A–G, 1 = the other section, without using its own leaf to define the axis.
- **Jump (J):** distance between the two sections.

## Tests
1. **Late Herbal (decisive, A):** combined score of leaves O1 and Q1. Pure jump: 0. Pure drift with order: near 1. Error: SD of the 231 pairs of Herbal A–G leaves treated identically; 90% interval.
2. **Full order (level b):** slope of the score in Herbal A from start to finish (1 = one full jump), permuting leaves. Distance between the first and second halves of Herbal A–G, divided by the jump.
3. **Within quire (level a):** whether distance increases with separation between folios, permuting leaves across depths. Herbal A (quires A–G), Balneological (M), and Recipes (T), each separately.
4. **Order-independent:** the jump compared against randomly splitting the same leaves into two groups of the same size (5000 splits in A; all 126 in B). And the largest distance between halves of Herbal A–G under any ordering of the seven quires.
5. **Boundary in quire O:** scores of f87, f88, f89, and f90, which run Herbal, Pharmaceutical, Pharmaceutical, Herbal. Abrupt if the difference between the two types exceeds 0.5.

## Decision (using A, where power resides)
- **Jump with section:** upper bound of test 1 < 0.5; non-significant slope (p ≥ 0.025) with 95% upper bound < 1; halves/jump < 0.5; random split p < 0.025.
- **Drift with order:** lower bound of test 1 > 0.5, or slope with p < 0.025 and lower bound > 0.5.
- **Mixed or undecided:** any other combination.
- In B, we report only whether the jump exceeds random splits and internal variation.
- **Levels a and b:** if one shows drift and the other does not, this is stated and the verdict drops to mixed.

## Mandatory Sensitivity Checks
- Line interior only and excluding the first line of each paragraph, because page shape changes with illustrations.
- EVA slot split and halves; uncertain spaces joined. If any changes the verdict, this is declared.

## Power (r50.txt)
- Test 1: with no drift the score is −0.06 ± 0.20; with full drift, 1.24 ± 0.10. It separates them well; at half drift (0.47) it is undecided.
- Slope in A: detects full drift 100% of the time, half drift 42%, and quarter drift 10%. In B, 12% for full drift: **B cannot measure drift.**
- Within quire in A: detects a full jump spread across seven folios 100% of the time, half a jump 18%.

## What This Test Cannot Separate
- Text and illustration sit on the same leaf, and no leaf by hand 1 mixes sections. A jump with section fits content, but also fits leaves written in batches (each batch with its own habit) and later bound elsewhere. A jump **does not prove** that the text talks about the illustration.

## Plane and Control
- Placed in the section 14 plane: start vs. end of a single book of Celsus, distinct books, and Herbal A, Balneological, and Recipes split in half.

## Exploratory, Without Sealed Criteria
- Chained Naibbe with minor shifts between sections: moving cards between tables or permuting a few letters.
