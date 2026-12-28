import csv
from pathlib import Path
import matplotlib.pyplot as plt

folder = Path(__file__).parent

counts = []
times = []

with open(folder / "benchmark_results.csv") as file:
    reader = csv.DictReader(file)

    for row in reader:
        counts.append(
            int(row["Policy Count"])
        )

        times.append(
            float(
                row["Average Compilation Time (ms)"]
            )
        )

plt.figure(figsize=(8, 5))

plt.plot(
    counts,
    times,
    marker="o",
    linewidth=2
)

plt.title(
    "Policy Compilation Performance"
)

plt.xlabel("Number of Policies")

plt.ylabel(
    "Average Compilation Time (ms)"
)

plt.grid(True, alpha=0.3)

plt.tight_layout()

plt.savefig(
    folder / "performance_graph.png",
    dpi=200
)

plt.show()
