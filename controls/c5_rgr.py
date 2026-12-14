"""C5 (FREEZE A5): Rio Grande Rise graded-sill benchmark vs Vergoz et al. 2021. Run with HS_REGION=atlantic.
Reciprocal: source at H10N2, field to the ARA San Juan wreck. Step in BL_M2(r) across the Rise crest."""
import os, sys, json
import numpy as np
os.environ.setdefault('HS_REGION', 'atlantic')
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E, pe

HERE = os.path.dirname(os.path.abspath(__file__))
st = json.load(open(os.path.join(E.DATA, 'stations.json')))['H10N']
WRECK = (-45.950, -59.773)
env = E.path_env(st['lat'], st['lon'], *WRECK, extend_m=45e3)
r, zb = env['r'], env['zb']
m = (r > 1500e3) & (r < 4500e3)
k = np.where(m)[0][np.argmin(zb[m])]
crest_r, crest_z = r[k], zb[k]
res = dict(crest_depth=float(crest_z), crest_lat=float(env['lats'][k]), crest_lon=float(env['lons'][k]),
           crest_r_from_H10N_km=float(crest_r / 1e3), dist_km=float(env['dist'] / 1e3),
           wreck_depth=float(np.interp(env['dist'], r, zb)))
print(res, flush=True)
for f in (5.0, 15.0):
    out = {}
    for v in ('real', 'flat'):
        rr, zz, tlg, zbv = pe.run_pe_full(env, f, st['depth'], flat=(v == 'flat'))
        out[v] = (rr, zz, tlg, zbv)
    prof = {}
    centers = np.arange(crest_r - 400e3, crest_r + 400e3 + 1, 20e3)
    for v in ('real', 'flat'):
        rr, zz, tlg, zbv = out[v]
        prof[v] = np.array([pe.metric(rr, zz, tlg, r, zbv, c, 40e3, 'M2') for c in centers])
    bl = prof['real'] - prof['flat']
    after = (centers >= crest_r + 100e3) & (centers <= crest_r + 300e3)
    before = (centers >= crest_r - 300e3) & (centers <= crest_r - 100e3)
    step = float(np.nanmean(bl[after]) - np.nanmean(bl[before]))
    rr, zz, tlg, zbv = out['real']; a = pe.all_metrics(rr, zz, tlg, r, zbv, env['dist'])
    rr2, zz2, tlg2, zbv2 = out['flat']; b = pe.all_metrics(rr2, zz2, tlg2, r, zbv2, env['dist'])
    res[f'{f:g}Hz'] = dict(step_dB=step, BL_before=float(np.nanmean(bl[before])), BL_after=float(np.nanmean(bl[after])),
                           BL_M2_at_wreck=a['M2'] - b['M2'], BL_M1_at_wreck=a['M1'] - b['M1'],
                           in_range=bool(10 <= step <= 30),
                           profile=dict(r_km=(centers / 1e3).round(1).tolist(), BL_M2=np.round(bl, 2).tolist()))
    print(f, {k2: v2 for k2, v2 in res[f'{f:g}Hz'].items() if k2 != 'profile'}, flush=True)
json.dump(res, open(os.path.join(HERE, 'c5_result.json'), 'w'), indent=1, default=float)
