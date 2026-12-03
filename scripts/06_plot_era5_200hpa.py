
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
output_dir = PROJECT_ROOT / "figures" / "200hPa"
output_dir.mkdir(parents=True, exist_ok=True)

input_file = data_dir / "era5_200hpa_north_america_jan2014.nc"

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
# 3. OPEN ERA5 DATA
# ============================================================

ds = xr.open_dataset(input_file)
ds = ds.sel(pressure_level=200)

# Convert geopotential to geopotential height in dam
geopotential_height = ds["z"] / 9.80665 / 10

# Wind components in m/s
u_wind = ds["u"]
v_wind = ds["v"]

# Calculate horizontal wind speed
wind_speed = np.sqrt(u_wind**2 + v_wind**2)

longitude = ds.longitude
latitude = ds.latitude

# ============================================================
# 4. MAP SETTINGS
# ============================================================

projection = ccrs.PlateCarree()

wind_levels = np.arange(20, 105, 5)

# Reduce wind-vector density
skip = 20

fig, axes = plt.subplots(
    nrows=2,
    ncols=2,
    figsize=(17, 12),
    subplot_kw={"projection": projection}
)

axes = axes.flatten()

# ============================================================
# 5. PLOT FOUR SYNOPTIC MAPS
# ============================================================

for i, (ax, valid_time) in enumerate(zip(axes, selected_times)):

    speed = wind_speed.sel(valid_time=valid_time)
    height = geopotential_height.sel(valid_time=valid_time)

    u = u_wind.sel(valid_time=valid_time)
    v = v_wind.sel(valid_time=valid_time)

    # Map extent
    ax.set_extent([-140, -50, 20, 80], crs=projection)

    # Geographic features
    ax.coastlines(resolution="110m", linewidth=0.8)
    ax.add_feature(
        cfeature.BORDERS,
        linewidth=0.5,
        edgecolor="black"
    )
    ax.add_feature(
        cfeature.LAKES,
        edgecolor="gray",
        facecolor="none",
        linewidth=0.4
    )

    # Wind speed shading
    cf = ax.contourf(
        longitude,
        latitude,
        speed,
        levels=wind_levels,
        cmap="YlOrRd",
        extend="both",
        transform=projection
    )

    # Geopotential height contours
    height_min = float(height.min())
    height_max = float(height.max())

    height_levels = np.arange(
        np.floor(height_min / 12) * 12,
        np.ceil(height_max / 12) * 12 + 12,
        12
    )

    cs = ax.contour(
        longitude,
        latitude,
        height,
        levels=height_levels,
        colors="black",
        linewidths=0.8,
        transform=projection
    )

    ax.clabel(
        cs,
        inline=True,
        fontsize=7,
        fmt="%.0f"
    )

    # Horizontal wind vectors
    q = ax.quiver(
        longitude.values[::skip],
        latitude.values[::skip],
        u.values[::skip, ::skip],
        v.values[::skip, ::skip],
        transform=projection,
        color="black",
        scale=500,
        width=0.002,
        headwidth=3.5
    )

    # Geographic gridlines
    gl = ax.gridlines(
        draw_labels=True,
        linewidth=0.4,
        color="gray",
        alpha=0.5,
        linestyle="--"
    )

    gl.top_labels = False
    gl.right_labels = False
    gl.xlabel_style = {"size": 8}
    gl.ylabel_style = {"size": 8}

    # Panel titles
    panel_label = ["(a)", "(b)", "(c)", "(d)"][i]

    ax.set_title(
        f"{panel_label}  {valid_time} UTC",
        fontsize=11,
        fontweight="bold",
        loc="left",
        pad=10
    )

# ============================================================
# 6. ADD WIND VECTOR REFERENCE
# ============================================================

axes[3].quiverkey(
    q,
    X=0.68,
    Y=0.15,
    U=40,
    label="40 m/s",
    labelpos="E",
    coordinates="axes"
)

# ============================================================
# 7. ADD SHARED WIND SPEED COLORBAR
# ============================================================

cbar_ax = fig.add_axes([0.25, 0.105, 0.50, 0.025])

cbar = fig.colorbar(
    cf,
    cax=cbar_ax,
    orientation="horizontal",
    extend="both"
)

cbar.set_label(
    "Wind speed at 200 hPa (m/s)",
    fontsize=11
)

# ============================================================
# 8. ADD FIGURE TITLE AND DESCRIPTION
# ============================================================

fig.suptitle(
    "ERA5 200 hPa Synoptic Analysis over North America\n"
    "3–9 January 2014",
    fontsize=16,
    fontweight="bold",
    y=0.98
)

fig.text(
    0.5,
    0.025,
    "Black contours: geopotential height (dam) | "
    "Black arrows: horizontal wind (m/s)",
    ha="center",
    fontsize=10
)

fig.subplots_adjust(
    top=0.90,
    bottom=0.18,
    hspace=0.25,
    wspace=0.08
)

# ============================================================
# 9. SAVE SCIENTIFIC FIGURES
# ============================================================

png_file = output_dir / "Figure_02_ERA5_200hPa.png"
pdf_file = output_dir / "Figure_02_ERA5_200hPa.pdf"

fig.savefig(
    png_file,
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    pdf_file,
    bbox_inches="tight"
)

print("\n200 hPa maps generated successfully.")
print("PNG:", png_file)
print("PDF:", pdf_file)

plt.show()

ds.close()
