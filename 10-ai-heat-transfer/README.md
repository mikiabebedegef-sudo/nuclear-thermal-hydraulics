# Heat ML Lab

**Synthetic heat-transfer regression**

Train a linear model on synthetic single-phase convection examples and inspect held-out predictions.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Synthetic dimensionless response y=0.25+0.65x+bounded deterministic noise. Fit y=b+wx with full-batch gradient descent; separate interleaved held-out points.

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Educational synthetic regression, not a physical heat transfer correlation, boiling prediction, or model trained on real experimental data.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
