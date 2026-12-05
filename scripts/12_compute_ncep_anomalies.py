import numpy as np, pandas as pd
from pathlib import Path
R = Path(__file__).resolve().parents[1]
df = pd.read_csv(R / "data" / "ncep_series_1990_2020.csv", index_col=0, parse_dates=True)
df.index = df.index.normalize()
df["w"] = np.where(df.index.month == 12, df.index.year + 1, df.index.year)
df["pd"] = [pd.Timestamp(2013 if d.month == 12 else 2014, d.month, d.day) for d in df.index]
cl = df[(df.w >= 1991) & (df.w <= 2020)].groupby("pd")[["u60", "tpc", "t850"]]
ob = df[df.w == 2014].set_index("pd").sort_index()[["u60", "tpc", "t850"]]
mn = cl.mean().reindex(ob.index).rolling(5, center=True, min_periods=1).mean()
sd = cl.std().reindex(ob.index).rolling(5, center=True, min_periods=1).mean()
pd.concat({"obs": ob, "clim": mn, "std": sd}, axis=1).to_csv(R / "data" / "ncep_2013_14_vs_clim.csv")
cw = (ob.index >= "2014-01-03") & (ob.index <= "2014-01-09")
dec = ob.index < "2014-01-01"
for k in ["u60", "tpc", "t850"]:
    a = ob[k] - mn[k]
    print(f"\n{k}: 3-9 Jan obs {ob[k][cw].mean():.1f} clim {mn[k][cw].mean():.1f} anom {a[cw].mean():+.1f} ({a[cw].mean() / sd[k][cw].mean():+.1f} sigma)")
    print(f"   15-31 Dec anom {a[dec].mean():+.1f} | min {ob[k].min():.1f} on {ob[k].idxmin():%d %b} | max {ob[k].max():.1f} on {ob[k].idxmax():%d %b}")
    print(f"   most negative anom {a.min():+.1f} on {a.idxmin():%d %b} | days below clim: {(a < 0).sum()} of {len(a)}")
a = ob["t850"] - mn["t850"]
print("\nt850 days with anom < -5:", [f"{d:%d %b}" for d in a.index[a < -5]])
print("t850 days with anom < -10:", [f"{d:%d %b}" for d in a.index[a < -10]])
