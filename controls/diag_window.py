"""Diagnostic (control paths only): near-surface TL_s vs range for windows +-5 and +-40 km on the C2 bearings."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E, pe
s = json.load(open(os.path.join(E.DATA, 'stations.json')))['HA01']
res = {}
for f in (5.0, 15.0):
    for brg in (301.6, 302.36):
        lon1, lat1, _ = E.GEOD.fwd(s['lon'], s['lat'], brg, 6500e3)
        env = E.path_env(s['lat'], s['lon'], lat1, lon1, extend_m=0)
        rr, zz, tlg = pe.run_pe(env, f, s['depth'])
        for w in (5e3, 40e3):
            p = pe.tl_s_profile(rr, zz, tlg, win=w)
            res[(f, brg, w)] = (rr, p)
        # crest
        m = (env['lons'] > 70) & (env['lons'] < 76); k = np.where(m)[0][np.argmin(env['zb'][m])]
        res[(f, brg, 'crest')] = env['r'][k]
        res[(f, brg, 'zb')] = (env['r'], env['zb'])
for f in (5.0, 15.0):
    print('f', f, 'crest km', [round(res[(f, b, 'crest')] / 1e3) for b in (301.6, 302.36)])
    for w in (5e3, 40e3):
        rows = []
        for rk in range(3000, 6501, 250):
            a = np.interp(rk * 1e3, *res[(f, 301.6, w)]); b = np.interp(rk * 1e3, *res[(f, 302.36, w)])
            rows.append(f'{rk}:{b - a:+.1f}')
        print('  win', w / 1e3, 'diff(302.36-301.6) by range km:', ' '.join(rows))
    # std of the 5 km window profile around 3000-4000 km (CZ ripple)
    rr, p = res[(f, 301.6, 5e3)]; m = (rr > 3e6) & (rr < 4e6)
    rr2, p2 = res[(f, 301.6, 40e3)]
    print('  ripple std 5km-window 3000-4000 km: %.1f dB; 40km-window: %.1f dB' % (np.std(p[m] - np.convolve(p, np.ones(201)/201, 'same')[m]), np.std(p2[m] - np.convolve(p2, np.ones(201)/201, 'same')[m])))
np.savez('controls/diag_window.npz', **{str(k): np.array(v, dtype=object) for k, v in res.items()})
