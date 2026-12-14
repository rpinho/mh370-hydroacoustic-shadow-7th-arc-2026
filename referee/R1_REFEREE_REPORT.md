[Release note, 2026-12-14, added by the authors; the review text below is otherwise verbatim. `agy_reference/` and the file and column names cited below (a per-latitude 0 NM table, a PE module, an environment module) were the other team's (Antigravity's) working files, given to the referee and not redistributed here. The public record of that work is https://github.com/rpinho/mh370, study `studies/02_sofar_318s_deepdive` (`REPORT.md`, which also describes the source clamp, cited there as `model_b_pe.py:188`). Quoted code lines from the working files are replaced by a bracketed paraphrase.]

# Referee report: "Where along MH370's 7th arc would bathymetry block a surface-impact sound from HA01 and HA08S?" (Claude lane `mh370_hydro_shadow_1214`)

Blind referee, working only in this directory. Scratch files are in `_referee_audit/`. The authors' git history is not in this copy, so none of the quoted commit hashes could be checked.

## 1. Executive assessment

The work is careful, transparent and mostly honest. It reports its own control failures, and the pre-registration ledger (FREEZE, then A1–A4) is unusually candid. The code is clean and deterministic. I reproduced the C0a Pekeris check with an independent mode sum, and I reproduced six arc cells bit-for-bit with the authors' code.

Every number in RESULT_BLIND.md that I checked against `arc_v2.jsonl` is correct. So are the COMPARISON.md numbers, with two small exceptions listed under (f).

The core numerical finding stands as a statement about this 2D PE model: no cell has BL ≥ 15 dB at both stations on all four station × frequency combinations, and HA01's M2 maximum is 11 dB.

The interpretation is stronger than the evidence, in four ways:

1. **The claim "the model's errors run toward too much blocking" is not supported.** Two controls point the other way. C2, the only graded ridge test, under-predicts the published ~20 dB (M2 +3.9 / +8.8 dB). C2c, the Dec-2001 aftershocks, are "open" in the model, but the published observation suggests partial blockage by Broken Ridge. The model's convergence and metric noise are also several dB, as I show below.
2. **The controls that "pass" for blocking are trivial.** C4 and C1-north are land or atoll sills of 5–14 m, which any code that sets land to 5 m of water will block. No control validates a graded 500–1,500 m sill verdict, which is exactly the regime of the 39.25°S feature and of the Broken Ridge crossings.
3. **C0b was never run on an informative arc path under the v2 metric.** The v2 C0b has two paths: one is saturated at 300+ dB, and the third path failed with a NaN. On the real deep arc cells, halving the grid changes M2 by up to 3.0 dB. That exceeds the authors' own 2 dB convergence rule, although the class does not change.
4. **The headline "no cell … at any threshold from 15 to 30 dB … on the v1 metric" depends on a 4-way AND definition.** At 15 Hz alone on v1, 60 cells have both stations ≥ 15 dB, 7 cells have both ≥ 20 dB, and 1 cell has both ≥ 25 dB. This is not reported.

None of these changes the conclusion that no robust "shadow" is established. They do weaken the positive-sounding statement that the "open" calls are the robust part. I recommend **REVISE**: reword and add disclosures. No re-run of the arc is required. I recommend a modest set of extra controls and convergence checks.

## 2. Detailed audit

### (a) Pre-registration integrity

- **Sequence.** The FREEZE → A1 → A2 → A3 → A4 → arc run → RESULT_BLIND → COMPARISON order is internally consistent. A2 and A3 each disclose that earlier controls had been seen: "C1 and C2 had already been run at the unconverged grid", and the v1 control failures.
  - A4 says it was written before C3. `controls/v2_jobs.json` carries the A4 wreck coordinates (−11.3164, 43.3269), which is consistent.
  - I cannot verify the commit times. The ordering relies on authors' claims, and the git history was withheld.
