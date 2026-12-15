# cfop.io

A free, in-browser trainer for the CFOP method on the 3x3 Rubik's Cube: F2L (41 cases), OLL (57) and PLL (21), with spaced-repetition Learn mode, unlimited drills, a csTimer-style timer and a case library.

Live site: https://wkdgz88.github.io/cfop-io/

Progress is saved in your browser (localStorage), so it stays on the device you practise on.

## Layout

- `index.html` is the whole site (one self-contained page, served by GitHub Pages).
- `src/` holds the build inputs: `page2.html` is the template, and the JSON files hold the cases, algorithms and scrambles. `cube.py` is a sticker simulator used to verify every algorithm and scramble.
