"""C2 (gating): Curtin RAMGeo case, bearings 301.6 vs 302.36 from H01W, surface field 300 km past the
Chagos-Laccadive Ridge crest. C2b/C2c reported. C0b: dz, dr halved on three control paths."""
import os, sys, json
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E
import pe

HERE = os.path.dirname(os.path.abspath(__file__))
ST = json.load(open(os.path.join(E.DATA, 'stations.json')))
FREQS = (5.0, 15.0)


def bl_point(st, lat, lon, f, half=False):
    s = ST[st]
    env = E.path_env(s['lat'], s['lon'], lat, lon)
    lam = 1500 / f
    kw = dict(dz=0.0125 * lam, dr=1.0 * lam) if half else {}
    out = {}
    for v in ('real', 'flat'):
        rr, zz, tlg = pe.run_pe(env, f, s['depth'], flat=(v == 'flat'), **kw)
        out[v] = pe.tl_s(rr, zz, tlg, env['dist'])
    return dict(TL_real=out['real'], TL_flat=out['flat'], BL=out['real'] - out['flat'], dist_km=env['dist'] / 1e3,
                sill_depth=float(env['zb'][(env['r'] > 50e3) & (env['r'] < env['dist'] - 20e3)].min()))


def cls(bl):
    return 'deep' if bl >= 20 else ('partial' if bl >= 10 else 'open')


def main():
    res = {}
    s = ST['HA01']
    # ---- C2 ----
    c2 = {}
    for brg in (301.6, 302.36):
        lon1, lat1, _ = E.GEOD.fwd(s['lon'], s['lat'], brg, 6500e3)
        env = E.path_env(s['lat'], s['lon'], lat1, lon1, extend_m=0)
        m = (env['lons'] > 70) & (env['lons'] < 76)
        k = np.where(m)[0][np.argmin(env['zb'][m])]
        c2[brg] = dict(env=env, crest_r=env['r'][k], crest_depth=float(env['zb'][k]),
                       crest_lat=float(env['lats'][k]), crest_lon=float(env['lons'][k]))
    r_eval = max(c2[b]['crest_r'] for b in c2) + 300e3
    res['C2'] = {'r_eval_km': r_eval / 1e3}
    for f in FREQS:
        tl = {}
        for brg, d in c2.items():
            rr, zz, tlg = pe.run_pe(d['env'], f, s['depth'])
            tl[brg] = pe.tl_s(rr, zz, tlg, r_eval)
            res['C2'][f'{brg}_crest'] = dict(depth=d['crest_depth'], lat=d['crest_lat'], lon=d['crest_lon'],
                                             r_km=d['crest_r'] / 1e3)
            # also before the ridge (300 km before the crest), to show the step is the ridge's
            tl[f'{brg}_pre'] = pe.tl_s(rr, zz, tlg, d['crest_r'] - 300e3)
        diff = tl[302.36] - tl[301.6]
        res['C2'][f'{f:g}Hz'] = dict(TL_301p6=tl[301.6], TL_302p36=tl[302.36], diff=diff,
                                     pre_ridge_diff=tl['302.36_pre'] - tl['301.6_pre'], passed=diff >= 10)
        print('C2', f, res['C2'][f'{f:g}Hz'], flush=True)
    res['C2']['pass'] = all(res['C2'][f'{f:g}Hz']['passed'] for f in FREQS)
    # ---- C2b, C2c ----
    for name, (la, lo) in {'C2b_carlsberg': (2.11, 69.31), 'C2c_dec2001': (-42.813, 124.688)}.items():
        res[name] = {}
        for st in ('HA01', 'HA08S'):
            for f in FREQS:
                try:
                    r = bl_point(st, la, lo, f)
                except ValueError as e:
                    r = dict(error=str(e))
                res[name][f'{st}_{f:g}Hz'] = r
                print(name, st, f, r, flush=True)
    # ---- C0b ----
    c0b = {}
    lon1, lat1, _ = E.GEOD.fwd(s['lon'], s['lat'], 302.36, 6500e3)
    s8 = ST['HA08S']
    lonN, latN, _ = E.GEOD.fwd(s8['lon'], s8['lat'], 0.0, 1300e3)  # A1: bearing 0, 1300 km
    paths = {'H01W_302.36_6500km': ('HA01', lat1, lon1), 'H08S_dec2001': ('HA08S', -42.813, 124.688),
             'H08S_north_1300km': ('HA08S', latN, lonN)}
    ok = True
    for name, (st, la, lo) in paths.items():
        for f in FREQS:
            a = bl_point(st, la, lo, f)
            b = bl_point(st, la, lo, f, half=True)
            d = b['BL'] - a['BL']
            same = cls(a['BL']) == cls(b['BL'])
            ok &= (abs(d) <= 2) and same
            c0b[f'{name}_{f:g}Hz'] = dict(BL_default=a['BL'], BL_half=b['BL'], dBL=d, class_same=same)
            print('C0b', name, f, c0b[f'{name}_{f:g}Hz'], flush=True)
    c0b['pass'] = bool(ok)
    res['C0b'] = c0b
    json.dump(res, open(os.path.join(HERE, 'c2_c0b_result.json'), 'w'), indent=1, default=float)
    print('C2', 'PASS' if res['C2']['pass'] else 'FAIL', '| C0b', 'PASS' if ok else 'FAIL')


if __name__ == '__main__':
    main()
