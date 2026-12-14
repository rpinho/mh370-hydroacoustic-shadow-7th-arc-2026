"""v2 control jobs: C3, C4 (held-out, gating), C1/C2/C2b/C2c re-reported, C0b on M2 (3 A1 paths)."""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E
ST = json.load(open(os.path.join(E.DATA, 'stations.json')))
s8, s1 = ST['HA08S'], ST['HA01']
J = []
J.append(dict(id='C3_yemenia_H08S', station='HA08S', lat=-11.3164, lon=43.3269, ctl='C3'))
J.append(dict(id='C3_yemenia_H08N', station='HA08N', lat=-11.3164, lon=43.3269, ctl='C3_report'))
for b in (300, 320):
    lon, lat, _ = E.GEOD.fwd(s8['lon'], s8['lat'], b, 1000e3)
    for st in ('HA08S', 'HA08N'):
        J.append(dict(id=f'C4_{b}_{st}', station=st, lat=lat, lon=lon, ctl='C4'))
for j in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c1_jobs.json'))):
    J.append(dict(j, id='v2_' + j['id'], ctl='C1'))
for b in (301.6, 302.36):
    lon, lat, _ = E.GEOD.fwd(s1['lon'], s1['lat'], b, 6500e3)
    J.append(dict(id=f'C2_{b}', station='HA01', lat=lat, lon=lon, ctl='C2'))
for st in ('HA01', 'HA08S'):
    J.append(dict(id=f'C2b_{st}', station=st, lat=2.11, lon=69.31, ctl='C2b'))
    J.append(dict(id=f'C2c_{st}', station=st, lat=-42.813, lon=124.688, ctl='C2c'))
json.dump(J, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2_jobs.json'), 'w'), indent=1)
# C0b on M2: the three A1 paths, halved grid
lonN, latN, _ = E.GEOD.fwd(s8['lon'], s8['lat'], 0.0, 1300e3)
lon3, lat3, _ = E.GEOD.fwd(s1['lon'], s1['lat'], 302.36, 6500e3)
H = [dict(id='C0b_H01W_302.36', station='HA01', lat=lat3, lon=lon3), dict(id='C0b_H08S_dec2001', station='HA08S', lat=-42.813, lon=124.688),
     dict(id='C0b_H08S_north1300', station='HA08S', lat=latN, lon=lonN)]
json.dump(H, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'v2_c0b_jobs.json'), 'w'), indent=1)
print(len(J), len(H))
