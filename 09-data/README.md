# Data — Logged, Measured, Tested

Raw data in, charts out. The rule: **`raw/` is immutable, `processed/` is generated, and no
number ever gets typed into a document by hand if a script can pull it.** Hand-typed numbers
drift out of sync with their source and you stop trusting the whole document.

---

## Folders

| Folder | Contents | Format |
|---|---|---|
| `raw/` | Untouched logger exports. **Never edit.** | Whatever the device produces |
| `track-sessions/` | Per-session CSVs: lap times, GPS, speed, g, temps | CSV |
| `dyno/` | Dyno pulls, one CSV + one scan of the sheet per pull | CSV + PDF |
| `thermal/` | Oil/coolant/diff/brake/tire temperature logs | CSV |
| `alignment/` | Alignment sheets, before/after | CSV + scan |
| `scales/` | Corner weights, cross-weight, CG height measurements | CSV |
| `tire-temps/` | Pyrometer readings across tread — in/mid/out | CSV |
| `processed/` | Anything a script produced. Deletable and regenerable. | CSV/JSON |

## File naming

```
YYYYMMDD-<type>-<venue-or-config>-<seq>.csv
20270601-session-summitpoint-01.csv
20270601-thermal-summitpoint-01.csv
20270615-dyno-baseline-01.csv
20270620-scales-postcoilover-01.csv
```

## The session-record convention

Every track outing produces a **Test Log** (`templates/test-log.md` → `01-vehicle/logs/`) that
references its data files. The log holds context — weather, tire pressures, what changed since
last time, what the car did, what you'd change. The CSVs hold numbers. Neither is useful alone:
data without context is noise, and impressions without data are stories.

**Record every time, or the comparison is worthless:**

| Field | Why |
|---|---|
| Ambient temp, track temp, humidity | Air density changes power, downforce, and cooling |
| Tire pressures cold and hot, all four | The single biggest confounder in any back-to-back test |
| Fuel level | ~90 lb of swing on a full tank |
| Alignment as-run | If you don't record it, you can't reproduce it |
| Damper settings, click counts, all four | Same |
| Exactly one thing changed since last session | **This is the whole discipline.** Change two things and you've learned nothing. |

## Instrumentation plan

**Phase 1 minimum:**
- Oil temperature, oil pressure, coolant temperature, diff temperature — gauges you can see
- GPS/IMU logger with lap timing (AiM Solo 2 DL, RaceBox Pro, or similar)
- OBD-II bridge so engine channels land in the same file as GPS
- IR pyrometer + tire pressure gauge in the toolbox
- Temperature paint or stickers on rotors and the diff cover — cheap, and they catch the
  peak you weren't looking at

**Phase 2+:**
- Thermocouples: brake ducts, brake fluid, intake air, wheel-well pressure
- Linear potentiometers on all four dampers — unlocks real suspension analysis (histogram of
  damper velocities, which is how you actually tune dampers instead of guessing)
- Steering angle, brake pressure, throttle position
- Differential pressure sensors for the aero and louver work

Every added channel is another thing to fail and another wire to route. Add them when there's a
question you can't answer without them, not preemptively.

## Charts

`tools/make_charts.py` reads from here and writes PNG/SVG into `08-media/charts/`. Charts are
build artifacts — regenerate rather than edit. If a chart is wrong, the data or the script is
wrong.
