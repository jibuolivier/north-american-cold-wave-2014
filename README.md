# Polar Vortex and the January 2014 North American Cold Wave

| | |
|---|---|
| **Author** | Jibu Olivier |
| **Programme** | MSc Meteorology |
| **University** | Nanjing University of Information Science & Technology (NUIST), Nanjing, China |
| **Course** | Introduction to Atmospheric Science |
| **Semester** | Autumn 2026 |
| **Report** | [Cold_Wave_Jan2014_Report.pdf](report/Cold_Wave_Jan2014_Report.pdf) ([DOCX](report/Cold_Wave_Jan2014_Report.docx)) |

---

## 1. Overview

This repository contains the data processing, figures and report for an assessment of the polar vortex during the January 2014 North American cold wave. The assignment asks four questions:

1. Where did the cold wave occur?
2. How intense was it (minimum temperature, duration)?
3. How did the polar vortex evolve in the lower troposphere (850 hPa), upper troposphere (200 hPa) and upper stratosphere (10 hPa)?
4. Was the polar-vortex change related to the cold wave, and if so, how?

The synoptic analysis (3–9 January 2014) uses **ERA5** reanalysis. Climatological context (15 December 2013 – 20 January 2014 compared with 1991–2020) uses **NCEP/NCAR Reanalysis 1**.

## 2. Key findings

| Level | Finding |
|---|---|
| Surface | Peak cold on 6–7 January 2014. Chicago −27 °C, below −18 °C for 37 consecutive hours; Atlanta record low −14 °C. |
| 850 hPa | A lobe of the tropospheric polar vortex moved south to Hudson Bay (≈96 dam on 7 January). Regional temperature (35–55°N, 110–70°W) fell to **9.8 °C below the 1991–2020 normal** on 7 January and was more than 5 °C below normal on 8 days (30 December – 8 January). |
| 200 hPa | Amplified western ridge and deep eastern trough, jet of about 90 m s⁻¹; the closed low lay above the 850 hPa low (deep, cold-core vortex). |
| 10 hPa | The stratospheric vortex stayed intact but stretched. Zonal-mean zonal wind at 60°N never reversed and was **above the 1991–2020 normal on every day** from 15 December to 20 January (3–9 January mean: 49.5 vs 32.8 m s⁻¹). **No sudden stratospheric warming.** |

**Conclusion:** the cold wave was driven directly by the southward displacement of the *tropospheric* polar vortex. The *stratospheric* vortex was strong but stretched; it likely played only a secondary role through weak downward wave reflection (Cohen et al., 2022).

## 3. Data

| Dataset | Use | Period | Resolution | Access |
|---|---|---|---|---|
| ERA5 pressure levels (Hersbach et al., 2020) | Maps and diagnostics at 850, 200 and 10 hPa | 3–9 January 2014, 6-hourly | 0.25° | Copernicus Climate Data Store (`cdsapi`) |
| NCEP/NCAR Reanalysis 1 (Kalnay et al., 1996) | 1991–2020 daily climatology and anomalies | 15 Dec – 20 Jan, winters 1991–2020 and 2013/14, daily means | 2.5° | NOAA PSL THREDDS (OPeNDAP, no account needed) |

ERA5 NetCDF files are not stored in the repository because of their size (see [`data/README.md`](data/README.md)). The two small NCEP CSV files produced by scripts 11–12 are included so the climatology results can be checked without re-downloading.

### Spatial domains

| Diagnostic | Domain |
|---|---|
| ERA5 maps, 850 and 200 hPa | 20–80°N, 140–50°W |
| ERA5 maps, 10 hPa | 0–90°N, all longitudes |
| Regional 850 hPa temperature | 35–55°N, 110–70°W |
| Regional 200 hPa wind speed | 25–60°N, 130–50°W |
| Stratospheric vortex strength | Zonal-mean zonal wind at 10 hPa, 60°N |
| Polar-cap temperature | Area-weighted (cos φ) mean, 10 hPa, 60–90°N |

## 4. Methods

- Temperature converted from K to °C; geopotential converted to geopotential height (dam).
- Regional and polar-cap means are area-weighted by cos(latitude).
- NCEP climatology: daily mean over winters 1991–2020 (December of the previous year plus January), smoothed with a 5-day running mean. Anomaly = 2013/14 value minus climatology. The ±1σ band is the interannual standard deviation for each calendar day.
- A sudden stratospheric warming is identified by a reversal (easterly) of the 10 hPa zonal-mean zonal wind at 60°N.

