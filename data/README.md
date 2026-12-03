# ERA5 Datasets

This directory stores the ERA5 pressure-level datasets required by the
North American Cold Wave (3–9 January 2014) analysis.

## Required datasets

| Pressure level | Filename | Geographic coverage |
|---|---|---|
| 850 hPa | era5_850_north_america_jan2014.nc | 20–80°N, 140–50°W |
| 200 hPa | era5_200hpa_north_america_jan2014.nc | 20–80°N, 140–50°W |
| 10 hPa | era5_10hpa_northern_hemisphere_jan2014.nc | 0–90°N, global longitude |

## Temporal coverage

- Period: 3–9 January 2014
- Frequency: 6-hourly
- Analysis times: 00, 06, 12 and 18 UTC
- Expected time steps: 28 per dataset

## Variables

- Temperature (t)
- Geopotential (z)
- U-component of wind (u)
- V-component of wind (v)

## Download instructions

1. Create an account at the Copernicus Climate Data Store (CDS):
   https://cds.climate.copernicus.eu/

2. Configure the CDS API credentials according to the official CDS API
   documentation:
   https://cds.climate.copernicus.eu/how-to-api

3. Install the Python dependencies from the repository root:

   pip install -r requirements.txt

4. Run the three download scripts from the repository root:

   python scripts/01_download_era5_850.py
   python scripts/02_download_era5_200.py
   python scripts/03_download_era5_10.py

5. Verify the downloaded datasets:

   python scripts/04_verify_era5_datasets.py

## Data management

The ERA5 NetCDF datasets are not committed to this GitHub repository
because of their size. They must be downloaded independently using
the scripts provided in the scripts/ directory.

The .gitignore file excludes NetCDF and GRIB data files from Git tracking.
