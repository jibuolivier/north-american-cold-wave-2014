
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
output_dir = PROJECT_ROOT / "figures" / "diagnostics"
output_dir.mkdir(parents=True, exist_ok=True)

input_file = data_dir / "era5_10hpa_northern_hemisphere_jan2014.nc"

# ============================================================
# 2. OPEN ERA5 DATA
# ============================================================

ds = xr.open_dataset(input_file)

# Select 10 hPa and 60°N
u = ds["u"].sel(
    pressure_level=10,
    latitude=60,
    method="nearest"
)

# Calculate zonal-mean zonal wind across all longitudes
zonal_mean_wind = u.mean(dim="longitude")

times = ds["valid_time"].values
wind_values = zonal_mean_wind.values

# Calculate statistics
wind_max = float(zonal_mean_wind.max())
wind_min = float(zonal_mean_wind.min())
wind_initial = float(wind_values[0])
wind_final = float(wind_values[-1])
wind_change = wind_final - wind_initial

# ============================================================
# 3. CREATE SCIENTIFIC FIGURE
# ============================================================

fig, ax = plt.subplots(figsize=(13, 6.5))

ax.plot(
    times,
    wind_values,
    color="darkblue",
    linewidth=2.2,
    marker="o",
    markersize=5,
    label="10 hPa zonal-mean zonal wind at 60°N"
)

# Zero-wind reference line
ax.axhline(
    0,
    color="black",
    linestyle="--",
    linewidth=1.3,
    label="Zero-wind reference"
)

# Initial and final values
ax.scatter(
    [times[0], times[-1]],
    [wind_initial, wind_final],
    color="red",
    zorder=5,
    s=65
)

ax.annotate(
    f"Initial: {wind_initial:.1f} m/s",
    (times[0], wind_initial),
    xytext=(10, 12),
    textcoords="offset points",
    fontsize=9
)

ax.annotate(
    f"Final: {wind_final:.1f} m/s",
    (times[-1], wind_final),
    xytext=(-105, -20),
    textcoords="offset points",
    fontsize=9
)

# ============================================================
# 4. AXES AND LABELS
# ============================================================

ax.set_title(
    "ERA5 10 hPa Zonal-Mean Zonal Wind at 60°N\n"
    "Northern Hemisphere, 3–9 January 2014",
    fontsize=15,
    fontweight="bold",
    pad=15
)

ax.set_xlabel("Date and time (UTC)", fontsize=11)
ax.set_ylabel("Zonal-mean zonal wind (m/s)", fontsize=11)

ax.xaxis.set_major_locator(mdates.DayLocator())
ax.xaxis.set_major_formatter(
    mdates.DateFormatter("%d %b\n%H UTC")
)

ax.grid(
    True,
    linestyle="--",
    alpha=0.4
)

ax.legend(
    loc="best",
    fontsize=9
)

ax.set_xlim(times[0], times[-1])

# ============================================================
# 5. ADD SCIENTIFIC SUMMARY
# ============================================================

summary = (
    f"Maximum: {wind_max:.1f} m/s\n"
    f"Minimum: {wind_min:.1f} m/s\n"
    f"Net change: {wind_change:.1f} m/s"
)

ax.text(
    0.02,
    0.04,
    summary,
    transform=ax.transAxes,
    fontsize=9,
    verticalalignment="bottom",
    bbox=dict(
        boxstyle="round",
        facecolor="white",
        alpha=0.85
    )
)

fig.tight_layout()

# ============================================================
# 6. SAVE FIGURE
# ============================================================

png_file = output_dir / "Figure_05_ERA5_10hPa_60N_ZonalWind.png"
pdf_file = output_dir / "Figure_05_ERA5_10hPa_60N_ZonalWind.pdf"

fig.savefig(png_file, dpi=300, bbox_inches="tight")
fig.savefig(pdf_file, bbox_inches="tight")

print("\nFIGURE 05 GENERATED SUCCESSFULLY")
print("Maximum wind:", round(wind_max, 2), "m/s")
print("Minimum wind:", round(wind_min, 2), "m/s")
print("Initial wind:", round(wind_initial, 2), "m/s")
print("Final wind:", round(wind_final, 2), "m/s")
print("Net change:", round(wind_change, 2), "m/s")
print("PNG:", png_file)
print("PDF:", pdf_file)

plt.show()
ds.close()