- **Rule relaxation after failure (A2).** C0b failed as frozen. `c2_c0b_result.json` still says `"pass": false`, with the 5 Hz class flip 10.28→9.43. The authors then "clarified" the pass rule so that it passes. This is disclosed, and the flip is real noise on a value sitting on the threshold. It is still a post-hoc relaxation, and the result file says FAIL. The report should say "passed under a rule clarified after the failure".
- **v1 → v2 as a forking-paths problem.**
  - The change was made after seeing v1 fail C1 and C2 and after a diagnostic on the C2 bearings (`diag_window.py`). The diagnostic showed ±5 km ripple of 2.4–2.7 dB std and jumps of up to 15 dB.
  - v2 is therefore partly tuned to the control paths. The authors acknowledge this: "C1/C2 are not held out under v2".
  - The change itself is physically well motivated, since the near-surface ±5 km window is dominated by convergence-zone ripple. The v1-versus-v2 comparison at the same cells is a useful sensitivity.
  - The risk is not that M2 was chosen to produce a result. M2 was chosen before the arc was run, and it gives the most "open" answer. The risk is that three metrics are reported. M1/v1 give very different pictures: 45–80% of cells are not "open" at 15 Hz.
  - A reader who wants a shadow can find one in v1/M1 at 15 Hz. The write-up chooses M2 as "primary" for "blocked by bathymetry". That choice is defensible, but it should be flagged as a metric choice that decides the headline.
- **Are C3 and C4 held out?**
  - C3 (Yemenia) is genuinely held out. Its outcome was not known, and it failed.
  - C4 is only weakly held out. The authors already knew from C1 (v1 results) that a path through Diego Garcia land is blocked at 300+ dB. C4 can only pass if the model blocks a path over land or an atoll that is 5–14 m deep (`C4_300_HA08S sill = 14 m`). BL = 145–362 dB is a numerical floor, not a physical result. Its H08N half is informative (M2 1.1–3.7 dB). I rate C4 as a weak control, not a "PASS" of equal weight to C3.
- **A4 coordinate change.** Legitimate. The Kadri 2024 point is inland on GMRT, and the change was made before C3 ran. Two caveats:
  - The new site is a wreck position that the authors took from Wikipedia and ASN. The 2D path sill is 25 m (Saya de Malha) at H08S and 5 m, i.e. land, at H08N.
  - The positive control itself is a single paper's reading of an HA08 detection of an aircraft crash. It is not an independently confirmed observation.

### (b) Physics and code

- **pyram usage is correct.**
  - Seabed parameters: `z_sb = [0]` becomes `[z_ss[-1]]` in `PyRAM.setup`. The seabed is then a homogeneous fluid half-space below the local bathymetry, with cb/ρ/α as intended. The `+=` mutates the array in place, but it is created fresh per call.
  - `c0 = 1500` is fixed and np = 8; my cross-check with np = 6 agrees to within 0.1 dB.
  - The absorbing layer is 20λ below the deepest SSP point (9,500 m), which is fine.
  - The source is not buried: GMRT depth at H01W2 is 1,635 m (station 1,046 m) and at H08S2 it is 1,685 m (1,356 m).
- **Earth flattening.** The sound speed gets (1 + z/R). Bathymetry depth is not transformed (ΔH ≈ z²/2R ≈ 0.04–0.1%), which is negligible.
- **Reciprocity.** Valid in principle. The M2 reading, "sound already in the channel at the cell reaches the hydrophone", answers path blockage only. It says nothing about injecting surface-impact energy into the channel at the cell. That is M1, which is noisy and of marginal reliability (see (e)).
- **Band mismatch in M2 (minor).**
  - In `metric()` the flat reference uses a 200–2,000 m band, but the real run uses 200–min(2000, seafloor−50) at shallow cells. I re-ran three crest cells with the real mask applied to the flat field.
  - BL_M2 drops by 1.0–1.3 dB: HA01 32.25°S −40 NM at 15 Hz goes 10.96→9.94, and at 5 Hz 9.92→8.64. This is an artefact that biases toward more blocking at crest cells. It is small, but it affects the "HA01 max 11 dB" statement.
