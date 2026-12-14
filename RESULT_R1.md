# RESULT (revised after referee R1) — MH370 7th arc: where would bathymetry block a surface-impact sound from HA01 and HA08S?

This file replaces the interpretation in `RESULT_BLIND.md`. That file is kept byte-identical as the frozen blind record.
The arc runs, numbers and method are unchanged. What changed: the wording about which verdicts the controls support,
two disclosures, per-frequency counts, a convergence check on the deep arc cells, and one new benchmark (C5).
Item-by-item: `RESPONSE_R1.md`. Referee report: `referee/R1_REFEREE_REPORT.md`.

Revised again after referee R2 (`referee/R2_REFEREE_REPORT.md`, answered in `RESPONSE_R2.md`). The scaling
sensitivity is re-stated with its break-even factors, because the earlier "×2.5, far from the threshold" wording
implied a margin the data do not have. Also: C0a is re-run at the final grid, the arc-cell C0b is compared with the
2 dB rule, and the two v1 implementations are compared at the same range. The arc runs and numbers are unchanged.

## Answer

In an N×2D parabolic-equation model (RAM via pyram; GMRT ~30″; WOA23 Jan–Mar; 5 and 15 Hz; reciprocity from H01W2
and H08S2; 405 cells from 20°S to 40°S, ±40 NM), **no cell on the 7th arc is in a path shadow (M2 ≥ 20 dB) of both
HA01 and HA08S**, at each frequency separately. That is a statement about this model. The model gives less loss on
graded ridges than two published RAM computations (C2, C5 below), and the dual-station result is **not** robust to
that bias. If every M2 value is multiplied by a constant, the first dual-station cell appears at ×2.85 at 5 Hz
(32.25°S −40 NM) and ×4.4 at 15 Hz (32.25°S −20 NM). The lane's own C2 ratio at 5 Hz is about ×5. So the model
cannot exclude a dual-station shadow near the Broken Ridge at 32.0–32.25°S (see "Scaling sensitivity" below).

- **HA01:** in this model, path blockage (M2) is at most 11 dB anywhere on the arc (median 0.1–0.2 dB). The highest
  values are where the paths cross the Broken Ridge near 32°S. HA01 "open" carries the same ridge-bias caveat as the
  dual-station result: At ×2.5, HA01 has deep cells at 32.25°S −40 NM (5 and 15 Hz) and 32.0°S 0 NM (5 Hz). The HA01 paths' shallowest points are mostly the Naturaliste Plateau and
  the slope near the station, at 1,600 m or deeper for 95% of cells.
- **HA08S:** M2 is below 10 dB for 94% (5 Hz) and 97% (15 Hz) of cells. Partial values (10–16 dB) occur where paths
  cross the Ninety East Ridge and Broken Ridge region (sills 600–1,400 m). The only 2D deep values are at **39.25°S**
  (−20, 0, +20 NM at 5 Hz, 24–34 dB; −20, 0 NM at 15 Hz, 24–31 dB; ±3 dB numerically, see C0b), where paths cross a real bank near 33.75°S
  82.95°E (530–580 m in GMRT; also in ETOPO1). 38.5°S +40 NM at 5 Hz is 20.1 dB, on the threshold, and is not called
  deep.
- **No shadow claim is made.** The model failed controls on both sides (next section). The 39.25°S values and the
  partial cells are model numbers, not established shadows.
- **Surface coupling (M1),** the near-surface source, is a separate and weaker result. To HA08S at 15 Hz the median is
  14 dB worse than over a flat deep ocean. 80% of cells are not "open" on M1 at 15 Hz. The metric is noisy (see v1
  below) and changes class at 11 of 81 cells when the hydrophone depth is varied. A surface impact couples into the
  channel about 30 dB worse than an in-channel source, by absolute TL (M1 ≈ 131 dB vs M2 ≈ 100–104 dB). This says
  nothing about detection: no source level or noise is modelled.

## What the controls support, and what they do not

