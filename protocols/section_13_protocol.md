# Section 13 Protocol: Four Families Against the 7 Signatures
*English translation of the original SHA-256-sealed Spanish protocol (`sealed-es/protocolo_seccion13.md`).*

Written before generating any model and before measuring the holdout bifolia. I already knew the entire manuscript from sections 1–12: the holdout prevents fitting parameters to test data, not choosing the signatures blindly.

Already seen when writing this: metrics on the fitting bifolia and on the plaintext controls. I changed one metric during that phase ("optional glyph") because it was unstable.

## Data
- ZL3b without illustration breaks, paragraphs (unit P), sections H, P, B, and S, with A and B separated. Uncertain spaces = space, but excluded from junction measures. Sensitivity check: uncertain spaces joined.
- Holdout: `analisis/reserva13.json`, 16 bifolia (seed 1313): A 3686 words, B 7590.
- Each model fills the line template of the measured bifolia (same pages and words per line) to match sample sizes. 5 seeds per model.
- Plaintext controls: Latin, Pliny XVI (trees) and Celsus V for A; Celsus II and VII and Caesar for B. Italian, *Libro della cucina* (14th c.) and Dante.

## Signatures
| | Submeasures | Zero point |
|---|---|---|
| 1 | h2 with spaces; glyph-position rigidity | median of plaintext controls |
| 2 | % of space uncertainty eliminated (3+3 glyphs); rho external/internal junctions | median of plaintext controls |
| 3 | net bits final→initial of next word; net bits first glyph ~ line start | median of plaintext controls; 0 |
| 4 | probability mass of forbidden internal pairs (observed < 10% of expected) | median of plaintext controls |
| 5 | net bits final glyph ~ line end; log2 of the most favored glyph at line end | 0; median of plaintext controls |
| 6 | rho of A/B internal rules; log2(A/B ending divergence ÷ between-halves divergence) | 0; 0 |
| 7 | relative excess of vocabulary similarity between pages of the same section (distinct bifolia, 60 words) | 0 |

The `d-` alternation of `daiin`/`aiin` is reported separately and only for models that output EVA.

## Verdict
- V = holdout value; p = (model − zero)/(V − zero). Tolerance = max(1.96·standard error from resampling fitting pages to holdout size; 0.15·|V − zero|).
- Submeasure score: 1 if |model − V| ≤ tolerance; 0.5 if 0.5 ≤ p ≤ 1.5; 0 otherwise. For signatures 5, 6 (divergence), and 7, overshooting is not penalized: p ≥ 1 scores 1.
- Signature score: mean of submeasures across A and B. **Pass** ≥ 0.75; **partial** ≥ 0.4; **fail** < 0.4.
- Validation: the fitting-set Voynich, scored like any other model, must pass. If it fails a signature, that signature is declared unreliable.
- **Family eliminated:** its best variant fails any core signature (1, 2, or 4), or fails 3 or more of the 7 even with the scribe layer.
- **Circularity:** models built from Voynich chunks get signatures 1, 2, and 4 for free. They are flagged and compared on 3, 5, 6, and 7.

## Models and What Is Fitted (using fitting bifolia only)
- **A.** A1: Naibbe with Greshko's original tables (built looking at Voynich B; variety A = different deck weights). A2: 1–2-letter verbose cipher with random tables, without Voynich (2, 4, or 6 homophones). A3: Naibbe-type cipher using chunks from the fitting bifolia, per variety.
- **B.** Syllables; toggleable rules: distinct initial/final glyph, merging of frequent clusters into a single glyph, position-dependent homophones.
- **C.** Vowelless; 1–3 homophones, free or positional; abbreviations yes/no; initial vowel marked or not.
- **D.** D1: original output from Timm. D2: custom self-citation (copy distance, mutation rate). D3: grid over prefix-middle-suffix table.
- The variant with the lowest mean of min(|p − 1|, 1) is selected.
- **Scribe layer**, identical for all: special glyph at line end and optional initial glyph conditioned on previous final glyph and line start, using rates from the fitting bifolia. Reported with and without this layer: anything fixed solely by the scribe layer does not distinguish families.
- Baselines: plaintext, order-2 Markov chain trained on the fitting bifolia, and Voynich with words shuffled within variety.

## Inverse Test
Group Voynich words into pairs, triplets, and across uncertain spaces. Measures: per-glyph entropy, mean and SD of word length, types/tokens, and cross-half stability (% of words in one half already seen in the other). Plus two cipher-specific measures: repetition of 2- and 3-word sequences and mutual information (bits) between adjacent words, compared against shuffling within lines. Positive control: authentic Naibbe on Pliny, at the same size. Null control: shuffled Voynich.
