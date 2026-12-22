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

## Animated page with the three papers side by side

[index.html](index.html) is a self-contained, animated version of the waterfall: a 20-second loop, back to front. Kandala et al. 2017 (left) and O'Malley et al. 2016 (right) sit on the 2017 plane next to Zhang, and keep their numbers on as the comparison. The trapped-ion line in the centre steps forward through 2020, 2023 and 2026, with the newest year glowing for one second and taking the numbers. Open `index.html?phase=1` … `?phase=4` for a still frame of each year.

- [compare.csv](compare.csv) holds the side papers. Qubits are experimental (Kandala up to 6; O'Malley 3 in phase estimation). The five percent scores are **proposed by Claude** as a starting point (`status=proposed`); Albert sets the final values. The page embeds the numbers, so edit both the CSV and the arrays at the top of the script.
- The hosted page at qimono-qc-wiki.grok.me was built outside this repo; to update it, redeploy `index.html`.
