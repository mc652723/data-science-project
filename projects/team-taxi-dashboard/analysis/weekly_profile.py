"""Reproduce the weekday/weekend hourly profile for the Jinan taxi project.

Input : data/hourly_trips_week.csv  (one row per hour, 12-18 September 2013)
Output: figures/weekday_weekend_profile.png

The 17:00 dip is annotated as "cause untested": the data count recorded trips only, so
the shift-change explanation remains a hypothesis that would need driver schedules or a
measure of taxis in service to be tested (peer-review point, see README).
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "hourly_trips_week.csv"
FIG = ROOT / "figures"
FIG.mkdir(exist_ok=True)

plt.rcParams.update(
    {
        "figure.dpi": 120,
        "savefig.dpi": 150,
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "axes.grid": True,
        "grid.alpha": 0.25,
        "axes.spines.top": False,
        "axes.spines.right": False,
    }
)

df = pd.read_csv(DATA, encoding="utf-8-sig", parse_dates=["time"])
df["hour"] = df["time"].dt.hour
df["weekend"] = df["time"].dt.dayofweek >= 5

profile = df.groupby(["hour", "weekend"])["count"].mean().unstack()
weekday = profile[False]
weekend = profile[True]

fig, ax = plt.subplots(figsize=(9.2, 4.6))
ax.plot(weekday.index, weekday.values, marker="o", linewidth=2, color="#4C72B0", label="weekday")
ax.plot(weekend.index, weekend.values, marker="s", linewidth=2, color="#DD8452", label="weekend")

ax.axvspan(16.5, 17.5, color="#F0B27A", alpha=0.25, linewidth=0)
ax.annotate(
    "17:00 dip — cause untested",
    xy=(17, weekday.loc[17]),
    xytext=(18.6, 5200),
    fontsize=10,
    arrowprops=dict(arrowstyle="->", color="#8A5A2B", linewidth=1.2),
    color="#8A5A2B",
)

ax.set_title("Average trips per hour, weekday versus weekend (12-18 September 2013)")
ax.set_xlabel("Hour of day (Beijing time)")
ax.set_ylabel("Average recorded trips per hour")
ax.set_xticks(range(0, 24, 2))
ax.set_ylim(bottom=0)
ax.legend(frameon=False, loc="upper left")
ax.text(
    0.99,
    0.02,
    "Counts are recorded taxi trips, not unmet demand",
    transform=ax.transAxes,
    ha="right",
    va="bottom",
    fontsize=8.5,
    color="#555555",
)
fig.tight_layout()
fig.savefig(FIG / "weekday_weekend_profile.png")
plt.close(fig)

print(f"weekday 17:00 mean = {weekday.loc[17]:.0f} trips")
print(f"weekend 17:00 mean = {weekend.loc[17]:.0f} trips")
print(f"weekday peak hour   = {weekday.idxmax()}:00 ({weekday.max():.0f})")
print(f"weekend peak hour   = {weekend.idxmax()}:00 ({weekend.max():.0f})")
print(f"wrote {FIG / 'weekday_weekend_profile.png'}")
