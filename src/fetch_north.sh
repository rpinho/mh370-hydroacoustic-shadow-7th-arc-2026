#!/bin/zsh
cd "$(dirname $0)/../data"
for la in 0 5; do for lo in 60 65 70 75; do f=gmrt/tile_${la}_${lo}.nc; [ -s $f ] && continue
curl -s -m 300 --retry 3 -o $f "https://www.gmrt.org/services/GridServer?north=$((la+5))&south=${la}&east=$((lo+5))&west=${lo}&layer=topo&format=netcdf&resolution=low"; done; done
for la in -45 -40 -35 -30 -25 -20 -15 -10 -5; do f=gmrt/tile_${la}_60.nc; [ -s $f ] && continue
curl -s -m 300 --retry 3 -o $f "https://www.gmrt.org/services/GridServer?north=$((la+5))&south=${la}&east=65&west=60&layer=topo&format=netcdf&resolution=low"; done
echo done
for la in -45 -40 -35; do curl ... tile_${la}_120 (lon 120-125); done  # added 12-14 for the Dec-2001 control path
for la in -15 -10; do for lo in 40 45 50 55; do ... tile_${la}_${lo} ; done; done  # added 12-14 for C3 (Yemenia 626)
curl GMRT max-res check tile 32.3-34.2S, 82.2-84.3E -> data/check/hi_33_83.nc
curl GMRT max-res +-0.15 deg boxes at the 4 disputed sills -> data/check/hi_*sill.nc
curl ERDDAP etopo180 1-arcmin subset 36.5S-7S, 72-97.5E -> data/check/etopo1_1min_sub.nc
