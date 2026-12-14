[Release note, 2026-12-14, added by the authors; the review text below is otherwise verbatim. `agy_reference/` and the file and column names cited below (a per-latitude 0 NM table, a PE module, an environment module) were the other team's (Antigravity's) working files, given to the referee and not redistributed here. The public record of that work is https://github.com/rpinho/mh370, study `studies/02_sofar_318s_deepdive` (`REPORT.md`, which also describes the source clamp, cited there as `model_b_pe.py:188`). Quoted code lines from the working files are replaced by a bracketed paraphrase.]

# Referee report, round 2: "Where along MH370's 7th arc would bathymetry block a surface-impact sound from HA01 and HA08S?" (revised claim, RESULT_R1.md)

Blind referee. Scratch work is in `_referee_audit/` (a patched copy of `src/` that builds the mosaic in chunks, plus my own scripts). The authors' git history is not in this copy. I could only check file modification times, which are consistent with the claimed order.

## 1. Executive assessment

Round 1's two FATAL items are handled in `RESULT_R1.md`. The "open calls are robust / errors run toward too much blocking" claim is gone. The control table now says that the blocked-side controls are trivial and that no graded-sill verdict is validated. `RESULT_BLIND.md` is kept as a frozen record. The self-reporting is candid and the numbers are correct. I recomputed every table entry and count from `arc_v2.jsonl`, and every one matches.

I reproduced the following myself:
- HA08S 39.25°S 0 NM: M2 33.81 / 30.79 dB.
- HA01 32.25°S −40 NM: M2 9.92 / 10.96 dB.
- C5, bit-for-bit: 11.17 / 8.76 dB steps.
- C0a, with my own mode sum and a different method.
- The ETOPO1 +82 m cell at 30.20°S 87.30°E, and 25 cells shallower than 300 m in that box.
- The AGY table rows quoted in COMPARISON.md.

**One new substantive problem remains, and it concerns the headline.** The revised claim says that the "no dual-station cell" result "still holds" if every M2 value is multiplied by 2.5. It describes the result as being "far from the threshold". It is not far.

From `arc_v2.jsonl`, the multiplier at which the first dual-station cell appears is:

| Frequency | First dual-station cell | Factor needed |
|---|---|---|
| 5 Hz | 32.25°S, −40 NM | **×2.85** |
| 15 Hz | 32.25°S, −20 NM | ×4.4 |

Counts of dual-station cells (both stations ≥ 20 dB after scaling):

| Factor | 5 Hz | 15 Hz | Four-way AND (both stations, both frequencies) |
|---|---|---|---|
| ×3 | 1 | 0 | 0 |
| ×5 | 3 | 1 | 1 |
| ×8 | 5 | 3 | 3 |

The ×5 dual cells at 5 Hz are 32.25°S −40 NM, 32.25°S −20 NM and 32.0°S 0 NM. This is exactly the 31.8–32.2°S Broken Ridge corridor where the other team claims its "blackout". The factor 2.5 matches the 15 Hz ratios of the lane's own benchmarks (C2 15 Hz: 20/8.8 = 2.3; C5: 20/8.8 = 2.3, 20/11.2 = 1.8). It omits C2 at 5 Hz, where the lane's own number is +3.9 dB against the published ~20 dB, a ratio of **5.1**. At that ratio the model, rescaled, reproduces a dual-station corridor at the Broken Ridge. So the statement that the dual-station result survives the model's known bias is not supported. It holds only if the bias is ≤ ×2.8 at 5 Hz. The lane's own control suggests ×5.

The scaling is also not an established correction. It treats model-to-model under-prediction as a uniform multiplier of BL. It is only a sensitivity, and it should be labelled as such.

The underlying model statement is correct and honestly reported: no cell is shadowed from both stations in this 2D PE model, at any frequency. The question is whether the release text implies more than that. It currently does, in `README.md` and in `RESULT_R1.md`, "Answer" and "What the controls support".

**Recommendation: REVISE.** The fixes are to wording and disclosure, plus one small re-statement of the sensitivity. No arc re-run is required.

## 2. Detailed audit

### (a) Pre-registration integrity

