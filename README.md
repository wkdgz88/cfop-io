# cfop.io

**Learn and drill the last three steps of CFOP.** A free, in-browser trainer for the 3x3 Rubik's Cube: F2L (41 cases), OLL (57) and PLL (21).

**Try it: https://wkdgz88.github.io/cfop-io/**

![cfop.io homepage](docs/home.png)

## What it does

- **Learn.** Spaced repetition for algorithms. Set up the case, practice it as many times as you like, then test yourself against the clock. Cases you miss go back to practice. Cases you know come back on a schedule.
- **Unlimited.** Endless scrambles for the cases you pick, or just the essentials (2-look OLL, 2-look PLL, basic F2L inserts).
- **Time.** A csTimer-style spacebar timer. You solve from a scramble, then the site shows the case and its algorithm.
- **Library.** Every case grouped by type, with algorithms and alternatives.
- **Streaks.** A daily streak on the homepage, counted only on days you actually practice.

No account, no sign-up. Progress is saved in your browser (localStorage), so it stays on the device you practice on.

![The OLL page](docs/oll.png)

## Keyboard

Space does the main action on every screen (start, stop the timer, next). Esc goes back. On a phone or tablet, tap instead.

## Accuracy

Every algorithm and scramble on the site is checked with a sticker-level cube simulator (`src/cube.py`): each scramble must produce the case it claims, and the algorithm shown must solve it from the angle shown.

## Project layout

| Path | What it is |
| --- | --- |
| `index.html` | The whole app: one self-contained page served by GitHub Pages |
| `about.html`, `privacy.html` | Static pages linked from the footer |
| `src/page2.html` | The app template |
| `src/*.json` | Cases, algorithms and scrambles for F2L, OLL and PLL |
| `src/build.py` | Builds `index.html` from the template and data |
| `src/cube.py` | Cube simulator used to verify algorithms and scrambles |
| `versions/` | Earlier versions of the site, kept for reference |

To rebuild after a change:

```sh
python3 src/build.py
```

Then open `index.html` in a browser. There are no dependencies.

## Hosting

cfop.io is served by Cloudflare Workers static assets (`wrangler.jsonc`). Every push to `main` deploys; `.assetsignore` keeps `src/`, `docs/` and `versions/` off the live site.

## Roadmap

- COLL, then ZBLL
- Optional accounts to sync progress across devices

## Feedback

Found a wrong algorithm or a bug? [Open an issue](https://github.com/wkdgz88/cfop-io/issues).
