from pathlib import Path
import xarray as xr

# Resolve the repository root independently of the working directory.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"

files = {
    "850 hPa": "era5_850_north_america_jan2014.nc",
    "200 hPa": "era5_200hpa_north_america_jan2014.nc",
    "10 hPa": "era5_10hpa_northern_hemisphere_jan2014.nc",
}

for level, filename in files.items():

    path = DATA_DIR / filename

    print("\n" + "=" * 60)
    print(f"VERIFYING {level}")
    print("=" * 60)

    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {path}\n"
            "Download the corresponding ERA5 dataset first."
        )

    with xr.open_dataset(path) as ds:

        print("File:", filename)
        print("Pressure level:", ds.pressure_level.values)
        print("Time steps:", ds.sizes["valid_time"])
        print("First time:", ds.valid_time.values[0])
        print("Last time:", ds.valid_time.values[-1])
        print(
            "Latitude:",
            ds.latitude.min().item(),
            "to",
            ds.latitude.max().item()
        )
        print(
            "Longitude:",
            ds.longitude.min().item(),
            "to",
            ds.longitude.max().item()
        )
        print("Variables:", list(ds.data_vars))

        expected = {"t", "z", "u", "v"}

        assert expected.issubset(ds.data_vars), (
            f"Missing variables in {level}"
        )

        assert ds.sizes["valid_time"] == 28, (
            f"Unexpected number of time steps in {level}"
        )

        print("QUALITY CONTROL: PASSED")

print("\nALL THREE ERA5 DATASETS VERIFIED.")
