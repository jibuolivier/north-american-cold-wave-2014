
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from pathlib import Path

# ============================================================
# 1. FILE PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

data_dir = PROJECT_ROOT / "data"

file_850 = data_dir / "era5_850_north_america_jan2014.nc"
file_200 = data_dir / "era5_200hpa_north_america_jan2014.nc"
file_10 = data_dir / "era5_10hpa_northern_hemisphere_jan2014.nc"

output_dir = PROJECT_ROOT / "figures" / "diagnostics"
output_dir.mkdir(parents=True, exist_ok=True)

# ============================================================
# 2. AREA-WEIGHTED MEAN FUNCTION
# ============================================================

def area_weighted_mean(data):
    weights = np.cos(np.deg2rad(data.latitude))
    return data.weighted(weights).mean(
        dim=("latitude", "longitude")
    )

# ============================================================
# 3. OPEN ERA5 DATASETS
# ============================================================

ds850 = xr.open_dataset(file_850)
ds200 = xr.open_dataset(file_200)
ds10 = xr.open_dataset(file_10)

# Select pressure levels
d850 = ds850.sel(pressure_level=850)
d200 = ds200.sel(pressure_level=200)
d10 = ds10.sel(pressure_level=10)

# ============================================================
# 4. PANEL (a): 850 hPa REGIONAL TEMPERATURE
# ============================================================

# Region: 35–55°N, 110–70°W
t850 = d850["t"] - 273.15

region_850 = t850.where(
    (t850.latitude >= 35) &
    (t850.latitude <= 55) &
    (t850.longitude >= -110) &
    (t850.longitude <= -70),
    drop=True
)

mean_t850 = area_weighted_mean(region_850)

# ============================================================
# 5. PANEL (b): 200 hPa REGIONAL WIND SPEED
# ============================================================

u200 = d200["u"]
v200 = d200["v"]

wind_speed_200 = np.sqrt(u200**2 + v200**2)

# Region: 25–60°N, 130–50°W
region_200 = wind_speed_200.where(
    (wind_speed_200.latitude >= 25) &
    (wind_speed_200.latitude <= 60) &
    (wind_speed_200.longitude >= -130) &
    (wind_speed_200.longitude <= -50),
    drop=True
)

mean_wind_200 = area_weighted_mean(region_200)

# ============================================================
# 6. PANEL (c): 10 hPa ZONAL-MEAN ZONAL WIND AT 60°N
# ============================================================

u10_60 = d10["u"].sel(
    latitude=60,
    method="nearest"
)

zonal_wind_10 = u10_60.mean(dim="longitude")

# ============================================================
# 7. PANEL (d): 10 hPa POLAR-CAP MEAN TEMPERATURE
# ============================================================

t10 = d10["t"] - 273.15

polar_cap = t10.where(
    t10.latitude >= 60,
    drop=True
)

mean_t10_polar = area_weighted_mean(polar_cap)

# ============================================================
# 8. CHECK TIME COORDINATES
# ============================================================

time850 = mean_t850.valid_time.values
time200 = mean_wind_200.valid_time.values
time10 = zonal_wind_10.valid_time.values
timepolar = mean_t10_polar.valid_time.values

if not (
    np.array_equal(time850, time200)
    and np.array_equal(time850, time10)
    and np.array_equal(time850, timepolar)
):
    raise ValueError("ERA5 time coordinates do not match.")

times = time850

print("\nTIME COORDINATE CHECK: PASSED")
print("Number of time steps:", len(times))
print("First time:", times[0])
print("Last time:", times[-1])

# ============================================================
# 9. CREATE FOUR-PANEL COMPARISON
# ============================================================

fig, axes = plt.subplots(
    2,
    2,
    figsize=(16, 10)
)

axes = axes.flatten()

# Panel (a): 850 hPa temperature
axes[0].plot(
    times,
    mean_t850.values,
    color="darkblue",
    marker="o",
    linewidth=2
)

axes[0].set_title(
    "(a) 850 hPa Regional Mean Temperature",
    fontweight="bold"
)

axes[0].set_ylabel("Temperature (°C)")

# Panel (b): 200 hPa wind speed
axes[1].plot(
    times,
    mean_wind_200.values,
    color="darkorange",
    marker="o",
    linewidth=2
)

axes[1].set_title(
    "(b) 200 hPa Regional Mean Wind Speed",
    fontweight="bold"
)

axes[1].set_ylabel("Wind speed (m/s)")

# Panel (c): 10 hPa zonal wind
axes[2].plot(
    times,
    zonal_wind_10.values,
    color="darkgreen",
    marker="o",
    linewidth=2
)

axes[2].axhline(
    0,
    color="black",
    linestyle="--",
    linewidth=1
)

axes[2].set_title(
    "(c) 10 hPa Zonal-Mean Zonal Wind at 60°N",
    fontweight="bold"
)

axes[2].set_ylabel("Zonal wind (m/s)")

# Panel (d): 10 hPa polar-cap temperature
axes[3].plot(
    times,
    mean_t10_polar.values,
    color="purple",
    marker="o",
    linewidth=2
)

axes[3].set_title(
    "(d) 10 hPa Polar-Cap Mean Temperature",
    fontweight="bold"
)

axes[3].set_ylabel("Temperature (°C)")

# ============================================================
# 10. FORMAT ALL PANELS
# ============================================================

for ax in axes:
    ax.set_xlim(times[0], times[-1])

    ax.xaxis.set_major_locator(
        mdates.DayLocator()
    )

    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%d %b\n%H UTC")
    )

    ax.grid(
        True,
        linestyle="--",
        alpha=0.4
    )

    ax.set_xlabel("Date and time (UTC)")

fig.suptitle(
    "ERA5 Tropospheric–Stratospheric Diagnostics\n"
    "North American Cold Wave, 3–9 January 2014",
    fontsize=16,
    fontweight="bold"
)

fig.tight_layout(
    rect=[0, 0, 1, 0.93],
    h_pad=3,
    w_pad=2
)

# ============================================================
# 11. SAVE FIGURE
# ============================================================

png_file = output_dir / "Figure_06_Troposphere_Stratosphere_Comparison.png"
pdf_file = output_dir / "Figure_06_Troposphere_Stratosphere_Comparison.pdf"

fig.savefig(
    png_file,
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    pdf_file,
    bbox_inches="tight"
)

# ============================================================
# 12. PRINT SUMMARY
# ============================================================

print("\nCOMPARATIVE DIAGNOSTICS GENERATED")

print(
    "850 hPa mean temperature range:",
    round(float(mean_t850.min()), 2),
    "to",
    round(float(mean_t850.max()), 2),
    "°C"
)

print(
    "200 hPa mean wind speed range:",
    round(float(mean_wind_200.min()), 2),
    "to",
    round(float(mean_wind_200.max()), 2),
    "m/s"
)

print(
    "10 hPa zonal wind at 60N range:",
    round(float(zonal_wind_10.min()), 2),
    "to",
    round(float(zonal_wind_10.max()), 2),
    "m/s"
)

print(
    "10 hPa polar-cap temperature range:",
    round(float(mean_t10_polar.min()), 2),
    "to",
    round(float(mean_t10_polar.max()), 2),
    "°C"
)

print("\nPNG:", png_file)
print("PDF:", pdf_file)

plt.show()

ds850.close()
ds200.close()
ds10.close()
