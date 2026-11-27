# Did US car sales fall in recessions?

**Portfolio project 3** - XIE AN (MC652723), CISC7204 Data Science, University of Macau.
**Status: complete** - the notebook runs end to end from the CSV in `data/`.

## Research question

How do US automobile sales behave during recessions, and do the usual macro indicators -
unemployment, GDP growth and consumer confidence - track the same swings?

## Data

| Item | Detail |
|---|---|
| File | `data/automobile-sales.csv` |
| Records | 2,112 rows covering **528 months**, 1980-01 to 2023-12 |
| Dimensions | 5 vehicle types x 4 cities per month, with a recession flag and macro indicators |
| Fields used | `Automobile_Sales`, `Recession`, `unemployment_rate`, `GDP`, `Growth_Rate`, `Consumer_Confidence`, `Price`, `Month` |

**Source and permissions.** The file is the teaching extract issued with CISC7204
(Assignment 02). It is a synthetic teaching dataset: sales are expressed in course units
rather than registrations, the four cities are illustrative rather than a complete market,
and the file carries no personal data of any kind. It is reproduced here unchanged for
coursework.

One aggregation decision matters: each month has several rows (vehicle type x city) and
the macro columns repeat across them, so the analysis sums sales to one row per month and
keeps a single copy of each macro value.

## Methods

1. Aggregate to monthly totals and a monthly recession flag.
2. Compare mean and median sales in recession and normal months, overall and by vehicle
   type.
3. Examine the association between monthly sales and the macro indicators, with the
   trend problem stated rather than hidden.
4. Profile seasonality by calendar month.

## Findings

![Monthly sales with recessions shaded](figures/fig1_sales_with_recessions.png)

*Recession months are visibly different from the rest of the series, and the recovery
after each recession is quick.*

![Sales by vehicle type in and out of recession](figures/fig2_sales_by_vehicle_type.png)

*Every category falls, but not equally: sports cars (-76 per cent) and executive cars
(-75 per cent) fall furthest, super-minis (-46 per cent) least.*

![Sales against unemployment](figures/fig3_sales_vs_unemployment.png)

*Higher unemployment goes with lower sales, but the scatter is wide: the linear
association is weak.*

![Seasonality by month](figures/fig4_seasonality.png)

*Sales peak in December and in the March, June and September promotional months.*

| Finding | Evidence |
|---|---|
| Recessions halve the market | Mean 14,774 units in normal months against 5,458 in recession months - a **2.7x** gap |
| Discretionary models are most cyclical | Sports -76%, Executive -75%, SuperMini -46% |
| Macro indicators are weaker than the recession flag | Strongest monthly correlation is unemployment at **-0.23**; GDP, growth and confidence all below 0.1 in absolute value |
| Seasonality is strong | December mean 8,508 units against roughly 1,100-2,500 in the quiet months |

**Answer to the research question.** Sales fall sharply in recessions, and the fall is
concentrated in discretionary vehicle types. The individual macro indicators do not track
sales nearly as well as the recession flag itself, which is worth stating plainly: the
label captures the episode, while any single monthly indicator is a noisy proxy for it.

## Limitation

Sales are nominal teaching units rather than real registrations, and the series changes
level over four decades, so every correlation here describes co-movement, not a causal
effect - a proper test would detrend or difference the series before estimating anything.
The macro columns repeat across vehicle types and cities, so they carry no within-month
variation, and the recession flag is coarse: it says whether a month is in a recession,
not how deep the recession was.

## Repository layout

```
projects/auto-sales/
├── notebooks/auto_sales_analysis.ipynb   # executed notebook, all figures reproduced
├── data/automobile-sales.csv
├── figures/                              # four PNGs written by the notebook
└── README.md
```

## How to run

```bash
pip install -r ../../requirements.txt
jupyter lab notebooks/auto_sales_analysis.ipynb   # Run All
```

The notebook takes a few seconds and needs no network access.
