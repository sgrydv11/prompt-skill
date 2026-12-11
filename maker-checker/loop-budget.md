# Per-task limits

| Level | Repair cycles after first check | Elapsed minutes | Model tokens (input + output) | Provider spend ceiling |
| --- | ---: | ---: | ---: | ---: |
| L1 | 0 | 10 | 8,000 | USD 0.25 |
| L2 | 1 | 20 | 20,000 | USD 1.00 |
| L3 | 1 | 15 | 12,000 | USD 0.75 |

The initial patch plus checker run is attempt 1. Starting any repair consumes a repair cycle, including one that yields no usable diff. Rerunning a check after a blocker is cleared still consumes elapsed time and any model usage. Hooks count against elapsed time. Stop before an action that would exceed a limit. On L1/L2, use client counters and record any unavailable usage as unknown. On L3, missing enforceable metering prevents admission. These are sample ceilings chosen by the team, independent of Loop Engineering's estimate.
