[Release note, 2026-12-14, added by the authors; the review text below is otherwise verbatim. `agy_reference/` and the file and column names cited below (a per-latitude 0 NM table, a PE module, an environment module) were the other team's (Antigravity's) working files, given to the referee and not redistributed here. The public record of that work is https://github.com/rpinho/mh370, study `studies/02_sofar_318s_deepdive` (`REPORT.md`, which also describes the source clamp, cited there as `model_b_pe.py:188`). Quoted code lines from the working files are replaced by a bracketed paraphrase.]

# Referee report, round 3 (blind, independent): MH370 7th-arc hydroacoustic blockage map (N×2D RAM PE)

## 1. Executive assessment

The revised claim is now a narrow, honest statement. In this model no arc cell is shadowed (M2 ≥ 20 dB) from both HA01 and HA08S. That statement is not robust to the model's own under-prediction on graded ridges. The model can therefore neither show nor exclude a dual-station shadow near 32°S. HA01 is open in the model. HA08S is open except near 39.25°S, which is a 2D upper bound.

I checked the following and found it sound.
- Every headline number I recomputed from `results/arc_v2.jsonl` matches the text.
- The break-even factors (×2.85 at 5 Hz, ×4.42 at 15 Hz) and the cell lists match.
- C0a reproduces exactly.
- Three arc cells reproduce exactly when I re-ran the code.
- The authors' dispute with R2 item 5 is correct.

Both R2 FATAL items are fixed:
- The scaling sensitivity is restated with break-even factors.
- README carries a "superseded" note on RESULT_BLIND.

What remains is wording and scope, not a wrong main claim. The result is weakly informative, because the controls leave the model unable to rule anything in or out on graded ridges. It is acceptable for release as a documented negative or methods result, provided the non-fatal fixes in section 3 are made. Item N1 matters most.

## 2. Audit

### (a) Pre-registration integrity
- The sequence FREEZE → A1 → A2 → A3 → A4 → arc run → RESULT_BLIND → COMPARISON is disclosed in the text and internally consistent. I cannot verify the git ordering, since the history is not in this copy.
- The label "author-recorded design freeze, git-timestamped, not externally registered" is accurate.
- The v1 → v2 change is a forking path. It is disclosed, and the choices were made on control-path diagnostics before any arc run. The ±40 km window, the 200 m to min(2000 m, floor − 50 m) band and the 5500 m flat reference are all free choices. The first dual-station break-even factor shows the headline depends on them.
- C3 and C4 are held out in the sense that they were not run before A3. C1 and C2 are correctly declared non-held-out.
- C4 is only half a test. The H08S side is a 14 m atoll sill, which is trivially blocked. Only the H08N-open side is informative.
- The A4 move of the C3 coordinate is legitimate. Kadri's point is inland, and the wreck site is 1,138 m deep in GMRT. It was done before the run. The failure is not coordinate-sensitive: the model gives >150 dB over a 25 m sill.
- Disclosure that C1/C2 were run once at the unconverged grid (A2) is adequate.

### (b) Physics and code
- **C0a:** I reproduced it. PE vs normal-mode RMS is 0.108 dB at 5 Hz and 0.084 dB at 15 Hz, identical to `c0a_result.json`.
- **Arc cells:** I re-ran three cells with the authors' `run2.py`.

  | Cell | Station | M2 at 5 Hz (dB) | M2 at 15 Hz (dB) | Matches arc_v2? |
  |---|---|---|---|---|
  | 39.25°S, 0 NM | HA08S | 33.8 | 30.8 | yes |
  | 32.25°S, −40 NM | HA01 | 9.9 | 11.0 | yes |
  | 25.0°S, 0 NM | HA01 | 0.4 | 0.4 | yes |

  This is the same code, so it checks reproducibility, not independence. My independent check of the code is C0a, a flat waveguide only.
- **Pyram usage** is sensible. The seabed is a single fluid layer, the grid is 0.025λ × 2λ, and earth-flattening is applied to c only. The depth of the seabed is not transformed, a negligible error.
- **Reciprocity** is fine. Stations sit 300–600 m above the GMRT seafloor (HA01 1046 m vs 1635 m, HA08S 1356 m vs 1685 m).
- **Gaps:**
  - There is no range-dependent analytic benchmark (wedge or seamount). The only range-dependent numerics check is grid halving, which gives up to 2.97 dB at a deep cell.
  - The seabed is fluid only, with no shear, and Kadri 2019 argues elasticity matters.
  - GMRT "low" at 30″ smooths crests. My check of `data/check` shows:

    | Feature | Full-resolution GMRT | 30″ value |
    |---|---|---|
    | Path sill near 32.2°S | 704 m | 981 m |
    | Path sill near 35.7°S | 834 m | ~905 m |
    | Bank box near 33.75°S, 82.95°E | shallowest point 224 m | 530–580 m along the crossing |

    For the bank, the 224 m point may be a different peak from the one the path crosses. Smoothing biases toward under-blocking, the same direction as C2 and C5. The text uses this only for AGY's sills, not as a limit of the lane's own result.
