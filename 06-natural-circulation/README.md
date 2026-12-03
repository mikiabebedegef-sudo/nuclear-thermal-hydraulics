# Buoyancy Lab

**Natural circulation concept**

Explore a generic buoyancy-driven circulation illustration with a dimensionless first-order response.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Illustrative scalar model: du/dτ = drive − damping × u, with u(τ)=u∞+(u0−u∞)exp(−damping τ).

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Dimensionless teaching model only; no loop geometry, pressure, fluid properties, heat load or engineering flow prediction. Animation shows a schematic circulation direction.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
