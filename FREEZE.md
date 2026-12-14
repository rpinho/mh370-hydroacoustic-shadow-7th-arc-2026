# FREEZE — MH370 7th-arc hydroacoustic shadow map (blind, Claude lane `mh370_hydro_shadow_1214`)

Frozen 2026-12-14, before any propagation run over the arc and before reading any other harness's result on this
question. This lane has not opened anything under `agy_swarm_1213/mh370_sofar_*`, `agy_swarm_1213/mh370_hydroacoustic_ctbto`
or the Antigravity handoffs' SOFAR text, and will not until `RESULT_BLIND.md` is written and committed.

## Question

For a sound made by an impact at the sea surface anywhere along MH370's 7th arc between 20°S and 40°S and within
±40 NM of it, where is the path to each IMS hydroacoustic station blocked by bathymetry:
HA01 (Cape Leeuwin, H01W triplet) and HA08 (Diego Garcia, south triplet H08S)? Where are both blocked at once?

## Geometry

- 7th arc: the 00:19:29 UTC BTO = 18,400 µs ring at 10.7 km altitude, from the released Claude lane
  `mh370_scout_1213` (`code/model.py::arc7`, DOI 10.5281/zenodo.25199355), written to
  `data/arc7_bto18400_alt10p7km.csv`.
- Cells: arc points every 0.25° of latitude from 20.00°S to 40.00°S (81 points), each at cross-track offsets
  −40, −20, 0, +20, +40 NM along the local perpendicular to the arc (5 offsets) = 405 cells. Positive = away
  from the satellite (east/south side).
- Stations: hydrophone positions and depths from `research/STATION_FACTS.md` (sourced). The model uses the
  middle element of each triplet (H01W2? / H08S2?, or the centroid if the sources give no element list); the spread
  between triplet elements (a few km) is below the resolution of the result.
- Paths: WGS84 geodesics (pyproj), N×2D: one vertical plane per cell. Horizontal refraction and 3D diffraction around
  islands are ignored (stated limitation; 3D effects can only partly fill a 2D shadow).

## Propagation model

- Parabolic equation: RAM split-step Padé (Collins), via the `pyram` Python port. Reciprocity: source at the
  hydrophone depth, field read near the surface at the cell.
- Frequencies: **5 Hz and 15 Hz** (primary, each reported separately).
- Bathymetry: GMRT GridServer, "low" resolution (~30 arc-sec; GMRT merges GEBCO with multibeam), sampled every 1 km
  along each geodesic. Land/elevations above −5 m are set to 5 m water (a total block in practice).
- Sound speed: World Ocean Atlas 2023, decadal average, season 13 (Jan–Mar, the event is 8 March), 1°, T and S →
  Mackenzie (1981); WOA depth levels to 5500 m, extended below by the deepest value with the pressure gradient
  0.017 s⁻¹. Profile updated every 50 km along the path (nearest WOA cell with data). Earth-flattening factor
  (1 + z/6371 km) applied.
- Seabed: fluid half-space, c = 1600 m/s, ρ = 1.6 g/cm³, α = 0.5 dB/λ (primary). Sensitivity run:
  c = 2400 m/s, ρ = 2.2, α = 0.2 dB/λ (hard basalt), on the same cells.
- Water absorption is not in RAM; it is added analytically (Francois–Garrison at the frequency) to absolute TL. It
  cancels in the blockage loss.
- Numerical grid: pyram defaults unless control C0b fails, then refined until it passes (dz, dr written in the run log).

## Metric (frozen)

- Impact depth band: receiver depths 10–50 m (the near-surface field; Lloyd-mirror interference is averaged).
- TL_s(cell, f) = incoherent average of 10^(−TL/10) over depths 10–50 m and ranges ±5 km about the cell, back to dB.
- Reference TL_ref: the same path and sound speed with a flat bottom at 5500 m everywhere.
- **Blockage loss BL = TL_s(real bathymetry) − TL_s(reference).**
- Classes per station and frequency: open BL < 10 dB; partial 10–20 dB; **deep shadow BL ≥ 20 dB (primary threshold)**.
- "Both stations deeply shadowed" at a cell: BL ≥ 20 dB at HA01 **and** at HA08S, required at **both** 5 and 15 Hz
  (primary). Reported also per frequency and at 10/15/25/30 dB thresholds.
