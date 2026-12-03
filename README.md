# January 2014 North American Cold Wave: ERA5 Analysis

## 1. Project Overview

This project investigates the January 2014 North American cold wave using the European Centre for Medium-Range Weather Forecasts (ECMWF) ERA5 reanalysis dataset.

The analysis examines the evolution of tropospheric and stratospheric circulation during **3–9 January 2014**, focusing on the relationship between the lower-tropospheric cold-air outbreak, upper-tropospheric circulation and stratospheric polar vortex variability.

## 2. Research Objectives

The main objectives are to:

- Identify the geographical distribution and evolution of the cold-air outbreak.
- Examine atmospheric circulation at 850 hPa and 200 hPa.
- Investigate the structure and evolution of the stratospheric polar vortex at 10 hPa.
- Assess possible relationships between stratospheric variability and the North American cold wave.

## 3. Data and Methodology

The study uses ERA5 reanalysis fields at three pressure levels:

| Pressure level | Variables and purpose |
|---|---|
| 850 hPa | Temperature, geopotential height and horizontal winds |
| 200 hPa | Wind speed, geopotential height and horizontal winds |
| 10 hPa | Zonal-mean zonal wind, geopotential height, wind and temperature |

The selected analysis period is 3–9 January 2014, using six-hourly ERA5 data.

Python was used for data extraction, processing, diagnostics and meteorological visualisation.

## 4. Analysis and Figures

The project includes:

- 850 hPa maps showing lower-tropospheric temperature and circulation evolution.
- 200 hPa maps showing upper-tropospheric geopotential height and wind patterns.
- 10 hPa maps illustrating stratospheric polar vortex structure.
- Time-series diagnostics comparing tropospheric and stratospheric conditions.

## 5. Scientific Considerations

The analysis distinguishes between observed atmospheric evolution and inferred physical mechanisms. The persistence of westerly zonal-mean winds at 60°N during the selected period does not support interpreting the event as a major sudden stratospheric warming or complete polar vortex breakdown.

The results are considered alongside published research to assess possible stratosphere–troposphere interactions without assuming direct causation.

## 6. Repository Structure

The repository will contain the Python scripts, generated figures, data-processing documentation and instructions required to understand and reproduce the analysis.

## 7. Data Source

ERA5 reanalysis dataset, provided by the European Centre for Medium-Range Weather Forecasts through the Copernicus Climate Data Store.

## 8. Reproducibility

Scripts, software requirements, processing procedures and figure-generation instructions will be documented in this repository as the project is organised.

## 9. Author

**Research project:** January 2014 North American Cold Wave  
**Analysis period:** 3–9 January 2014  
**Primary tools:** Python, xarray, NumPy and Matplotlib  
**Data:** ERA5 reanalysis
