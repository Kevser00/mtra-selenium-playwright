
import pandas as pd
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "mtra_dimension_results.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "sensitivity_analysis.csv"
)


df = pd.read_csv(INPUT_FILE)

dimensions = [
    "stability_score",
    "fault_detection_score",
    "resilience_score",
    "efficiency_score"
]


# Her senaryoda bir boyuta %40,
# diğer üç boyuta eşit olarak %20 ağırlık verilir.
weight_scenarios = {
    "Equal_Weights": {
        "stability_score": 0.25,
        "fault_detection_score": 0.25,
        "resilience_score": 0.25,
        "efficiency_score": 0.25
    },
    "Stability_Priority": {
        "stability_score": 0.40,
        "fault_detection_score": 0.20,
        "resilience_score": 0.20,
        "efficiency_score": 0.20
    },
    "Fault_Detection_Priority": {
        "stability_score": 0.20,
        "fault_detection_score": 0.40,
        "resilience_score": 0.20,
        "efficiency_score": 0.20
    },
    "Resilience_Priority": {
        "stability_score": 0.20,
        "fault_detection_score": 0.20,
        "resilience_score": 0.40,
        "efficiency_score": 0.20
    },
    "Efficiency_Priority": {
        "stability_score": 0.20,
        "fault_detection_score": 0.20,
        "resilience_score": 0.20,
        "efficiency_score": 0.40
    }
}


results = []

for scenario_name, weights in weight_scenarios.items():

    if round(sum(weights.values()), 10) != 1:
        raise ValueError("Ağırlıkların toplamı 1 olmalıdır.")

    for _, row in df.iterrows():

        score = sum(
            row[dimension] * weights[dimension]
            for dimension in dimensions
        )

        results.append({
            "scenario": scenario_name,
            "tool": row["tool"],
            "mtra_score": score
        })


results_df = pd.DataFrame(results)

print("\n===== MTRA DUYARLILIK ANALİZİ =====\n")

pivot = results_df.pivot(
    index="scenario",
    columns="tool",
    values="mtra_score"
)

print(pivot.round(4).to_string())

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

results_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print(f"\nSonuçlar kaydedildi: {OUTPUT_FILE}")