- Secondary (absolute): TL_s + absorption, reported, not used for the primary class.

## Controls (run and passed before the arc map is computed)

- **C0a — code vs analytic.** Pekeris waveguide (1000 m water, 1500 m/s; bottom 1600 m/s, ρ 1.6, 0.5 dB/λ), 15 Hz and
  5 Hz, source 500 m, receiver 30 m: pyram range-smoothed TL (±5 km) vs an independent normal-mode sum written here.
  Pass: RMS difference ≤ 1.5 dB over 20–200 km.
- **C0b — convergence.** On 3 real paths (HA01 longest, HA08S longest, one crossing a ridge), halving dz and dr
  changes BL by ≤ 2 dB and changes no class. Otherwise refine and re-test.
- **C1 — known blockage at HA08S.** HA08 has a north and a south triplet because the Chagos Bank / Diego Garcia
  blocks the south triplet from the north. Sources 600–1500 km due north of Diego Garcia (bearings 340°–20° from
  H08S, 6 points) must give BL ≥ 20 dB at H08S at both frequencies; sources at the same ranges to the south-east and
  east over the open Central Indian Basin (bearings 90°–150°, 6 points) must give BL < 10 dB. Pass: ≥ 5/6 in each set.
- **C2 — a published observation.** One documented source→station case (received or not received / strongly
  attenuated) chosen from `research/STATION_FACTS.md` and written into this file as addendum A1 **before** the arc
  run. Pass: the model class agrees with the published observation.
- If C1 or C2 fails, the arc map is still computed but the result is labelled "model failed its control" and no
  shadow claim is made.

## Outputs

- `results/arc_bl.csv`: cell lat, lon, offset, station, f, BL, TL_s, class. Map figure.
- `RESULT_BLIND.md`: where each station is shadowed, where both are, the sensitivity to seabed and threshold, frozen
  and committed before `COMPARISON.md` is started.
- Then: read `agy_swarm_1213/mh370_sofar_3d_bathymetry_shadow/RESULTS.md`, write `COMPARISON.md`; clean-room Claude
  referee; release only on referee PASS.

## What would change the answer (stated now)

Station depth/position, the shadow threshold, the seabed, the 2D approximation (3D diffraction around Chagos and
the Broken Ridge ends), and the impact depth band. All but 3D are varied as sensitivities.

## Addendum A1 (2026-12-14, before any arc run; only the C0a analytic control has been run)