- **C0a reproduced.**
  - My independent mode sum uses a different root finder, quadrature normalisation and ~20,000 points.
  - Against pyram at the authors' grid, the unsmoothed intensity profile 20–200 km has RMS 0.53 dB (5 Hz) and 1.64 dB (15 Hz), with a mean offset ≈ 0.02 dB. Maximum excursions are 6.6 / 18.5 dB at interference nulls.
  - TL at 100 km: 103.18 vs 103.21 dB (5 Hz) and 99.83 vs 99.48 dB (15 Hz). The authors' 0.13 / 0.25 dB figures rest on ±5 km smoothing, so they flatter the agreement. C0a passes either way.
  - C0a is a flat-bottom, range-independent test. It does not test the sloping-bottom or sill handling, which is what the claim depends on. An ASA wedge or seamount benchmark is missing.
- **Arc cells reproduced.**
  - HA08S 39.25°S 0 NM: BL_M2 33.81 (5 Hz) and 30.79 (15 Hz), exactly as stored.
  - HA01 32.25°S −40 NM: 9.92 / 10.96.
  - HA01 32.0°S 0 NM and 34.5°S 0 NM also match.
  - That confirms determinism, not independence, because I used the authors' code.
- **Convergence on arc cells (not tested by the authors).** I ran the half grid (dz = 0.0125λ, dr = 1λ) and np = 6 on ten arc cells:
  - HA08S 39.25°S 0 NM: 5 Hz M2 33.81→30.85 (−2.96), 15 Hz 30.79→28.92 (−1.87).
  - HA08S 39.25°S −20 NM, 5 Hz: 25.1→23.7. HA08S 39.25°S +20 NM, 15 Hz: 18.78→18.57.
  - HA08S 38.5°S +40 NM, 5 Hz: 20.08→20.07.
  - HA08S 35.5°S 0 NM: 15.2→14.4. HA01 32.25°S −40 NM: 9.92→9.67 and 10.96→11.07.
  - np = 6 changes nothing (≤ 0.1 dB).
  - So the deep cells do not meet the authors' own ≤ 2 dB rule at 5 Hz (−2.96 dB). The classes survive, because the cells sit well above 20 dB. The "20.1 dB" at 38.5°S +40 NM is above threshold only by 0.1 dB and should not be cited as "deep".
- **v1 implemented twice.**
  - The v1 diff for C2 (302.36° minus 301.6°) is +10.8 / −10.8 dB in `run.py`/`c2_c0b.py` (1 m depth grid).
  - The same "v1" in `run2.py` (5–7.5 m output grid) gives −12.2 / −8.3 dB.
  - So the "frozen v1" metric differs by more than 20 dB between two implementations for the same path pair. This demonstrates that v1 is noise-dominated. It is another reason to treat v1 and M1 verdicts as non-informative, not as a candid second metric.

### (c) Controls

