# RESULT_BLIND — where along MH370's 7th arc would bathymetry block a surface-impact sound from HA01 and HA08S?

Claude lane `mh370_hydro_shadow_1214`, 2026-12-14. Written and committed **before** reading any other harness's result
on this question (`agy_swarm_1213/mh370_sofar_*`, `mh370_hydroacoustic_ctbto`, Antigravity SOFAR handoffs: unread).
Pre-registration: `FREEZE.md` (committed 2a1c698c6d) and addenda A1–A4, all committed before the arc run.

## Answer in one paragraph

In an N×2D parabolic-equation model (RAM/pyram, GMRT ~30″ bathymetry, WOA23 Jan–Mar sound speed, 5 and 15 Hz,
405 cells from 20°S to 40°S, ±40 NM), **no cell on the arc is shadowed from both stations**: not on the path metric (M2),
the near-surface metric (M1), or the frozen v1 metric, at any threshold from 15 to 30 dB. **HA01 has a clear path
from the whole arc**: largest path blockage 11 dB, median 0.1–0.2 dB. **HA08S has a clear path from almost the whole
arc**. Its paths cross the Ninety East Ridge at 1,000–1,600 m, which costs a few dB. The only 2D deep shadow
(M2 ≥ 20 dB) sits at **arc latitude ≈ 39.25°S** (offsets −20 to +20 NM, both frequencies, up to 31–34 dB) and at
38.5°S +40 NM at 5 Hz. Those paths cross a bank near 33.75°S 82.9°E that is 530–580 m deep in GMRT (224 m at full
GMRT resolution nearby). **The model failed a held-out positive control** (Yemenia 626 was recorded at H08S, but the
model calls that 2D path completely blocked). So the 2D *shadow* calls, including 39.25°S, are upper bounds and are
not claimed. The *open* calls are the robust part of the result, because the model's errors run toward too much
blocking.

## Method (as frozen)

- Reciprocity: source at the hydrophone (H01W2, 34.897°S 114.134°E, 1,046 m; H08S2, 7.645°S 72.493°E, 1,356 m),
  field read at each cell. 405 cells: 81 arc latitudes (0.25° steps) × 5 cross-track offsets (−40, −20, 0, +20,
  +40 NM; + = south-east, away from the satellite). The arc is the 00:19:29 BTO ring from `mh370_scout_1213`.
- Grid after C0b refinement: dz = λ/40, dr = 2λ, 8 Padé terms. Seabed: fluid half-space 1,600 m/s, 1.6 g/cm³,
  0.5 dB/λ (sensitivity: basalt 2,400 m/s, 2.2, 0.2 dB/λ). Reference: the same path and sound speed with a flat
  5,500 m bottom.
- Blockage loss BL = TL(real) − TL(reference), with three metrics:
  - **v1** (the original frozen metric): near-surface 10–50 m, ±5 km.
  - **M1** (v2): near-surface 10–50 m, ±40 km. This is the surface-impact coupling.
  - **M2** (v2, the primary "blocked by bathymetry" metric): 200 m to min(2,000 m, seafloor − 50 m), ±40 km. This is
    path blockage.
- Classes: open < 10 dB; partial 10–20 dB; deep shadow ≥ 20 dB.

## Controls

| Control | What | Result |
|---|---|---|
| C0a | pyram vs independent Pekeris normal modes | PASS: RMS 0.13 dB (5 Hz), 0.25 dB (15 Hz) |
| C0b (v1) | halve dz, dr on 3 control paths | FAIL at pyram defaults (−5.9 dB); grid refined (A2); then PASS, max \|ΔBL\| 0.85 dB |
| C0b (v2, M2) | same, on M2 | PASS on 2 paths (≤ 0.1 dB); the Dec-2001 path left the bathymetry mosaic, not run |
| C1 (v1, gating) | H08S: north of Diego Garcia blocked, east and south-east open | **FAIL**: north 4/6 (bearing 15° passes east of the atoll in 2D), open 4/6 at 15 Hz (CZ ripple) |
| C2 (v1, gating) | Curtin RAMGeo: C-L Ridge costs ~20 dB on 302.36° vs 301.6° from H01W | **FAIL**: +10.8 dB at 5 Hz, −10.8 dB at 15 Hz; under v2 (not held out) M2 +3.9 / +8.8 dB |
| C4 (v2, held out, gating) | island shadow: H08S blocked from the NW, H08N open | **PASS**: H08S total block at 300° and 320°; H08N M2 1.1–3.7 dB |
| C3 (v2, held out, gating) | Yemenia 626 (2009), recorded at H08S | **FAIL**: the 2D path crosses Saya de Malha (25 m deep over ~100 km), BL > 150 dB |
| C2b (reported) | Carlsberg Ridge event, 8 Mar 2014: clear at HA01, absent or weak at HA08S | consistent: HA01 M2 2.6/1.0 dB; H08S fully blocked (path over the Chagos Bank) |
| C2c (reported) | Dec-2001 Mw 7.1 S of Australia: main shock at H08S, small aftershocks not | v1 BL at H08S 4.7/7.3 dB (open), so the model gives no Broken Ridge shadow on that path |