- **Sequence.** FREEZE → A1 → A2 → A3 → A4 → arc run → RESULT_BLIND → COMPARISON, then R1 → A5 → C5. File mtimes are consistent:
  - `arc_v2.jsonl` 14:22.
  - `RESULT_BLIND.md` 14:54.
  - `c0b_arc_half.jsonl` 15:26.
  - `FREEZE.md` with A5 15:27:58.
  - `c5_rgr.py` 15:28:23, after A5.
  - The Atlantic tiles were fetched 15:28–15:36.
  - I could not verify commit hashes.
- **A5 / C5 pre-registration.**
  - The A5 prediction was written before C5 ran, and it is falsifiable.
  - The [10, 30] dB window is wide: ±10 dB around ~20 dB.
  - The 5 Hz pass (11.2 dB) is only 1.2 dB inside the lower edge.
  - The 15 Hz value fails.
  - The authors report this honestly: 5 Hz in range, 15 Hz outside.
  - I would not call C5 a "pass". It is "marginal at one frequency and a miss at the other". RESULT_R1 words it correctly.
  - C5 is reported, not gating. It was added after the arc result and after R1 had already shown under-blocking in C2. It is a disclosed post-result benchmark, which is acceptable.
- **A2: C0b rule clarified after the failure.**
  - It is now disclosed in RESULT_R1 as "passed under a rule clarified after the failure".
  - `c2_c0b_result.json` keeps `"pass": false`, and the README explains it.
- **v1 → v2.**
  - This is a forking-paths risk. v2 was designed after seeing v1 fail C1/C2 and after the `diag_window.py` diagnostic.
  - It is mitigated by three things: M2 was frozen before the arc run, v1/M1 are still reported, and the physical rationale (convergence-zone ripple, 2.4–2.7 dB std) is sound.
  - The headline metric (M2) is also the one that gives the most "open" answer. The release text should state this plainly, with v1/M1 reported beside it. RESULT_R1 does so partly, in its "v1 is noise-dominated" paragraph.
- **C3 and C4.**
  - C3 is genuinely held out, and it failed.
  - C4 is held out for H08N only. For H08S the block is an atoll or land sill of 5–14 m, which is trivial. RESULT_R1 now says so.
  - The A4 coordinate change (inland on GMRT → wreck site, before C3 ran) is legitimate.
  - C3 is a single 2D total block (25 m Saya de Malha). It shows that 2D can over-block around a bank. It does not measure the accuracy of a graded sill. RESULT_R1 says this.

### (b) Physics and code

- **pyram usage.**
  - The seabed is a half-space below `z_ss[-1]` with c = 1600 m/s, ρ = 1.6, α = 0.5 dB/λ.
  - c0 = 1500 m/s, dz = λ/40, dr = 2λ, np = 8.
  - Earth flattening is applied to c only. The depth error is below 0.1%.
  - Reciprocity is valid in principle. M2 answers the question "does sound in the channel at the cell reach the hydrophone", not "does a surface impact couple in".
- **Absolute levels and TL normalisation.** TL is pyram's TL, with the same normalisation in the real and flat runs. BL cancels this. Francois–Garrison absorption is added to absolute TL only.
- **C0a.**
  - My independent mode sum (a different root finder, numerically integrated normalisation) agrees with pyram at the final grid.
  - Smoothed band RMS: 0.11 dB (5 Hz) and 0.08 dB (15 Hz).
  - Unsmoothed at 30 m: RMS 0.53 dB (5 Hz) and 1.55 dB (15 Hz). The 15 Hz figure is dominated by interference nulls, with median |Δ| 0.55 dB.
  - **Stale file.** The stored `controls/c0a_result.json` (0.13 / 0.25 dB; TL at 100 km 105.57 / 96.72 dB) comes from the pre-A2 default grid. Re-running the authors' own script at the final grid gives 0.11 / 0.08 dB and TL at 100 km of 104.59 / 96.68 dB. C0a still passes, but the reported numbers do not correspond to the grid used for the arc. Re-run C0a and update the file and the text.
  - C0a is a flat-bottom test. It does not test sloping bathymetry or sills. C5 and C2 are the only sill checks, and both are model-vs-model.
