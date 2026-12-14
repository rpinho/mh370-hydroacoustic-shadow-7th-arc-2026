#!/bin/zsh
# Fetch GMRT 'low' (~30 arc-sec) 5-degree tiles covering 45S-0, 65E-120E, and WOA23 JFM 1-degree T and S.
cd "$(dirname $0)/../data"
for la in -45 -40 -35 -30 -25 -20 -15 -10 -5; do for lo in 65 70 75 80 85 90 95 100 105 110 115; do
  f=gmrt/tile_${la}_${lo}.nc; [ -s $f ] && continue
  curl -s -m 300 --retry 3 -o $f "https://www.gmrt.org/services/GridServer?north=$((la+5))&south=${la}&east=$((lo+5))&west=${lo}&layer=topo&format=netcdf&resolution=low"
done; done
mkdir -p woa
for v in t s; do f=woa/woa23_decav_${v}13_01.nc; [ -s $f ] || curl -s -m 600 --retry 3 -o $f "https://www.ncei.noaa.gov/thredds-ocean/fileServer/woa23/DATA/$([ $v = t ] && echo temperature || echo salinity)/netcdf/decav/1.00/woa23_decav_${v}13_01.nc"; done
echo done
