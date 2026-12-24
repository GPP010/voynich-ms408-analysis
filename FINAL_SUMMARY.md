# Final Summary — Voynich Manuscript (MS 408) Investigation

**Status:** Closed after **32 sections** of reproducible analysis (December 23–24, 2026).  
**Full technical report:** [REPORT.md](REPORT.md) (with all SHA-256 sealed preregistrations in `protocols/` and the figures in `figures/`).

---

## Executive Conclusion in Three Sentences

1. **No direct proof of a readable message (`H7` remains open):** no coarse correlation appears with the illustrations tested (Balneological water color `p = 0.88`, Zodiac ring `p = 0.086 / 0.26`, nymph headdress `p = 0.29`, running text of repeated Pharmaceutical ↔ Botanical plants `p = 0.98`), no directional bigram order survives removing split words (`−0.12` A, `−0.08` B, `−0.71` unused B), and the manuscript is too short to detect 3-word chaining across hands (`5/20` in `S2`, `9/20` in encrypted Celsus).
2. **Yet a simple local non-message generator (`S1`) does not explain everything either:** in the cross-hand test **Hand 2 ↔ Hand 3** (Section 29), both share **word families (`+6.7`, `p = 0.0025`)** and **specific pairs (`+3.5`, `p = 0.0005`)** that `0/24` non-message texts reproduce (directionality `+1.7`, `p = 0.036`, short of the strict cutoff). Giving `S1` a neighbor rule learned on one hand explains the families (`122/200` texts reach the Voynich) but **not the specific pairs (`0/200`)** (Section 32). That is a concrete gap, not proof of a message.
3. **The strongest contribution is the sealed map of mechanical and line-level rules:** physical inter-word gap measurements across 20 real Yale folios, distinct margin markers, line-break cutoffs for links and rhymes, short-range repetition at 1–2 words, and the `e+d` switch.

---

## 1. Established and Replicated Findings

| Finding | Main Evidence | Sections |
|---|---|---|
| **Not a letter-for-letter substitution** of Latin, Italian, Spanish, or Middle English | Validated on real control ciphers; in Voynich the key is unstable (1/18 Latin, 7/18 Italian) and fails the global test | 3, 4, 13 |
| **Initial `d-` of `daiin`/`aiin` depends on the preceding glyph** (like Italian `e/ed`, Latin `a/ab`) | Removes **46%** of uncertainty from the boundary glyph alone (vs. 42% Italian, 40% Latin; −2% random homophones) | 7 |
| **Physical space width depends on the following glyph** (`y|k` and `y|l` narrower than `y|o`) | **Preregistered replication** on 12 new Yale folios (`y|k` −0.63, `y|l` −0.32, `y|a` −0.23 vs. `y|o`), holding inside the central glyph band | 9–12 |
| **Spaces are non-random** (6–8% weak/doubtful) | Space predictability reaches 76–83%; intra-word vs. inter-word junctions resemble syllable-spaced Italian (0.60–0.69 vs. 0.50) more than normal prose (0.08–0.20) | 8, 10 |
| **The line acts as a self-contained unit** (links, near-repeats, and rhymes cut off across line breaks) | Link strength: `1.41` doubtful → `1.01` line-interior → `0.28` drawing → **`0.01` line break**; rhymes: `+24% → −19%` (A) and `+20% → −7%` (B), vs. continuous `+40%` in Latin | 22, 26, 28 |
| **Distinct margin and break rules** | `y-, t-` before `ch-/sh-` are almost exclusive to the page left margin (`×7–11.5` vs. `×0.6–0.7` in labels/drawings); `-m` dominates line ends (`19.3 + 0.2 = 19.5` vs. `7.7 + 11.8 = 19.5` with `-ly/-ldy` in Hand 2) | 18–22 |
| **Within-line linking weakens at wider gaps in B** | From `1.10/1.16` (narrow/medium) to `0.61` (very wide), 0/500 permutations; 6× indication that habitual pairs are written closer together rather than pure physical distance | 23–24 |
| **Shared word pairs across Hands 2 and 3** | Families **`+6.7` (`p = 0.0025`)** and specific pairs **`+3.5` (`p = 0.0005`)**; `0/24` non-message texts pass (`S1`, Timm, shuffled-line `S2`). Direction: `+1.7` (`p = 0.036`, below strict cutoff) | 29 |
| **A neighbor rule explains the shared families, not the shared pairs** | Sealed test: pairs `+4.7` sd above `S1` + simple rule, `0/200` texts; holds without any one sheet. A finer rule closes the gap only at about twice the strength seen inside each hand | 32 |
| **Section/block shifts occur in word pieces, not whole words** | In Currier A (`O–S`), even Botanical folios (`f87, f90, f96`) shift toward Pharmaceutical-like pieces and cut `d-` (×3); the bigram **`e+d`** acts as a switch between A and B | 14–18 |

---

## 2. Ruled Out or Heavily Weakened

