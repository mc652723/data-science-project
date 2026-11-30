# Mapping taxi demand in Jinan — team project

**Portfolio project 4** · Status: **complete (course submission)** · CISC7204 semester
project, Class E – Team 03.

A six-person project that turns 243 million raw taxi GPS fixes into a trip table, a map of
boarding hotspots and an interactive dashboard. This page documents the project; the code
in `code/` is the team's working application, and the 1.4 GB of processed data is not
shipped (see `data/README.md`).

**Team:** ZENG ZHAORONG, XIE AN, ZHANG HAOYIN, YING LINGLIN, XI YUHANG, SUN YUANJIAO.

**My contribution:** team scribe from week 2 (coordinator in week 1) — meeting agendas and
records, the task board and four-week milestones, the risk log, and the repository
structure that held the scripts, data products and documents. I did not write the whole
application; the dashboard and pipeline were built jointly by the team.

## Research question

Which temporal and spatial regularities shape Jinan taxi travel between 12 and 18 September
2013, and how can they be shown to a non-technical audience? Three sub-questions follow:
weekday versus weekend demand, the spatial concentration and rhythm of boarding hotspots,
and whether absolute counts and per-kilometre intensity agree once points are matched to
road segments.

## Data

- **Dataset 1:** ~243 million GPS fixes from ~7,400 licensed taxis over seven consecutive
  days, 12–18 September 2013, as seven daily CSV files totalling 13.5 GB uncompressed.
- **Dataset 2:** hourly temperature, humidity, wind and precipitation for the same week.
- **Source and permissions:** the taxi data are the teaching dataset for the course,
  downloaded anonymously from the data service named in the project proposal; vehicle
  identifiers are already de-identified, there is no driver or passenger information, and
  all results are reported in aggregate at the grid-cell, road-segment or district level.

Four data defects were found and handled before any analysis: the supplied field
description swaps the latitude and longitude labels; coordinates are integers scaled by
100,000 and speed is in centimetres per second; occupancy is bit 28 of `TFLAG` rather than a
0/1 column, so it needs a bitwise AND; and every record for 12–14 September appears twice.

## Method

1. **Cleaning and trip extraction.** Stream the seven files, de-duplicate on vehicle and
   timestamp, restore decimal degrees and filter to the municipal bounding box, apply a
   speed bound, group by vehicle, sort by time and cut trips at transitions of the
   occupancy bit; drop trips shorter than 60 s or longer than 3 h, under 200 m straight
   line, averaging over 120 km/h, with a gap over 300 s, or with fewer than three fixes.
2. **Spatial features.** Accumulate boarding density on a 100 m grid, keep the top 1 per
   cent of cells and merge adjacent dense cells into hotspots; assign districts and street
   names; snap boarding and alighting points to road segments by geometric map matching;
   rank segments twice, by absolute count and by intensity per kilometre.
3. **Temporal features.** Build the hourly demand series, compare weekday and weekend
   profiles, and correlate residuals with weather only after the within-day cycle is
   removed from both series.
4. **Presentation.** A Django application with the Baidu Maps API and ECharts: a
   time-filtered map, vehicle trajectory replay, static and animated heat maps and a 3D
   scatter of duration, distance and departure hour, designed to run offline.

## Findings

![Dashboard](figures/dashboard.png)

*The dashboard: a Baidu Maps base map of Jinan with UTC, time-range and vehicle query
panels, and an analysis panel on the left (Chinese interface, as built for the course).*

![Pickup density](figures/pickup_density.png)

*Pickup density on a 100 m grid, log colour scale. Demand is extremely uneven — the
central districts carry two orders of magnitude more pickups than the edges — which is why
the grid-then-merge step matters.*

![Weekday and weekend profile](figures/weekday_weekend_profile.png)

*Average trips per hour, weekday against weekend. The 17:00 dip is sharper on weekdays
(7,567 trips against 9,512 at the weekend), but **the cause is untested**: the file counts
recorded trips only and carries no measure of how many taxis were in service, so the
shift-change explanation remains a hypothesis rather than a finding.*

- Raw DBSCAN on the pickups chained about **93 per cent of all points into a single
  cluster**, which is why the analysis grids first and clusters the grid.
- Correlating hourly demand with humidity gives a strong negative coefficient, but
  **the sign reverses once the within-day cycle is removed**: the first coefficient was
  measuring the diurnal rhythm, not weather.
- The study week was effectively **dry** (station file 0 mm, ERA5 1.8 mm), so no claim
  about rain is made; the limitation is stated rather than worked around.

## Limitation

Map matching is point-level rather than trajectory-level, so per-segment speeds are not
estimated and the travel-speed analysis was dropped as unsupportable at this data quality.
Street names come from the present-day road network while the travel data are from 2013, so
places rebuilt since then can be mislabelled. The dashboard reads pre-computed CSVs, so it
demonstrates the pipeline's output rather than running the pipeline live. And this is a
**team** deliverable: the contribution above is mine, the rest belongs to five teammates.

Two limits matter more than any of those, because they decide what the project can claim.
First, the map shows **where people got into a taxi, not where they tried and failed** —
unmet demand is invisible in recorded trips, so a sparse area is not evidence that nobody
wanted a ride there. Second, the hourly curve counts trips, not vehicles in service, so the
17:00 dip cannot be attributed to a shift change without driver schedules or a measure of
fleet availability.

## Peer feedback and the change it produced

A classmate reviewed this page and the summary on the portfolio home page. The feedback had
three parts:

1. **Research question.** They read the project as asking where pickups clustered in Jinan
   from 12 to 18 September 2013, and how hourly trip counts differed between weekdays and
   weekends — which matches the question stated above.
2. **Clearest finding and limitation.** They found the 100 m grid map the clearest piece,
   and added a limitation we had under-stated: the data cover recorded trips, so the map
   cannot show where people tried and failed to get a taxi.
3. **Suggested change.** Replace the "shift change" label on the hourly chart with
   **"17:00 dip — cause untested"** and use the same wording in the home-page summary,
   because testing the shift-change explanation would need driver schedules or another
   measure of taxis in service.

All three were accepted. The chart is now regenerated from `data/hourly_trips_week.csv` by
`analysis/weekly_profile.py`, so the figure is reproducible rather than pasted from the
team deck, and the unmet-demand limitation was added to the paragraph above.

**Commit that addresses it:** [`8760a14`](https://github.com/mc652723/data-science-project/commit/8760a14)
— *"Taxi project: label the 17:00 dip cause-unstated, add unmet-demand limitation,
regenerate figure from source CSV"*. The figure under `figures/` and the wording on the
portfolio page were changed in that commit; this note was added afterwards so the commit
could be cited by hash.


## Code and how to run

```
code/
├── dc/                 data-cleaning helpers (clean_data.py, def_func.py)
└── Jntaxi/             Django application: views, templates, static JS/CSS
```

The application is not self-contained because the processed data is too large for a
repository. `data/README.md` records what the files are and where they come from; the
short version is: place `data/` under `Jntaxi/static/`, put `dc/` on the Python path, then

```bash
cd code/Jntaxi
python manage.py runserver     # then open http://127.0.0.1:8000/
```
