# Sealed Protocol, Section 30: Does the Text Relate to the Drawings?
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion30.md`).*

Sealed **before** downloading the 8 images and before assigning any labels. Approved design: [diseno_seccion30_fase1.md](section_30_phase1_design.md). The cross-analysis script is `analisis/cruce30.py`.

**Approved by the user:** download Yale images 1006200 through 1006207 (cap: 35 MB) and label without a second rater.

## Labels
Two passes in different random orders. Only labels that agree count. Minimum kappa: 0.80; if not reached, the feature is withdrawn.

- **Water** (19 pages, images from the PDF): color occupying the largest area in pools, jets, and pipes. `verde` (green), `azul` (blue), or `sin` (uncolored, brown, or other).
- **Scene** (19 pages): what occupies the largest area. `piscina` (pool: multiple figures in the same water), `tina` (tub: single-figure vessels), or `tubos` (pipes: conduits, jets, and objects, with or without figures).
- **Nymph** (Zodiac labels), yes or no; `null` if not visible or unclear which figure it is:
  - `vestida` (clothed): wears clothing on the torso.
  - `tocado` (headdress): wears a crown, cap, veil, or hat; loose or tied hair does not count.
  - `tina` (tub): stands inside a barrel or tub.
- Each nymph is linked to its label by ring and clock position from the transliteration, without reading the label.

## Tests
The four tests from the design: water, scene, ring, and **one** nymph feature—whichever varies most within the same wheel and ring with at least 25% in the minority class. For water and scene, the class closest to half of the pages versus the rest.

**Not measurable,** declared before the cross-analysis: kappa below 0.80 or fewer than 240 possible assignments within the bifolia. I verified this with random labels and a 25% effect: with 240 or more, power is 99%; with fewer than 160, at most 9%.

## Decision
**Real visual correlation,** if all of the following hold:
1. p ≤ 0.0125 with 100,000 permutations.
2. p ≤ 0.05 upon removing any bifolium or any wheel.
3. p ≤ 0.05 without `ed`, `-ly`, or `-ldy`; in Balneological, also including margins; in the ring test, also matched by length.

**Ruled out at the measured level:** everything else. Limits: 25% of words for water and scene, 40% for ring, and 45% for nymph.

## What is not blind
I had already seen 75r and 76v. I have read labels from 70v2, 72r1, and 73v, as well as the transcriber's notes about the drawings, which state, for example, how many figures are clothed on 71v. The ring test requires no labels from me.

**My prediction:** ring, possible; water, scene, and nymph, ruled out or not measurable.
