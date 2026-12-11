
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT
    / "results"
    / "raw_data"
    / "fault_detection_results.csv"
)

df = pd.read_csv(DATA_FILE)

print("\n===== MTRA HATA TESPİT ANALİZİ =====\n")

summary = df.groupby("tool").agg(
    total_tests=("detection_result", "count"),
    detected_faults=(
        "detection_result",
        lambda x: (x == "DETECTED").sum()
    ),
    average_time=("duration_seconds", "mean"),
    std_deviation=("duration_seconds", "std")
)

summary["detection_rate"] = (
    summary["detected_faults"]
    / summary["total_tests"]
    * 100
)

print(summary.round(4))

print("\n===== HATA TÜRÜNE GÖRE ANALİZ =====\n")

fault_summary = df.groupby(
    ["tool", "fault_mode"]
).agg(
    test_count=("detection_result", "count"),
    detected=("detection_result",
              lambda x: (x == "DETECTED").sum()),
    average_time=("duration_seconds", "mean")
)

fault_summary["detection_rate"] = (
    fault_summary["detected"]
    / fault_summary["test_count"]
    * 100
)

print(fault_summary.round(4))

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "fault_analysis.csv"
)

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

fault_summary.to_csv(
    OUTPUT_FILE,
    encoding="utf-8"
)

print(f"\nAnaliz kaydedildi: {OUTPUT_FILE}")
