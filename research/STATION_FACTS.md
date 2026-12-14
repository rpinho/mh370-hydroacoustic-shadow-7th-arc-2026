# STATION_FACTS: HA01 / HA08 geometry, MH370 hydroacoustic findings, blockage controls

Compiled 2026-12-14 from web sources only. Every number has a URL and a page/section pointer.
"ATSB-OS" = ATSB, *The Operational Search for MH370* (AE-2014-054, 3 Oct 2017). Live URL
https://www.atsb.gov.au/sites/default/files/media/5773565/operational-search-for-mh370_final_3oct2017.pdf
(the ATSB server refused scripted fetches; text read from the Wayback copy
http://web.archive.org/web/20221106053826/https://www.atsb.gov.au/media/5773565/operational-search-for-mh370_final_3oct2017.pdf).
**The full Curtin report (CMST 2014-30) is reproduced as ATSB-OS Appendix H**, the Scott Reef
follow-up as Appendix I, the LANL report as Appendix J. Page refs below: "CMST p.N" = the report's own
page number; ATSB-OS PDF page = 368 + N.

## 1. Hydrophone coordinates and depths

### 1a. Per-element (FDSN station service, network IM)
Source: https://service.earthscope.org/fdsnws/station/1/query?net=IM&sta=H01W*,H08*&level=channel&format=text
(queried 2026-12-14; "Elevation" column, metres, negative = below sea level; 250 Hz sample rate).

| Element | Lat | Lon | Elev (m) | Epoch |
|---|---|---|---|---|
| H01W1 | -34.892899 | 114.153900 | -1063 | 2001-08-28 – |
| H01W2 | -34.897079 | 114.134033 | -1046 | 2004-06-02 – |
| H01W3 | -34.880932 | 114.139977 | -1056 | 2004-06-02 – |
| H08S1 | -7.645300 | 72.474403 | -1413 | 2002-01-17 – |
| H08S2 | -7.645340 | 72.493248 | -1356 | 2002-01-17 – |
| H08S3 | -7.627500 | 72.483833 | -1359 | 2002-01-17 – |
| H08N1 | -6.342100 | 71.014297 | -1248 | 2002-01-17 – |
| H08N2 | -6.325060 | 71.000053 | -1243 | 2002-01-17 – |
| H08N3 | -6.345440 | 70.991882 | -1182 | 2002-01-17 – |

(H01W2/W3 had slightly different pre-2004 positions: -34.897099/114.134003 and -34.880901/114.1399.)

### 1b. Station-level table (CTBTO)
CTBTO Spectrum 22 (Aug 2014), "The hydroacoustic network", Fig. 1 table, magazine p.19:
https://www.ctbto.org/sites/default/files/2022-08/spectrum_22_web.pdf

| Station | Lat | Lon | Hydrophone depth (m) | Water depth (m) |
|---|---|---|---|---|
| HA01W | -34.892 | 114.153 | 1055 | 1558 |
| HA08N | -6.342 | 71.014 | 1250 | 2300 |
| HA08S | -7.645 | 72.474 | 1350 | 1800 |

Same page: all cabled stations have two triplets "except for HA01 at Cape Leeuwin which has only one";
elements are ~2 km apart; hydrophones "are floated at the depth which provides optimal sound propagation".

### 1c. Conflicting H01 depths (flag)
Kadri et al. 2017, Sci. Rep. 7:13357, section "Signal processing and bearing calculation"
(https://pmc.ncbi.nlm.nih.gov/articles/PMC5654828/) list "Channel 1: latitude −34.89299, longitude
114.15398, depth 1385 m"; Channel 2 −34.89848, 114.13385, 1473 m; Channel 3 −34.88316, 114.13608, 1419 m.
These depths (and the Ch2/Ch3 positions, which differ by ~100-500 m from FDSN) do not match FDSN
(~1050 m) or CTBTO (1055 m); they may be water depths. Use FDSN/CTBTO for the receiver depth.
(The "HA08, at −65.5445°, 32.4730°" in the same paper is a triangulated *source* location, not HA08.)

### 1d. Triplet geometry and SOFAR axis
- Hanson 2001 (SAIC/DTRA, 23rd Seismic Research Review), abstract p.1:
  https://www.ldeo.columbia.edu/res/pi/Monitoring/Doc/Srr_2001/Screen/05-02.pdf
  "The northern triad is 190 km northwest of the Diego Garcia atoll, and the southern triad is 30 km
  south of the atoll"; triangles with "sides approximately 2.5 km"; hydrophones "suspended near the
  sound channel axis depth by subsurface buoys".
- CMST 2014-30 p.28: Deep Sound Channel axis "lies somewhere between 800-1200 m depth depending on
  latitude". ATSB-OS p.114: SOFAR layer "At a depth of about 1,000 m". No source found giving a
  station-specific axis depth; derive it from WOA/GDEM at each site.
- Station status 8 Mar 2014: CMST media release (4 Jun 2014) p.3: "Only the southern HA08 array was
  operational at the time MH370 was lost." https://cmst.curtin.edu.au/wp-content/uploads/sites/4/2016/03/MH370-media-release-2014.pdf
  CMST 2014-30 p.5: HA08S and HA01 "were the only operational CTBTO hydroacoustic stations in the
  Indian ocean at the time" (HA04 Crozet down until 2017 per Kadri 2024, below). HA08N back online
  17 Jun 2026: https://www.ctbto.org/news-and-events/news/ha08-north-repaired-full-hydroacoustic-coverage-achieved-first-ims

## 2. What Curtin / ATSB / LANL / Kadri concluded

### 2a. The ~01:34 UTC event (CMST 2014-30, Duncan, Gavrilov, McCauley, 23 Jun 2014)
- RCS (IMOS Perth Canyon logger, seabed, 450 m water depth) peak arrival "01:33:44 UTC +/- 4 seconds";
  HA01 peak arrival "01:34:50 UTC +/- 3seconds" (CMST p.6).
- Bearing from HA01: "301.6° +/- 0.75°" (CMST p.6). Signal SNR "poor on a single HA01 hydrophone"
  but strongly correlated across the triplet (p.6).
- Most probable source 5.93°S, 77.22°E; 4961.6 km from HA01; travel time 3338.4 s; emitted
  ~00:39:11 UTC (p.6, Table 1 p.11). Group velocities 1486.20 m/s (to HA01) and 1486.35 m/s (to RCS)
  from adiabatic normal modes + WOA2005 (p.7). Uncertainty box with +/-1°, +/-7 s runs from 16.6°N 53.1°E
  to 23.0°S 96.3°E (Table 2, p.11), i.e. very elongated along the bearing.
- To lie on the 7th arc the arrival-time difference "would have to be 17 seconds less than measured"
  (p.25). If on the arc, emission would be 01:16:19 UTC, "some 25 minutes after the latest time"
  MH370 could have hit the water (p.26).
- HA01 automatic detections 00:10-08:00 UTC: vast majority from "the Antarctic sector, which extends
  from 158° to 209°"; the 01:34:50 arrival is "the only signal over this time period that originated
  from a northerly direction" (p.14).
- Conclusion: most likely explanation is a natural source unrelated to MH370 (p.2, p.26).
- Follow-up (ATSB-OS App. I, Duncan, McCauley, Gavrilov, 4 Sep 2014): Scott Reef IMOS logger
  (15°29.002'S, 121°15.060'E) arrival at 01:32:49 UTC; least-squares fix 2.11°N, 69.31°E (SD 0.67°,
  0.96°), event time 00:25:13.3 UTC (App. I Table 1, ATSB-OS PDF p.405); "near the geologically active
  Carlsberg Ridge", "likely that the event is of geological origin"; fix is "about 400km southeast" of
  the Dall'Osto & Dahl (APL-UW, Jul 2014) fix "based on a low frequency arrival at HA08S" (PDF p.404).
  ATSB-OS p.115: source "likely of geological origin and originating from the Carlsberg Ridge".

### 2b. HA08S on 8 Mar 2014
- CMST 2014-30 sec. 6 (p.20-24), Table 4: HA08S detections 00:00-03:00 UTC were seismic surveys at
  bearings 34.9-35.4° (Sri Lanka / Bay of Bengal) and 113.0-113.6° (TGS Huzzas 3D survey, NW Australia),
  plus one at 168.05° ("Possibly ice cracking") and one at 92.5-93.5° ("Small earthquake in the Java
  Trench"). "Neither of the discreet detections is consistent with the HA01 data" (p.20).
  HA08S bearing check against TGS navigation: "mean bearing offset of 0.6°" (p.23).
- Coupling control in the same report (p.22): the TGS survey (continental slope, ~260 m water) was
  received at HA08S; the Woodside Centaurus survey ("fairly flat seabed in just over 1000 m of water")
  "was not detected" — shallow sources need "a favourably sloping seabed" to enter the sound channel.
- CMST media release (4 Jun 2014), Fig. 3 caption, p.6: "The signal was not received at HA08S which
  could be due to it being blocked by shallow water to the north or northwest of this station or poor
  coupling of the signal into the Deep Sound Channel due to an unfavorable seabed slope."
- Nature news (Butler, 12 Jun 2014, vol 510 p.199): Duncan analysed Diego Garcia data "but found
  nothing. The data were too polluted by noises from seismic surveys".
  https://cmst.curtin.edu.au/wp-content/uploads/sites/4/2016/03/duncan_sound_clue_in_hunt_for_MH370_jun14.pdf
- LANL (Stead, LA-UR-14-24972, 3 Jul 2014 = ATSB-OS App. J, PDF p.424): H08S dominated by repeating
  broadband signals at ~10 s (DOA 29.8°) and ~8 s (DOA ~117°) intervals that "preclude any possibility
  of identifying any signal from the impact"; and: "H08 also has a northern array, but it would be
  blocked by Diego Garcia Island for any arrivals coming from the vicinity of the expected impact site."

### 2c. Propagation / blockage statements for 7th-arc paths
- No source found in which Curtin or ATSB says a given latitude band of the 7th arc is
  bathymetrically blocked to HA01 or HA08S. Their blockage/coupling discussion concerns the
  north-western bearing (Chagos-Laccadive Ridge), not the arc.
- CMST p.28-29 (RAMGeo PE, Collins 1993; WOA2005; low-reflectivity silt seabed from Jensen 2011):
  TL from a 20 Hz source at 30 m depth to HA01 along 301.6°; "Transmission loss calculations were
  also carried out for frequencies of 10 Hz and 40 Hz and produced similar results." The
  Chagos-Laccadive Ridge "is too deep to have much effect along a bearing of 301.6° where it reaches a
  minimum depth of about 2200 m, but reduces the transmission loss by 20 dB along 302.36° where it
  rises to a minimum depth of just over 1000m." Fig. 13 TL axis spans 80-180 dB over 0-9000 km
  (absolute TL values only readable from the figure). Features labelled along 301.6° from HA01:
  Naturaliste Plateau, Batavia Seamount, Ninety East Ridge, Osborn Plateau, Chagos-Laccadive Ridge.
  For a surface source "most likely ... water depths less than 2000m and where the seabed slopes
  downwards towards the east or southeast" (p.3, p.31). A deep implosion would couple "irrespective of
  the bathymetry" (p.30, Fig. 14).
- Kadri 2024, Sci. Rep. 14:10102, section "The final search stage" and Methods "Transmission losses due
  to changing bathymetry" (https://europepmc.org/article/PMC/PMC11065988 ; DOI 10.1038/s41598-024-60529-1):
  7th arc to H01W "about 1600 km"; to H08S "around 3700 km". "The transect from the 7th arc to H01W has
  no bathymetric irregularities ... minimum loss of energy is expected." Path to H08S has "a bathymetric
  barrier of comparable size, half way along the route" (Fig. 15c: "a large barrier half way to H08S"),
  compared with the ARA San Juan / Rio Grande Rise case. H08S airgun noise "2-4 [Pa]" vs an expected
  0.5 Pa signal. Only candidate at H01W in the window: 00:52 UTC, bearing 306° (not seen at H08S).
- Kadri et al. 2017 (PMC5654828, section on MH370): E1 "301.4 ± 0.4°, 1900 ± 200 km from HA01,
  centred at −23.662°, 96.676°, recorded at 01:34:40 UTC"; E2 "234.6 ± 0.4°, 1940 ± 200 km",
  −43.487°, 94.469°, 00:50:00 UTC. (Range from a single-station inverse method; contradicts CMST's
  two-station fix.)
- LANL (App. J, PDF p.421): candidate H01 arrival ~00:52 UTC, DOA 246.9° (phase velocity fixed at
  1.46 km/s), interfered by an ice arrival with DOA 190.5°; best band 10-20 Hz. Would indicate "the
  southern portion of the broad search area" (PDF p.431).
- ATSB-OS p.116: at the first-principles review "hydroacoustic analysis did not contribute any useful
  new information to the search."

## 3. Control cases (source, station, observation)

**Control A (best, MH370-adjacent and in-band): Carlsberg Ridge event, 8 Mar 2014.**
Source 2.11°N 69.31°E, 00:25:13 UTC (ATSB-OS App. I). Received: HA01 (bearing 301.6°, ~6200 km),
RCS Perth Canyon, Scott Reef. HA08S (~1140 km away, bearing ~342° from H08S by my great-circle
calculation): Curtin's search found no consistent detection (CMST p.20) and Curtin suggested blockage
"by shallow water to the north or northwest" (media release p.6). Dall'Osto & Dahl (APL-UW, Jul 2014,
unpublished, cited in App. I) did report "a low frequency arrival at HA08S", so the observation is
"absent or strongly attenuated at HA08S, clear at HA01 ~6000 km away". Test: a PE run from 2.1°N 69.3°E
to H08S should show strong TL from the Chagos Bank, and the run to H01W should not.

**Control B (Broken Ridge, magnitude-dependent): south-of-Australia sequence, Dec 2001-2002.**
Tolstoy & Bohnenstiehl 2002 (LDEO/DTRA, 24th SRR), p.9 (proc. p.674):
https://www.ldeo.columbia.edu/res/pi/Monitoring/Doc/Srr_2002/print/04-05.pdf
"a cluster of events at ~ 43S, 125E that are not observed at Diego Garcia South (HO8S). These events
are aftershocks of a very large (Mw=7.1) earthquake in the same area in December 2001 that was
observed at Diego Garcia South"; misses attributed "perhaps due in part to partial blockage associated
with Broken Ridge (the elevated area running along ~32°S west of Cape Leeuwin)". Main shock (Fig. 4,
"7.1 Mw, JD 346, 2001") was recorded at H08N, H08S and H01W. USGS: Mw 7.1, 2001-12-12, 42.813°S
124.688°E, 10 km, "south of Australia" (https://earthquake.usgs.gov/earthquakes/eventpage/usp000aufx).
My calculation: ~6400 km to H08S at azimuth ~137°; ~1270 km to H01W. Its H08S path crosses the same
region as southern 7th-arc paths, which makes it the most direct check of a Broken Ridge/Ninety East
shadow. Received = big event; not received = mb >3 aftershocks.

**Control C (Diego Garcia island shadow, N vs S triads).**
Hanson 2001 p.1: "The archipelago forms a large bathymetric obstruction between the two triads so
signals observed at one triad are often completely or partially blocked at the other triad"; Fig. 1
caption p.2: "The northern triad has similar ray coverage but is not blocked to the northwest."
H08N azimuth residuals "often 50° or more" mostly "from signals with partially blocked paths" (p.1).
Aircraft-impact positive controls, all from Kadri 2024 (Results; Supplementary p.1-3,
https://media.springernature.com/original/springer-static/esm/art%3A10.1038%2Fs41598-024-60529-1/MediaObjects/41598_2024_60529_MOESM1_ESM.pdf):
Yemenia 626 (A310, 29 Jun 2009 22:50 UTC, 11°40'29"S 43°16'40"E, ~480 km/h) "recorded at both H08S and
H08N"; Sriwijaya 182 (B737-500, 9 Jan 2021, 5°54'54"S 107°07'06"E) recorded at H08S "at a distance of
4,694 km"; Lion Air 904 (Bali, 2013) on H01W and H08S; AirAsia 8501 (Java Sea, 2014) on H01W;
F-35A (Pacific, 2019, ~300 m/s) on H11N/H11S at ~3340 km. Note Sriwijaya, Lion Air and AirAsia are in
the Java Sea/Bali, so their paths are partly through shelf/land; Kadri treats this as land coupling.

Also usable: ARA San Juan (15 Nov 2017, 45°56'59"S 59°46'22"W): Kadri 2024 Methods cites
Dall'Osto (JASA 2019, doi 10.1121/1.5125251) for "a transmission loss reduction of 20 dB due to
scattering by the Rio Grande Rise along H10N path", with H04S (~8000 km) receiving higher levels.
Not checked here: the Heard Island Feasibility Test (Munk et al. 1994, JASA 96(4)); I found no reception
record for a Cape Leeuwin/Perth receiver, so I did not use it.

## 4. Noise, detection thresholds, source energy

- HA01W mean noise, 10-13 Hz: **89.0 dB re 1 µPa²/Hz** (2004-2012); 30-36 Hz: 84.7 dB.
  Matsumoto et al. 2014, G-Cubed 15, doi 10.1002/2014GC005454, Table 1 and text p.6:
  https://archimer.ifremer.fr/doc/00205/31613/30035.pdf . HA01W noise correlates with Antarctic
  iceberg volume (r = 0.92 at 10-13 Hz). Southern Indian Ocean seasonal range "~7 dB in 8–16 Hz"
  (citing Hanson & Bowman 2006).
- HA08: Hanson 2001 p.3-4 (Fig. 3-4): DG South ambient noise "somewhat higher than the northern triad"
  (shallower, closer to shore); 4-8 Hz noise drops "3- to -dB" Jan to Jul. Figure axes span
  65-100 dB re µPa/√Hz; no tabulated value. Tolstoy & Bohnenstiehl 2002 p.10: DG North quieter than
  DG South, "both are quieter than Cape Leeuwin" (their conclusions paragraph says the reverse for N/S;
  the paper contradicts itself).
- Detection threshold: Tolstoy & Bohnenstiehl 2002 abstract p.1: "> 3.0 mb events within the deep
  basin should be detectable on at least one hydrophone triad". Hanson 2001 p.3: ~20 T-phases/day per
  triad.
- 8 Mar 2014 conditions: HA08S swamped by airguns (LANL App. J; CMST Table 4; Kadri 2024: 2-4 Pa).
  HA01 high noise below 25 Hz "probably from shipping" (CMST media release Fig. 2 p.5); HA01 "receives a
  lot of sound from the Southern Ocean and Antarctic coastline" (release p.1). CMST high-passed HA01 at
  3 Hz (CMST p.14); Kadri 2017 high-passed at 5 Hz because of noise in 0-4 Hz.
- Source level: **no dB source level for an aircraft impact is given** in CMST 2014-30, ATSB-OS or
  Kadri. Energy only. Kadri 2024 Discussion: 200 t at 200 m/s gives 4 GJ (956 kg TNT, "magnitude 3.2");
  at 100 m/s, 1 GJ (239 kg TNT, M 2.8); at 30 m/s, 89 MJ (21 kg TNT, M 2.1). Methods: the M 2.7
  Sinabang earthquake (7 Mar 2014 18:55:12 UTC, 3.072°N 96.873°E, ~3000 km) was picked at H08S with
  bearing 63.7° vs 67.12° expected, energy mostly 2.5-6 Hz, needing filtering because of "extremely
  high noise" from 210°. Kadri 2024 Suppl. p.4: average speed
  1450-1570 m/s used for travel-time windows. CMST media release p.2: impact sound "would include a
  substantial amount of energy at very low frequency (less than 100 Hz)".
- Measured amplitudes: CMST media release Fig. 1: the 01:34 event peaked near ~1 Pa on an HA01
  hydrophone and ~1.5 Pa at RCS (read from the axis scale, not stated in text).

## 5. Gaps / cautions
- No published per-latitude blockage map for 7th-arc → HA01/HA08S; Pulli & Upton (2001) blockage
  maps are cited by Tolstoy & Bohnenstiehl but I did not retrieve them.
- Dall'Osto & Dahl 2014 (APL-UW) is cited but I found no public copy. Dall'Osto's SnT2017 talk on H08
  blockage (Carlsberg Ridge T-phases 2000-2014, "keyhole" arrivals, high frequencies attenuated) is only
  visible as search snippets; the CTBTO link is dead.
- FDSN, CTBTO and Kadri 2017 disagree on H01 element depths (1046-1063 m, 1055 m, 1385-1473 m).
