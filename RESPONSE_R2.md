# Response to referee R2

The report is in `referee/R2_REFEREE_REPORT.md` (verdict REVISE, two fatal items). The revised claim is still
`RESULT_R1.md`, now edited for R2. `RESULT_BLIND.md` is unchanged. No arc cell was re-run. The only new model runs
are C0a at the final grid, the v1 implementation check, and one post-hoc point at AGY's 32.0°S coordinates.

1. **FATAL: scaling sensitivity.** Agree. I reproduced your break-even factors from `results/arc_v2.jsonl`
   (`results/scaling_breakeven.txt`): ×2.85 at 5 Hz (32.25°S −40 NM) and ×4.42 at 15 Hz (32.25°S −20 NM). At ×5 there
   are 3 dual cells at 5 Hz, 1 at 15 Hz and 1 on the four-way AND; at ×8, 5, 3 and 3. Every one is at 32.0–32.25°S.
   - RESULT_R1 "Answer" now says the dual-station result is a statement about this model, is not robust to the
     graded-ridge bias, and that the model cannot exclude a dual-station shadow near 32°S.
   - A new "Scaling sensitivity" subsection gives the table and the benchmark ratios, including C2 at 5 Hz (~5.1),
     and calls the uniform multiplier a crude sensitivity, not a correction.
   - "far from the threshold" and "survives" are gone.
   - The ×2.5 deep counts are now per frequency: HA01 2 (5 Hz) and 1 (15 Hz), HA08S 36 and 26 (2 and 42 at either
     frequency).
   - README and COMPARISON carry the same change. COMPARISON's headline row now reads "not reproduced in my model;
     not excluded", and its bottom line says the lane neither confirms nor excludes a dual-station blackout near 32°S.
2. **FATAL: RESULT_BLIND superseded.** Done. A note at the top of README says RESULT_BLIND is superseded by RESULT_R1
   and names the unsupported statements. The Zenodo description will carry the same note.
3. **C0a at the final grid.** Done. 0.11/0.08 dB RMS; TL at 100 km 104.59/96.68 dB, matching your re-run.
   `controls/c0a_result.json` is the new run. The pre-A2 file is kept as `controls/c0a_result_pregrid_A2.json`.
4. **Arc-cell C0b vs the 2 dB rule.** Done. The control table says 2.97 dB exceeds the 2 dB part of the rule, and the
   39.25°S deep values are quoted ±3 dB.
5. **COMPARISON at 32.0°S and the clamp.** Done, with two post-hoc checks.
   - The clamp: with AGY's own environment code and WOA18 file, the axis at 31.9°S is 1,125 m. The clamp binds by
     25 m, and their source sits 20 m above the crest seabed.
   - At 32.0°S: one correction to your item. On my arc, 931 m at 32.0°S 0 NM is the source cell's own depth (its
     HA01 path minimum is 1,173 m), so it is not a comparable sill. Instead I ran my model at AGY's exact 32.0°S
     coordinates (`comparison/agy_32p0_v2.jsonl`). The GMRT path minimum is 1,073 m at 33.12°S 101.30°E, and HA01
     M2 is 6.5/8.4 dB against AGY's 15.8/20.1 dB. COMPARISON now says this is a path effect, not a source effect, and
     that the factor of ~2 matches my model's under-prediction in C2 (15 Hz) and C5.
6. **Two v1 implementations.** Settled (`controls/v1_impl_check.py`, `.json`). Both codes were run on the same
   paths and read at both ranges, and they agree within 0.7 dB per bearing. The 302.36° − 301.6° TL difference is
   +10.8/+10.6 dB (old/new code) at crest+300 km and −6.9/−7.5 dB at 6,500 km at 5 Hz. At 15 Hz it is −10.8/−10.1 dB
   and −9.8/−9.7 dB. The disagreement was the reading range (and TL vs BL), not the code.
7. **Chunked mosaic fill.** Done in `src/env.py` (512-row chunks). Rebuilt the Atlantic mosaic with it: byte-identical
   to the saved one.
8. **Prior art.** Kadri 2024 full text read after R2 via Europe PMC (PMC11065988). It shows depth transects only
   (Fig. 15) and computes no transmission loss. It says the H01W transect has no bathymetric irregularities and the
   H08S path has a barrier halfway, like the Rio Grande Rise on the ARA San Juan path. It also says Yemenia 626 was
   recorded at H08S and H08N, which supports C3's observation. Pulli & Upton and Dall'Osto (including Dall'Osto &
   Dahl 2014, an APL-UW report cited by Kadri) are still not retrieved. No "first" language is used anywhere.

Also changed, not asked for: "pre-registered" is replaced by "author-recorded design freeze (git-timestamped, not
externally registered)" in README, and "frozen" in RESULT_R1's C5 row and RESPONSE_R1 item 5, because the freeze is the authors' own record.
