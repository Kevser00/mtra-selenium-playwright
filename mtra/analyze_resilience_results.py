
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT
    / "results"
    / "raw_data"
    / "resilience_results.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "resilience_analysis.csv"
)

df = pd.read_csv(DATA_FILE)

print("\n===== MTRA DAYANIKLILIK ANALİZİ =====\n")

summary = df.groupby(
    ["tool", "delay_seconds"]
).agg(
    test_count=("result", "count"),
    completed=("result", lambda x: (x == "COMPLETED").sum()),
    average_time=("duration_seconds", "mean"),
    std_deviation=("duration_seconds", "std"),
    min_time=("duration_seconds", "min"),
    max_time=("duration_seconds", "max")
)

summary["success_rate"] = (
    summary["completed"] / summary["test_count"] * 100
)

print(summary.round(4))

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

summary.to_csv(OUTPUT_FILE, encoding="utf-8")

print(f"\nAnaliz kaydedildi: {OUTPUT_FILE}")