| Control | Authors | My check |
|---|---|---|
| C0a | PASS 0.13 / 0.25 dB | Reproduced independently (see (b)) |
| C0b v1 | PASS after rule clarification | The stored `c2_c0b_result.json` says FAIL under the original rule (one class flip). |
| C0b v2 | "PASS on 2 paths ≤ 0.1 dB; Dec-2001 left the mosaic" | Of the two paths run, `C0b_H08S_north1300` is saturated at ≈300 dB, so it tests nothing. Only the H01W 302.36° path is informative (ΔM2 = 0.09 / 0.05). The third path errored out with NaN, even though A2 said the tiles had been added. The control was never run on a deep arc cell. |
| C1 | v1 FAIL, M2 open set < 0 dB | Numbers match. Under M2 the north set is 4/6, because the 15° bearings (sill 1,426 m) give 5.9–10 dB. In 2D that path passes east of the atoll. It is plain that the model cannot reproduce a graded sill (1.4 km) shadow, whichever way the truth label is set. |
| C2 | FAIL; M2 +3.9 / +8.8 dB | Numbers match. A second ambiguity: the source text quoted is Curtin's "reduces the transmission loss by 20 dB". Read literally, this is a decrease of TL (a sign opposite to the authors' reading). The authors read it as "costs ~20 dB" without noting the ambiguity. Either way, C2 cannot support the model. |
| C3 | FAIL, BL > 150 dB | Correct: sill 25 m (Saya de Malha) at H08S, and the H08N path also hits 5 m (land). It is a total 2D block, so it measures the failure of 2D for this geometry (3D bypass), not the accuracy of a graded sill. |
| C4 | PASS | The H08S block is land/atoll (sill 14 m, trivially blocked). The H08N half is a real test (1.1–3.7 dB). |
| C2b | consistent | The Carlsberg HA08S block is a 5 m sill, trivial. HA01 M2 2.6 / 1.0 dB. |
| C2c | v1 4.7 / 7.3 dB open | The model finds no Broken Ridge shadow although the published observation suggests partial blockage. It is an under-blocking case. This is not noted in "model errors run toward too much blocking". |

Is "2D open verdicts are trustworthy, 2D blocked verdicts are upper bounds" justified? Only partly.

- **For blocked verdicts as upper bounds:** C3 shows that a total 2D block can be filled in 3D. That is one failure with a 25 m / 5 m sill.
- **That does not generalise to a graded sill.** The 39.25°S feature (≈ 530–580 m sill) is a different regime. 3D bypass of a 500 m shoal at 5–15 Hz is plausible but untested. AGY's own 3D bypass halves it (29.5→12.4 dB), which supports the authors, but those are post-hoc model results from another team.
- **For open verdicts being robust:**
  - Supporting: C1 open set (all M2 < 0 dB), C4-H08N, C2b-HA01.
  - Against: C2 and C2c under-block. v1/M1 noise is ±10 dB. The two implementations of v1 differ by more than 20 dB at the same cell pair. Convergence is ±3 dB at deep cells.
  - The more defensible statement is "open calls are consistent with all the available controls, including two where the model under-predicts a published or implied blockage".
- **Controls available but not used.** ARA San Juan / Rio Grande Rise (~20 dB; Dall'Osto 2019, cited in the authors' own STATION_FACTS) and Sriwijaya/Lion Air/AirAsia at HA01/H08S. Either would test a graded sill. These should be run, or their omission justified.

### (d) Numbers

I recomputed everything from `arc_v2.jsonl` (810 records, no errors, no duplicates).

- **Table.** Every table entry matches: deep and open percentages and the medians. For example, M2 HA08S open 94.3 / 96.5% (rounded 94 / 97), M1 HA08S 15 Hz deep 10.6%, v1 HA08S 15 Hz deep 17.3%, M1 HA01 5 Hz open 91.9%.
- **HA08S deep M2 list.** Matches: 39.25°S −20 / 0 / +20 NM at 5 Hz (25.1 / 33.8 / 24.1), and at 15 Hz −20 / 0 (24.4 / 30.8) with +20 at 18.8. Also 38.5°S +40 NM at 5 Hz (20.1).
- **HA01.** Maximum M2 is 11.0 dB (32.25°S −40 NM, 15 Hz). The maximum 5 Hz is 9.9 dB.
- **Counts "both stations".** 0 cells at 15, 20, 25, 30 dB on all metrics under the four-way AND. At 10 dB: v1 15 cells, M1 1 cell, M2 0. These match.
- **Per-frequency, not reported (and not 0).**

