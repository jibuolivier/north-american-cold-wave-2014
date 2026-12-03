# January 2014 North American Cold Wave: ERA5 Analysis

## 1. Project Overview

This project investigates the January 2014 North American cold wave using the European Centre for Medium-Range Weather Forecasts (ECMWF) ERA5 reanalysis dataset.

The study examines the evolution of tropospheric and stratospheric circulation during **3–9 January 2014**, focusing on the lower-tropospheric cold-air outbreak, upper-tropospheric circulation and stratospheric polar vortex variability.

Python is used to retrieve, process, analyse and visualise ERA5 meteorological fields.

## 2. Research Objectives

The main objectives are to:

- Identify the geographical distribution and evolution of the North American cold-air outbreak.
- Examine atmospheric circulation at 850 hPa and 200 hPa.
- Investigate the structure and evolution of the stratospheric polar vortex at 10 hPa.
- Assess possible relationships between stratospheric variability and the North American cold wave.

## 3. ERA5 Data and Methodology

The analysis uses ERA5 pressure-level reanalysis data at three atmospheric levels.

| Pressure level | Meteorological variables | Main analytical purpose |
|---|---|---|
| 850 hPa | Temperature, geopotential and horizontal wind components | Lower-tropospheric temperature and circulation |
| 200 hPa | Geopotential, horizontal wind components and derived wind speed | Upper-tropospheric circulation and jet-stream evolution |
| 10 hPa | Temperature, geopotential and horizontal wind components | Stratospheric polar vortex structure and variability |

### Temporal coverage

- Study period: 3–9 January 2014
- Temporal resolution: 6-hourly
- Analysis times: 00, 06, 12 and 18 UTC
- Expected observations: 28 time steps per dataset

### Geographic coverage

| Pressure level | Latitude | Longitude |
|---|---|---|
| 850 hPa | 20–80°N | 140–50°W |
| 200 hPa | 20–80°N | 140–50°W |
| 10 hPa | 0–90°N | Global |

### Main analytical procedures

The workflow includes:

- Extraction of ERA5 pressure-level data.
- Conversion of temperature from Kelvin to degrees Celsius.
- Conversion of geopotential to geopotential height in decametres (dam).
- Calculation of horizontal wind speed.
- Analysis of zonal-mean zonal wind at 10 hPa and 60°N.
- Calculation of area-weighted polar-cap temperature over 60–90°N.
- Calculation of regional mean temperature and wind speed.
- Comparison of tropospheric and stratospheric diagnostic time series.

## 4. Repository Structure

    north-american-cold-wave-2014/
    |
    |-- README.md
    |-- requirements.txt
    |-- .gitignore
    |
    |-- scripts/
    |   |-- 01_download_era5_850.py
    |   |-- 02_download_era5_200.py
    |   |-- 03_download_era5_10.py
    |   |-- 04_verify_era5_datasets.py
    |   |-- 05_plot_era5_850.py
    |   |-- 06_plot_era5_200hpa.py
    |   |-- 07_plot_era5_10hpa.py
    |   |-- 08_analyze_era5_10hpa.py
    |   |-- 09_plot_era5_60N_wind.py
    |   |-- 10_compare_troposphere_stratosphere.py
    |
    |-- data/
    |   |-- README.md
    |
    |-- figures/
    |   |-- 850hPa/
    |   |-- 200hPa/
    |   |-- 10hPa/
    |   |-- diagnostics/
    |   |-- README.md
    |
    |-- docs/

## 5. Python Scripts and Their Functions

The ten scripts are organised into four stages.

### Stage 1: ERA5 data retrieval

| Script | Function |
|---|---|
| 01_download_era5_850.py | Downloads 850 hPa ERA5 data |
| 02_download_era5_200.py | Downloads 200 hPa ERA5 data |
| 03_download_era5_10.py | Downloads 10 hPa ERA5 data |

### Stage 2: Dataset verification

| Script | Function |
|---|---|
| 04_verify_era5_datasets.py | Checks downloaded datasets, variables, time steps and geographical coverage |

### Stage 3: Meteorological maps and diagnostics

