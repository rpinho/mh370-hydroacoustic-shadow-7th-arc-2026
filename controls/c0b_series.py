"""C0b refinement series on the H01W 302.36 deg 6500 km path: BL vs (dz, dr) in wavelengths."""
import os, sys, json, time
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src'))
import env as E, pe
ST = json.load(open(os.path.join(E.DATA, 'stations.json')))
name = sys.argv[1]
s8 = ST['HA08S']; s = ST['HA01']
if name == 'h01':
    st = s; lon1, lat1, _ = E.GEOD.fwd(s['lon'], s['lat'], 302.36, 6500e3)
elif name == 'h08n':
    st = s8; lon1, lat1, _ = E.GEOD.fwd(s8['lon'], s8['lat'], 15.0, 1300e3)
else:
    st = s8; lat1, lon1 = -42.813, 124.688
env = E.path_env(st['lat'], st['lon'], lat1, lon1)
for f in map(float, sys.argv[2].split(',')):
    lam = 1500 / f
    for dzf, drf, npd in [(0.1, 8, 8), (0.05, 4, 8), (0.025, 2, 8), (0.025, 1, 8), (0.0125, 1, 8), (0.025, 1, 6)]:
        t = time.time(); o = {}
        for v in ('real', 'flat'):
            rr, zz, tlg = pe.run_pe(env, f, st['depth'], flat=(v == 'flat'), dz=dzf * lam, dr=drf * lam, np_pade=npd)
            o[v] = pe.tl_s(rr, zz, tlg, env['dist'])
        print(name, f, dzf, drf, npd, 'real %.2f flat %.2f BL %.2f' % (o['real'], o['flat'], o['real'] - o['flat']), '%.0fs' % (time.time() - t), flush=True)
