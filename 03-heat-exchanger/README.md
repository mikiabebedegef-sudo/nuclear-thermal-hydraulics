# Exchanger Lab

**Counterflow sensible heat exchange**

Explore a generic two-stream exchanger with constant heat capacities.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

NTU=UA/Cmin. Counterflow effectiveness=(1−exp(−NTU(1−Cr)))/(1−Cr exp(−NTU(1−Cr))); limit Cr=1: NTU/(1+NTU).

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Single-phase sensible heat exchange with constant capacity rates and UA. No phase change; generic heat exchanger, not facility sizing.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
