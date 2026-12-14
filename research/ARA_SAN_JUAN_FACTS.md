# ARA San Juan (15 Nov 2017) at IMS HA10 / HA04: facts for a graded-sill control

Compiled 2026-12-14, web research only. Every number carries its source. Quotes are short;
everything else is paraphrase. "V21" = Vergoz, Cansi, Cano & Gaillard 2021, *Pure Appl. Geophys.*
178, doi:10.1007/s00024-020-02625-7 (CC-BY; note: PAGEOPH, not GJI).
"N21" = Nielsen et al. 2021 (online 2020), "CTBTO's Data and Analysis Pertaining to the Search for
the Missing Argentine Submarine ARA San Juan", *Pure Appl. Geophys.*, doi:10.1007/s00024-020-02445-9 (CC-BY).
"D19" = Dall'Osto 2019, JASA 146(3):2104-2112, doi:10.1121/1.5125251 (closed access; only abstract read).

Section names below are from the Springer HTML full text (the PDFs are behind a bot challenge;
read in a browser at https://link.springer.com/article/10.1007/s00024-020-02625-7 and
https://link.springer.com/article/10.1007/s00024-020-02445-9).

## IMPORTANT correction to the brief

The ~20 dB Rio Grande Rise figure is from **V21 (Vergoz et al., PAGEOPH)**, not from Dall'Osto 2019.
D19's abstract is about 3-D (bathymetrically refracted, continental-slope) arrivals used as a
"virtual station" for triangulation; it does not mention the Rio Grande Rise or a dB loss
(abstract via Semantic Scholar API, https://api.semanticscholar.org/graph/v1/paper/DOI:10.1121/1.5125251?fields=abstract).
Dall'Osto's companion Acoustics Today piece (Winter 2019, pp. 24-28,
https://acousticstoday.org/issues/2019AT/Winter2019/files/basic-html/page26.html) also has no
Rio Grande Rise / dB statement. I could not read D19's full text, so "D19 says nothing about RGR"
is unverified for the body of the paper.

## 1. Station positions and depths

FDSN (EarthScope), `net=IM`, queried 2026-12-14:
https://service.earthscope.org/fdsnws/station/1/query?net=IM&sta=H10*&level=channel&format=text
(Elevation field is negative = sensor depth below sea surface; Depth field = 0; channel EDH, 250 sps,
"1 to 100 Hz HiTech hydrophone"; epoch from 2004-09-14, open-ended.)

| Sensor | Lat | Lon | Depth (m) |
|---|---|---|---|
| H10N1 | -7.845673 | -14.48023 | 847 |
| H10N2 | -7.82779 | -14.48748 | 845 |
| H10N3 | -7.84093 | -14.50168 | 850 |
| H10S1 | -8.941177 | -14.64843 | 865 |
| H10S2 | -8.9591 | -14.64531 | 852 |
| H10S3 | -8.95274 | -14.6629 | 863 |

- H04 (Crozet): **not served** by EarthScope FDSN (`sta=H04*` returns nothing; same URL with H04*).
  - V21 Sect. 2.1 gives hydrophone depths "~500 m for H04S and ~800 m for H10N".
  - CTBTO EGU2017-17661 (Nielsen et al., https://meetingorganizer.copernicus.org/EGU2017/EGU2017-17661.pdf?pdf):
    water depth "approximately 1200 m", riser cable "approximately 700 m"; triplets 2 km triangles,
    north and south of Crozet.
  - UNVERIFIED (search-engine snippet of a CTBTO poster; the page now redirects to a "migrated to REMUX"
    stub, https://ctnw.ctbto.org/ctnw/event/3239/posters/B6FEA22F10044A6E9C8168B41723F7D0):
    H04S at about S46°53', E051°48', hydrophone depth 550 m; H04N at about S46°11', E051°35'.
    Per-element H04S1-3 coordinates not found publicly.
- H04N was not operating: V21 Sect. 1.1, "North triplet of Crozet Island station H04N was not operational".

## 2. Source position, time, frequency content

- Wreck used by V21 (Introduction): 45.950 S, 59.773 W (from La Nación / Wikipedia). V21's relocation:
  45.97°S, 59.81°W, 3.5 km from the wreck; origin 2017-11-15 13:51:05 ± 9 s UTC (V21 Sect. 3).
- Wreck depth: N21 abstract, "approximately 900 metres depth".
- Source depth in models: V21 uses "an arbitrary source depth of 500 m" (Sect. 2.1); N21 uses 700 m at 5 Hz
  and sweeps 50-800 m (Sect. 3).
- Ranges: V21, H10N 6035 km, H04S 7760 km (Fig. 1 caption). N21: H10N "approximately 6050 km".
- Frequency content (V21 Sect. 1.3): at H10N energy above noise "between 1 and 80 Hz"; dominant
  "between 7 and 10 Hz" (calibration charge: 15-20 Hz); signal ~10 s long at H10N, ~30 s at H04S.
  H04S loses >40 Hz (attributed to Antarctic ice interaction, citing Nielsen). PMCC used 10 bands, 1-40 Hz.
- Back-azimuths (V21 Sect. 1.4): 217.1 ± 0.05° at H10N, 223.6 ± 0.1° at H04S.
- Calibration event (for a second, known-depth source): Mark 54 depth charge, 2017-12-01 ~20:04 UTC,
  45°40.0'S 59°24.90'W, ~102 kg TNT eq., ~30 m depth from bubble delay (N21 Sect. 2); V21 uses
  45.666°S, 59.240°W, planned 38 m.

## 3. Observations per station

- **H10N** (V21 Sect. 1.3): peak overpressure "139 dB re 1 µPa" (San Juan) vs 130 dB (calibration);
  high SNR, ~10 s duration. N21 Sect. 2.1: SNR "up to 30 dB" for 15 Nov, 10-20 dB for 1 Dec.
- **H04S** (V21 Sect. 1.3): peak overpressure "134 dB re 1 µPa" (San Juan) vs 122 dB (calibration);
  more dispersed, mode-1 upsweep 3-15 Hz.
- **H04S vs H10N**: N21 Sect. 2.1, received levels at H04S "are higher at the lower frequencies than
  those at H10N", despite >1500 km longer path. V21 Sect. 2.1 likewise: "the received levels are higher
  at H04S than at H10N" (spectral levels; note peak overpressure is the reverse, 139 vs 134 dB).
  V21: H10N/H04S amplitude ratios differ between events (5 dB San Juan, 8 dB calibration).
- **H10S**: received both events. N21 Sect. 2: H10S1 has strong electronic noise and is excluded;
  cross-talk contaminates H10S2/3, so "The H10S triplet will for that reason not be considered further".
  V21 Sect. 1.1: H10S signals "very close to those of H10N", not shown; H10S1 not working, so no array
  processing. V21 used two H10S arrival times in its preliminary location. **No H10S received level is
  published.** H10S is ~125 km south of H10N (cited in search summary of a later JASA letter; consistent
  with the FDSN coordinates: ~1.1° latitude apart). Both H10 paths from the source run bearing ~NE
  through the same South Atlantic; given the 1.1° offset at 6000 km, the H10S geodesic almost surely also
  crosses the Rio Grande Rise region, so it is **not** a clean "open" control path (see Sect. 5 check).

## 4. Rio Grande Rise effect (the number you want)

- V21 Sect. 1.2: Rio Grande Rise "culminates at 700 m depth" and "partially blocks the propagation
  to H10N". Fig. 1 marks 400 m and 1000 m isobaths as the depths where intersections matter.
  The H10N and H04S profiles otherwise show no major blocking structures.
- V21 Sect. 2.1 (2-D PE, RAM, GDEM3.0, 7 Hz, source 500 m, receiver 800 m): at the Rio Grande Rise
  "signal amplitudes are divided by 10, corresponding to a transmission loss drop of 20 dB"; energy
  then re-couples into the SOFAR channel and propagates with low loss to H10N.
  Caveat, same section: value "very sensitive to the precise shape and depth" of the Rise; a
  sensitivity study would be needed. Only in-plane (2-D) scattering modelled; 3-D effects not studied.
  Total modelled loss: 138 dB at H10N vs 132 dB at H04S (7 Hz), i.e. model predicts lower level at
  H10N despite H04S being ~2000 km farther.
- N21 Sect. 3 (2-D PE, RAM, Copernicus T/S, GEBCO 2003, 5 Hz, source 700 m, receiver 800 m): field is
  SOFAR-guided to "around 2500 km", then "scattered and attenuated" by the Rio Grande Rise, then
  re-guided and "practically undisturbed" to H10N. Also scattering at the H10N mooring seamount.
  No dB number for the Rise given in text. Band-averaged (1-100 Hz) TL at 6050 km drops ~15 dB as
  source depth goes from 50 to 300 m, more gradual below 300 m.
- **Sign and size:** an extra loss (TL increase) of ~20 dB at 7 Hz across the Rise in a 2-D PE model.
  This is a **model** number, not a measured blockage; there is no measured "with vs without Rise"
  comparison. The observational hint is indirect: H04S spectral levels exceed H10N at low frequency
  despite the longer path, and both papers attribute part of that to the Rise.

## 5. Crest depth along the actual geodesic (own check, GMRT PointServer)

Method: spherical great circle from the wreck (45.9497°S, 59.7728°W) to H10N1 and to H10S1, 601 points
(~10 km spacing), GMRT PointServer elevation queried for points at 1800-3300 km range
(https://www.gmrt.org/services/PointServer?latitude=..&longitude=..&format=json). Script:
/private/tmp/claude-501/s/614076702777/scratchpad/geo.py (scratch). 10 km spacing can miss the true
shallowest point; treat as an upper bound on crest depth.

| Path | Geodesic length | Shallowest sample | Where (range, lat, lon) | Samples shallower than 1000 m |
|---|---|---|---|---|
| wreck -> H10N1 | 6045 km | **675 m** | 2700 km, 30.82°S 35.27°W | 4 (2640-2720 km) |
| wreck -> H10S1 | 5937 km | **785 m** | 2672 km, 31.19°S 35.25°W | 6 (2642-2741 km) |

Consistent with V21 ("culminates at 700 m") and N21 (Rise at ~2500+ km). Both H10 paths cross the
Rise crest above the ~800-1000 m SOFAR axis; H10S's crest is ~110 m deeper in this sampling, so H10S
is a *slightly less blocked* path, not an open one. The graded contrast between them is small and
H10S data quality is poor (H10S1 dead, cross-talk on S2/S3). H04S (the polar path) is the only
genuinely unblocked-by-RGR comparison, but it differs in nearly everything else (range, polar duct,
ice, receiver depth ~500 m).
