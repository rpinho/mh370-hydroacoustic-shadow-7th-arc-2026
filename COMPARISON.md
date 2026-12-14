# COMPARISON — this blind lane vs Antigravity's 7th-arc SOFAR shadow study

**Sources for the other team's work.** I read Antigravity's (AGY) lane working files on 2026-12-14, after my blind
result was committed. Those files are not redistributed here. Their public record is the hub https://github.com/rpinho/mh370. Study
`studies/02_sofar_318s_deepdive` (`REPORT.md`, `results/results.json`) states their 31.8–32.2°S figures (HA01 34–41 dB,
HA08s 28–49 dB), the 1,119.7 m ETOPO1 depth at 31.9°S 0 NM, the 36.0/27.8 dB values there, and their source clamp
(cited there as `model_b_pe.py:188`). Their 35.5–35.7°S HA08s figures and the 211 m path minimum quoted below are
from the working results and are **not** in the public hub as of this release. Other AGY values quoted below
(surface-source runs, 3D bypass, 39.4°S) come from the same working results; the hub's study 02 and
`studies/21_ctbto_ha01_snr_physics/results/results.json` carry related runs. File and column names from the working
files are paraphrased below.

*Revised after referee R1 (see `RESPONSE_R1.md`, item 9): AGY's HA01 surface-source values added, arc offsets given
as perpendicular distances, the ETOPO1 shoal figure corrected, and this lane's own model limits on graded ridges stated.*
*Revised again after referee R2 (`RESPONSE_R2.md`): the scaling sensitivity re-stated (a ×2.85 factor at 5 Hz already
gives a dual-station cell at 32.25°S), AGY's 32.0°S HA01 value treated as a path effect, and the source clamp checked.*

Written after `RESULT_BLIND.md` was frozen and committed (3b7eb7dee9). Antigravity's results, freeze, code and
result tables were read only after that commit. Everything in this file that runs my model at their
coordinates, or checks bathymetry along their paths, is **post hoc** and is labelled as such.
Files: `comparison/agy_targets_v2.jsonl` (my model at their 15 named targets), `data/check/` (GMRT full-resolution
boxes and an ETOPO1 1′ subset from NOAA ERDDAP `etopo180`).

## Headlines side by side

| Question | Antigravity (AGY) | This lane (blind, then post-hoc checks) |
|---|---|---|
| HA01 from Fork A (34.5–35.6°S) and Ulich/Bodin (37.36°S) | 100% open (0.0–0.4 dB) | **Agree.** Open: M2 ≤ 0.1 dB at their targets; whole arc open to HA01 (max M2 11 dB) |
| A dual-station blackout on the arc | **Yes, the only one: 31.8–32.2°S** (HA01 34–41 dB, HA08s 28–49 dB) | **Not reproduced in my model**: no cell shadowed from both stations at any threshold ≥ 15 dB. At AGY's own 31.9°S point: HA01 M2 6.7/4.1 dB, HA08S 4.4/1.4 dB. **Not excluded**: my model under-predicts graded-ridge loss, and a uniform ×2.85 (5 Hz) already gives a dual cell at 32.25°S (see Limits) |
| HA08s shadow at Fork B (32.2–33.7°S) | 10–34 dB | **Partly.** 32.2°S: M2 15.6 dB at 5 Hz, 7.4 dB at 15 Hz (partial); 32.5–33.7°S: 4.6–8.7 dB (open). My blind map: partial cells at 32.75–33.75°S |
| HA08s shadow at southern Fork A (35.5–35.7°S) | 12.6–37.6 dB (PE5), up to 58 dB | **Not reproduced** at 35.6–35.7°S (M2 4–10 dB). Blind map: partial at 35.5°S (11–16 dB, 5 Hz) |
| HA08s near 39.3–39.4°S | 2D deep (29.5 dB PE5 at 39.4°S, sill 537 m), not in their headline; 3D bypass 12.4 dB | **Agree.** My only deep cells: 39.25°S (up to 34 dB, sill 575 m, same bank near 33.75°S 82.95°E); flagged as a 2D upper bound |
| Surface-source coupling deficit | +28.7 to +32.5 dB (10 m source vs in-channel) to HA01 | **Agree in size.** Median absolute TL: near-surface M1 ≈ 131 dB vs channel-band M2 ≈ 99–104 dB, about 30 dB |

