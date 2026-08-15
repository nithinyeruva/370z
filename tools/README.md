# tools/

| Script | Purpose |
|---|---|
| `media_index.py` | `audit` \| `scaffold` \| `stats` — keeps `08-media/manifest.csv` honest |
| `make_charts.py` | Regenerates all charts from `09-data/` into `08-media/charts/` |
| `project_status.py` | One-screen rollup: spend, weight delta, document counts |

Run from the repo root: `python3 tools/media_index.py audit`

Requires `matplotlib` for charts: `pip install matplotlib --break-system-packages`

**Suggested end-of-session ritual** (2 minutes, saves hours):

```bash
python3 tools/media_index.py scaffold   # index today's photos
python3 tools/media_index.py audit      # confirm nothing's stranded in inbox/
python3 tools/make_charts.py            # refresh charts if new data
python3 tools/project_status.py         # see where the project stands
```
