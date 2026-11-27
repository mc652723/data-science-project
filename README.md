# Data Science Portfolio - XIE AN (MC652723)

Three small, reproducible analyses, each with an executed Jupyter notebook, a README, the
data it uses and the figures it produces. Every number in every README can be regenerated
by running the notebook next to it.

**Portfolio site:** https://mc652723.github.io/data-science-portfolio/

## The projects

| # | Project | Research question | Headline finding |
|---|---|---|---|
| 1 | [Medical insurance charges](projects/medical-insurance) | Which policyholder attributes are associated with annual charges, and how does smoking change the effect of BMI? | Smoking is the dominant factor: a 4.7x gap in median charges, and BMI only raises cost for smokers |
| 2 | [US domestic flight delays](projects/flight-delays) | When do departure delays concentrate during the day, and how much do they vary by carrier and airport? | Delay builds from 5.3% at 06:00 to 26.3% at 20:00, and the gradient repeats in every month |
| 3 | [US car sales and recessions](projects/auto-sales) | How do car sales behave in recessions, and do the usual macro indicators track them? | Recessions cut average monthly sales by two-thirds, and discretionary models fall furthest |

Each project folder has the same shape:

```
projects/<name>/
├── notebooks/<name>_analysis.ipynb   # executed; produces every figure
├── data/<source>.csv
├── figures/*.png
└── README.md                         # question, data, methods, findings, limitation, how to run
```

## How to run

```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
jupyter lab projects/flight-delays/notebooks/flight_delay_analysis.ipynb
```

Run All in any notebook; it writes its figures into that project's `figures/` folder. No
notebook needs a network connection, because the data sits beside it.

## Data and permissions

| Project | Source | Personal data | Terms |
|---|---|---|---|
| Medical insurance | IBM Skills Network teaching dataset for DA0101EN | None: anonymised policyholder records, no names or identifiers | Course teaching resource, reproduced for educational use |
| Flight delays | US Department of Transportation, *Airline On-Time Performance* | None: carrier, flight and airport only | US government public record |
| Car sales | CISC7204 teaching extract | None: synthetic monthly aggregates | Course teaching resource |

No repository here contains passwords, API keys, restricted datasets or personal data.

## Licence

The analysis code and text are released under the MIT licence. The datasets remain subject
to their sources' terms; they are included so that each analysis can be rerun as it was
reported.