- **Arc cells.** My runs of the authors' code give identical values (above). This confirms determinism. It is not independent, because it is the same code.
- **Convergence on arc cells.** I confirm the C0b arc check shown in `c0b_arc_half.jsonl` (max |ΔM2| 2.97 dB at 39.25°S 0 NM, 5 Hz, class unchanged). Because 2.97 dB exceeds the authors' own 2 dB rule, the text should say so rather than only reporting "no class change". Deep values should be quoted as ±3 dB.
- **M2 band mismatch.** Disclosed in RESULT_R1 as +1.0 to +1.3 dB at crest cells, toward more blocking. This does not matter for any conclusion here.

### (c) Controls

- **C0a, C0b, C1-north, C4-H08S, C2b-H08S.** Numbers match. The blocked-side controls are trivial. RESULT_R1 now labels them so.
- **C2.** Under-blocks at 5 Hz: +3.9 vs ~20 dB, a ratio of 5.1. The sign ambiguity of the Curtin sentence ("reduces the transmission loss by 20 dB") is disclosed.
- **C5.** Computed correctly. The step is defined as mean BL over 100–300 km after the crest minus mean BL over 100–300 km before, using M2 and the ±40 km window. I reproduced 11.17 / 8.76 dB. The profile shows a plateau at ~10.8 dB (5 Hz) and ~8.5 dB (15 Hz) for more than 400 km past the crest, so the model gives no re-coupling within the window. The published figure is a model number for a single receiver depth (800 m) at 7 Hz and a 500 m source. That differs from the M2 band mean and the 5/15 Hz frequencies, so the comparison is approximate. The authors state that it is model-vs-model.
- **C2c.** The model is open where the observation suggests partial blockage. The observation is ambiguous. RESULT_R1 lists it as possible under-blocking.
- **"2D open verdicts trustworthy, blocked verdicts upper bounds."** This is no longer asserted. RESULT_R1 says errors run both ways. That is correct and sufficient.

### (d) Numbers

Recomputed from `arc_v2.jsonl` (810 records, no errors):

- **Table.** Every table entry in RESULT_BLIND matches. I checked deep% / open% / median / max for each of M2, M1 and v1, for each station and frequency.
- **Per-frequency "both stations" counts.** All match the RESULT_R1 table: M2 0/0/0/0/0 at both frequencies; M1 15 Hz 183/30/0; v1 15 Hz 165/60/7/1/0; v1 5 Hz 34/1/0; M1 5 Hz 2/0/0.
- **HA01 max M2.** 11.0 dB (15 Hz) and 9.9 dB (5 Hz).
- **HA08S deep M2 list.** Matches.
- **×2.5 numbers.** "HA01 2 deep cells, HA08S 42" are union-over-frequency counts. Per frequency they are HA01 2 (5 Hz) and 1 (15 Hz), HA08S 36 (5 Hz) and 26 (15 Hz). The text should say "at either frequency". The statement of zero dual-station cells is correct at ×2.5, but not at ×3 or beyond (see Executive assessment).
- **Stale C0a numbers.** See (b).

### (e) Interpretation

- **Correct and sufficient:**
  - 2D PE.
  - Both frequencies.
  - Four-way AND.
  - Stated sampling (0.25° × 5 offsets).
  - One season, one arc, a fluid seabed.
  - No detection claim. The text says this clearly: no source level or noise is modelled.
- **Overstated:** "far from the threshold" and "still holds if every M2 is multiplied by 2.5". The break-even is ×2.85 at 5 Hz, and the lane's own C2 ratio at 5 Hz is 5.1. The README bullet repeats this without the qualification.
- **Understated:** the dual cells appear in the Broken Ridge corridor, exactly where the other team claims a blackout. The COMPARISON section "Limits of this lane as arbiter" gets close to this, but it quotes ×2.5 only (HA01 5 Hz 16.8 dB) and does not say that ×3 gives a dual cell.
- **Sampling.** 0.25° (~28 km) sampling can miss a narrow crest. At 32°S the Broken Ridge crest is the main case. The 15 cells near 32°S include the three shallowest ones, so this is partly covered. The text states it.

