# Transient Heat Lab

**One-dimensional heat diffusion**

Compare a finite-difference temperature history against an exact sine-mode benchmark.

## Run

Open `index.html` in a modern browser. Adjust inputs, apply, play/pause, scrub the timeline or export the model series as CSV.

![Actual application interface](preview.jpg)

![Actual calculated result or labeled schematic](results.jpg)

## Model

T(x,0)=Tb+A sin(πx/L). Explicit FTCS with Fourier number 0.4; exact solution decays as exp(−απ²t/L²).

## Verification

Five built-in checks run on loading the app. Browser tests: `python test_browser.py` with Playwright and Chromium (set `CHROMIUM_PATH` if required).

## Limitations

Fixed equal boundary temperatures; homogeneous slab; no heat source. One dimension, constant properties, manufactured initial condition.

New AI-assisted educational portfolio implementation inspired by thermal hydraulics coursework; not an original course submission or validated design/operation tool.
