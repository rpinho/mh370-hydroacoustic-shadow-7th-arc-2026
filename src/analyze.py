"""Summarise the arc runs: CSV table, per-station/per-frequency shadow bands, 'both shadowed' cells,
threshold and seabed sensitivity, station-depth sensitivity, and a map figure."""
import os, sys, json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
R = os.path.join(ROOT, 'results')
FREQS = ('5', '15')
METRICS = ('v1', 'M1', 'M2')
CAP = 200.0  # BL values above this mean the field is in the absorbing layer: a total 2D block; reported as >200


def load(fn):
    recs = [json.loads(l) for l in open(os.path.join(R, fn))]
    return [r for r in recs if 'error' not in r], [r for r in recs if 'error' in r]


def cls(bl, thr=20.0):
    return np.where(np.isnan(bl), 'nan', np.where(bl >= thr, 'deep', np.where(bl >= 10, 'partial', 'open')))


def table(recs):
    rows = []
    for r in recs:
        for f in FREQS:
            d = r[f]
            row = dict(arc_lat=r['arc_lat'], off_nm=r['off_nm'], lat=r['lat'], lon=r['lon'], station=r['station'], f=f,
                       dist_km=r['dist_km'], depth_cell=r['depth_cell'], sill_depth=r.get('sill_depth', np.nan),
                       sill_lat=r.get('sill_lat', np.nan), sill_lon=r.get('sill_lon', np.nan),
                       absorption_db=d['absorption_db'])
            for m in METRICS:
                row[f'BL_{m}'] = d[f'BL_{m}']
                row[f'BLbas_{m}'] = d.get(f'BLbas_{m}', np.nan)
                row[f'TL_{m}'] = d[f'{m}_real']
            rows.append(row)
    return rows


def grid(rows, station, f, key):
    lats = sorted({r['arc_lat'] for r in rows})
    offs = sorted({r['off_nm'] for r in rows})
    G = np.full((len(lats), len(offs)), np.nan)
    for r in rows:
        if r['station'] == station and r['f'] == f:
            G[lats.index(r['arc_lat']), offs.index(r['off_nm'])] = r[key]
    return np.array(lats), np.array(offs), G


def bands(lats, mask):
    """Contiguous latitude runs where mask is true (mask per arc latitude)."""
    out, start = [], None
    for i, m in enumerate(mask):
        if m and start is None:
            start = i
        if (not m or i == len(mask) - 1) and start is not None:
            end = i if m else i - 1
            out.append((lats[start], lats[end]))
            start = None
    return out


def main(fn='arc_v2.jsonl'):
    recs, errs = load(fn)
    rows = table(recs)
    import csv
    with open(os.path.join(R, 'arc_bl.csv'), 'w', newline='') as fo:
        w = csv.DictWriter(fo, fieldnames=list(rows[0].keys()))
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
    S = dict(n_records=len(recs), n_errors=len(errs), errors=[e['id'] + ': ' + e['error'] for e in errs])
    # per station / freq / metric: fraction of cells deep, and latitude bands where all 5 offsets / any offset deep
    for m in METRICS:
        for st in ('HA01', 'HA08S'):
            for f in FREQS:
                lats, offs, G = grid(rows, st, f, f'BL_{m}')
                deep = G >= 20
                S[f'{m}_{st}_{f}'] = dict(frac_deep=float(np.nanmean(deep)), frac_open=float(np.nanmean(G < 10)),
                                          deep_all_offsets=bands(lats, deep.all(1)), deep_any_offset=bands(lats, deep.any(1)),
                                          median_BL=float(np.nanmedian(G)))
        # both stations, both frequencies
        for thr in (10, 15, 20, 25, 30):
            both = None
            for st in ('HA01', 'HA08S'):
                for f in FREQS:
                    lats, offs, G = grid(rows, st, f, f'BL_{m}')
                    d = G >= thr
                    both = d if both is None else (both & d)
            S[f'{m}_both_thr{thr}'] = dict(n_cells=int(both.sum()), frac=float(both.mean()),
                                           all_offsets=bands(lats, both.all(1)), any_offset=bands(lats, both.any(1)))
        # seabed sensitivity: class agreement real(primary) vs basalt at 20 dB
        agree = []
        for r in rows:
            if not np.isnan(r[f'BLbas_{m}']):
                agree.append((r[f'BL_{m}'] >= 20) == (r[f'BLbas_{m}'] >= 20))
        S[f'{m}_basalt_class_agreement'] = float(np.mean(agree)) if agree else None
    # which features block: sill positions for HA08S deep cells (M2, 15 Hz)
    sills = [(r['sill_lat'], r['sill_lon'], r['sill_depth']) for r in rows
             if r['station'] == 'HA08S' and r['f'] == '15' and r['BL_M2'] >= 20]
    S['HA08S_M2_deep_sills'] = dict(n=len(sills), sill_depth_median=float(np.median([s[2] for s in sills])) if sills else None,
                                    sill_lon_range=[float(min(s[1] for s in sills)), float(max(s[1] for s in sills))] if sills else None)
    sills1 = [(r['sill_lat'], r['sill_lon'], r['sill_depth']) for r in rows
              if r['station'] == 'HA01' and r['f'] == '15' and r['BL_M2'] >= 20]
    S['HA01_M2_deep_sills'] = dict(n=len(sills1), sill_depth_median=float(np.median([s[2] for s in sills1])) if sills1 else None)
    json.dump(S, open(os.path.join(R, 'summary.json'), 'w'), indent=1, default=float)

    # figure: rows = metric (v1, M2), cols = station x freq
    fig, ax = plt.subplots(2, 4, figsize=(15, 9), sharey=True)
    for i, m in enumerate(('v1', 'M2')):
        for j, (st, f) in enumerate([(s, f) for s in ('HA01', 'HA08S') for f in FREQS]):
            lats, offs, G = grid(rows, st, f, f'BL_{m}')
            a = ax[i, j]
            im = a.pcolormesh(offs, lats, np.clip(G, -10, 40), cmap='RdYlBu_r', vmin=-10, vmax=40, shading='nearest')
            a.contour(offs, lats, G, levels=[20], colors='k', linewidths=1)
            a.set_title(f'{st} {f} Hz, BL {m}')
            a.set_xlabel('cross-track offset (NM, + = SE)')
            if j == 0:
                a.set_ylabel('arc latitude')
    fig.colorbar(im, ax=ax, label='blockage loss BL (dB, clipped -10..40); black line = 20 dB')
    fig.suptitle('MH370 7th arc: 2D PE blockage loss vs flat 5,500 m reference (v1 = ±5 km near-surface; M2 = ±40 km, 200-2000 m)')
    fig.savefig(os.path.join(R, 'arc_bl_map.png'), dpi=110)
    print(json.dumps({k: v for k, v in S.items() if 'both' in k or k.endswith('_15')}, indent=1, default=float)[:6000])


if __name__ == '__main__':
    main(*sys.argv[1:])