### (f) COMPARISON.md

- **Source-clamp argument.**
  - Verified in `arc_0nm_table.csv`: at 31.9°S, `local_depth_m` = `HA01_min_depth_m` = `HA08s_min_depth_m` = 1119.7 m.
  - Verified in `model_b_pe.py:188`: [paraphrased at release: the source depth is limited to between 10 m and 20 m above the seafloor].
  - However, the clamp only binds if the source depth exceeds ~1100 m. The AGY SOFAR-axis depth near 31.9°S is probably ~1000–1100 m, so the clamp may not even bind. The real point is that the source cell is the shallowest point on both paths, so the high loss is a source-on-crest effect. That reading is plausible but unproven, and COMPARISON labels it as the author's reading.
  - At 32.0°S AGY's HA01 path has a 907 m minimum along the path (not at the source; local depth 2162 m) and gets PE 15.8 / 20.1 dB. My model gives 9.7 / 5.3 dB at a comparable 931 m sill. That is a path effect, not a source effect, and it is the same factor-of-two under-prediction the lane's own controls show. COMPARISON should mention it, because at 32.0°S it argues against dismissing the AGY value as a source artefact.
- **Arc offsets.** The 17 / 1.5 / 17 / 78 km (perpendicular) numbers are consistent with the data. They are given with the east–west numbers.
- **ETOPO1.** I confirm the +82 m cell at 30.20°S 87.30°E and 25 cells shallower than 300 m in that box. The GMRT figure (~905 m at 30″) and the 2″ box minima (834–842 m) are consistent. The "ETOPO1 artefact" argument for the 35.7°S shoal is well supported. I did not check GEBCO.
- **Fairness.**
  - The tone is fair, and the lane's own limits are now stated.
  - Calling AGY's controls "mostly synthetic" is accurate. This lane's own blocked-side controls are also mostly trivial, and RESULT_R1 now says so.
  - The conclusion "the disagreement traces to an input I can point to" is reasonable for 35.7°S. For 31.9–32.0°S it is weaker, per the points above.
  - The recommendation to AGY is phrased as information, not an instruction, which is appropriate.

### (g) Prior art