- **B as a fixed word-for-word rewrite of A (`H3b`):** refuted for the rules tested (Section 6).
- **Randomly placed spaces (`H11`):** refuted (Section 8).
- **Vowelless Latin/Italian (40 variants):** none passes fingerprints 1, 2, and 4 (Section 13).
- **Pure syllables and independent-piece grille (including per-section tables):** discarded (Sections 13–14).
- **Published *Naibbe* cipher (Greshko 2025) and per-page-table variant:** fail margin/link rules, unseen-word prediction (`24.5` bits vs. `17.6` for Pieces), page clustering (fixed tables), and lack of bigram order (per-page tables) (Sections 13–14, 21, 25–26).
- **`-ol`/`-edy` as grammatical agreement (`H9`):** weakened; context tests and line-break rhyme cutoff oppose it (Sections 7, 18, 28).
- **Jar labels as uniquely specific names (`H6`):** weakened; no rarer than plant or Zodiac/Astronomy labels (Section 14).
- **Coarse correlation with tested illustrations:**
  - Running text of repeated Pharmaceutical ↔ Botanical plants: negative (`p = 0.98` firm pairs; `0.64` all) (Section 26).
  - Balneological water color (19 pages): **discarded** at the measured level (`p = 0.88`) (Section 30).
  - Zodiac inner vs. outer ring (293 labels): **discarded** at the measured level (`p = 0.086`; `0.26` matched by label length) (Section 30).
  - Nymph headdress (exploratory, 239 labels): no signal (`p = 0.29`) (Section 30).
- **3-word chaining from Hand 2 to Hand 3:** **not measurable** at Voynich length (`5/20` in `S2`, `9/20` in Naibbe-encrypted Celsus; would require >2× the text) (Section 31).

---

## 3. Final Status of Hypotheses (`H1`–`H17`)

| Status | Hypotheses |
|---|---|
| **High / confirmed** | `H1` (not simple substitution), `H8` (`d-` of `daiin` depends on preceding glyph), `H12` (space width depends on following glyph), `H16` (line acts as a unit in B; medium in A) |
| **Medium-high** | `H3` (A and B share one system), `H5` (`-m` as margin abbreviation), `H14` (`e+d` as switch), `H15` (margin rules), `H17` (weaker linking at wider gaps in B) |
| **Medium** | `H2` (each word encodes little information), `H4` (`p`/`f` on first line), `H10` (firm vs. weak spaces), `H13` (piece weights shift by quire block in A) |
| **Low / discarded** | `H3b` (B = fixed rewrite of A), `H6` (specific jar labels), `H9` (grammatical `-ol`/`-edy`), `H11` (random spaces) |
| **Open** | **`H7` (whether the text carries a readable message)** |

---

## 4. Key Figures at a Glance

- Physical spaces at Yale: [huecos_por_pareja.png](figures/huecos_por_pareja.png) · [contrastes_letra_siguiente.png](figures/contrastes_letra_siguiente.png) · [mapa_y_letra_siguiente.png](figures/mapa_y_letra_siguiente.png)
- Blocks `A–G`, `O–S`, `B`, and `e+d`: [deriva_o_salto.png](figures/deriva_o_salto.png) · [piezas_o_palabras_15.png](figures/piezas_o_palabras_15.png) · [escala_ab.png](figures/escala_ab.png) · [escala_habitos.png](figures/escala_habitos.png)
- Margins and line breaks: [regla_cierre.png](figures/regla_cierre.png) · [margen_y_dibujo.png](figures/margen_y_dibujo.png) · [zonas_virgenes.png](figures/zonas_virgenes.png) · [enlace_renglones.png](figures/enlace_renglones.png) · [rimas_salto.png](figures/rimas_salto.png)
- Long range, unseen words, and `S1`/`S2` duel: [palabras_nuevas.png](figures/palabras_nuevas.png) · [mapa_largo_alcance.png](figures/mapa_largo_alcance.png) · [orden_parejas.png](figures/orden_parejas.png) · [pico_desglose.png](figures/pico_desglose.png) · [duelo_mapa.png](figures/duelo_mapa.png) · [pregunta_sin_parecido.png](figures/pregunta_sin_parecido.png)
- Cross-hand pairs, illustrations, and trigram power: [manos_cruzadas.png](figures/manos_cruzadas.png) · [texto_y_dibujos.png](figures/texto_y_dibujos.png) · [tres_palabras.png](figures/tres_palabras.png) · [en_neighbor_rule.png](figures/en_neighbor_rule.png)

---

## 5. How to Resume Later

1. **Section 33 (recommended, designed at the end of Section 32):** plant morphology in 104 herbal pages (flower color, root type, leaf margin), labeled blind and compared with the vocabulary of each page. Simulated power: 99% if 8% of the words depend on a feature that splits the pages in half.
2. **Other new fronts:**
   - **Other language families:** agglutinative (Turkish, Hungarian, Finnish), Semitic (Hebrew, Arabic), or Slavic, reusing the project's clean filters.
   - **Other historical systems:** medieval shorthand (Tironian notes), non-Naibbe syllabic ciphers, and cosmological diagrams/rosettes.
   - **Computer vision across all 200+ Yale folios:** erasures, corrections, ink shifts, and scribal copying errors.
3. **External peer review:** share in specialized forums (e.g., *voynich.ninja*) to check which findings (especially band-measured Yale gaps, the `-m`/`-ly/-ldy` tradeoff, line-break rhyme cutoffs, and *Naibbe* 2025 stress tests) are novel in the literature.