| Control | Kind | Outcome | What it tests |
|---|---|---|---|
| C0a Pekeris | code vs analytic | PASS at the final grid: 0.11/0.08 dB RMS smoothed (`controls/c0a_result.json`; the earlier 0.13/0.25 dB was the pre-A2 default grid, kept as `c0a_result_pregrid_A2.json`). Unsmoothed at 30 m the referee finds 0.53/1.55 dB | flat waveguide only |
| C0b | grid halving | FAIL under the frozen rule at the default grid. After refinement, it passed under a rule clarified after the failure (A2). On 7 arc cells, max \|ΔM2\| is 2.97 dB (39.25°S 0 NM, 5 Hz). That exceeds the 2 dB part of the rule, with no class change, so deep values are quoted ±3 dB | numerics |
| C1 north, C4 H08S, C2b H08S | blocked side | blocked, as expected | **trivial**: land or atoll sills of 5–14 m. Any code that turns land into 5 m of water blocks these. They say nothing about graded 500–1,500 m sills |
| C4 H08N, C1 open set, C2b H01W | open side | open (M2 −1.5 to 3.7 dB), as expected | open deep-water paths |
| **C3** Yemenia 626 → H08S (held out) | total block over a bank | **FAIL**: 2D gives > 150 dB over Saya de Malha (25 m), but the impact was recorded at H08S (Kadri 2024) | 2D over-blocks when energy can go around a bank in 3D |
| **C2** Curtin RAMGeo, C-L Ridge 766 m vs 2,372 m | graded sill, vs a published model | **FAIL**: M2 +3.9/+8.8 dB vs ~20 dB | under-blocking on a graded sill |
| **C5** Rio Grande Rise, 676 m crest (A5) | graded sill, vs a published model | step +11.2 dB at 5 Hz (in the frozen 10–30 dB range), +8.8 dB at 15 Hz (outside); Vergoz et al. 2021 report ~20 dB at 7 Hz | under-blocking on a graded sill, by ~half |
| C2c Dec-2001 Mw 7.1 → H08S | graded sills, vs an observation | model open (v1 4.7/7.3 dB); the small aftershocks were not seen at H08S, "perhaps due in part to" Broken Ridge | possible under-blocking (the observation is ambiguous) |

So the model's errors run **both ways**:
- Over a bank or island that sound can go around, 2D blocks too much (C3).
- On graded ridges with 650–1,000 m crests, it gives about half the loss that two published RAM computations report
  (C2, C5). Those comparisons are model against model. The published values use other metrics (receiver depth,
  window) and are themselves called "very sensitive" to the ridge shape.

No control validates a graded-sill verdict in absolute terms.

### Scaling sensitivity (crude; not a correction)

Multiplying every M2 value by one constant is a crude sensitivity. The model's under-prediction need not be uniform,
and it is measured only against other models. The ratios from the lane's own benchmarks are ~2.3 (C2 15 Hz,
20/8.8), 1.8 and 2.3 (C5, 20/11.2 and 20/8.8) and **5.1 (C2 5 Hz, 20/3.9)**. The round-1 text used ×2.5, which
leaves out the 5 Hz C2 ratio. From `results/arc_v2.jsonl` (`results/scaling_breakeven.txt`):

| Factor | Dual-station cells, 5 Hz | 15 Hz | Both stations at both frequencies |
|---|---|---|---|
| ×2.5 | 0 | 0 | 0 |
| ×2.85 | 1 (32.25°S −40 NM) | 0 | 0 |
| ×3 | 1 | 0 | 0 |
| ×5 | 3 (32.25°S −40, −20 NM; 32.0°S 0 NM) | 1 | 1 |
| ×8 | 5 | 3 | 3 |

Every one of these cells is at 32.0–32.25°S, where the paths to both stations cross the Broken Ridge region. This
is the corridor where the other team reports a dual-station blackout (`COMPARISON.md`). At ×2.5, HA01 has 2 deep
cells at 5 Hz and 1 at 15 Hz, and HA08S has 36 and 26 (2 and 42 at either frequency).

## Counts, per frequency (from `results/arc_bl.csv`)

Cells where **both** stations are at or above the threshold, at one frequency:

| Metric, f | ≥ 10 dB | ≥ 15 | ≥ 20 | ≥ 25 | ≥ 30 |
|---|---|---|---|---|---|
| M2, 5 Hz | 0 | 0 | 0 | 0 | 0 |
| M2, 15 Hz | 0 | 0 | 0 | 0 | 0 |
| M1, 5 Hz | 2 | 0 | 0 | 0 | 0 |
| M1, 15 Hz | 183 | 30 | 0 | 0 | 0 |
| v1, 5 Hz | 34 | 1 | 0 | 0 | 0 |
| v1, 15 Hz | 165 | 60 | 7 | 1 | 0 |