| Metric, f | both ≥ 10 | both ≥ 15 | both ≥ 20 | both ≥ 25 | both ≥ 30 |
|---|---|---|---|---|---|
| v1, 15 Hz | 165 | 60 | 7 | 1 | 0 |
| v1, 5 Hz | 34 | 1 | 0 | 0 | 0 |
| M1, 15 Hz | 183 | 30 | 0 | 0 | 0 |
| M2, either | 0 | 0 | 0 | 0 | 0 |

  - The seven v1 15 Hz cells with both ≥ 20 dB are at 29.25°S +20, 26.25°S +40, 26.0°S 0, 21.75°S −40, 21.5°S −20, 21.0°S −40 and 20.75°S −40.
  - The FREEZE says "reported also per frequency", but RESULT_BLIND does not do so.
- **Seabed and station sensitivities.** I did not recompute these from `sens_v2.jsonl`. They are plausible.
- **Corrections.**
  - "Median TL ≈ 131 dB (M1) and ≈ 100–104 dB (M2)": plausible, not recomputed.
  - STATUS.md is stale: it says the run is "running, 3 procs" and "Not read yet". It should be updated or dropped.

### (e) Interpretation

- "No cell shadowed from both stations": correctly stated as 2D, M2, 4-way AND, 0.25° × 5 offsets, one season, one arc definition. But:
  - **The bound is incomplete.** Each of these is only listed as a limitation. None is bounded quantitatively: horizontal refraction, out-of-plane scattering that adds loss, the 0.25° sampling against crest features of ~30 km, and the arc offset.
  - **Arc offset.** The authors' arc and AGY's differ by 77 km at 20°S (about the ±40 NM window), though 1.5 km at 35.7°S. The ±40 NM offsets cover most of this.
  - **Single WOA decadal 1° climatology, one seabed** (basalt sensitivity done; agreement 99.6% for M2).
  - **No frequency below 5 Hz or above 15 Hz.**
- **Understated:** HA01 M1 at 15 Hz reaches 21.8 dB in the 30.75–31.25°S region (5 cells), and HA08S M1/v1 at 15 Hz is partial or deep for ~80% of cells (median 14 dB). The text calls this "coupling" and moves on. For the stated question, "a surface impact is not coupled well into the channel, and that varies by 10 dB at metric noise level" is as important a result as the blockage map.
- **Overstated:**
  - "Where the 2D model says open, it agrees with every observation available". There are two under-blocking controls, C2 and C2c.
  - "The model's errors run toward too much blocking" is not demonstrated.
  - "A sound that reached the sound channel anywhere on this arc section had an open 2D path to HA01". This is acceptable only with M2 ≤ 11 dB and the model-failure caveats attached.
- **Detection.** The text correctly avoids detection claims, noting the airgun interference at HA08S on 8 Mar 2014, and absolute levels are labelled context only. The absolute TL values (131–135 dB) are shown without a noise or source level, and that is fine.

### (f) COMPARISON.md

- **Source-clamp argument.** Correct and verified. In `agy_reference/arc_0nm_table.csv` at 31.9°S, `local_depth_m = HA01_min_depth_m = HA08s_min_depth_m = 1119.7`. `model_b_pe.py` clips the source depth to `depth_m[0] − 20`. AGY's surface run to HA08s is 3.74 dB.
  - **Selective quoting.** AGY's own surface-source run to HA01 at 31.9°S is 19.4 dB, and 30.7 dB at 32.0°S. COMPARISON.md quotes only the HA08s surface run that supports the argument. The HA01 surface values should be cited, with the explanation that they are surface-coupling effects and not path blockage.
  - The sentence "That is a statement about the source location, not a path" is a reasonable reading. It is not proven, because I could not re-run AGY's model.
