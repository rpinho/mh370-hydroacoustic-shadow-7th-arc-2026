# MH370 7th arc: where would bathymetry block sound from a surface impact reaching HA01 and HA08?

A blind N×2D parabolic-equation map of the paths from MH370's 7th arc (20°S–40°S, ±40 NM) to the
two IMS hydroacoustic stations operating on 8 March 2014: HA01 (Cape Leeuwin, H01W) and HA08 (Diego Garcia, south
triplet H08S).

> **Note.** [RESULT_BLIND.md](RESULT_BLIND.md) is kept byte-identical as the frozen blind record, and it is superseded
> by [RESULT_R1.md](RESULT_R1.md). It contains statements the controls do not support: that the open calls are
> robust, that the model's errors run toward too much blocking, and that where it says open it "agrees with every
> observation available". Two published computations (C2, C5) point to under-blocking, and one ambiguous
> observation (C2c) may too.

**Result ([RESULT_R1.md](RESULT_R1.md)):**
- In this model, no cell on the arc is in a path shadow of both stations, at 5 or 15 Hz. That result is not robust
  to the model's known bias. The model gives less loss on graded ridges than two published computations, by about
  ×2 to ×5. With every path loss multiplied by 2.85 (5 Hz) or 4.4 (15 Hz), the first dual-station cell appears, at
  32.25°S, near the Broken Ridge. So a dual-station shadow near 32°S is neither shown nor excluded.
- In this model HA01 has an open path from the whole arc section (path loss ≤ 11 dB). That "open" carries the same
  ridge-bias caveat. The highest values are where the paths cross the Broken Ridge near 32°S, and they turn deep
  under the scaling sensitivity. At ×2.5, HA01 has deep cells at 32.25°S −40 NM (5 and 15 Hz) and 32.0°S 0 NM (5 Hz). At Fork A (34.5–35.6°S) and near 37.36°S, HA01 stays
  below 2 dB even at ×5.
- HA08S is open for 94–97% of cells. The 2D model's only deep values are near 39.25°S, where the paths cross a bank
  near 33.75°S 82.95°E.
- No shadow claim is made, because the model failed controls in both directions: it over-blocks around banks and
  under-blocks graded ridges.
- This is not a detection study: no source level or noise is modelled.

**DOI:** [10.5281/zenodo.25212037](https://doi.org/10.5281/zenodo.25212037) (v1.0.0; concept DOI 10.5281/zenodo.25212036).

**Status:** not peer-reviewed. Reviewed by a blind clean-room AI referee (Claude): R1 REVISE, addressed in
[RESPONSE_R1.md](RESPONSE_R1.md); R2 REVISE, addressed in [RESPONSE_R2.md](RESPONSE_R2.md); R3 ACCEPT with non-fatal wording items, addressed in
[RESPONSE_R3.md](RESPONSE_R3.md). The reports are in `referee/`; the referee prompts are kept with the authors.

## Reading order

1. [FREEZE.md](FREEZE.md): the author-recorded design freeze (git-timestamped, not externally registered) and addenda A1–A5, in the order written.
2. [RESULT_BLIND.md](RESULT_BLIND.md): the blind result, frozen before reading the other team's work. Kept as
   written, and superseded (see the note above).
3. [RESULT_R1.md](RESULT_R1.md): the revised claim after referees R1–R3. **Read this one for the result.**
4. [COMPARISON.md](COMPARISON.md): comparison with an independent team's result, written after the blind result.
5. `referee/`: the referee reports.

## Method in short

- **Model:** RAM split-step Padé PE via the `pyram` port, used with reciprocity. The source sits at the hydrophone
  (H01W2 at 1,046 m, H08S2 at 1,356 m; FDSN network IM) and the field is read at each cell.
- **Environment:** GMRT GridServer 'low' bathymetry (~30″); WOA23 Jan–Mar temperature and salinity, converted with
  Mackenzie (1981); fluid seabed (sensitivity: basalt).
- **Grid:** dz = λ/40, dr = 2λ.
- **Cells:** 405 cells on the 00:19:29 BTO ring at 10.7 km altitude.
- **Metrics:**
  - M2 (path blockage): 200 m to min(2,000 m, seafloor − 50 m), ±40 km, compared with a flat 5,500 m reference.
  - M1: near-surface 10–50 m.
  - v1: the original frozen metric (near-surface, ±5 km). It failed its controls and is kept for the record.

## Reproduce

Python 3.12+ with numpy, scipy, numba, netCDF4, matplotlib, pyproj, pyram.

```bash
src/fetch.sh && src/fetch_north.sh
```

```bash
python controls/c0a_pekeris.py
```

```bash
python src/run2.py results/arc_jobs.json results/arc_v2.jsonl 3
```

```bash
python src/analyze.py
```

- `fetch.sh` and `fetch_north.sh` download the GMRT tiles and WOA23 (about 330 MB). They are not redistributed here;
  see Data.
- `c0a_pekeris.py` is control C0a.
- The arc run takes about 3 h on 3 cores (810 paths).
- C5 uses the South Atlantic: `src/fetch_atlantic.sh`, then `HS_REGION=atlantic python controls/c5_rgr.py`.
- The first call builds a 30″ bathymetry mosaic in about a minute. The NaN fill is done in row chunks to keep memory
  down (after R2; checked byte-identical against the saved Atlantic mosaic).

## Notes on the output files

- `controls/c2_c0b_result.json` says `"pass": false` for C0b and C2. That is the frozen rule's outcome at the time.
  See FREEZE A2 and RESULT_R1 for how C0b was then passed under a clarified rule.
- Some records in `controls/v2_out.jsonl` and `controls/v2_c0b_*.jsonl` are errors ("path leaves the bathymetry
  mosaic"). Those are the Dec-2001 control paths, which extend past 125°E. They were not run under v2.
- BL values above about 200 dB mean the field fell into the absorbing layer: a total 2D block over land or a bank.
  They are not physical numbers.

## Data

- GMRT (Ryan et al. 2009, doi:10.1029/2008GC002332; CC-BY 4.0) and WOA23 (NOAA NCEI) are downloaded by the scripts,
  not redistributed.
- `data/check/` (GMRT full-resolution boxes and an ETOPO1 1′ subset from NOAA ERDDAP `etopo180`, used in
  COMPARISON.md) is not redistributed either. `src/fetch_check.sh` downloads it.
- The 7th-arc points come from the released `mh370-bto-bfo-end-point-2026` model (doi:10.5281/zenodo.25199355).
- Station positions and the control observations are in `research/`, with sources.

## How this was made

Ricardo Pinho directed the work. AI agents (Claude) wrote the code and ran the analysis. A separate blind,
clean-room AI referee (Claude) reviewed it.

License: CC-BY-4.0.