## 5. Figures

Figure numbers in the report differ from the file numbers in this repository:

| Report | Repository file | Content |
|---|---|---|
| Figure 1 | [`Figure_01_ERA5_850hPa`](figures/850hPa/Figure_01_ERA5_850hPa.png) | 850 hPa temperature, geopotential height and wind, 3–9 Jan |
| Figure 2 | [`Figure_02_ERA5_200hPa`](figures/200hPa/Figure_02_ERA5_200hPa.png) | 200 hPa wind speed, geopotential height and wind |
| Figure 3 | [`Figure_03_ERA5_10hPa_PolarVortex`](figures/10hPa/Figure_03_ERA5_10hPa_PolarVortex.png) | 10 hPa stratospheric polar vortex |
| Figure 4 | [`Figure_06_Troposphere_Stratosphere_Comparison`](figures/diagnostics/Figure_06_Troposphere_Stratosphere_Comparison.png) | 850, 200 and 10 hPa diagnostic time series |
| Figure 5 | [`Figure_04_ERA5_10hPa_Vortex_Diagnostics`](figures/diagnostics/Figure_04_ERA5_10hPa_Vortex_Diagnostics.png) | Latitude–time zonal wind and polar-cap temperature |
| Figure 6 | [`Figure_07_NCEP_Climatology_Anomalies`](figures/diagnostics/Figure_07_NCEP_Climatology_Anomalies.png) | 2013/14 compared with the 1991–2020 climatology |
| — (supplementary) | [`Figure_05_ERA5_10hPa_60N_ZonalWind`](figures/diagnostics/Figure_05_ERA5_10hPa_60N_ZonalWind.png) | 10 hPa zonal-mean zonal wind at 60°N |

### 850 hPa — tropospheric polar-vortex lobe
![Figure 1: ERA5 850 hPa](figures/850hPa/Figure_01_ERA5_850hPa.png)

### 200 hPa — trough, ridge and jet stream
![Figure 2: ERA5 200 hPa](figures/200hPa/Figure_02_ERA5_200hPa.png)

### 10 hPa — stratospheric polar vortex
![Figure 3: ERA5 10 hPa](figures/10hPa/Figure_03_ERA5_10hPa_PolarVortex.png)

### Troposphere–stratosphere diagnostics
![Figure 4: Diagnostics](figures/diagnostics/Figure_06_Troposphere_Stratosphere_Comparison.png)

![Figure 5: 10 hPa vortex diagnostics](figures/diagnostics/Figure_04_ERA5_10hPa_Vortex_Diagnostics.png)

### Comparison with the 1991–2020 climatology
![Figure 6: NCEP climatology anomalies](figures/diagnostics/Figure_07_NCEP_Climatology_Anomalies.png)

## 6. Repository structure

    north-american-cold-wave-2014/
    ├── README.md
    ├── requirements.txt
    ├── .gitignore
    ├── report/
    │   ├── Cold_Wave_Jan2014_Report.pdf
    │   └── Cold_Wave_Jan2014_Report.docx
    ├── scripts/                      # run in numerical order
    ├── data/
    │   ├── README.md
    │   ├── ncep_series_1990_2020.csv
    │   └── ncep_2013_14_vs_clim.csv
    └── figures/
        ├── 850hPa/
        ├── 200hPa/
        ├── 10hPa/
        └── diagnostics/

## 7. Scripts

