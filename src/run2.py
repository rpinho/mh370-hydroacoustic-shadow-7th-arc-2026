"""v2 runner (FREEZE A3). Usage: run2.py <jobs.json> <out.jsonl> [nproc<=3] [--half] [--no-basalt]
jobs: list of {id, station, lat, lon, ...}. Per (station, point): real / flat / basalt at 5 and 15 Hz;
records v1 (+-5 km, 10-50 m), M1 (+-40 km, 10-50 m), M2 (+-40 km, 200-2000 m) and BLs vs the flat reference."""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import env as E
import pe

STATIONS = json.load(open(os.path.join(E.DATA, 'stations.json')))
FREQS = (5.0, 15.0)
HALF = '--half' in sys.argv
VARIANTS = ('real', 'flat') if '--no-basalt' in sys.argv else ('real', 'flat', 'basalt')


def job(j):
    st = STATIONS[j['station']]
    t0 = time.time()
    try:
        env = E.path_env(st['lat'], st['lon'], j['lat'], j['lon'], extend_m=45e3)
    except ValueError as e:
        return dict(j, error=str(e))
    rc = env['dist']
    rec = dict(j, dist_km=rc / 1e3, az=env['az'], depth_cell=float(np.interp(rc, env['r'], env['zb'])))
    m = (env['r'] > 50e3) & (env['r'] < rc - 45e3)
    if m.any():
        k = np.argmin(np.where(m, env['zb'], np.inf))
        rec.update(sill_depth=float(env['zb'][k]), sill_lat=float(env['lats'][k]), sill_lon=float(env['lons'][k]),
                   sill_r_km=float(env['r'][k] / 1e3))
    for f in FREQS:
        lam = 1500.0 / f
        kw = dict(dz=0.0125 * lam, dr=1.0 * lam) if HALF else {}
        res = {}
        for v in VARIANTS:
            rr, zz, tlg, zb = pe.run_pe_full(env, f, st['depth'], seabed='basalt' if v == 'basalt' else 'primary',
                                             flat=(v == 'flat'), **kw)
            res[v] = pe.all_metrics(rr, zz, tlg, env['r'], zb, rc)
        d = {f'{k}_{v}': res[v][k] for v in res for k in res[v]}
        for k in ('v1', 'M1', 'M2'):
            d[f'BL_{k}'] = res['real'][k] - res['flat'][k]
            if 'basalt' in res:
                d[f'BLbas_{k}'] = res['basalt'][k] - res['flat'][k]
        d['absorption_db'] = float(pe.francois_garrison_db_per_km(f) * rc / 1e3)
        rec[f'{f:g}'] = d
    rec['sec'] = time.time() - t0
    return rec


def main():
    jobs = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    nproc = min(3, int(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 3
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)['id'] for l in open(out)}
    todo = [j for j in jobs if j['id'] not in done]
    print(f'{len(todo)} jobs, nproc={nproc}, half={HALF}, variants={VARIANTS}', flush=True)
    with Pool(nproc) as p, open(out, 'a') as fo:
        for i, rec in enumerate(p.imap_unordered(job, todo)):
            fo.write(json.dumps(rec, default=float) + '\n'); fo.flush()
            if 'error' in rec:
                print(i + 1, rec['id'], 'ERROR', rec['error'], flush=True); continue
            print(i + 1, rec['id'], f"{rec['sec']:.0f}s",
                  {f: {k: round(rec[f][f'BL_{k}'], 1) for k in ('v1', 'M1', 'M2')} for f in ('5', '15')}, flush=True)


if __name__ == '__main__':
    main()