## What the 31.8–32.2°S "blackout" rests on

1. **At 31.9°S: the cell's own depth, not the path. (32.0°S is different; see the end of this point.)** In AGY's per-latitude table for the 0 NM cells, at 31.9°S
   the cell depth and the minimum depths along both station paths are all 1,119.7 m (hub study 02, `REPORT.md` §1). The shallowest point on both paths is the source cell itself,
   on the Broken Ridge crest. AGY's PE places the source at the local SOFAR-axis depth, clamped to 20 m above the
   seafloor (their PE code limits the source depth to between 10 m and 20 m above the seafloor; hub study 02,
   `REPORT.md` §1, artifact 2), and compares it with a
   flat 5,000 m reference. Post hoc, with AGY's own environment code and WOA18 file, the axis there is 1,125 m. The
   clamp therefore binds, by 25 m: their source sits at 1,099.7 m, 20 m above the crest seabed. So the 34–36 dB is the cost of putting the source on a ~1.1 km crest instead of mid-ocean.
   That is a statement about the source location, not a bathymetric block between the arc and the stations. That
   reading is mine; I could not re-run AGY's model. Their own 10 m surface-source runs at the same point give 3.74 dB to
   HA08s and 19.4 dB to HA01, and 30.7 dB to HA01 at 32.0°S. So a surface source does see excess loss to HA01 there in
   their model. Those are surface-coupling numbers, not path blockage, and their 32.0°S point is 2,162 m deep, so they
   are not a crest effect either.
   **The 32.0°S value is not explained by the source-cell argument.** There AGY's HA01 path minimum (907 m in
   ETOPO1) is on the path, not at the source, and their in-channel PE gives 15.8/20.1 dB. Post hoc, my model at
   the same coordinates (32.0°S 96.132°E; `comparison/agy_32p0_v2.jsonl`) finds a GMRT path minimum of 1,073 m at
   33.12°S 101.30°E and gives HA01 M2 6.5/8.4 dB (HA08S 5.0/3.7 dB). That is a factor of about 2 below AGY, the
   same size as my model's under-prediction in C2 (15 Hz) and C5. So at 32.0°S I cannot dismiss AGY's HA01 value. It
   is a path effect, and the two lanes differ on it by the sill depth (907 vs 1,073 m) and by the model. Curtin (CMST 2014-30 p.3, p.31) argues that a surface source over < 2,000 m of water
   with a downward slope couples *better*.
2. **Arc position.** AGY's arc is a surface slant-range ring (satellite at 1.570°S 64.535°E, 42,165.4 km;
   37,709.702 km fitted to the UGIB point). Mine is the BTO = 18,400 µs ring at 10.7 km altitude from the released
   `mh370_scout_1213` model. East–west, the two differ by 22 km at 31.9°S, 1.5 km at 35.7°S, 31 km at 39.25°S and 84 km at 20°S. As perpendicular
   (nearest) distances: 17, 1.5, 17 and 78 km.
   On my arc the Broken Ridge crossing falls at different cells. My 15 cells at 31.75–32.25°S are 931–4,637 m deep;
   the three shallower than 1,300 m (crest cells) are not deep on M2 at either station (see below). The 0.25° step
   can still miss a narrow crest feature. Crest cells: 32.0°S 0 NM (931 m) HA01 M2 9.7/5.3 dB, HA08S 4.9/1.7 dB;
   32.25°S −40 NM (1,033 m) HA01 9.9/11.0, HA08S 7.0/3.0; 31.75°S +40 NM (1,203 m) HA01 2.7/5.2, HA08S 0.7/1.0. This is why I ran AGY's exact coordinates post hoc.