- A web search found Kadri et al. 2024 (Sci. Rep. 14, 10102, https://www.nature.com/articles/s41598-024-60529-1) and a CTBTO poster by Kadri (https://conferences.ctbto.org/event/30/contributions/5606/attachments/3236/6379/P1.4-254_Kadri.pdf). Both include bathymetric transects from the 7th arc to the stations. I did not retrieve the full text.
- I found no published per-cell PE blockage map for this arc section to both stations. That is not proof that none exists.
- Curtin CMST 2014-30 / ATSB 2017 App. H ran RAMGeo along bearings to HA01.
- RESULT_R1 makes no "first" claim and names Pulli & Upton and Dall'Osto as not retrieved. That is honest. Release text should keep it as "a reproducible N×2D PE map".

### (h) Release readiness

- **`RESULT_BLIND.md` still contains the wrong sentence** ("the open calls are the robust part … errors run toward too much blocking"). It is kept byte-identical on purpose. A reader who opens it first would be misled. The README's reading order puts it second and says "Kept as written", but the file itself has no banner. A banner would break byte-identity. The alternative is a prominent note at the top of the README and in the Zenodo description saying that `RESULT_BLIND.md` has been superseded and contains statements the controls do not support.
- **README bullet.** "That still holds with every path loss multiplied by 2.5" must be qualified (see Required fixes).
- **README run time.** "~3 h on 3 cores" is plausible. One cell took about 40 s on one core in my run.
- **Mosaic memory.** `env.py` build uses a 9-way stack that exceeds 2 GB on some machines. I had to chunk the NaN fill. The README says 2–3 GB, which is honest. Chunking would be easy.
- **Control JSONs.** `"pass": false` entries and NaN-error records are explained in the README. The stale `c0a_result.json` is not.

### (i) Round-1 fixes

| R1 item | Status |
|---|---|
| 1 (FATAL) "open calls robust" | **Fixed in RESULT_R1.** Remains in RESULT_BLIND. Needs a README/Zenodo pointer (see Required fixes). |
| 2 (FATAL) trivial controls | **Fixed.** The control table labels C1-north, C4-H08S, C2b-H08S as 5–14 m land or atoll sills. |
| 3 arc-cell convergence | Done; 2.97 dB is stated. Say that it exceeds the 2 dB rule. |
| 4 per-frequency counts | Done; matches. |
| 5 graded-sill control | Done (C5); correct and honestly reported. |
| 6 C2 sign, C0b rule | Disclosed. |
| 7 two v1 implementations | The authors' answer is plausible (300 km past the crest vs the 6,500 km path end; different output sampling). I did not test it. It could be settled in a few minutes by reading both implementations at the same range. Until then "different quantity" is an untested explanation, although the "v1 is noise-dominated" conclusion stands either way. |
| 8 band mismatch | Disclosed, not fixed. Acceptable. |
| 9 COMPARISON | Done, except for the 32.0°S point above. |
| 10 prior art | Done. |
| 11 hygiene | Done, except the stale C0a result. |
| 12 wedge / seamount benchmark | Not done; stated as a limitation. Acceptable, with C5 and C2 as the sill checks. |

The **×2.5 scaling argument** is the new element. It is stated as a sensitivity, but it is not labelled as an arbitrary choice, it omits the lane's own worst ratio, and it implies a margin that does not exist. See above.

## 3. Required fixes

1. **FATAL (release would mislead). Re-state the scaling sensitivity.**
   - Replace "still holds with every path loss multiplied by 2.5" with the break-even factors: first dual-station cell at ×2.85 at 5 Hz (32.25°S −40 NM) and ×4.4 at 15 Hz. At ×5 there are three dual cells at 5 Hz (32.25°S −40 and −20 NM, 32.0°S 0 NM) and one on the four-way AND.
   - Say that the lane's own C2 5 Hz ratio is ~5, and that the factor 2.5 was taken from the 15 Hz ratios and C5.
   - Say that a uniform multiplier is only a crude sensitivity, not a correction.
   - Remove "far from the threshold" and "survives because it is far from the threshold".
   - Apply the same change to `README.md` and to the COMPARISON limits section, which should say that ×3 already gives a dual cell in the Broken Ridge corridor and that the model cannot exclude a dual-station shadow there.
   - Note that "HA01 2 deep cells and HA08S 42" are unions over the two frequencies.
2. **FATAL for release (disclosure). Mark `RESULT_BLIND.md` as superseded.** Put a note at the top of the README and in the Zenodo description that it contains statements ("open calls are robust", "errors run toward too much blocking", "agrees with every observation available") that the controls do not support.
3. **NON-FATAL.** Re-run C0a at the final grid and update `controls/c0a_result.json` and the text. The stored values are from the pre-A2 grid (my re-run: 0.11 / 0.08 dB).
4. **NON-FATAL.** State that the arc-cell C0b change of 2.97 dB exceeds the 2 dB rule, and quote 39.25°S values as ±3 dB.
5. **NON-FATAL.** COMPARISON: add that at 32.0°S AGY's HA01 loss of 15.8 / 20.1 dB is a path effect (907 m minimum along the path, source cell 2,162 m deep) that is not explained by the source-cell argument, and that my model gives 9.7 / 5.3 dB at a comparable 931 m sill. State that the clamp may not bind at 31.9°S.
6. **NON-FATAL.** Settle the v1 two-implementation discrepancy by running both at the same range, or label the authors' explanation as untested.
7. **NON-FATAL.** Chunk the mosaic NaN fill in `env.py`, as I did, to stay under 2 GB.
8. **NON-FATAL.** Keep the prior-art wording as "a reproducible N×2D PE map", retrieve Kadri 2024's TL section and the Pulli & Upton and Dall'Osto work if possible, and avoid any "first" language.

## 4. Verdict

The arithmetic, code and self-reporting are sound. Round 1's two fatal items are addressed. The remaining fatal item is new: the ×2.5 argument overstates the robustness of the dual-station result. The model's own 5 Hz control (ratio ~5) would put dual-station cells at the Broken Ridge near 32°S. This needs rewording, not a re-run.

VERDICT: REVISE
