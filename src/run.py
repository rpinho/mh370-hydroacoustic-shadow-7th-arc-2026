"""Run PE jobs: for each (station, point) build the path once, then run real/flat/basalt at 5 and 15 Hz.
Usage: run.py <jobs.json> <out.jsonl> [nproc<=3] [--dzdr-half]
jobs.json: list of {id, station, lat, lon}. Stations from data/stations.json."""
import os, sys, json, time
import numpy as np
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import env as E
import pe

STATIONS = json.load(open(os.path.join(E.DATA, 'stations.json')))
FREQS = (5.0, 15.0)
VARIANTS = ('real', 'flat', 'basalt')
HALF = '--dzdr-half' in sys.argv


def job(j):
    st = STATIONS[j['station']]
    t0 = time.time()
    env = E.path_env(st['lat'], st['lon'], j['lat'], j['lon'])
    rc = env['dist']
    rec = dict(j, dist_km=rc / 1e3, az=env['az'], min_depth_path=float(env['zb'][:-11].min()),
               depth_cell=float(np.interp(rc, env['r'], env['zb'])))
    # where along the path is it shallowest (exclude 50 km around the station and 20 km around the cell)
    m = (env['r'] > 50e3) & (env['r'] < rc - 20e3)
    if m.any():
        k = np.argmin(np.where(m, env['zb'], np.inf))
        rec.update(sill_depth=float(env['zb'][k]), sill_lat=float(env['lats'][k]), sill_lon=float(env['lons'][k]),
                   sill_r_km=float(env['r'][k] / 1e3))
    for f in FREQS:
        lam = 1500.0 / f
        dz = 0.0125 * lam if HALF else None
        dr = 1.0 * lam if HALF else None
        tl = {}
        for v in VARIANTS:
            rr, zz, tlg = pe.run_pe(env, f, st['depth'], seabed='basalt' if v == 'basalt' else 'primary',
                                    flat=(v == 'flat'), dz=dz, dr=dr)
            tl[v] = pe.tl_s(rr, zz, tlg, rc)
        a = pe.francois_garrison_db_per_km(f) * rc / 1e3
        rec[f'{f:g}'] = dict(TL_real=tl['real'], TL_flat=tl['flat'], TL_basalt=tl['basalt'],
                             BL=tl['real'] - tl['flat'], BL_basalt=tl['basalt'] - tl['flat'], absorption_db=a)
    rec['sec'] = time.time() - t0
    return rec


def main():
    jobs = json.load(open(sys.argv[1]))
    out = sys.argv[2]
    nproc = min(3, int(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3].isdigit() else 3
    done = set()
    if os.path.exists(out):
        for l in open(out):
            done.add(json.loads(l)['id'])
    todo = [j for j in jobs if j['id'] not in done]
    print(f'{len(todo)} jobs to run, nproc={nproc}, half={HALF}', flush=True)
    with Pool(nproc) as p, open(out, 'a') as fo:
        for i, rec in enumerate(p.imap_unordered(job, todo)):
            fo.write(json.dumps(rec) + '\n')
            fo.flush()
            print(i + 1, rec['id'], f"{rec['sec']:.0f}s", {k: round(rec[k]['BL'], 1) for k in ('5', '15')}, flush=True)


if __name__ == '__main__':
    main()
