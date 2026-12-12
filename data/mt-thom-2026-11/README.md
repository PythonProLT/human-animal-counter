# Mt. Thom test recordings (November 2026)

Real exports from the first trail tests, kept as **examples of what real data looks like**: they are early
development recordings, not a finished deployment. Do not quote counts from them.

| Folder | Files |
|---|---|
| `test1/` | `South1`, `SonarSouth`, `SonarNorth`, `Experimental` (recorded 2026-11-25/26) |
| `test2/` | `North1`, `SonarSouth`, `SonarNorth`, `Experimental` |

(File names are the names of the spreadsheet tabs they were exported to. `test2/SonarNorth.csv` was originally `Sonar North.csv`.)

What the checks in [analysis/README.md](../../analysis/README.md) (section 5) show, and why it matters:

- Several nodes have a clock that was **never set** (timestamps in year 2000), no SYNC rows, and `test2/North1.csv` **restarted 6 times**
  (its `ms` column drops back toward zero). Time-of-day counts cannot be trusted for those nodes. This is exactly the failure the setup
  steps in [docs/04](../../docs/04-configure-and-deploy.md) are there to prevent.
- Some nodes carry a mix of sonar and PIR channels from older test configurations, and `test2/SonarSouth.csv` has a stuck sonar (every sonar value is 3599).
- `test1/Experimental.csv` is the best-behaved file: 37 SYNC rows, one session, clock set.

For a worked example with a known answer, use `data/demo/` instead.