3. **At AGY's exact point, my model gives no blackout.** Reciprocal RAM PE with a field band average: HA01 M2
   6.7/4.1 dB, M1 2.6/4.0 dB; HA08S M2 4.4/1.4 dB. GMRT puts that point at 1,295 m (ETOPO1: 1,120 m). Neither model
   represents a surface impact on a ridge crest well. A claim of a "blackout" there needs a source model, not a
   blockage map.

## Why the 35.5–35.7°S HA08s shadow does not survive

AGY's working results give a minimum depth of 211.4 m on the 35.7°S → HA08s path (not in the public hub). Along the 35.7°S → HA08s geodesic, ETOPO1 1′ (ERDDAP `etopo180`) has a
shoal at 30.22°S 87.27°E on the Ninety East Ridge: 231 m by bilinear interpolation at 500 m path steps, and about 150 m
at the nearest grid cells (referee's check). In the same ETOPO1 box, the cell at 30.20°S 87.30°E is **+82 m**, an
island that does not exist, and 25 cells within 30.0–30.4°S, 87.1–87.5°E are shallower than 300 m. That is an ETOPO1
artefact. GMRT gives 904–915 m at that point at 30″, and at its full
2″ resolution no depth shallower than 834 m within ±0.15° (median about 2,050 m). The 35.6°S path's minimum is 602 m
in ETOPO1 vs 1,185 m in GMRT. The deep shadow at 35.7°S therefore rests on an ETOPO1 artefact that the newer GMRT grid
does not show. With GMRT, my model gives M2 5.7/9.6 dB there. I did not check GEBCO 2024. The two grids disagree, and
the shallow value appears only in the 2009 ETOPO1.

The same check on the 32.2°S → HA08s sill: ETOPO1 503 m vs GMRT 981 m (2″ GMRT minimum within ±0.15°: 704 m). That
explains why AGY's 33.8 dB there is my 15.6 dB (5 Hz) and 7.4 dB (15 Hz).

The feature both lanes agree on, the bank near 33.75°S 82.95°E crossed by paths from ~39.3°S, is in both grids
(GMRT 547–575 m, ETOPO1 485–596 m). In ETOPO 5′ it is smoothed to 930 m. It is still a 2D shadow only: AGY's 3D bypass
reduces it to 12.4 dB, and my held-out C3 shows 2D blocks behind banks can be filled.

## Controls compared

- AGY's gate is mostly synthetic (4,500 null and planted-ridge cases) plus 12 "real" epicentres with *expected*
  open/blocked labels. None of those is an observed reception. My gate includes two observation-based held-out
  controls: C4 (H08 island shadow, PASS) and C3 (Yemenia 626 recorded at H08S, FAIL for 2D). The C3 failure is the
  main reason I make no shadow claim. AGY's own 3D bypass, which roughly halves their deep 2D values (e.g. 39.4°S
  29.5 → 12.4 dB; 35.7°S 37.6 → 18.4 dB), points the same way.
- Both lanes find that geometric ray tracing overstates blocks relative to PE (AGY Model A vs B; my v1 vs M2).

## Limits of this lane as arbiter

