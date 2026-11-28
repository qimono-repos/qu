# Plot waterfall

Self-contained drawing of the four-layer research waterfall. Same numbers as [trapped-ion-waterfall](../trapped-ion-waterfall/data.csv). The layer colors are the reference palette, back to front:

| Year | Hex | Plane |
|---|---|---|
| 2017 | `#1B365D` | back |
| 2020 | `#2E6B9E` | |
| 2023 | `#4A90E2` | |
| 2026 | `#87CEEB` | front |

![Waterfall](waterfall.svg)

Qubits are experimental counts (Zhang 53, Pagano 40, Joshi 51, Haghshenas 56). The other five columns are illustrative percent scores, not measured statistics. Counts and percents share one 0–100 axis, so 53 qubits is drawn at the same height as 53%.

## Files

- [data.csv](data.csv) — one row per year and category.
- [plot.py](plot.py) — stdlib only. Reads the CSV and writes the SVG.
- [waterfall.svg](waterfall.svg) — the drawing `plot.py` produces.

Regenerate after editing the CSV:

```bash
python3 plot.py
```

Papers: [Zhang 2017](https://doi.org/10.1038/nature24654), [Pagano 2019/2020](https://arxiv.org/abs/1906.02700), [Joshi 2023](https://doi.org/10.1038/s41586-023-06768-0), [Haghshenas 2026](https://doi.org/10.1038/s41586-026-10445-3).
