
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

print("\nERA5 DATASET")
print(ds)

# Select 10 hPa
u = ds["u"].sel(pressure_level=10)
t = ds["t"].sel(pressure_level=10)

# Convert temperature from Kelvin to Celsius
temperature = t - 273.15

# ============================================================
# 3. CALCULATE ZONAL-MEAN ZONAL WIND
# ============================================================

# Average zonal wind across all longitudes
zonal_mean_u = u.mean(dim="longitude")

# Restrict latitude to 30–90 degrees North
zonal_mean_u = zonal_mean_u.sel(
    latitude=slice(90, 30)
)

print("\nZONAL-MEAN ZONAL WIND")
print("Minimum:", float(zonal_mean_u.min()), "m/s")
print("Maximum:", float(zonal_mean_u.max()), "m/s")

# ============================================================
# 4. CALCULATE AREA-WEIGHTED POLAR-CAP TEMPERATURE
# ============================================================

# Select polar cap: 60–90 degrees North
polar_temperature = temperature.sel(
    latitude=slice(90, 60)
)

# Latitude weights account for grid-cell area
weights = np.cos(
    np.deg2rad(polar_temperature.latitude)
)

# Calculate area-weighted mean over latitude and longitude
polar_cap_temperature = polar_temperature.weighted(
    weights
).mean(dim=("latitude", "longitude"))

print("\nPOLAR-CAP TEMPERATURE")
print(
    "Minimum:",
    float(polar_cap_temperature.min()),
    "°C"
)
print(
    "Maximum:",
    float(polar_cap_temperature.max()),
    "°C"
)

# ============================================================
# 5. PREPARE FIGURE
# ============================================================

times = ds.valid_time.values
latitudes = zonal_mean_u.latitude.values

fig, axes = plt.subplots(
    nrows=2,
    ncols=1,
    figsize=(15, 11),
    gridspec_kw={"height_ratios": [2, 1]}
)

# ============================================================
# 6. PANEL A: LATITUDE-TIME WIND DIAGRAM
# ============================================================

wind_levels = np.arange(-80, 85, 5)

cf = axes[0].contourf(
    times,
    latitudes,
    zonal_mean_u.transpose("latitude", "valid_time"),
    levels=wind_levels,
    cmap="RdBu_r",
    extend="both"
)

# Zero-wind reference line
axes[0].contour(
    times,
    latitudes,
    zonal_mean_u.transpose("latitude", "valid_time"),
    levels=[0],
    colors="black",
    linewidths=1.2
)

cbar = fig.colorbar(
    cf,
    ax=axes[0],
    orientation="vertical",
    pad=0.02
)

cbar.set_label(
    "Zonal-mean zonal wind (m/s)"
)

axes[0].set_ylabel("Latitude (°N)")
axes[0].set_ylim(30, 90)
axes[0].set_title(
    "(a) ERA5 10 hPa Zonal-Mean Zonal Wind",
    fontsize=13,
    fontweight="bold"
)

axes[0].grid(
    linestyle="--",
    alpha=0.35
)

# ============================================================
# 7. PANEL B: POLAR-CAP TEMPERATURE
# ============================================================

axes[1].plot(
    times,
    polar_cap_temperature.values,
    linewidth=2,
    marker="o",
    markersize=4
)

axes[1].set_ylabel(
    "Temperature (°C)"
)

axes[1].set_xlabel(
    "Date (UTC)"
)

axes[1].set_title(
    "(b) Area-Weighted Polar-Cap Mean Temperature (60–90°N)",
    fontsize=13,
    fontweight="bold"
)

axes[1].grid(
    linestyle="--",
    alpha=0.4
)

# Format dates
# Format dates
for ax in axes:
    ax.xaxis.set_major_formatter(
        mdates.DateFormatter("%d %b\n%H UTC")
    )

# Hide upper-panel date labels to prevent overlap
axes[0].tick_params(
    axis="x",
    labelbottom=False
)

# ============================================================
# 8. MAIN TITLE AND LAYOUT
# ============================================================

# Restrict both panels to the actual ERA5 data period
axes[0].set_xlim(times[0], times[-1])
axes[1].set_xlim(times[0], times[-1])
fig.suptitle(
    "ERA5 Stratospheric Polar Vortex Diagnostics at 10 hPa\n"
    "Northern Hemisphere, 3–9 January 2014",
    fontsize=16,
    fontweight="bold"
)

fig.tight_layout(
    rect=[0, 0, 1, 0.94],
    h_pad=3.0
)

# ============================================================
# 9. SAVE SCIENTIFIC FIGURES
# ============================================================

png_file = output_dir / "Figure_04_ERA5_10hPa_Vortex_Diagnostics.png"
pdf_file = output_dir / "Figure_04_ERA5_10hPa_Vortex_Diagnostics.pdf"

fig.savefig(
    png_file,
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    pdf_file,
    bbox_inches="tight"
)

print("\nDIAGNOSTICS GENERATED SUCCESSFULLY")
print("PNG:", png_file)
print("PDF:", pdf_file)

plt.show()

ds.close()
