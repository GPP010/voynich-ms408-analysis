# Sealed protocol for Section 17: a single scale from A to B?

*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion17.md`).*

Sealed before relating pieces to `d-`, `-m`, `-edy`, or `-ol` per folio.

**Previously observed:**
- The folio positions on the pieces axis (`r60.txt`), needed for power: A–G around 0, O–S at 0.5, f58 at 0.7, and B between 0.7 and 1.3.
- The `d-` and `-m` rates per group and the `d-` rate of each A–G folio (Section 16). Therefore, the main test compares folios **within** each block, where only A–G is partially known.

## Data
- Unit: folio × hand × variety, paragraphs, 140 words or more: 49 folios (28 from A, 21 from B).
- Blocks: A–G; O–S; f58 (hand 3, A); Herbal B from hands 2, 3, and 5; Balneological; Recipes; text-only.
- **Split:** on each folio, half of the lines at random (X) build the axis and the other half (Y) measure the habits. 100 splits with seed 17; the result is the mean, and the first split alone is also reported.
- **Axis:** pieces split into thirds, without initial `d-` and without the first or last word of the line. 0 = mean of Herbal A–G, 1 = mean of B. A folio never defines its own poles. Neither do O–S and f58.
- **Habits on Y:** `d-` (controlling for the preceding line-ending and stem) and `-m` at line-end. Secondary: `-edy` and `-ol`, using an axis that excludes those words.

## Metric
**R** = within-group slope of the habit on the axis, divided by the slope between A–G and B. Corrects for noise on the axis. R = 1: the scale operates identically within and between varieties. R = 0: within groups, it orders nothing. p-value by permutation of folios within the group (one-tailed); 90% interval by folio bootstrap.

## Decision (in this order)
1. **Multiple axes:** the second axis (direction A–G → O–S orthogonal to B) predicts `d-` or `-m` after controlling for the main scale, with p < 0.025.
2. **Single continuum:** `d-` within blocks with p < 0.05 and R ≥ 0.5; R > 0 in both the A blocks and the B blocks; and `-m` does not oppose it (upper bound of the interval above 0).
3. **Discrete states:** `d-` within blocks with p ≥ 0.05 and upper bound of the interval for R below 0.5.
4. **Undecided:** everything else.

## Power (`r60.txt`, simulated events)
- `d-` within blocks: detects a single scale 83% of the time and is wrong 3% of the time if there are discrete states. If there are states, it demonstrates them 43% of the time.
- Within A–G only: 53%.
- `-m`: 19%. **Cannot confirm anything on its own.**
- Second axis: 47% for a strong effect. False alarm rate 2–9%.
- **Within A or within B without separating blocks, the test does not distinguish scale from states:** with states it would be significant 97% and 61% of the time. Reported, but non-decisive.

## Reported strata
All; A; A–G; O–S; B; A blocks; B blocks; hands 1, 2, and 3; Recipes; Balneological.

## Sensitivities
Without G3; without O–S; alternative splits (halves and EVA grid); without paragraph-initial lines; pole B using Herbal B only; leave-one-folio-out.

## Knobs (part 2)
In addition to the second axis: principal components validated on the held-out half of the lines, and partial correlation between `d-` and `-m`.

## Latin orthography (exploratory)
Pairs and trios of realistic graphic habits with their proportions shifted across batches: how many reach 0.13 bits on pieces, and with what whole-word excess.