| Script | Purpose | Output |
|---|---|---|
| `01_download_era5_850.py` | Download ERA5 850 hPa data | `data/*.nc` |
| `02_download_era5_200.py` | Download ERA5 200 hPa data | `data/*.nc` |
| `03_download_era5_10.py` | Download ERA5 10 hPa data | `data/*.nc` |
| `04_verify_era5_datasets.py` | Check variables, time steps and coverage | console |
| `05_plot_era5_850.py` | 850 hPa synoptic maps | Figure_01 |
| `06_plot_era5_200hpa.py` | 200 hPa synoptic maps | Figure_02 |
| `07_plot_era5_10hpa.py` | 10 hPa polar-vortex maps | Figure_03 |
| `08_analyze_era5_10hpa.py` | Latitude–time zonal wind and polar-cap temperature | Figure_04 |
| `09_plot_era5_60N_wind.py` | 10 hPa zonal-mean zonal wind at 60°N | Figure_05 |
| `10_compare_troposphere_stratosphere.py` | Multi-level diagnostic time series | Figure_06 |
| `11_download_ncep_reanalysis.py` | Read NCEP/NCAR R1 slices via OPeNDAP (1990–2020) | `data/ncep_series_1990_2020.csv` |
| `12_compute_ncep_anomalies.py` | Daily climatology, anomalies and summary statistics | `data/ncep_2013_14_vs_clim.csv` |
| `13_plot_ncep_climatology.py` | 2013/14 versus 1991–2020 climatology | Figure_07 |

## 8. Reproducing the analysis

```bash
git clone https://github.com/jibuolivier/north-american-cold-wave-2014.git
cd north-american-cold-wave-2014
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

ERA5 download requires a Copernicus Climate Data Store account and API key ([instructions](https://cds.climate.copernicus.eu/how-to-api)). Never commit the key file (`~/.cdsapirc`).

```bash
# ERA5 synoptic analysis (Figures 01–06)
python scripts/01_download_era5_850.py
python scripts/02_download_era5_200.py
python scripts/03_download_era5_10.py
python scripts/04_verify_era5_datasets.py
python scripts/05_plot_era5_850.py
python scripts/06_plot_era5_200hpa.py
python scripts/07_plot_era5_10hpa.py
python scripts/08_analyze_era5_10hpa.py
python scripts/09_plot_era5_60N_wind.py
python scripts/10_compare_troposphere_stratosphere.py

# NCEP/NCAR climatology (Figure 07); script 11 takes about 30 minutes
python scripts/11_download_ncep_reanalysis.py
python scripts/12_compute_ncep_anomalies.py
python scripts/13_plot_ncep_climatology.py
```

## 9. Limitations

- Two reanalyses are used: ERA5 for the event maps and NCEP/NCAR R1 (coarser, 2.5°) for the climatology. Absolute values differ slightly between them (for example, the 850 hPa regional minimum is −18.4 °C in 6-hourly ERA5 and −16.5 °C in daily-mean NCEP), but the anomalies and conclusions are consistent.
- The NCEP ±1σ band is based on 30 winters, so it is an estimate of interannual variability for each calendar day.
- Regional and zonal means smooth out local extremes; they should not be read as station minima or local wind maxima.
- The analysis identifies associations. It does not by itself prove a causal link between stratospheric variability and the surface cold; the role of wave reflection is taken from the published literature.

## 10. References

- Cohen, J., Agel, L., Barlow, M., Furtado, J. C., Kretschmer, M., & Wendt, V. (2022). The "polar vortex" winter of 2013/2014. *Journal of Geophysical Research: Atmospheres*, 127(17), e2022JD036493. https://doi.org/10.1029/2022JD036493
- Haeseler, S., & Lefebvre, C. (2014). *Extreme Kälte in Nordamerika im Januar 2014*. Deutscher Wetterdienst, Offenbach.
- Hersbach, H., et al. (2020). The ERA5 global reanalysis. *Quarterly Journal of the Royal Meteorological Society*, 146, 1999–2049. https://doi.org/10.1002/qj.3803
- Kalnay, E., et al. (1996). The NCEP/NCAR 40-year reanalysis project. *Bulletin of the American Meteorological Society*, 77, 437–471.
- National Weather Service Chicago (2014). January 5–7, 2014 record cold. https://www.weather.gov/lot/2014Jan5-7_cold
- National Weather Service Peachtree City (2014). Arctic blast, January 2014. https://www.weather.gov/ffc/arcticblast2014

## 11. Software

Python 3 with `cdsapi`, `xarray`, `netCDF4`, `numpy`, `pandas`, `matplotlib` and `cartopy` (see [`requirements.txt`](requirements.txt)).

## 12. Acknowledgements

ERA5 data: Copernicus Climate Change Service (C3S), ECMWF. NCEP/NCAR Reanalysis 1 data: NOAA Physical Sciences Laboratory, Boulder, Colorado, USA (https://psl.noaa.gov).
