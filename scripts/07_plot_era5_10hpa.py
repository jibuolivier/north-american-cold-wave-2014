
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from pathlib import Path

# ============================================================
# 1. FILE PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

data_dir = PROJECT_ROOT / "data"
output_dir = PROJECT_ROOT / "figures" / "10hPa"
output_dir.mkdir(parents=True, exist_ok=True)

input_file = (
    data_dir / "era5_10hpa_northern_hemisphere_jan2014.nc"
)

# ============================================================
# 2. SELECT FOUR ANALYSIS TIMES
# ============================================================

selected_times = [
    "2014-01-03T00:00",
    "2014-01-05T12:00",
    "2014-01-07T12:00",
    "2014-01-09T12:00",
]

# ============================================================
# 3. OPEN AND PROCESS ERA5 DATA
# ============================================================

ds = xr.open_dataset(input_file)

ds = ds.sel(pressure_level=10)

# Convert geopotential to geopotential height in dam
geopotential_height = ds["z"] / 9.80665 / 10

# Horizontal wind components (m/s)
u_wind = ds["u"]
v_wind = ds["v"]

# Calculate horizontal wind speed (m/s)
wind_speed = np.sqrt(u_wind**2 + v_wind**2)

longitude = ds.longitude
latitude = ds.latitude

# ============================================================
# 4. MAP AND FIGURE SETTINGS
# ============================================================

data_crs = ccrs.PlateCarree()
projection = ccrs.NorthPolarStereo()

# Wind speed colour levels (m/s)
wind_levels = np.arange(10, 105, 5)

# Reduce wind-vector density
skip = 22

fig, axes = plt.subplots(
    nrows=2,
    ncols=2,
    figsize=(15, 14),
    subplot_kw={"projection": projection}
)

axes = axes.flatten()

# ============================================================
# 5. PLOT FOUR POLAR-VORTEX MAPS
# ============================================================

for i, (ax, valid_time) in enumerate(
    zip(axes, selected_times)
):

    speed = wind_speed.sel(valid_time=valid_time)
    height = geopotential_height.sel(valid_time=valid_time)
    u = u_wind.sel(valid_time=valid_time)
    v = v_wind.sel(valid_time=valid_time)
    # Northern Hemisphere map extent
    ax.set_extent(
        [-180, 180, 30, 90],
        crs=data_crs
    )

    # Geographic features
    ax.coastlines(
        resolution="110m",
        linewidth=0.7
    )

    ax.add_feature(
        cfeature.BORDERS,
        linewidth=0.35,
        edgecolor="black"
    )

    # --------------------------------------------------------
    # WIND SPEED SHADING
    # --------------------------------------------------------

    cf = ax.contourf(
        longitude,
        latitude,
        speed,
        levels=wind_levels,
        cmap="YlOrRd",
        extend="both",
        transform=data_crs
    )

    # --------------------------------------------------------
    # GEOPOTENTIAL HEIGHT CONTOURS
    # --------------------------------------------------------

    height_min = float(height.min())
    height_max = float(height.max())

    height_levels = np.arange(
        np.floor(height_min / 30) * 30,
        np.ceil(height_max / 30) * 30 + 30,
        30
    )

    cs = ax.contour(
        longitude,
        latitude,
        height,
        levels=height_levels,
        colors="black",
        linewidths=0.75,
        transform=data_crs
    )

    ax.clabel(
        cs,
        inline=True,
        fontsize=7,
        fmt="%.0f"
    )

    # --------------------------------------------------------
    # HORIZONTAL WIND VECTORS
    # --------------------------------------------------------

    q = ax.quiver(
        longitude.values[::skip],
        latitude.values[::skip],
        u.values[::skip, ::skip],
        v.values[::skip, ::skip],
        transform=data_crs,
        color="black",
        scale=900,
        width=0.002,
        headwidth=3.5
    )

    # --------------------------------------------------------
    # POLAR GRIDLINES
    # --------------------------------------------------------

    ax.gridlines(
        draw_labels=False,
        linewidth=0.4,
        color="gray",
        alpha=0.5,
        linestyle="--"
    )

    # --------------------------------------------------------
    # PANEL TITLES
    # --------------------------------------------------------

    panel_label = ["(a)", "(b)", "(c)", "(d)"][i]

    ax.set_title(
        f"{panel_label}  {valid_time} UTC",
        fontsize=11,
        fontweight="bold",
        pad=10
    )

# ============================================================
# 6. WIND VECTOR REFERENCE
# ============================================================

axes[3].quiverkey(
    q,
    X=0.70,
    Y=0.18,
    U=40,
    label="40 m/s",
    labelpos="E",
    coordinates="axes"
)

# ============================================================
# 7. SHARED WIND SPEED COLORBAR
# ============================================================

cbar_ax = fig.add_axes(
    [0.25, 0.13, 0.50, 0.018]
)

cbar = fig.colorbar(
    cf,
    cax=cbar_ax,
    orientation="horizontal",
    extend="both"
)

cbar.set_label(
    "Wind speed at 10 hPa (m/s)",
    fontsize=10,
    labelpad=4
)
# ============================================================
# 8. FIGURE TITLE AND CAPTION
# ============================================================

fig.suptitle(
    "ERA5 10 hPa Stratospheric Polar Vortex Analysis\n"
    "Northern Hemisphere, 3–9 January 2014",
    fontsize=15,
    fontweight="bold",
    y=0.975
)

fig.text(
    0.5,
    0.025,
    "Black contours: geopotential height (dam) | "
    "Black arrows: horizontal wind (m/s)",
    ha="center",
    fontsize=9
)

# Figure spacing
fig.subplots_adjust(
    left=0.025,
    right=0.975,
    top=0.87,
    bottom=0.18,
    hspace=0.14,
    wspace=0.0
)

# ============================================================
# 9. SAVE SCIENTIFIC FIGURES
# ============================================================

png_file = (
    output_dir / "Figure_03_ERA5_10hPa_PolarVortex.png"
)

pdf_file = (
    output_dir / "Figure_03_ERA5_10hPa_PolarVortex.pdf"
)

fig.savefig(
    png_file,
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    pdf_file,
    bbox_inches="tight"
)

print("\n10 hPa polar-vortex maps generated successfully.")

print("PNG:", png_file)
print("PDF:", pdf_file)

plt.show()

ds.close()
