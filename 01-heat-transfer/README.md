# Heat Transfer Lab

**Conduction · convection · radiation**

Compare three heat transfer mechanisms across illustrative independent surfaces.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

Qcond = kAΔT/L; Qconv = hAΔT; Qrad = εσA(Th⁴−Tc⁴).

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Independent mechanisms, not a series-coupled wall. Constant properties and ideal gray-surface exchange; generic educational inputs.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
