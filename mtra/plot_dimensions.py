import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "mtra_dimension_results.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "results" / "charts"
OUTPUT_FILE = OUTPUT_DIR / "mtra_dimensions.png"


df = pd.read_csv(INPUT_FILE)

dimensions = {
    "stability_score": "Stability",
    "fault_detection_score": "Fault Detection",
    "resilience_score": "Resilience",
    "efficiency_score": "Execution Efficiency"
}

plot_df = df.set_index("tool")[
    list(dimensions.keys())
].rename(columns=dimensions).T

ax = plot_df.plot(
    kind="bar",
    figsize=(10, 6),
    width=0.75
)

ax.set_title(
    "MTRA Dimension-Based Comparison",
    fontsize=14
)

ax.set_xlabel("Evaluation Dimension")
ax.set_ylabel("Score (0–100)")

ax.set_ylim(0, 110)
ax.legend(title="Automation Tool")

ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.xticks(rotation=0)
plt.tight_layout()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nGrafik kaydedildi: {OUTPUT_FILE}")
