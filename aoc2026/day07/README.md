# Day 7, Part 2

I started by copying the simple algorithm from Part 1. It stalled before finding `X`, so I printed the known locations and the remaining instructions to a file and started working through them by hand.

## Offsets that cancel

```text
NQDKCP is +58,-41 from DJNMMF
DJNMMF is -58,+41 from PKPSJ
```

**Conclusion.** `PKPSJ = NQDKCP`. The two offsets cancel.

## Same midpoint, swapped endpoints

```text
BPM is between HQM and PGGD
FQNF is between PGGD and HQM
```

**Conclusion.** `BPM = FQNF`. The order of the endpoints doesn't change the midpoint.

## Shifting a midpoint

```text
TQPC is between CR and FBK
CR is -97,-9 from PDKPHC
FBK is -97,-9 from KV
KKKJ is between PDKPHC and KV
```

```mermaid
block-beta
    columns 6
    space PDKPHC["PDKPHC"] space KKKJ["KKKJ (midpoint)"] space KV["KV"]
    space:6
    CR["CR"] space TQPC["TQPC (midpoint)"] space FBK["FBK"] space

    PDKPHC --> KKKJ
    KV --> KKKJ
    CR --> TQPC
    FBK --> TQPC
    PDKPHC -- "(-97, -9)" --> CR
    KV -- "(-97, -9)" --> FBK
```

**Conclusion.** `TQPC = KKKJ + (-97, -9)`. Both endpoints shift by the same amount, so the midpoint does too.

## Turning it into a matrix

The scratch work kept growing, and hard-coding every pattern I found didn't seem feasible. But each instruction can be written as an equation, with each location name standing for its coordinate pair.

| Instruction | Equation |
| --- | --- |
| `A is at 2,7` | `A = (2, 7)` |
| `B is +3,-4 from A` | `B - A = (3, -4)` |
| `M is between A and B` | `2*M - A - B = (0, 0)` |

In the shifted midpoint example, the equations for `TQPC` and `KKKJ` have the same endpoints after substituting the offsets. Subtracting one equation from the other cancels both endpoints, even though their coordinates are still unknown.

Writing the instructions this way lets us turn them into a matrix. Each instruction is a row and each location gets a column for its coefficient. The x and y coordinates use the same coefficients, so we can put both right-hand sides in the last two columns. Gaussian elimination combines rows to cancel unknowns, just like the subtraction above. Once a row says `X = (x, y)`, we can read off the coordinates even if other locations are still unknown.