**Reading of the controls.** The code and numerics are verified (C0a, C0b). Where the 2D model says *open*, it
agrees with every observation available: C1 open set under M2 (all six < 0 dB), C4 H08N, C2b H01W. Where it says
*blocked*, it is right for the Diego Garcia island and Chagos Bank shadows (C4, C2b), but wrong for at least one real
aircraft impact (C3): energy got around a bank that the 2D vertical-plane model treats as a wall. Horizontal
refraction and diffraction around banks and islands are missing from N×2D. Curtin's ~20 dB ridge effect (C2) is not
reproduced in full at either frequency on any metric (best: +10.8 dB, v1 at 5 Hz). Per the frozen rules, **no "shadow" claim is made**. What is reported is
the 2D geometry of where paths are open, and where they graze shallow features.

## Arc results (`results/arc_bl.csv`, `results/summary.json`, `results/arc_bl_map.png`)

Path lengths: HA01 1,480–2,722 km; HA08S 3,580–3,845 km (the arc is nearly a circle about a point close to Diego Garcia).

| Metric | Station, f | deep (≥ 20 dB) | open (< 10 dB) | median BL |
|---|---|---|---|---|
| M2 (path) | HA01 5 / 15 Hz | 0% / 0% | 100% / 100% | 0.1 / 0.2 dB |
| M2 (path) | HA08S 5 / 15 Hz | 1% / 0.5% | 94% / 97% | 0.8 / 0.9 dB |
| M1 (impact coupling) | HA01 5 / 15 Hz | 0% / 1% | 92% / 50% | 7.1 / 9.7 dB |
| M1 (impact coupling) | HA08S 5 / 15 Hz | 1% / 11% | 80% / 21% | 6.5 / 14.1 dB |
| v1 (frozen, ±5 km) | HA01 5 / 15 Hz | 0% / 6% | 76% / 52% | 6.6 / 9.5 dB |
| v1 (frozen, ±5 km) | HA08S 5 / 15 Hz | 3% / 17% | 69% / 20% | 7.0 / 14.9 dB |

- **Both stations at the same cell** (all four station × frequency combinations above threshold): **0 cells** at 15,
  20, 25 and 30 dB on every metric. At 10 dB: v1 15 cells, scattered single latitudes; M1 1 cell (32.75°S); M2 0.
- **HA08S deep M2 cells:** 39.25°S at offsets −20, 0, +20 NM at 5 Hz (24–34 dB) and −20, 0 NM at 15 Hz (24–31 dB;
  +20 NM is 18.8 dB). Sills are
  526–576 m at 32.5–33.8°S, 82.4–83.0°E. Also 38.5°S +40 NM at 5 Hz (20.1 dB). Partial (10–20 dB) M2 cells cluster at
  38.25–39.25°S, 35.5°S, 34.0°S and 32.75–33.75°S, where the paths cross the Ninety East Ridge and the Broken Ridge
  junction at 87–88°E and 93.6°E, sills 600–1,400 m.
- **HA01:** the only M2 value ≥ 10 dB is 11.0 dB (32.25°S −40 NM, 15 Hz; sill 788 m at 32.0°S 96.3°E, Broken Ridge).
  Most HA01 path minima are the Naturaliste Plateau and the continental slope near the station (34°S, 110–114°E).
- **Surface-impact coupling (M1)** is weaker than over a flat deep ocean, especially to HA08S at 15 Hz (median
  +14 dB). This is a property of the near-surface source over deep water, not a blockage, and it varies cell to cell.
- **Absolute levels (context only):** median TL plus Francois–Garrison absorption for a surface source (M1) is about
  131 dB (HA01) and 133–135 dB (HA08S); M2 is about 100–104 dB. No source level or detection claim is made.
- Seabed sensitivity: the class at 20 dB agrees with the basalt seabed for 99.6% (M2), 96.9% (M1) and 93.5% (v1)
  of station × frequency cells.
- Station-depth sensitivity (H01W at 1,385 m, H08S1 at 1,413 m; offset-0 cells): the M2 class at 20 dB is unchanged in
  all 324 cases (|ΔBL| 95th percentile ≤ 2.7 dB). M1 is more fragile: at HA08S1, 15 Hz, 11 of 81 cells change class
  (|ΔBL| 95th percentile 6.9 dB), so near-surface coupling verdicts at single cells are not robust.

## What this does and does not say

- It says that in 2D the 7th arc between 20°S and 40°S is not in a bathymetric shadow of both IMS stations, and
  that HA01's view of the arc is clear. A sound that reached the sound channel anywhere on this arc section had an
  open 2D path to HA01, and to HA08S except near 39°S.
- It does not say an impact would have been *detected*: it makes no source level, noise or coupling claim. On
  8 Mar 2014, HA08S was swamped by airgun surveys (CMST 2014-30; LANL), and coupling of a surface source into the
  channel depends on local slope (Curtin).
- It does not establish a shadow anywhere. The model's blocked verdicts failed a held-out positive control (C3), so
  the 39.25°S feature is a 2D grazing of a shallow bank that 3D propagation may fill.
- Limitations: N×2D, no horizontal refraction or 3D diffraction; GMRT 30″ (the bank near 33.75°S was checked at full
  resolution: real, 224 m minimum); one climatological season; a fluid seabed; one element of each triplet (plus the
  depth sensitivity); arc at 10.7 km altitude.

## Files

`FREEZE.md` (A1–A4) · `src/` (env, pe, run, run2, cells, analyze) · `controls/` (C0a, C0b series, C1, C2, v2
controls) · `results/arc_v2.jsonl` (raw), `arc_bl.csv`, `summary.json`, `arc_bl_map.png`, `sens_v2.jsonl` ·
`research/STATION_FACTS.md` (sources for station positions and control observations).
