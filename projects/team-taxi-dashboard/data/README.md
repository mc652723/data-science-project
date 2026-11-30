# Data for the Jinan taxi project

The processed data products are **not** stored in this repository: the largest single file
(`0912_view.csv`) is 1.4 GB, and the archived bundle (`data.zip`) is 402 MB. GitHub rejects
individual files over 100 MB, and shipping them would make the repository unusable.

## What the files are

| File | Size | Contents |
|---|---|---|
| `hourly_trips_week.csv` | 4.4 KB | **Shipped here.** One row per hour, 12–18 September 2013, count of recorded trips; the input to `analysis/weekly_profile.py` |
| `0912_view.csv` | 1.4 GB | Per-fix view used by the map page (vehicle, time, position, occupancy) |
| `record.json` | 23 MB | Trace records for the trajectory replay |
| `JN_o_number.csv` | 243 KB | Boarding counts per grid cell / hotspot |
| `0912_heart.csv` | 205 KB | OD-trip summary ("heart" table) behind the analysis panel |
| `JN_5T_kmh.csv` | 79 KB | Segment flow with per-kilometre intensity |
| `JN_TIME_O.csv` | 17 KB | Hourly boarding counts |
| `JN_TIME_O_WEEK.csv` | 4.4 KB | Hourly counts split weekday / weekend |
| `jn_weather_c.csv` | 5.5 KB | Hourly temperature, humidity, wind, precipitation |
| `JiNan.json`, `styleJson.json` | 112 KB | District boundaries and map styling |
| `JN_LuC.csv` | 178 B | Lookup for the district labels |

## Where they come from

Everything above is derived from the course teaching dataset: roughly 243 million GPS fixes
recorded by about 7,400 licensed taxis in Jinan, Shandong, over 12–18 September 2013, served
as seven daily CSV files totalling 13.5 GB. The download location is the one named in the
project proposal, and the files are de-identified: no driver or passenger information, no
fares, no personal attributes.

To rebuild the products, run the cleaning pipeline in `code/dc/` over the seven raw files
and write the outputs into `code/Jntaxi/static/data/`. The thresholds it uses are recorded
in the project report and as constants in the scripts.

## Why this is a limitation, not a defect

The dashboard therefore demonstrates the pipeline's output rather than running the pipeline
live. The project report states the same thing: the offline requirement and the size of the
intermediate products mean the application ships with prepared CSVs.
