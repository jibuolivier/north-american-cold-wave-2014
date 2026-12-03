from pathlib import Path
import cdsapi

# Resolve the repository root, independent of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

output_file = DATA_DIR / "era5_10hpa_northern_hemisphere_jan2014.nc"

dataset = "reanalysis-era5-pressure-levels"

request = {
    "product_type": ["reanalysis"],
    "variable": [
        "geopotential",
        "temperature",
        "u_component_of_wind",
        "v_component_of_wind",
    ],
    "year": ["2014"],
    "month": ["01"],
    "day": ["03", "04", "05", "06", "07", "08", "09"],
    "time": ["00:00", "06:00", "12:00", "18:00"],
    "pressure_level": ["10"],
    "area": [90, -180, 0, 180],
    "data_format": "netcdf",
    "download_format": "unarchived",
}

client = cdsapi.Client()
client.retrieve(dataset, request, str(output_file))

print(f"Download completed: {output_file}")
