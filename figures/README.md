# Figures — January 2014 North American Cold Wave

This directory contains the maps and diagnostic figures used in the report. Figures 01–06 are produced from **ERA5** reanalysis (3–9 January 2014, 6-hourly). Figure 07 uses **NCEP/NCAR Reanalysis 1** (15 December 2013 – 20 January 2014, daily) compared with the 1991–2020 climatology.

See the main [README](../README.md) for methods, data sources and how to reproduce the figures.

## Report figure numbers

| Report | File | Script |
|---|---|---|
| Figure 1 | `850hPa/Figure_01_ERA5_850hPa.png` / `.pdf` | `05_plot_era5_850.py` |
| Figure 2 | `200hPa/Figure_02_ERA5_200hPa.png` / `.pdf` | `06_plot_era5_200hpa.py` |
| Figure 3 | `10hPa/Figure_03_ERA5_10hPa_PolarVortex.png` / `.pdf` | `07_plot_era5_10hpa.py` |
| Figure 4 | `diagnostics/Figure_06_Troposphere_Stratosphere_Comparison.png` / `.pdf` | `10_compare_troposphere_stratosphere.py` |
| Figure 5 | `diagnostics/Figure_04_ERA5_10hPa_Vortex_Diagnostics.png` / `.pdf` | `08_analyze_era5_10hpa.py` |
| Figure 6 | `diagnostics/Figure_07_NCEP_Climatology_Anomalies.png` | `13_plot_ncep_climatology.py` |
| Supplementary | `diagnostics/Figure_05_ERA5_10hPa_60N_ZonalWind.png` / `.pdf` | `09_plot_era5_60N_wind.py` |

## Contents

### 850hPa/ — lower troposphere
**Figure_01_ERA5_850hPa** — air temperature (°C, shading), geopotential height (dam, contours) and horizontal wind (arrows) at 3 Jan 00 UTC, 5 Jan 12 UTC, 7 Jan 12 UTC and 9 Jan 12 UTC. Shows the lobe of the tropospheric polar vortex moving south to Hudson Bay.

### 200hPa/ — upper troposphere
**Figure_02_ERA5_200hPa** — wind speed (m s⁻¹, shading), geopotential height (dam) and wind at the same four times. Shows the western ridge, the deep eastern trough and the jet stream.

### 10hPa/ — upper stratosphere
**Figure_03_ERA5_10hPa_PolarVortex** — Northern Hemisphere wind speed, geopotential height and wind at the same four times. Shows the stretched, but intact, stratospheric polar vortex.

### diagnostics/
- **Figure_04_ERA5_10hPa_Vortex_Diagnostics** — (a) latitude–time zonal-mean zonal wind at 10 hPa; (b) area-weighted polar-cap temperature (60–90°N).
- **Figure_05_ERA5_10hPa_60N_ZonalWind** — 10 hPa zonal-mean zonal wind at 60°N with the zero-wind (reversal) line.
- **Figure_06_Troposphere_Stratosphere_Comparison** — (a) 850 hPa regional temperature (35–55°N, 110–70°W); (b) 200 hPa regional wind speed (25–60°N, 130–50°W); (c) 10 hPa zonal-mean zonal wind at 60°N; (d) 10 hPa polar-cap temperature.
- **Figure_07_NCEP_Climatology_Anomalies** — 2013/14 daily values compared with the 1991–2020 daily climatology (dashed line, ±1σ shading): (a) 10 hPa zonal-mean zonal wind at 60°N; (b) 10 hPa polar-cap temperature; (c) 850 hPa regional temperature. Blue shading marks 3–9 January.

## Formats

ERA5 figures are provided as PNG (for viewing on GitHub) and PDF (for printing). Figure 07 is provided as PNG at 300 dpi.
