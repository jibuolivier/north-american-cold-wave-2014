import pandas as pd, matplotlib.pyplot as plt, matplotlib.dates as mdates
from pathlib import Path
R = Path(__file__).resolve().parents[1]
d = pd.read_csv(R / "data" / "ncep_2013_14_vs_clim.csv", header=[0, 1], index_col=0, parse_dates=True)
P = [("u60", "(a) 10 hPa zonal-mean zonal wind at 60°N", "m/s", "#1f4e79"),
     ("tpc", "(b) 10 hPa polar-cap mean temperature (60–90°N)", "°C", "#7a2e8c"),
     ("t850", "(c) 850 hPa mean temperature (35–55°N, 110–70°W)", "°C", "#0b6e4f")]
fig, ax = plt.subplots(3, 1, figsize=(12, 11), sharex=True)
for a, (k, ti, un, c) in zip(ax, P):
    m, s = d["clim"][k], d["std"][k]
    a.fill_between(d.index, m - s, m + s, color="grey", alpha=0.25, label="1991–2020 mean ±1σ")
    a.plot(d.index, m, "--", color="grey")
    a.plot(d.index, d["obs"][k], "-o", color=c, ms=3, label="2013/14")
    a.axvspan(pd.Timestamp("2014-01-03"), pd.Timestamp("2014-01-09"), color="#9ecae1", alpha=0.35, label="Cold wave 3–9 Jan")
    a.set_title(ti, loc="left", fontweight="bold")
    a.set_ylabel(un)
    a.grid(ls="--", alpha=0.4)
ax[0].axhline(0, color="k", lw=1)
ax[0].legend(loc="lower left", frameon=False, ncol=3, fontsize=9)
ax[2].xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
ax[2].set_xlabel("Date (daily mean)")
fig.suptitle("NCEP/NCAR Reanalysis 1: 15 Dec 2013 – 20 Jan 2014 vs 1991–2020 daily climatology", fontweight="bold")
fig.tight_layout()
out = R / "figures" / "diagnostics" / "Figure_07_NCEP_Climatology_Anomalies.png"
fig.savefig(out, dpi=300)
print("SAVED", out)