- The M2 band mismatch at crest cells is disclosed (+1 dB toward blocking).

### (c) Controls
- **Pass/fail computation:** I recomputed C2 from `controls/v2_out.jsonl`: M2 +3.9 dB at 5 Hz and +8.8 dB at 15 Hz. I recomputed C3 (>150 dB at H08S, with H08N also blocked) and C4 (H08N M2 1.1–3.7 dB). All are reported correctly.
- **v1 implementations:** the v1 check shows the two codes agree within 0.7 dB. The C2 sign flip comes from the reading range.
- **C1 north at 15°:** it is open in 2D (M2 5.9/9.7 and 7.4/10.0 dB) because the path passes 10 km east of the Diego Garcia rim. Even the trivial blocked set is not fully captured.
- **The reading "2D open verdicts are trustworthy, blocked verdicts are upper bounds" has been withdrawn in RESULT_R1, correctly.** Each side now has a counterexample:
  - C3 shows over-blocking.
  - C2 and C5 show under-blocking, so open verdicts are not safe either.

  The remaining wording is "HA01 open in this model". That is a lower bound on loss, not a trustworthy-open verdict.
- **Observation basis:** C2c is an ambiguous observation, and only C3 and C2b are real observations. The README sentence "two published computations and one observation point to under-blocking" slightly overstates C2c.

### (d) Numbers
I recomputed everything from `arc_v2.jsonl` (810 records, 0 errors, 405 cells).

| Quantity | Result | Matches text? |
|---|---|---|
| "Both stations" counts, M2/M1/v1, 5 and 15 Hz, thresholds 10–30 dB | Match the RESULT_R1 table exactly (e.g. v1 15 Hz: 165/60/7/1/0; M1 15 Hz: 183/30/0) | yes |
| HA01 M2 maximum | 9.9 dB (5 Hz), 10.96 dB (15 Hz) | yes ("≤ 11") |
| HA08S M2 below 10 dB | 94.3% (5 Hz), 96.5% (15 Hz) | yes |
| HA08S deep cells | 5 Hz: 39.25°S at −20/0/+20 NM (25.1/33.8/24.1 dB) plus 38.5°S +40 NM (20.08 dB, not called deep). 15 Hz: 39.25°S at −20/0 NM (24.4/30.8 dB) | yes |
| Break-even factors | ×2.846 at 5 Hz (32.25°S −40 NM); ×4.42 at 15 Hz (32.25°S −20 NM) | yes |
| Dual cells at ×5 | 3 at 5 Hz, 1 at 15 Hz, 1 four-way | yes |
| Dual cells at ×8 | 5 at 5 Hz, 3 at 15 Hz, 3 four-way | yes |
| Dual cells at ×2.5 | 0 | yes |

For COMPARISON I checked `agy_reference/arc_0nm_table.csv`: the 31.9°S local depth is 1119.7 m and equals both path minima, and the 32.0°S HA01 PE is 15.8/20.05 dB. Those match. My arc cells and sill depths match the quoted 931/1033/1203 m.

### (e) Interpretation
- "No cell shadowed from both stations" is correctly framed as model-bound.
  - **Scope limits** that the text states: 2D, 0.25° sampling, one arc definition, one season, fluid seabed.
  - **Understated:** the dual-station answer is within a factor of 2.85 of flipping, which the text now says. HA01's "open" verdict has the same sensitivity. At ×2.5, HA01 has 2 deep cells at 5 Hz (the authors' own table). The HA01 maximum of ~10 dB sits exactly at the ridge where the bias bites. The text says so for HA01's top values. It does not say that HA01 "open" is equally uncertain.
- The result says nothing about detection, and the text says so repeatedly.
- The ~30 dB surface-coupling penalty (M1 vs M2) is a model comparison, not a detection statement. It is correctly caveated.