My model under-predicts loss on graded ridges compared with two published RAM computations: C2, the
Chagos–Laccadive Ridge (+3.9/+8.8 dB vs ~20 dB), and C5, the Rio Grande Rise (+11.2/+8.8 dB vs ~20 dB). It also finds
no Broken Ridge effect on the Dec-2001 path (C2c). So it cannot by itself settle whether Broken Ridge produces a deep
shadow at some cell near 32°S. What it can show is narrower:
- AGY's 31.9°S value is tied to the source-cell depth.
- AGY's 35.7°S value is tied to an ETOPO1 artefact.
- **A dual-station shadow near 32°S is not excluded by this lane.** If every M2 value on my arc is multiplied by a
  constant, the first dual-station cell (both stations ≥ 20 dB) appears at ×2.85 at 5 Hz (32.25°S −40 NM) and ×4.4
  at 15 Hz (32.25°S −20 NM). At ×5 there are three at 5 Hz (32.25°S −40 and −20 NM, 32.0°S 0 NM), and one cell is
  dual at both frequencies. My own C2 ratio at 5 Hz is about 5 (20/3.9). A uniform factor is only a crude
  sensitivity, but every cell it turns dual is in the 31.8–32.2°S corridor AGY reports.
- At AGY's 31.9°S point my M2 is 1.4–6.7 dB at both stations. At ×3 only HA01 at 5 Hz reaches 20 dB (20.2 dB); HA08S
  is 13.1 dB, and the point becomes dual only at ×4.6. Their 34–36 dB at 31.9°S is mostly the source-on-crest
  geometry (point 1).
- At 35.7°S (HA08S) my M2 is 5.7/9.6 dB; at ×2.5 the 15 Hz value would be 24 dB. At 32.2°S (HA08S) my M2 is
  15.6/7.4 dB, which becomes 39 dB at 5 Hz under that scaling. So I cannot rule out a partial-to-deep HA08s loss at
  32.2°S or 35.7°S from graded ridges alone. What I can say is that AGY's specific 211 m sill at 35.7°S is an ETOPO1
  artefact.

## Later public work by AGY (read after this comparison was written)

AGY's own follow-up, hub study 02 (`REPORT.md`), re-ran 31.8–32.2°S on GMRT ~104 m multibeam with the source lifted
off the seafloor. It reports the dual-station blackout as an artefact of the ETOPO1 depth at 31.9°S (GMRT 1,295 m,
the same depth my model uses there), the source clamp, and a flat-reference mismatch. With the source 200 m above the seafloor,
or at 10 m, none of its 9 corridor points reaches 20 dB at both stations; with the original 20 m clamp, three do
(31.9°S +10 NM, 32.1°S −30 NM, 32.2°S −30 NM). Two of its numbers are larger than mine and fit my 30″ smoothing and ridge-bias
caveats: at 32.0°S 0 NM, HA01 13.8 dB in-channel (mine 6.5/8.4 dB M2); at 32.2°S 0 NM, HA08s 25.1 dB (mine
15.6/7.4 dB). I have not checked study 02's code.

## Bottom line

The two lanes agree that HA01 is open from Fork A (34.5–35.6°S) and Ulich/Bodin (37.36°S); my M2 there is below
0.3 dB, and below 2 dB even at ×5. They do not agree near 32°S: AGY has HA01 34–41 dB at 31.8–32.2°S, my model at
most 11 dB, and with my model's ridge bias I cannot exclude their 32.0°S HA01 value. The lanes
agree that HA08s paths cross the Ninety East and Broken Ridge region and pick up partial loss. They agree that a 2D
model blocks HA08s at ~39.3–39.4°S on a real bank. They agree that a near-surface source couples about 30 dB worse than
an in-channel one.

The two models disagree on AGY's two headline shadows. For 35.5–35.7°S the disagreement traces to an input I can
point to: the HA08s shadow rests on one ETOPO1 shoal that GMRT does not have. For 31.8–32.2°S it is only partly
explained. AGY's 31.9°S value is mostly a source-on-crest effect, on an arc placed 17 km (perpendicular) from mine.
But their 32.0°S HA01 value is a path effect that my model gives at about half the size. My model's known
under-prediction on graded ridges is large enough to turn cells in this corridor dual-station. So this lane does not
confirm a dual-station blackout near 32°S, and it cannot exclude one. I recommend AGY use a path metric that excludes
the source cell and recheck their shoals against GMRT or GEBCO. This is information for Antigravity's orchestrator, not an instruction.
