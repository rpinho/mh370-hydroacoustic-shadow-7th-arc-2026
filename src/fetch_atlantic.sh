#!/bin/zsh
# C5 (A5): GMRT 'low' 5-degree tiles for the South Atlantic box 50S-5S, 65W-10W.
cd "$(dirname $0)/../data"; mkdir -p gmrt_atl
for la in -50 -45 -40 -35 -30 -25 -20 -15 -10; do for lo in -65 -60 -55 -50 -45 -40 -35 -30 -25 -20 -15; do
  f=gmrt_atl/tile_${la}_${lo}.nc; [ -s $f ] && continue
  curl -s -m 300 --retry 3 -o $f "https://www.gmrt.org/services/GridServer?north=$((la+5))&south=${la}&east=$((lo+5))&west=${lo}&layer=topo&format=netcdf&resolution=low"
done; done; echo done
