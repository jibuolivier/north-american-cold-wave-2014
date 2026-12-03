
import xarray as xr
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from pathlib import Path

# ============================================================
# 1. PROJECT PATHS
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

data_dir = PROJECT_ROOT / "data"
output_dir = PROJECT_ROOT / "figures" / "850hPa"
output_dir.mkdir(parents=True, exist_ok=True)

input_file = data_dir / "era5_850_north_america_jan2014.nc"

# ============================================================
# 2. SELECT FOUR SYNOPTIC TIMES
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

# Select the 850 hPa pressure level
ds = ds.sel(pressure_level=850)

# Convert meteorological variables
temperature = ds["t"] - 273.15

# Geopotential -> geopotential height (dam)
geopotential_height = ds["z"] / 9.80665 / 10

u_wind = ds["u"]
v_wind = ds["v"]

longitude = ds.longitude
latitude = ds.latitude

# ============================================================
# 4. DEFINE MAP AND CONTOUR SETTINGS
# ============================================================

projection = ccrs.PlateCarree()

# Temperature contours (degrees Celsius)
temp_levels = np.arange(-40, 22, 2)

# Wind vector spacing
skip = 14

# ============================================================
# 5. CREATE FOUR-PANEL FIGURE
# ============================================================

fig, axes = plt.subplots(
    nrows=2,
    ncols=2,
    figsize=(17, 12),
    subplot_kw={"projection": projection}
)

axes = axes.flatten()

# ============================================================
# 6. PLOT EACH SYNOPTIC TIME
# ============================================================

for i, (ax, valid_time) in enumerate(
    zip(axes, selected_times)
):

    # Select the exact analysis time
    temp = temperature.sel(valid_time=valid_time)
    height = geopotential_height.sel(valid_time=valid_time)
    u = u_wind.sel(valid_time=valid_time)
    v = v_wind.sel(valid_time=valid_time)

    # --------------------------------------------------------
    # A. MAP EXTENT
    # --------------------------------------------------------

    ax.set_extent(
        [-140, -50, 20, 80],
        crs=projection
    )

    # --------------------------------------------------------
    # B. GEOGRAPHICAL FEATURES
    # --------------------------------------------------------

    ax.coastlines(
        resolution="110m",
        linewidth=0.8
    )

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

    # --------------------------------------------------------
    # C. TEMPERATURE SHADING
    # --------------------------------------------------------

    cf = ax.contourf(
        longitude,
        latitude,
        temp,
        levels=temp_levels,
        cmap="RdBu_r",
        extend="both",
        transform=projection
    )

    # --------------------------------------------------------
    # D. GEOPOTENTIAL HEIGHT CONTOURS
    # --------------------------------------------------------

    height_min = float(height.min())
    height_max = float(height.max())

    height_levels = np.arange(
        np.floor(height_min / 3) * 3,
        np.ceil(height_max / 3) * 3 + 3,
        3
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

    # --------------------------------------------------------
    # E. WIND VECTORS
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # F. GRIDLINES
    # --------------------------------------------------------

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

    # --------------------------------------------------------
    # G. PANEL TITLE
    # --------------------------------------------------------

    panel_label = ["(a)", "(b)", "(c)", "(d)"][i]

    ax.set_title(
        f"{panel_label}  {valid_time} UTC",
        fontsize=11,
        fontweight="bold",
        loc="left",
        pad=10
    )

# ============================================================
# 7. ADD SHARED TEMPERATURE COLORBAR
# ============================================================
# Create a dedicated colourbar axis below all four panels
# Add reference wind vector (20 m/s)
axes[3].quiverkey(
    q,
    X=0.68,
    Y=0.08,
    U=20,
    label="20 m/s",
    labelpos="E",
    coordinates="axes"
)
cbar_ax = fig.add_axes([0.25, 0.105, 0.50, 0.025])

cbar = fig.colorbar(
    cf,
    cax=cbar_ax,
    orientation="horizontal",
    extend="both"
)

cbar.set_label(
    "Air temperature at 850 hPa (°C)",
    fontsize=11
)

# ============================================================
# 8. ADD FIGURE TITLE AND WIND SCALE
# ============================================================

fig.suptitle(
    "ERA5 850 hPa Synoptic Analysis over North America\n"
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

png_file = output_dir / "Figure_01_ERA5_850hPa.png"
pdf_file = output_dir / "Figure_01_ERA5_850hPa.pdf"

fig.savefig(
    png_file,
    dpi=300,
    bbox_inches="tight"
)

fig.savefig(
    pdf_file,
    bbox_inches="tight"
)

print("\n850 hPa maps generated successfully.")
print("PNG:", png_file)
print("PDF:", pdf_file)

plt.show()

ds.close()
