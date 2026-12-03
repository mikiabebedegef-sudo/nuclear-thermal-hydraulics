# Cycle Lab

**Illustrative Rankine energy balance**

Explore a four-state idealized cycle using user-supplied illustrative specific enthalpies.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Pump work=h2−h1; heat input=h3−h2; turbine work=h3−h4; rejection=h4−h1; η=(Wt−Wp)/Qin.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Illustrative enthalpy balances only. No steam property calculation, real cycle simulation, or quantitative T–s diagram. Inputs are not validated thermodynamic states.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
