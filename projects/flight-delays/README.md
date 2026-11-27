# When do US domestic flights run late?

**Portfolio project 2** - XIE AN (MC652723), CISC7204 Data Science, University of Macau.
**Status: complete** - the notebook runs end to end from the CSV in `data/`.

## Research question

During the scheduled day, when do departure delays concentrate, and how much do they
vary by carrier and by origin airport?

## Data

| Item | Detail |
|---|---|
| File | `data/airline_data.csv` |
| Records | 27,000 rows; **26,349 operated departures analysed**, 447 cancellations counted separately |
| Coverage | US domestic flights sampled from 1987 to 2020, 33 reporting carriers, 316 origin airports |
| Fields used | `Year`, `Month`, `CRSDepTime`, `Reporting_Airline`, `Origin`, `DepDelayMinutes`, `DepDel15`, `Cancelled` |

**Source and permissions.** The file is the teaching extract issued with CISC7204
(Assignment 02), drawn from the US Department of Transportation's public *Airline On-Time
Performance* tables. The DOT data are a US government public record: no passenger,
booking or personal information is present, and flights are identified only by carrier,
flight number and airport. The file is reproduced here unchanged for coursework.

Two preparation decisions shape the numbers: `CRSDepTime` is an `HHMM` integer, so the
hour is `// 100 % 24` (2400 becomes 0); and the hours before 05:00 hold only a handful of
flights each, where one late aircraft reads as a 50 per cent delay rate, so every hourly
result is restricted to the operating day, **05:00-23:00**.

## Methods

1. Remove cancelled flights from the delay statistics (reported separately) and drop
   records with no departure delay.
2. Aggregate the delay rate (share of departures at least 15 minutes late) and mean delay
   by scheduled hour, carrier, origin airport and month; carriers and airports are kept
   only where they have at least 300 flights.
3. Visual analysis: a two-panel hour profile, a carrier ranking, a month-by-hour heat map
   and an airport ranking.

## Findings

![Delay by scheduled hour](figures/fig1_delay_by_hour.png)

*Delay builds through the day: 5.3 per cent of departures at 06:00 leave late, against
26.3 per cent at 20:00. Evening flights (18:00-20:59) are late 25.5 per cent of the time,
early-morning flights (06:00-07:59) 5.9 per cent.*

![Delay rate by carrier](figures/fig2_delay_by_carrier.png)

*Carrier differences are large: the worst carrier runs 25.3 per cent of departures late,
the best 13.0 per cent, against a 17.2 per cent network average.*

![Month by hour heat map](figures/fig3_month_hour_heatmap.png)

*The evening build-up appears in every month, so it follows the daily schedule rather
than the season; the summer months simply sit a little higher on the same gradient.*

![Airports with the highest delay rate](figures/fig4_delay_by_airport.png)

*Origin airports differ too - JFK tops the list at 23.4 per cent - but the spread across
airports is narrower than the spread across the hours of the day.*

**Answer to the research question.** The strongest pattern is the hour of the day: delay
is a morning-to-evening gradient that repeats in every month, which is what a schedule
that reuses the same aircraft all day would produce. Carrier and airport differences are
real but second-order.

## Limitation

The extract pools flights from **1987 to 2020**, so airline mergers, reporting changes and
the 2020 collapse in traffic are mixed together; the carrier ranking describes this sample
rather than rating service. Cancellations are excluded from the delay statistics, the
sample is a small fraction of all US departures, and the file carries no weather,
air-traffic-control or aircraft-rotation data - so the evening build-up is an
**association with the schedule, not a demonstrated cause**.

## Repository layout

```
projects/flight-delays/
├── notebooks/flight_delay_analysis.ipynb   # executed notebook, all figures reproduced
├── data/airline_data.csv
├── figures/                                # four PNGs written by the notebook
└── README.md
```

## How to run

```bash
pip install -r ../../requirements.txt
jupyter lab notebooks/flight_delay_analysis.ipynb   # Run All
```

The notebook takes a few seconds and needs no network access.
