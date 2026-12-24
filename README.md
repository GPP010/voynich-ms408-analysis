# Voynich Manuscript (MS 408) — Reproducible Structural & Paleographic Analysis

Computational, statistical, and paleographic study of the **Voynich Manuscript** (Beinecke Rare Book & Manuscript Library, Yale, MS 408), organized across **32 sections** with **SHA-256 sealed preregistrations**, real-language and cipher controls, and holdout replications on unseen folios.

> **Start here:** [FINAL_SUMMARY.md](FINAL_SUMMARY.md) (executive conclusions, `H1`–`H17` hypothesis table, ruled-out models, and next steps).  
> **Full technical report:** [REPORT.md](REPORT.md) (Sections 1–32 and conclusion, in English).

## Key Findings

- **No direct proof of a readable message (`H7` open):** no coarse correlation appears with the illustrations tested (Balneological water color `p = 0.88`, Zodiac ring `p = 0.086 / 0.26`, nymph headdress `p = 0.29`, repeated Pharmaceutical ↔ Botanical plants in running text `p = 0.98`), no directional bigram order survives removing split words (`−0.12` A, `−0.08` B, `−0.71` unused B), and the corpus is too short for cross-hand trigram detection (`5/20` in `S2`, `9/20` in encrypted Celsus).
- **Yet a simple local non-message generator (`S1`) falls short:** across **Hand 2 ↔ Hand 3** (Section 29), both share **word families (`+6.7`, `p = 0.0025`)** and **specific pairs (`+3.5`, `p = 0.0005`)** reproduced by `0/24` non-message control texts (directionality `+1.7`, `p = 0.036`).
- **A neighbor rule without a message explains only part of it (Section 32, sealed):** taught on one hand which word families go together, `S1` matches the shared **families** (`122/200` texts reach the Voynich) but not the **specific pairs** (`0/200`, `+4.7` sd). A finer rule closes the gap only when made about twice as strong as each hand allows. This narrows the lead; it does not prove a message.
- **Physical gap widths on real Yale folios (`H12`):** preregistered replication on 12 new folios (`y|k` −0.63, `y|l` −0.32, `y|a` −0.23 vs. `y|o`), holding inside the central glyph band.
- **Line-as-a-unit cutoff (`H16`):** cross-word linking drops `1.41` (doubtful space) → `1.01` (line-interior) → `0.28` (drawing break) → **`0.01` (line break)**; rhymes drop `+24% → −19%` (A) and `+20% → −7%` (B), vs. continuous `+40%` in Latin.
- **Margin and block rules (`H5`, `H14`, `H15`):** `y-, t-` before `ch-/sh-` appear almost exclusively at page left margins (`×7–11.5` vs. `×0.6–0.7` in labels/drawings); `-m` ↔ `-ly/-ldy` tradeoff in Hand 2 (`19.3 + 0.2 = 19.5` vs. `7.7 + 11.8 = 19.5`); `e+d` acts as a switch between Currier A and B.
- **Stress tests against *Naibbe* (Greshko 2025):** neither the published version nor per-page-table variants simultaneously match local fingerprints, bigram order, and unseen-word prediction (`24.5` bits vs. `17.6` for the Pieces model).

## Highlighted Figures

| Physical Gaps at Yale | Line-Break Rhyme Cutoff | Hand 2 ↔ Hand 3 |
|---|---|---|
| ![Gaps by pair](figures/en_gaps_by_pair.png) | ![Rhymes across line breaks](figures/en_rhymes_linebreak.png) | ![Cross-hand pairs](figures/en_cross_hand.png) |

**Section 32: what a neighbor rule without a message can and cannot explain**

![Neighbor rule](figures/en_neighbor_rule.png)

## Repository Structure

