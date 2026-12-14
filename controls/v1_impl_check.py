"""R2 item 6: are the two v1 implementations the same quantity when read at the same range?
Both runs use one environment per bearing (HA01 bearings 301.6 and 302.36 deg, 6500 km, extend_m=45e3 as in run2.py).
(a) pe.run_pe + pe.tl_s (c2_c0b.py style, 10-50 m, +-5 km, near-surface output grid)
(b) pe.run_pe_full + pe.metric(kind v1) (run2.py style, ~5 m x ~1 km output grid)
Each is read at crest+300 km and at 6500 km. Real bathymetry only (C2 is a difference between bearings)."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E
import pe
HERE = os.path.dirname(os.path.abspath(__file__))
s = json.load(open(os.path.join(E.DATA, 'stations.json')))['HA01']
envs, crest = {}, {}
for brg in (301.6, 302.36):
    lon1, lat1, _ = E.GEOD.fwd(s['lon'], s['lat'], brg, 6500e3)
    e = E.path_env(s['lat'], s['lon'], lat1, lon1, extend_m=45e3)
    m = (e['lons'] > 70) & (e['lons'] < 76)
    k = np.where(m)[0][np.argmin(e['zb'][m])]
    envs[brg], crest[brg] = e, e['r'][k]
r_eval = max(crest.values()) + 300e3
r_end = 6500e3
out = dict(r_eval_km=r_eval / 1e3, r_end_km=r_end / 1e3)
for f in (5.0, 15.0):
    v = {}
    for brg, e in envs.items():
        rr, zz, tlg = pe.run_pe(e, f, s['depth'])
        a = (pe.tl_s(rr, zz, tlg, r_eval), pe.tl_s(rr, zz, tlg, r_end))
        R, Z, G, zb = pe.run_pe_full(e, f, s['depth'])
        b = (pe.metric(R, Z, G, e['r'], zb, r_eval, 5e3, 'M1'), pe.metric(R, Z, G, e['r'], zb, r_end, 5e3, 'M1'))
        v[brg] = dict(a_eval=a[0], a_end=a[1], b_eval=b[0], b_end=b[1])
        print(f, brg, v[brg], flush=True)
    d = {k: v[302.36][k] - v[301.6][k] for k in v[301.6]}
    out[f'{f:g}Hz'] = dict(per_bearing=v, diff_302p36_minus_301p6=d)
    print(f, 'diff', d, flush=True)
json.dump(out, open(os.path.join(HERE, 'v1_impl_check.json'), 'w'), indent=1, default=float)
