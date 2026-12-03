# Boiling Curve Lab

**Qualitative boiling stages**

Explore an explicitly schematic normalized boiling curve, not a predictive correlation.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Piecewise linear interpolation through illustrative dimensionless points. No material, pressure or actual heat flux is modeled.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Qualitative teaching illustration only. Not a CHF correlation, boiling limit, or heat flux prediction.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
