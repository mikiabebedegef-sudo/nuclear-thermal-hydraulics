# Resistance Lab

**Composite wall thermal network**

Calculate a two-layer wall with convection at both surfaces.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Per-area R = 1/hhot + L1/k1 + L2/k2 + 1/hcold; q″ = ΔT/R; each temperature drop = q″Ri.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Steady one-dimensional conduction with constant properties, planar wall and no internal heat generation.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
