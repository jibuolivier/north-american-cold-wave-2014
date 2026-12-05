"""
Stratosphere-troposphere coupling and surface anomaly diagnostics
(NCEP/NCAR Reanalysis 1 via NOAA PSL OPeNDAP; 1991-2020 daily climatology).

Outputs (figures/diagnostics/):
  Figure_08_NCEP_PolarCap_Coupling.png
      (a) time-height polar-cap (60-90N) geopotential height anomaly, 1000-10 hPa
      (b) 100 hPa eddy meridional heat flux [v*T*], 45-75N, 2013/14
  Figure_09_NCEP_T2m_Anomaly.png
      2 m air temperature anomaly averaged over 6-7 January 2014
Also prints the numbers used in the report.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import xarray as xr
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

R = Path(__file__).resolve().parents[1]
OUT = R / "figures" / "diagnostics"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "https://psl.noaa.gov/thredds/dodsC/Datasets/ncep.reanalysis"
DAILY = f"{BASE}/Dailies/pressure"
LTM = f"{BASE}.derived/pressure"
SFC = f"{BASE}/Dailies/surface_gauss"
SFC_LTM = f"{BASE}.derived/surface_gauss"

DEC = slice("2013-12-01", "2013-12-31")
JAN = slice("2014-01-01", "2014-01-31")
DAYS = pd.date_range("2013-12-01", "2014-01-31", freq="D")


def opn(url, **kw):
    print("  opening", url.split("/")[-1], flush=True)
    return xr.open_dataset(url, **kw)


def squeeze_level(da):
    return da.isel(level=0) if "level" in da.dims else da


def wmean(da, dims=("lat", "lon")):
    return da.weighted(np.cos(np.deg2rad(da.lat))).mean(dims)


CACHE = R / "data"
CACHE.mkdir(parents=True, exist_ok=True)


def cached(name, fn):
    """Load from data/<name>.nc if present, otherwise download and save."""
    f = CACHE / f"ncep_cache_{name}.nc"
    if f.exists():
        print("  using cached", f.name, flush=True)
        return xr.open_dataarray(f).load()
    da = fn()
    da.to_netcdf(f)
    return da


def two_years(var, url_tpl, sel, lon_step=1):
    parts = []
    for y, t in ((2013, DEC), (2014, JAN)):
        da = opn(url_tpl.format(y))[var].sel(time=t, **sel)
        parts.append(da.isel(lon=slice(None, None, lon_step)).load())
    return xr.concat(parts, "time")


def ltm(var, url, sel, lon_step=1):
    """1 Dec - 31 Jan from a 365/366-day climatology, as two contiguous blocks."""
    da = opn(url, decode_times=False)[var].sel(**sel).isel(lon=slice(None, None, lon_step))
    off = 1 if da.sizes["time"] == 366 else 0
    dec = da.isel(time=slice(334 + off, 365 + off)).load()
    jan = da.isel(time=slice(0, 31)).load()
    out = xr.concat([dec, jan], "time")
    return out.assign_coords(time=np.arange(out.sizes["time"]))


# ------------------------------------------------------------
# 1. Polar-cap geopotential height anomaly (time-height)
# ------------------------------------------------------------
print("1/3 polar-cap height")
cap = dict(lat=slice(90, 60))
# every 2nd longitude (5 deg) is ample for a polar-cap mean and halves the download
z = cached("hgt_2013_14", lambda: two_years("hgt", DAILY + "/hgt.{}.nc", cap, lon_step=2))
zc = cached("hgt_ltm", lambda: ltm("hgt", LTM + "/hgt.day.ltm.1991-2020.nc", cap, lon_step=2))
levels = z.level.values
z_pc = wmean(z).transpose("time", "level").values
zc_pc = wmean(zc).transpose("time", "level").values
z_anom = z_pc - zc_pc                       # (time, level) in metres

# ------------------------------------------------------------
# 2. 100 hPa eddy meridional heat flux, 45-75N
# ------------------------------------------------------------
print("2/3 100 hPa heat flux")
band = dict(level=100, lat=slice(75, 45))
v = cached("v100", lambda: two_years("vwnd", DAILY + "/vwnd.{}.nc", band))
t = cached("t100", lambda: two_years("air", DAILY + "/air.{}.nc", band))
vT = ((v - v.mean("lon")) * (t - t.mean("lon"))).mean("lon")
hf = vT.weighted(np.cos(np.deg2rad(vT.lat))).mean("lat").values   # K m/s

# ------------------------------------------------------------
# 3. 2 m temperature anomaly, 6-7 January 2014
# ------------------------------------------------------------
print("3/3 2 m temperature")
dom = dict(lat=slice(80, 20), lon=slice(190, 310))
t2 = cached("t2m_0607", lambda: squeeze_level(opn(SFC + "/air.2m.gauss.2014.nc")["air"]).sel(
    time=slice("2014-01-06", "2014-01-07"), **dom).mean("time").load())
t2c = cached("t2m_ltm_0607", lambda: squeeze_level(opn(
    SFC_LTM + "/air.2m.gauss.day.ltm.1991-2020.nc", decode_times=False)["air"]).isel(
    time=slice(5, 7)).sel(**dom).mean("time").load())
t2a = t2 - t2c
t2abs = t2 - 273.15 if float(t2.mean()) > 100 else t2

# ------------------------------------------------------------
# Numbers for the report
# ------------------------------------------------------------
lv = list(levels)
def at(p, d0, d1):
    m = (DAYS >= d0) & (DAYS <= d1)
    return z_anom[m, lv.index(p)].mean()

print("\nPOLAR-CAP HEIGHT ANOMALY (m), mean over period")
for p in (10, 50, 100, 300, 500, 1000):
    if p in lv:
        print(f"  {p:5d} hPa: 15-31 Dec {at(p,'2013-12-15','2013-12-31'):+7.0f} | "
              f"3-9 Jan {at(p,'2014-01-03','2014-01-09'):+7.0f}")
i = int(np.argmax(hf))
print(f"\n100 hPa HEAT FLUX: max {hf[i]:.1f} K m/s on {DAYS[i]:%d %b %Y}; "
      f"1-31 Dec mean {hf[DAYS.month == 12].mean():.1f}; 3-9 Jan mean "
      f"{hf[(DAYS >= '2014-01-03') & (DAYS <= '2014-01-09')].mean():.1f}")
top3 = np.argsort(hf)[-3:][::-1]
print("  three largest days:", ", ".join(f"{DAYS[k]:%d %b} ({hf[k]:.0f})" for k in top3))

amin = t2a.where(t2a == t2a.min(), drop=True)
print(f"\n2 m T ANOMALY 6-7 Jan: minimum {float(t2a.min()):+.1f} K at "
      f"{float(amin.lat[0]):.0f}N, {float(amin.lon[0]) - 360:.0f}E; maximum {float(t2a.max()):+.1f} K")
boxes = {"Cold-wave box 35-55N,110-70W": dict(lat=slice(55, 35), lon=slice(250, 290)),
         "Alaska 55-70N,165-140W": dict(lat=slice(70, 55), lon=slice(195, 220)),
         "US West 32-49N,125-110W": dict(lat=slice(49, 32), lon=slice(235, 250))}
for name, b in boxes.items():
    print(f"  {name}: mean anomaly {float(wmean(t2a.sel(**b))):+.1f} K")
print(f"  coldest 2 m temperature in domain: {float(t2abs.min()):.1f} degC")

# ------------------------------------------------------------
# Figure 08: coupling
# ------------------------------------------------------------
fig, ax = plt.subplots(2, 1, figsize=(12, 10), sharex=True,
                       gridspec_kw={"height_ratios": [2, 1]})
lim = 400
lev_c = np.linspace(-lim, lim, 21)
cf = ax[0].contourf(DAYS, levels, z_anom.T, levels=lev_c, cmap="RdBu_r", extend="both")
ax[0].contour(DAYS, levels, z_anom.T, levels=[0], colors="k", linewidths=0.8)
ax[0].set_yscale("log")
ax[0].set_ylim(1000, 10)
ax[0].set_yticks([1000, 850, 500, 300, 200, 100, 50, 30, 10])
ax[0].set_yticklabels(["1000", "850", "500", "300", "200", "100", "50", "30", "10"])
ax[0].set_ylabel("Pressure (hPa)")
ax[0].set_title("(a) Polar-cap (60–90°N) geopotential height anomaly (m) vs 1991–2020",
                loc="left", fontweight="bold")
fig.colorbar(cf, ax=ax[0], pad=0.01, label="m")
ax[1].plot(DAYS, hf, "-o", color="#b2182b", ms=3)
ax[1].axhline(0, color="k", lw=0.8)
ax[1].set_ylabel("K m s$^{-1}$")
ax[1].set_title("(b) 100 hPa eddy meridional heat flux [v*T*], 45–75°N (2013/14)",
                loc="left", fontweight="bold")
ax[1].grid(ls="--", alpha=0.4)
for a in ax:
    a.axvspan(pd.Timestamp("2014-01-03"), pd.Timestamp("2014-01-09"),
              color="#9ecae1", alpha=0.35, zorder=0)
for d in ("2014-01-03", "2014-01-09"):
    ax[0].axvline(pd.Timestamp(d), color="k", ls="--", lw=1.2)
ax[1].xaxis.set_major_locator(mdates.DayLocator(interval=5))
ax[1].xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
fig.suptitle("NCEP/NCAR Reanalysis 1: stratosphere–troposphere coupling, 1 Dec 2013 – 31 Jan 2014",
             fontweight="bold")
fig.tight_layout()
f8 = OUT / "Figure_08_NCEP_PolarCap_Coupling.png"
fig.savefig(f8, dpi=300)
print("\nSAVED", f8)

# ------------------------------------------------------------
# Figure 09: 2 m temperature anomaly map
# ------------------------------------------------------------
try:
    import cartopy.crs as ccrs
    import cartopy.feature as cfeature
    fig = plt.figure(figsize=(11, 7.5))
    axm = plt.axes(projection=ccrs.LambertConformal(central_longitude=-100, central_latitude=50))
    axm.set_extent([-165, -55, 22, 75], ccrs.PlateCarree())
    pm = axm.contourf(t2a.lon, t2a.lat, t2a, levels=np.arange(-24, 25, 3), cmap="RdBu_r",
                      extend="both", transform=ccrs.PlateCarree())
    axm.contour(t2a.lon, t2a.lat, t2a, levels=[0], colors="k", linewidths=0.6,
                transform=ccrs.PlateCarree())
    axm.add_feature(cfeature.COASTLINE, linewidth=0.6)
    axm.add_feature(cfeature.BORDERS, linewidth=0.4)
    axm.add_feature(cfeature.STATES, linewidth=0.2, edgecolor="grey")
    axm.gridlines(draw_labels=True, linewidth=0.3, alpha=0.5)
except ImportError:
    fig, axm = plt.subplots(figsize=(11, 7))
    pm = axm.contourf(t2a.lon - 360, t2a.lat, t2a, levels=np.arange(-24, 25, 3),
                      cmap="RdBu_r", extend="both")
    axm.set_xlabel("Longitude (°E)")
    axm.set_ylabel("Latitude (°N)")
fig.colorbar(pm, ax=axm, orientation="horizontal", pad=0.07, shrink=0.8,
             label="2 m air temperature anomaly (K) vs 1991–2020")
axm.set_title("NCEP/NCAR Reanalysis 1: 2 m temperature anomaly, mean of 6–7 January 2014",
              fontweight="bold")
f9 = OUT / "Figure_09_NCEP_T2m_Anomaly.png"
fig.savefig(f9, dpi=300, bbox_inches="tight")
print("SAVED", f9)
