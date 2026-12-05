import numpy as np, pandas as pd, xarray as xr
from pathlib import Path
B = "https://psl.noaa.gov/thredds/dodsC/Datasets/ncep.reanalysis/Dailies/pressure"
OUT = Path(__file__).resolve().parents[1] / "data" / "ncep_series_1990_2020.csv"
def wm(d):
    return d.weighted(np.cos(np.deg2rad(d.lat))).mean(("lat", "lon"))
def keep(d):
    m, dd = d.time.dt.month, d.time.dt.day
    return d.sel(time=((m == 1) & (dd <= 20)) | ((m == 12) & (dd >= 15)))
rows = []
for y in range(1990, 2021):
    print("reading", y, flush=True)
    u = xr.open_dataset(f"{B}/uwnd.{y}.nc")["uwnd"]
    t = xr.open_dataset(f"{B}/air.{y}.nc")["air"]
    rows.append(pd.DataFrame({
        "u60": keep(u.sel(level=10, lat=60)).mean("lon").load().to_series(),
        "tpc": wm(keep(t.sel(level=10, lat=slice(90, 60)))).load().to_series(),
        "t850": wm(keep(t.sel(level=850, lat=slice(55, 35), lon=slice(250, 290)))).load().to_series()}))
df = pd.concat(rows).sort_index()
if df["tpc"].mean() > 100:
    df[["tpc", "t850"]] -= 273.15
df.to_csv(OUT)
print("SAVED", OUT)