- **Arc offsets.** The numbers reproduce: 84 / 22 / 1.5 / 31 km. Those are longitude differences converted to km, not perpendicular distances. The nearest-distance values are 78 / 17 / 1.5 / 17 km. COMPARISON should say "east-west".
- **ETOPO1 versus GMRT.**
  - GMRT 30″ at 30.22°S 87.27°E: 905 m. The 2″ boxes give minima of 842 and 834 m. These match.
  - The stated "ETOPO1 231 m" is not reproducible from `data/check/etopo1_1min_sub.nc`. I find a cell at +82 m (above sea level!) at 30.20°S 87.30°E, and a path minimum of ~150 m along the 35.7°S → HA08S geodesic.
  - An ETOPO1 cell above sea level on a ridge in mid-ocean is an obvious artefact. COMPARISON.md should say so, since that supports the authors' argument more strongly than "231 m".
  - The 32.2°S sill (ETOPO1 503 vs GMRT 981 m) and the 33.75°S bank (ETOPO1 485–596 vs GMRT 547–575) were not re-derived, though the GMRT 224 m min in `hi_33_83.nc` matches.
- **At AGY's own coordinates.** Reproduced from `agy_targets_v2.jsonl`: HA01 M2 6.7 / 4.1, M1 2.6 / 4.0; HA08S M2 4.4 / 1.4; 32.2°S HA08S M2 15.6 / 7.4; 35.7°S M2 5.7 / 9.6. All match.
- **Fairness.**
  - The tone is largely fair. "Not supported" is applied to AGY's headline claims while the authors' own 2D shadow is likewise "an upper bound". The comparison is clear that the checks are post hoc.
  - But the comparison calls AGY's controls "mostly synthetic", while this lane's controls are also mostly trivial land blocks plus a 2D failure, and the 31.8–32.2°S "blackout" rebuttal rests on a model that fails C2 by 10–20 dB. The authors' model cannot reproduce a ridge effect that the very same Curtin literature reports, so it is not obviously the better arbiter of whether a Broken Ridge shadow exists.
  - The recommendation to AGY to "drop 'blackout' language" is reasonable, but the text should state that the two models disagree and that this lane's model under-predicts the published ridge effect.

### (g) Prior art

- **Limits.** The web search tools returned little. The PMC page for Kadri 2024 was not retrievable (a reCAPTCHA page). I rely on the authors' STATION_FACTS and on search snippets, which I could not independently confirm.
- **What exists.**
  - Curtin CMST 2014-30 (ATSB App. H) runs RAMGeo PE TL along bearings to HA01, including the Chagos–Laccadive Ridge effect.
  - Kadri 2024, Sci. Rep. 14:10102, has a "Transmission losses due to changing bathymetry" section with transects from the 7th arc to H01W/H08S. These show no irregularity to H01W and a "large barrier half way" to H08S.
  - Dall'Osto's work on H08 blockage (APL-UW 2014, SnT 2017) and Pulli & Upton's blockage maps are cited but not retrieved.
- **Is it fair to call it new?**
  - A published per-latitude 2D PE blockage map for the 7th arc to both stations does not appear in what I could find, and the authors say they found none.
  - It is not demonstrated that none exists, so "first" claims must be avoided. Pulli & Upton / CTBTO blockage maps and Dall'Osto should be retrieved and compared.
  - Kadri 2024's qualitative "barrier half way to H08S" fits the model's partial ridge crossings and M2 median ≈ 1 dB. This should be discussed.
  - The authors present this as new only implicitly. The release text should claim "a reproducible N×2D PE map", not "the first".

### (h) Release readiness

- The repo lacks a README (STATUS.md is stale), a licence, and a data-provenance note for GMRT and WOA. The ~1 minute auto-build of the mosaic runs ~2+ GB in `env.py`; on my machine I had to chunk its NaN-fill step to stay under 2 GB.
- `controls/c2_c0b_result.json` says `"pass": false` for C0b and C2. This is fine if explained, but unexplained in the repo it could be read as a contradiction with "C0b PASS".
- There are NaN-error records in `v2_out.jsonl` and `v2_c0b_*.jsonl` (C2c, Dec-2001). The text discloses "left the mosaic" but should also say C0b-v2 then covers only one non-saturated path.
- The BL values of 300+ dB in the control outputs are numerical floors. Never report them as physical. `analyze.py` has a CAP = 200 comment, but the controls tables do not.
- The map figure (`arc_bl_map.png`) shows v1 and M2 only, not M1.
- The commit hashes in FREEZE.md/RESULT_BLIND.md should be verifiable in the released repo. Otherwise the pre-registration claim cannot be audited.

