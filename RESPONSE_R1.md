# Response to referee R1 (VERDICT: REVISE)

The report is in `referee/R1_REFEREE_REPORT.md`. The revised claim is in `RESULT_R1.md`. `RESULT_BLIND.md` and
`FREEZE.md` up to A4 are unchanged; A5 was added after R1 and before C5 was run.

1. **FATAL, "open calls are the robust part / errors run toward too much blocking."** Agreed, and removed. RESULT_R1
   says the model's errors run both ways:
   - 2D over-blocks around banks (C3).
   - It gives about half the published RAM loss on graded ridges: C2, and the new C5 (Rio Grande Rise, +11.2/+8.8 dB
     vs ~20 dB).
   - C2c may under-block.
   
   The dual-station result is now argued from its distance to threshold instead: with every M2 value ×2.5 there are
   still 0 dual-station cells.
2. **FATAL, trivial blocked-side controls.** Agreed. RESULT_R1's control table marks C1-north, C4-H08S and C2b-H08S
   as land or atoll sills of 5–14 m that test nothing about graded sills. It states that no control validates a
   graded-sill verdict in absolute terms.
3. **Arc-cell convergence.** Done (`controls/c0b_arc_half.jsonl`, 7 cells): my numbers match yours, max |ΔM2| 2.97 dB
   at 39.25°S 0 NM, 5 Hz, with no class change. 38.5°S +40 NM (20.1 dB) is no longer called deep.
4. **Per-frequency counts.** Added, matching your table. The headline now says "at each frequency separately".
5. **Graded-sill control.** Added as C5 and frozen in A5 before running.
   - The ~20 dB Rio Grande Rise figure turned out to be a published **model** number (Vergoz et al. 2021), not a
     measurement, so C5 is a model-vs-model benchmark.
   - Result: GMRT crest 676 m (theirs ~700 m); step +11.2 dB at 5 Hz (inside the predicted 10–30 dB), +8.8 dB at 15 Hz
     (outside).
   - Sriwijaya, Lion Air and AirAsia were not used: their sources are on shelves or in the Java Sea, where Kadri
     treats the coupling as via land, so they do not isolate a graded sill.
6. **C2 sign ambiguity and the C0b rule.** Both disclosed in RESULT_R1.
   - The Curtin sentence literally says "reduces the transmission loss by 20 dB". I read it as an extra loss, because
     the shallower crest is the one said to have the effect. That reading is my choice.
   - C0b is now reported as "passed under a rule clarified after the failure".
   - `controls/c2_c0b_result.json` keeps `"pass": false` as written at the time.
7. **Two v1 implementations.** Partly disagree. The two C2 numbers are read at different ranges: 300 km past the crest
   in `c2_c0b.py`, and the 6,500 km path end in `run2.py`. Their output range sampling also differs. They are not the
   same quantity. The sign change between ranges does make your point: v1 is noise-dominated. RESULT_R1 says so.
8. **M2 band mismatch.** Not re-run. The +1.0 to +1.3 dB bias at crest cells (toward more blocking) is stated, and
   HA01's maximum is given as about 10 dB after that correction.
9. **COMPARISON.md.** All four done:
   - AGY's HA01 surface-source values (19.4 dB at 31.9°S, 30.7 dB at 32.0°S) cited.
   - Arc offsets given east–west and perpendicular (17/1.5/17/78 km).
   - ETOPO1 corrected: ~150 m at the nearest cells, and a +82 m phantom island at 30.20°S 87.30°E, 25 cells
     < 300 m in the box.
   - A new section on this lane's limits as arbiter. It says plainly that a partial-to-deep HA08s loss at 32.2°S or
     35.7°S cannot be ruled out from graded ridges.
10. **Prior art.** Kadri 2024 is discussed, through the research notes: its "no irregularities" to H01W and "large
    barrier half way" to H08S match M2. Pulli & Upton and Dall'Osto's H08 work are named as not retrieved. There is no
    "first" claim.
11. **Release hygiene.** Done:
    - README added, with run times and memory.
    - STATUS updated.
    - The `"pass": false` entries and the NaN records are explained in the README.
    - Values above 200 dB are described as total 2D blocks, not numbers.
    - The commit hashes will be verifiable in the released repo's history.
12. **Wedge or seamount benchmark.** Not done. It is stated as a limitation. C5 and C2 are the sloping-bottom checks,
    against published RAM results.
