"""Frozen cell grid: arc points every 0.25 deg latitude 20-40 S, cross-track offsets -40, -20, 0, 20, 40 NM.
Positive offset = away from the satellite sub-point (64.5 E, ~0 N), i.e. the south-east side of the arc."""
import os
import numpy as np
from env import GEOD, DATA

NM = 1852.0
OFFSETS_NM = (-40, -20, 0, 20, 40)


def cells():
    a = np.loadtxt(os.path.join(DATA, 'arc7_bto18400_alt10p7km.csv'), delimiter=',', skiprows=1)
    la_all, lo_all = a[:, 0], a[:, 1]
    lats = np.round(np.arange(-40.0, -20.0 + 1e-9, 0.25), 2)
    out = []
    for la in lats:
        lo = float(np.interp(la, la_all, lo_all))
        lo_n = float(np.interp(la + 0.05, la_all, lo_all))
        az_arc, _, _ = GEOD.inv(lo, la, lo_n, la + 0.05)  # arc direction (northward)
        # perpendicular: pick the side that increases distance from the sub-satellite point
        cand = []
        for s in (+90.0, -90.0):
            x, y, _ = GEOD.fwd(lo, la, az_arc + s, 10e3)
            _, _, dsat = GEOD.inv(64.5, 0.0, x, y)
            cand.append((dsat, s))
        side = max(cand)[1]
        for off in OFFSETS_NM:
            if off == 0:
                x, y = lo, la
            else:
                x, y, _ = GEOD.fwd(lo, la, az_arc + side * np.sign(off), abs(off) * NM)
            out.append(dict(arc_lat=float(la), off_nm=off, lat=float(y), lon=float(x)))
    return out


if __name__ == '__main__':
    c = cells()
    print(len(c), c[:5])