The v1 15 Hz cells with both ≥ 20 dB are 29.25°S +20, 26.25°S +40, 26.0°S 0, 21.75°S −40, 21.5°S −20, 21.0°S −40 and
20.75°S −40. **v1 is noise-dominated.** The frozen ±5 km near-surface window samples convergence-zone ripple: std 2.4–2.7 dB, with
jumps of up to 15 dB between bearings 0.76° apart (`controls/diag_window.py`). The referee noticed that the C2 v1
numbers in `controls/c2_c0b.log` (+10.8/−10.8 dB) and in `controls/v2_out.jsonl` (−12.2/−8.3 dB) disagree. They are
not the same quantity: the first is a TL difference read 300 km past the ridge crest, the second a BL difference read
at the 6,500 km path end. After R2 both implementations were run on the same paths and read at both ranges
(`controls/v1_impl_check.py`, `.json`). They agree within 0.7 dB per bearing. The 302.36° − 301.6° TL difference is
+10.8 (old code) and +10.6 dB (new code) at crest+300 km, and −6.9 and −7.5 dB at 6,500 km, at 5 Hz. At 15 Hz it is
−10.8 and −10.1 dB at crest+300 km, and −9.8 and −9.7 dB at 6,500 km. So the codes agree and the v1 value depends on
where it is read. That is the point: v1 and single-cell M1 verdicts should not be read as shadows.

The per-station table (deep/open fractions, medians) is unchanged from `RESULT_BLIND.md`.

## Known biases and limits

- M2 band mismatch: at crest cells the real run averages 200 m to (seafloor − 50 m), while the flat reference
  averages 200–2,000 m. The referee measured a bias of +1.0 to +1.3 dB toward more blocking at three crest cells.
  HA01's maximum of 11.0 dB becomes about 10 dB.
- N×2D: no horizontal refraction or 3D diffraction. Sampling is 0.25° along the arc (~28 km) × 5 offsets, which can
  miss a narrow crest. There is one arc definition (BTO ring at 10.7 km altitude), one season (WOA23 Jan–Mar) and a
  fluid seabed (basalt sensitivity: 99.6% class agreement on M2).
- The arc used by the other team differs from this one by 78 km (perpendicular) at 20°S and 1.5 km at 35.7°S.
- No 3D, wedge or seamount benchmark was run, and the numerics have no range-dependent analytic benchmark (C0a is a
  flat waveguide). C5 and C2 are the sloping and sill checks, against published RAM results, not against analytic
  solutions or measurements.
- The 30″ GMRT grid smooths crests, which biases toward under-blocking. At full GMRT resolution (2″) the minima near
  disputed sills are shallower than at 30″: 704 m vs 981 m on the 32.2°S → HA08S path, and 834 m vs ~905 m on the
  35.7°S → HA08S path (`data/check/`). The 32.0–32.25°S cells were not re-run on a finer grid.

## Prior work

- Curtin (CMST 2014-30, ATSB 2017 App. H) ran RAMGeo along bearings to HA01 near 301.6°.
- Kadri (2024, Sci. Rep. 14:10102; full text read via Europe PMC, PMC11065988, after R2) shows depth transects only
  (Fig. 15) and computes no transmission loss. It says the 7th-arc-to-H01W transect has "no bathymetric
  irregularities", and that the path to H08S "presents a bathymetric barrier of comparable size, half way along the
  route" to the Rio Grande Rise on the ARA San Juan path. That matches the M2 picture here in direction: HA01 open,
  HA08S paths crossing the Ninety East and Broken Ridge region with partial loss. Kadri also states that Yemenia 626
  was recorded at both H08S and H08N, which is the observation behind C3.
- Pulli & Upton's IMS blockage maps, Dall'Osto & Dahl's 2014 APL-UW report on H08S data for MH370, and Dall'Osto's
  later H08 work were not retrieved.
- I don't know of a published per-cell PE blockage map for this arc section to both stations. That is not the same
  as knowing there isn't one.