## 3. Required fixes

1. **FATAL for release (wording).** Remove or rewrite "The open calls are the robust part … because the model's errors run toward too much blocking" and "agrees with every observation available". Replace with a statement consistent with C2 and C2c (the model under-predicts a published 20 dB ridge effect and has no Broken Ridge shadow in the Dec-2001 case), or add evidence. The pre-release text must not tell readers that 2D-open verdicts are validated by controls that include under-blocking failures.
2. **FATAL for release (disclosure).** State in RESULT_BLIND that the blocked-side controls that pass (C4-H08S, C1-north, C2b-H08S) are land/atoll total blocks (sills 5–14 m) and test nothing about graded sills. Report that no graded-sill (500–1,500 m) verdict is validated.
3. **NON-FATAL, but needed before citing the 39.25°S feature.** Run C0b on real deep arc cells (at least HA08S 39.25°S −20 / 0 / +20 NM at 5 and 15 Hz) and report the 2–3 dB grid sensitivity. Do not describe 38.5°S +40 NM (20.1 dB) as "deep".
4. **NON-FATAL.** Report the per-frequency "both stations" counts (v1 15 Hz: 60 / 7 / 1 at 15 / 20 / 25 dB; M1 15 Hz: 183 / 30 at 10 / 15 dB). Qualify "any threshold 15–30 dB, every metric" as "all four station × frequency combinations".
5. **NON-FATAL.** Add at least one graded-sill control run before release. Candidates: ARA San Juan with the Rio Grande Rise (~20 dB), or Sriwijaya / Lion Air at HA01/H08S. Report the outcome whichever way it comes out.
6. **NON-FATAL.** Disclose that C2's source phrase ("reduces the transmission loss by 20 dB") is ambiguous, and that the sign interpretation was the authors' choice. Disclose that C0b "PASS" is under a rule clarified after the failure.
7. **NON-FATAL.** Disclose that v1 is implemented in two code paths (`run.py` and `run2.py`) that give different C2 numbers (+10.8/−10.8 vs −12.2/−8.3 dB), and say what this implies about v1/M1 noise.
8. **NON-FATAL.** Fix the M2 band mismatch (use the same real-bathymetry mask for the flat reference), or state the 1–1.3 dB bias at crest cells.
9. **NON-FATAL.** COMPARISON.md:
   - Cite AGY's surface-source HA01 values at 31.9–32.0°S (19.4, 30.7 dB).
   - Say "east–west" for the arc offsets (or give the perpendicular distances).
   - Correct or explain the ETOPO1 "231 m" figure (my check of the supplied file gives +82 m at the cell and ≈150 m along the path), and note that a +82 m cell on the Ninety East Ridge is clearly an artefact.
   - State that the lane's own model fails C2, and that it therefore cannot arbitrate the Broken Ridge question alone.
10. **NON-FATAL.** Retrieve and discuss Kadri 2024 (TL section, Fig. 15), the Curtin report text on C2 and Dall'Osto / Pulli & Upton. Avoid "first" language.
11. **NON-FATAL.** Add a README with the dependency, the mosaic memory requirement and the expected run times. Update the stale STATUS.md, and supply verifiable commit hashes. Explain the `"pass": false` entries and the NaN errors. Do not report BL values above ~200 dB as numbers.
12. **NON-FATAL.** Add a flat-bottom-excluded convergence test (wedge or seamount benchmark) for the sill-handling code path. C0a only tests a flat waveguide.

## 4. Verdict

The arithmetic, code and bookkeeping are sound and the self-reporting is good. The remaining problems are interpretive and presentational: items 1 and 2 must be fixed before release, and items 3–12 are strongly recommended. No arc re-run is required.

VERDICT: REVISE