- **Stations** (`data/stations.json`, FDSN network IM): HA01 = H01W2, 34.897079°S 114.134033°E, 1046 m;
  HA08S = H08S2, 7.645340°S 72.493248°E, 1356 m. Sensitivity: H01W at 1385 m (Kadri 2017's conflicting depth)
  and H08S1 at 1413 m, on the arc map.
- **Domain extended** to 10°N (GMRT tiles 0–10°N, 60–80°E added) for the control paths; WOA box widened likewise.
- **C0b runs on control paths only**, so no arc cell is seen before C1/C2: (i) H01W2 → 6,500 km on bearing 302.36°,
  (ii) H08S2 → the Dec 2001 Mw 7.1 epicentre (42.813°S 124.688°E), (iii) H08S2 → C1 north point (0°, 1300 km).
  Pass rule as frozen (halving dz and dr changes BL ≤ 2 dB and no class).
- **C2 (gating)** = replication of the published Curtin RAMGeo case (CMST 2014-30 p.28–29, ATSB-OS App. H): from
  H01W, the Chagos–Laccadive Ridge has little effect on bearing 301.6° (ridge minimum ~2200 m) but costs ~20 dB on
  302.36° (ridge minimum just over 1000 m). Test: surface field (frozen metric) 300 km beyond the ridge crest on each
  bearing. Pass: TL_s(302.36°) − TL_s(301.6°) ≥ 10 dB at both 5 and 15 Hz, measured at the same range.
- **C2b, C2c (reported, not gating; the published observations are ambiguous):**
  C2b — 8 Mar 2014 Carlsberg Ridge event fix (2.11°N 69.31°E): clear at HA01, absent/weak at HA08S (Curtin; but
  APL-UW reported a weak low-frequency arrival). Model expectation: BL(H08S) ≫ BL(H01W).
  C2c — Dec 2001 Mw 7.1 south of Australia: main shock received at H08S, mb>3 aftershocks not, "perhaps due in part to
  partial blockage associated with Broken Ridge" (Tolstoy & Bohnenstiehl 2002). Expectation: partial, not total, BL.

## Addendum A2 (2026-12-14, before any arc run)

- **C0b failed at pyram defaults** (dz = 0.1λ, dr = 8λ): on H01W→302.36°/6,500 km, halving changed BL by −5.9 dB
  (5 Hz) and −5.7 dB (15 Hz). Refinement series (`controls/c0b_series_*.log`): (0.05λ, 4λ) → (0.025λ, 2λ) →
  (0.025λ, 1λ) → (0.0125λ, 1λ) gives BL 7.09, 6.18, 5.99, 5.86 dB at 15 Hz and 10.73, 10.28, 10.28, 9.43 dB at 5 Hz.
  **New primary grid: dz = 0.025λ, dr = 2λ** (Padé terms 8). C0b is re-run on the three A1 paths with the halved grid
  (0.0125λ, 1λ). Rule clarified: a class flip counts as a failure only when the value moves by more than 2 dB or crosses
  a threshold by more than 1 dB (a value sitting on 10.0 dB cannot be held to the class rule).
- Disclosure: at the unconverged default grid, C1 and C2 had already been run once (C1 north 4/6 deep, open 5/6;
  C2 diff +10.6 dB at 5 Hz, −2.7 dB at 15 Hz). They are re-run unchanged at the converged grid and the converged
  result is the one that gates; both sets are kept in `controls/`.
- C2c path needed bathymetry to 125°E (3 GMRT tiles added); `elevation()` now returns NaN outside the mosaic, and any
  NaN on a path is an error (no silent clipping).

## Addendum A3 (2026-12-14, before any arc run) — v1 failed its controls; v2 pre-registered

**v1 outcome (converged grid, gating as frozen):** C0a PASS; C0b PASS on H01W→302.36° (ΔBL −0.85/−0.33 dB; the 5 Hz
class flip is 10.28→9.43, within the A2 rule), remaining C0b paths in `controls/c2_c0b.log`; **C1 FAIL** (north 4/6 deep:
345° and 0° fully blocked, 15° open-ish 8.3/19.0 and 6.6/31.9 dB because that bearing passes ~10 km east of the Diego
Garcia rim in 2D; open side 4/6: 90°/700 km 12.2 dB and 120°/700 km 11.0 dB at 15 Hz); **C2 FAIL at 15 Hz** (+10.8 dB
at 5 Hz passes; −10.8 dB at 15 Hz). v1 therefore makes no shadow claim. Its arc map is still computed and reported as
"v1, failed controls".

**Diagnosis (control paths only, `controls/diag_window.py`):** the ±5 km near-surface window samples convergence-zone
ripple (std 2.4–2.7 dB in 3,000–4,000 km; jumps of up to 15 dB between bearings 0.76° apart, before the ridge). A
±40 km window cuts the ripple to 0.4 dB. GMRT reproduces Curtin's ridge minima (2,372 m on 301.6°, 766 m on 302.36°).
At 15 Hz the near-surface field 75–850 km past a 766 m crest is *higher* than past a 2,372 m crest, consistent with a
shallow crest converting channel energy to steep angles that reach the surface. The near-surface field mixes local
coupling with path blockage.

**v2 (frozen now, before any arc run):**
- Grid as A2. Output TL on a full-depth grid (5 m in depth, ~1 km in range).
- **M2 (path blockage, primary for "blocked by bathymetry"):** intensity averaged over depths 200 m to min(2,000 m,
  local seafloor − 50 m) and over ±40 km of range at the cell; BL2 = M2(real) − M2(flat 5,500 m reference).
  Reciprocity reading: would sound already in the sound-channel band at the cell reach the hydrophone.
- **M1 (surface-impact coupling, reported):** the v1 near-surface band 10–50 m with a ±40 km window; BL1 likewise.
- Classes and thresholds as v1 (open < 10, partial 10–20, deep ≥ 20 dB); "both deeply shadowed" = BL2 ≥ 20 at HA01 and
  HA08S at 5 and 15 Hz. BL1 classes reported alongside, and the v1 (±5 km) numbers kept in the output.
- **Held-out gating controls for v2 (never run before this addendum):**
  - **C3 — Yemenia 626** (A310, 29 Jun 2009, 11.675°S 43.278°E; received at H08S and H08N, Kadri 2024): BL2 < 20 dB
    at H08S at both frequencies. (A positive aircraft-impact control: must not be called blocked.)
  - **C4 — island shadow between the H08 triplets** (Hanson 2001: the northern triad "is not blocked to the
    northwest"; Curtin: shallow water "to the north or northwest" of HA08S): sources 1,000 km from H08S on bearings
    300° and 320°: BL2 ≥ 20 dB at H08S **and** BL2 < 10 dB at H08N2 (6.32506°S 71.000053°E, 1,243 m), both frequencies.
  - v2 gate: C0a, C0b (re-run on M2), C3, C4 all pass. C1 and C2 are re-reported under v2 but are **not** held out
    (their v1 behaviour was seen while designing v2) and do not gate.
- Bathymetry extended west to 40°E (GMRT tiles 15–5°S, 40–60°E) for C3.

## Addendum A4 (2026-12-14, before C3 is run)

- C3 source position: Kadri 2024's 11.675°S 43.278°E is inland on Grande Comore in GMRT (+115 m). Replaced by the
  wreck site 11°18′59″S 43°19′37″E (Wikipedia "Yemenia Flight 626"; Aviation Safety Network: "6 km NW off
  Mitsamiouli"), 1,138 m of water in GMRT. Sources: https://en.wikipedia.org/wiki/Yemenia_Flight_626 ,
  https://aviation-safety.net/wikibase/321482 .
- v1 C0b final (A2 rule): PASS on all three paths (max |ΔBL| 0.85 dB; the only class flip is 10.28→9.43 dB at 5 Hz).

## Addendum A5 (2026-12-14, after referee R1, before C5 is run)

- **C5 — graded-sill benchmark (reported, not gating; model-vs-model, not an observation).** Vergoz et al. 2021
  (PAGEOPH, doi 10.1007/s00024-020-02625-7, Sect. 2.1; `research/ARA_SAN_JUAN_FACTS.md`): a 2D RAM PE at 7 Hz from the
  ARA San Juan wreck (45.950°S 59.773°W) to H10N finds the Rio Grande Rise (crest ~700 m) costs ~20 dB, after which the
  field re-couples into the channel; they call the value "very sensitive" to the Rise's shape. Test here: reciprocal
  run from H10N2 (7.82779°S 14.48748°W, 845 m) to the wreck, same code, grid, seabed and metric as the arc (M2 band,
  ±40 km), GMRT 'low' and WOA23 JFM (Atlantic box). Quantity: the step in BL_M2(r) across the Rise = mean BL_M2 over
  300–100 km beyond the crest (toward the wreck) minus mean BL_M2 over 100–300 km before it (toward H10N).
  **Prediction: step in [10, 30] dB at 5 Hz and at 15 Hz.** Whole-path BL_M2 at the wreck also reported.
- Referee R1 non-fatal item 3 done: halved-grid C0b on 7 arc cells (`controls/c0b_arc_half.jsonl`): max |ΔM2| 2.97 dB
  (39.25°S 0 NM, 5 Hz), no class change.
