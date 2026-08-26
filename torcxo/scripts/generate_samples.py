"""Generate dummy datasets for torcxo examples.
Uses only stdlib — no numpy/pandas dependency at generation time.
"""

import csv
import math
import random
from pathlib import Path

out = Path(__file__).parent.parent / "samples"
out.mkdir(exist_ok=True)

random.seed(42)


def _gauss(mu: float, sigma: float) -> float:
    """Box-Muller transform for Gaussian noise."""
    u1 = random.random()
    u2 = random.random()
    return mu + sigma * math.sqrt(-2 * math.log(u1)) * math.cos(2 * math.pi * u2)


def write_csv(filename: str, header: list[str], rows: list[list]) -> Path:
    p = out / filename
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    return p


# --- housing.csv: square_feet → price ---
rows = []
for _ in range(200):
    sqft = random.uniform(600, 3500)
    price = 50_000 + 120 * sqft + _gauss(0, 15_000)
    rows.append([round(sqft), round(price)])
p = write_csv("housing.csv", ["square_feet", "price"], rows)
print(f"  {p.name}: {len(rows)} rows")

# --- salary.csv: years_experience → salary ---
rows = []
for _ in range(150):
    years = random.uniform(0, 20)
    salary = 30_000 + 4_500 * years + _gauss(0, 5_000)
    rows.append([round(years, 1), round(salary)])
p = write_csv("salary.csv", ["years_experience", "salary"], rows)
print(f"  {p.name}: {len(rows)} rows")

# --- energy.csv: temperature → energy_usage ---
rows = []
for _ in range(300):
    temp = random.uniform(-10, 40)
    usage = 200 - 3.5 * temp + 0.08 * temp**2 + _gauss(0, 15)
    rows.append([round(temp, 1), round(usage, 1)])
p = write_csv("energy.csv", ["temperature_c", "energy_kwh"], rows)
print(f"  {p.name}: {len(rows)} rows")

print(f"\nGenerated 3 datasets in {out}/")
