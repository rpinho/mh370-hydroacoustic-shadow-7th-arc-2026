#!/bin/zsh
# Fetch the bathymetry check files used in COMPARISON.md into data/check/ (not redistributed in the repo).
# GMRT GridServer (CC-BY 4.0) at full resolution, and NOAA ETOPO1 1' via ERDDAP etopo180.
# The four sill boxes are +-0.15 deg around the shallowest points named in COMPARISON.md; GMRT snaps box edges to its
# own grid, so the returned extents can differ from these by a few metres of arc.
set -e
cd "$(dirname "$0")/../data" && mkdir -p check && cd check
G="https://www.gmrt.org/services/GridServer?layer=topo&format=netcdf&resolution=max"
curl -sf -o hi_33_83.nc          "$G&north=-32.3&south=-34.2&east=84.3&west=82.2"
curl -sf -o hi_FA35.6sill.nc     "$G&north=-30.009&south=-30.310&east=87.530&west=87.229"
curl -sf -o hi_FA35.7sill.nc     "$G&north=-30.069&south=-30.371&east=87.411&west=87.109"
curl -sf -o hi_FB31.9HA01sill.nc "$G&north=-31.990&south=-32.290&east=97.361&west=97.059"
curl -sf -o hi_FB32.2sill.nc     "$G&north=-31.569&south=-31.871&east=95.500&west=95.199"
curl -sf -o etopo1_1min_sub.nc "https://coastwatch.pfeg.noaa.gov/erddap/griddap/etopo180.nc?altitude%5B(-36.5):1:(-7)%5D%5B(72):1:(97.5)%5D"
ls -la