### (f) COMPARISON.md
- **Source-clamp argument.** The code line [paraphrased at release: the source depth is limited to between 10 m and 20 m above the seafloor] is present in `model_b_pe.py`, and the 31.9°S depth fits it. The conclusion "mostly a source-on-crest effect" is a reasoned inference, flagged as the author's reading, and could not be re-run. AGY's own neighbours support it: 31.8°S gives HA08s 5.9 dB and 32.0°S gives HA08s 14.6 dB, so the 36/28 dB at 31.9°S is cell-specific.
- **32.0°S.** AGY's HA01 value of 15.8/20 dB is a path effect. The authors' own run at those coordinates gives 6.5/8.4 dB. Presenting this as a factor ~2 below AGY and consistent with the model's under-prediction is fair.
- **The 931 m dispute: the authors are right.** `run2.py` computes the sill only for r between 50 km and rc − 45 km. For 32.0°S 0 NM, `depth_cell` is 931 m and `sill_depth` is 1,173 m. My R2 item was wrong.
- **ETOPO1 vs GMRT.**
  - `data/check` confirms +82 m at 30.20°S 87.30°E in ETOPO1.
  - It confirms 25 ETOPO1 cells shallower than 300 m in that 0.4° × 0.4° box.
  - GMRT at full resolution has a minimum of 834 m there.
  - The 704 m figure at 32.2°S is also confirmed.

  The "ETOPO1 artefact" claim stands. GEBCO was not checked, as the text says.
- **Fairness.**
  - **Bottom-line overstatement.** The Bottom line says the two lanes "agree that HA01 has an open path from the whole southern arc". That contradicts the table, where AGY has HA01 34–41 dB at 31.8–32.2°S, and the text's own statement that this lane cannot exclude a 32.0°S HA01 effect. The agreement is on Fork A and Ulich/Bodin only. This should be fixed (N1).
  - **Opening sentence of the 32.0°S passage.** It is mild but reads as if the source-cell argument settles things.
  - **Fair otherwise.** The recommendation to AGY is reasonable.

### (g) Prior art
- My search found no published per-cell PE blockage map for this arc to HA01 and HA08S. Kadri 2024 (Sci. Rep. 14:10102) shows depth transects only, and the earlier Kadri papers focus on source localisation.
- Curtin CMST 2014-30 and ATSB App. H gave RAM along bearings to HA01.
- Pulli & Upton, Dall'Osto & Dahl 2014 (APL-UW) and CTBTO material were not retrieved, by me or by the authors.
- "Not new" is not claimed. "I don't know of one" is fair.

### (h) Release readiness
- The RESULT_BLIND superseded note, the replacement of "pre-registered" with "author-recorded design freeze", and the preserved old control files are all good.
- Remaining risks:
  - The Bottom line in COMPARISON (N1).
  - The README bullet "HA01 has an open path from the whole arc section" without the same bias caveat.
  - The "one observation" wording for C2c.
  - The 30″ smoothing bias is stated nowhere as a limit.
  - The `c2_c0b_result.json` `"pass": false` is explained in the README, which is fine.
  - Large BL numbers (up to 362 dB) are explained as absorbing-layer artefacts.

### (i) Round-2 fixes
- **R2 FATAL 1 (scaling): fixed.** The break-even table matches my recomputation. "Far from the threshold" and "survives" are gone, and the C2 5 Hz ratio of ~5 is listed.
- **R2 FATAL 2 (RESULT_BLIND superseded): fixed.** README names the unsupported statements.
- **C0a at the final grid: fixed.** I reproduced it.
- **C0b vs the 2 dB rule: fixed.** The 2.97 dB overrun is stated and the deep values are quoted ±3 dB.
- **v1 implementation check: fixed.** My reading of the log agrees: same code behaviour, different reading range.
- **Chunked fill: done.** I could not check the claimed byte-identity. `src/env.py` runs, with a harmless "Mean of empty slice" warning.
- **Prior art / Kadri 2024: adequate.**
- **Remaining over-implication of robustness:**
  - COMPARISON's Bottom line (N1).
  - README's HA01 bullet.

## 3. Required fixes

No FATAL items remain.

**Non-fatal**
- **N1.** Rewrite COMPARISON's Bottom line. Drop "agree that HA01 has an open path from the whole southern arc". Say the agreement covers Fork A and Ulich/Bodin only, and that AGY's HA01 value near 32.0°S is not excluded.
- **N2.** State in RESULT_R1 and README that HA01 "open" carries the same ridge-bias caveat. Give the ×2.5 count (2 deep HA01 cells at 5 Hz) next to the "open" claim.
- **N3.** Add the 30″ GMRT smoothing as a limit toward under-blocking. Give the full-resolution minima (704 vs 981 m at 32.2°S, 834 vs ~905 m at 35.7°S). If cheap, run the 32.0–32.25°S cells with a finer grid.
- **N4.** Soften the README phrase "two published computations and one observation point to under-blocking". C2c is ambiguous and should be labelled as such.
- **N5.** Say plainly that the numerics have no range-dependent analytic benchmark. Add a wedge or seamount check if feasible.
- **N6.** The Pulli & Upton and Dall'Osto searches are still open. Keep "I don't know of one" and do not tighten it.
- **N7.** Keep the "Zenodo description carries the superseded note" as stated.

## 4. Verdict

All R2 fatals are closed. No remaining statement is wrong in the main claim. The remaining fixes are wording and disclosure. The release is acceptable once N1 and N2 are made.

VERDICT: ACCEPT
