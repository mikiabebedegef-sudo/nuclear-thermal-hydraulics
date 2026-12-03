# Regime Lab

**Schematic two-phase flow patterns**

Explore animated illustrations of bubbly, slug, churn and annular flow.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Manual pattern selection; schematic visual models only. No empirical transition map or calculated regime.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

No operational flow regime prediction, fluid properties, flow rates, or transition thresholds. Chart is a dimensionless illustrative pattern descriptor.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
