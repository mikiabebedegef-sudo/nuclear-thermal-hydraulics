# Mixture Lab

**Homogeneous mixture identities**

Explore mass fraction, volume fraction and mixture density for a hypothetical two-component mixture.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Specific volume v=(1−x)/ρl+x/ρv; ρmix=1/v; α=(x/ρv)/v.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Homogeneous equilibrium volume identity for illustrative density inputs; no slip, flow regime, pressure loss, or operational prediction.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