| Path | Contents |
|---|---|
| `FINAL_SUMMARY.md` | Executive summary and `H1`–`H17` hypothesis table |
| `REPORT.md` | Full 32-section technical report and conclusion, in English |
| `figures/` | The 48 figures of the report, with English labels, plus 4 summary figures (`en_*.png`) |
| `protocols/` | English translations of the 24 preregistrations, protocols, and notes of Sections 8–31, plus the Section 32 protocol, written and sealed in English |
| `protocols/sealed-es/` | 47 original Spanish sealed files and `.sha256.txt` manifests *(preserved byte-for-byte so SHA-256 seals remain verifiable)* |
| `data/` | `ZL3b-n.txt` transliteration, control texts (Celsus, Pliny, 14th-c. cookbook, Project Gutenberg), Yale IDs, and `seccion13/` reference files; see [third-party notices](data/THIRD_PARTY_NOTICES.md) |
| `analysis/` | 247 study scripts and their `r1.txt`–`r187.txt` outputs *(preserved verbatim to avoid breaking internal paths or SHA-256 hashes)*; see the [guide to the code](analysis/README.md) |

> **Why original sealed files remain in Spanish alongside English versions:** every `.sha256.txt` file in `protocols/sealed-es/` seals the original byte contents of the Spanish protocols and of the scripts in `analysis/`. The English files in `protocols/` are translations and are not the sealed documents, except for Section 32, whose original is in English.

> **Yale high-resolution images (not redistributed here for size):** the 28 JPEG folios used in Sections 9–12, 16, and 30 are publicly accessible via Yale's IIIF API (`https://collections.library.yale.edu/iiif/2/<ID>/full/full/0/default.jpg`). Exact IDs are listed in `data/yale_ids.txt` and `protocols/section_30_phase1_design.md`.

> **Reproducibility:** check all seals with `python3 verify_seals.py` (168 match; `corre17.py` is the one known mismatch against the section 17 manifest). The scripts were written with Spanish folder names, so the repository includes the links `datos -> data` and `analisis -> analysis`; run scripts from inside `analysis/`. On Windows, clone with `git config --global core.symlinks true` (requires Developer Mode), or copy the two folders under the old names. `analysis/intermedios/` holds the four small pickle files that the main scripts load at import time; other intermediate files are not included and have to be regenerated by running the earlier scripts. Dependencies are listed in [`requirements.txt`](requirements.txt). The image scripts read the Yale folios from `~/Downloads/manuscrito voynich/imagenes/`.

> **Language:** the report, summary, figures and protocol translations are in English. Code, comments, file names, run outputs and the sealed originals are in Spanish, the working language of the study; the [guide to the code](analysis/README.md) has a glossary.

## Status

The study is complete through Section 32. `H7` (whether the text carries no message) remains open. A possible Section 33, testing plant features in the drawings against the text, is outlined at the end of Section 32 of the report and has not been started.

## Methodological Transparency

This study was executed in collaboration with AI systems (experimental design, Python implementation, statistical analysis, and writing) under human direction and review. Every finding explicitly distinguishes preregistered tests, exploratory analyses, self-corrections, and statistical power limits. **No decipherment of the manuscript is claimed.**

## Primary Sources

- **Images (MS 408):** Beinecke Rare Book & Manuscript Library, Yale — https://collections.library.yale.edu/catalog/2002046
- **Transliteration:** `ZL3b-n.txt` — https://www.voynich.nu/data/ZL3b-n.txt
- **Naibbe cipher:** Greshko, M. A. (2025), *Cryptologia*, https://doi.org/10.1080/01611194.2025.2566408 — https://github.com/greshko/naibbe-cipher
- **Self-citation generator:** Timm — https://github.com/TorstenTimm/SelfCitationTextgenerator
- **Medical / control texts:** Celsus (*De medicina*, PerseusDL), *Libro della cucina del sec. XIV* (Gutenberg 33954), and Project Gutenberg (218, 1000, 2000, 2383)

## License

Code: MIT. Report, summary and original figures: CC BY 4.0. See [LICENSE](LICENSE) and, for third-party material, [data/THIRD_PARTY_NOTICES.md](data/THIRD_PARTY_NOTICES.md).
