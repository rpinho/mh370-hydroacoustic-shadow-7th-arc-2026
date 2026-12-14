"""C1 (FREEZE): H08S, 'north' set = bearings 345, 0, 15 deg at 700 and 1300 km (expect BL >= 20 dB);
'open' set = bearings 90, 120, 150 deg at 700 and 1300 km (expect BL < 10 dB). Both frequencies."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E

st = json.load(open(os.path.join(E.DATA, 'stations.json')))['HA08S']
jobs = []
for name, bears in (('north', (345, 0, 15)), ('open', (90, 120, 150))):
    for b in bears:
        for rkm in (700, 1300):
            lon, lat, _ = E.GEOD.fwd(st['lon'], st['lat'], b, rkm * 1e3)
            jobs.append(dict(id=f'C1_{name}_{b}_{rkm}', station='HA08S', lat=lat, lon=lon, set=name, bearing=b, r_km=rkm))
json.dump(jobs, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1_jobs.json'), 'w'), indent=1)
print(len(jobs))
