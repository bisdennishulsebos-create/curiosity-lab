# The Curiosity Lab · Experiment 001

A small static site with two interactive investigations built from real data.

| Path | What it is |
|---|---|
| `index.html` | The Lab landing page |
| `physics/index.html` | **Beyond Newton's classroom**: weighing WASP-39 with Newton's gravity and four JWST light curves, plus a 39-star survey and a TRAPPIST-1 orbit lab |
| `history/index.html` | **A century that transformed Asia, 1200–1300**: a time-travel map, a web of connections, a 1200 vs 1300 comparison, an argument builder and competing interpretations |
| `physics/curiosity-lab-physics.html`, `history/curiosity-lab-history.html` | Standalone downloads (identical to each `index.html`; all data inlined, work offline) |
| `prompts/` | The original prompts, for "Recreate" |
| `data/physics/` | Raw JWST white-light curves (MAST, programme 1366), archive query results, survey table and the Python analysis scripts |
| `data/history/` | `build_history_data.py` (every event, source and link, editable), the generated JSON and the projected base map |
| `src/` | Page templates, shared CSS and `build.py` |

Nothing loads from the network: no fonts, libraries, trackers or APIs. Any static host works.

## Rebuild

```bash
python3 data/history/build_history_data.py   # after editing events/sources
python3 src/build.py                         # rebuilds all pages from src/
```

## Reproduce the physics analysis

Needs Python 3 with numpy and scipy. Run it from `data/physics/scripts/`:

```bash
python3 fitw39.py     # fits the four JWST transits
python3 derive.py     # period, a/R*, stellar density -> w39_analysis.json
python3 survey.py     # NASA Exoplanet Archive + MAST check (network)
python3 survey2.py    # densities and disagreement in sigma -> survey.json
```

After rerunning, rebuild `data/physics/physics_data.json`, which bundles `w39_analysis.json`, `survey.json` (one planet per star) and `ps_t1.csv`. Then run `src/build.py`.

## Publish free

**GitHub Pages:** push this folder to a repository, then Settings → Pages → deploy from the branch root.
**Cloudflare Pages:** create a project, upload this folder (no build command), and set the output directory to `/`.