| Script | Function | Figure output |
|---|---|---|
| 05_plot_era5_850.py | Four-panel 850 hPa synoptic analysis | Figure 1 |
| 06_plot_era5_200hpa.py | Four-panel 200 hPa synoptic analysis | Figure 2 |
| 07_plot_era5_10hpa.py | Four-panel 10 hPa polar vortex analysis | Figure 3 |
| 08_analyze_era5_10hpa.py | Latitude–time zonal wind and polar-cap temperature diagnostics | Figure 4 |
| 09_plot_era5_60N_wind.py | 10 hPa zonal-mean zonal wind at 60°N | Figure 5 |

### Stage 4: Troposphere–stratosphere comparison

| Script | Function | Figure output |
|---|---|---|
| 10_compare_troposphere_stratosphere.py | Four-panel comparison of 850, 200 and 10 hPa diagnostics | Figure 6 |

Figures are saved in PNG and PDF formats.

## 6. Software Requirements

The project uses Python and the following scientific packages:

- cdsapi
- xarray
- NumPy
- Matplotlib
- Cartopy
- netCDF4

The package requirements and minimum versions are provided in `requirements.txt`.

## 7. Reproducing the Analysis

### 7.1 Clone the repository

    git clone https://github.com/jibuolivier/north-american-cold-wave-2014.git

    cd north-american-cold-wave-2014

### 7.2 Create a Python environment

    python -m venv .venv

Activate the environment on Linux:

    source .venv/bin/activate

### 7.3 Install dependencies

    pip install --upgrade pip

    pip install -r requirements.txt

### 7.4 Configure the Copernicus Climate Data Store API

An active Copernicus Climate Data Store account and API credentials are required to retrieve ERA5 data.

Follow the official CDS API instructions:

https://cds.climate.copernicus.eu/how-to-api

Do not publish personal API credentials in this repository.

### 7.5 Download ERA5 datasets

Run the download scripts from the repository root:

    python scripts/01_download_era5_850.py

    python scripts/02_download_era5_200.py

    python scripts/03_download_era5_10.py

The downloaded NetCDF files will be stored in the `data/` directory.

### 7.6 Verify the datasets

    python scripts/04_verify_era5_datasets.py

The verification script checks the required variables and expected 28 six-hourly time steps.

### 7.7 Generate the meteorological figures

Run the plotting and diagnostic scripts in sequence:

    python scripts/05_plot_era5_850.py

    python scripts/06_plot_era5_200hpa.py

    python scripts/07_plot_era5_10hpa.py

    python scripts/08_analyze_era5_10hpa.py

    python scripts/09_plot_era5_60N_wind.py

    python scripts/10_compare_troposphere_stratosphere.py

Generated figures are saved in their corresponding subdirectories under `figures/`.

## 8. Scientific Considerations and Limitations

The analysis distinguishes between observed atmospheric evolution and inferred physical mechanisms.

The persistence of westerly zonal-mean winds at 10 hPa and 60°N during the selected period does not demonstrate a major sudden stratospheric warming or complete breakdown of the stratospheric polar vortex.

Regional averages and zonal means represent different spatial statistics and should not be interpreted as local temperature minima or local wind maxima.

Although published research discusses possible stratosphere–troposphere interactions during the winter of 2013–2014, this analysis does not independently establish a direct causal relationship between stratospheric variability and the North American cold wave.

The results should therefore be interpreted within the temporal and spatial limitations of the selected ERA5 analysis.

## 9. Data Source and Acknowledgement

The atmospheric reanalysis data used in this project are obtained from:

**Copernicus Climate Change Service (C3S): ERA5 Reanalysis**

https://cds.climate.copernicus.eu/

The ERA5 datasets are not stored in this GitHub repository because of their size. Instructions for retrieving the required datasets are provided in `data/README.md`.

## 10. Author and Project Information

**Research project:** January 2014 North American Cold Wave

**Analysis period:** 3–9 January 2014

**Primary tools:** Python, xarray, NumPy, Matplotlib and Cartopy

**Meteorological data:** ECMWF ERA5 reanalysis

**Repository:** https://github.com/jibuolivier/north-american-cold-wave-2014
