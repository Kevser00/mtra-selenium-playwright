import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "sensitivity_analysis.csv"
)

OUTPUT_DIR = PROJECT_ROOT / "results" / "charts"
OUTPUT_FILE = OUTPUT_DIR / "sensitivity_analysis.png"


df = pd.read_csv(INPUT_FILE)

pivot = df.pivot(
    index="scenario",
    columns="tool",
    values="mtra_score"
)

scenario_labels = {
    "Equal_Weights": "Equal Weights",
    "Stability_Priority": "Stability Priority",
    "Fault_Detection_Priority": "Fault Detection Priority",
    "Resilience_Priority": "Resilience Priority",
    "Efficiency_Priority": "Efficiency Priority"
}

scenario_order = list(scenario_labels.keys())
pivot = pivot.reindex(scenario_order)
pivot.index = [scenario_labels[name] for name in pivot.index]

ax = pivot.plot(
    kind="bar",
    figsize=(11, 6),
    width=0.75
)

ax.set_title(
    "Sensitivity Analysis of MTRA Scores",
    fontsize=14
)

ax.set_xlabel("Weighting Scenario")
ax.set_ylabel("MTRA Score (0–100)")

ax.set_ylim(0, 105)
ax.legend(title="Automation Tool")

ax.grid(axis="y", linestyle="--", alpha=0.4)
ax.set_axisbelow(True)

plt.xticks(rotation=20, ha="right")
plt.tight_layout()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.savefig(
    OUTPUT_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nGrafik kaydedildi: {OUTPUT_FILE}")
