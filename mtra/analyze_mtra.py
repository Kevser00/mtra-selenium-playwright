
import pandas as pd
from pathlib import Path

from metrics import calculate_rate


PROJECT_ROOT = Path(__file__).resolve().parents[1]

RESULTS_DIR = PROJECT_ROOT / "results"

RAW_DIR = RESULTS_DIR / "raw_data"
ANALYSIS_DIR = RESULTS_DIR / "analysis"

STABILITY_FILE = ANALYSIS_DIR / "stability_analysis_30.csv"
FAULT_FILE = RAW_DIR / "fault_detection_results_30_each.csv"
RESILIENCE_FILE = RAW_DIR / "resilience_results_30_each.csv"

OUTPUT_FILE = ANALYSIS_DIR / "mtra_dimension_results.csv"


# 1. Stability ve Efficiency sonuçlarını oku
stability_df = pd.read_csv(STABILITY_FILE)

# En düşük ortalama süreyi referans alarak Efficiency hesapla
best_average = stability_df["average_time"].min()

stability_df["efficiency_score"] = (
    best_average / stability_df["average_time"]
) * 100


# 2. Fault Detection verilerini oku
fault_df = pd.read_csv(FAULT_FILE)

fault_results = []

for tool, group in fault_df.groupby("tool"):

    detected = (
        group["detection_result"] == "DETECTED"
    ).sum()

    total = len(group)

    score = calculate_rate(detected, total)

    fault_results.append({
        "tool": tool,
        "fault_detection_score": score
    })

fault_summary = pd.DataFrame(fault_results)


# 3. Resilience verilerini oku
resilience_df = pd.read_csv(RESILIENCE_FILE)

resilience_results = []

for tool, group in resilience_df.groupby("tool"):

    completed = (
        group["result"] == "COMPLETED"
    ).sum()

    total = len(group)

    score = calculate_rate(completed, total)

    resilience_results.append({
        "tool": tool,
        "resilience_score": score
    })

resilience_summary = pd.DataFrame(resilience_results)


# 4. Dört boyutu birleştir
mtra_df = stability_df[
    ["tool", "stability_score", "efficiency_score"]
].merge(
    fault_summary,
    on="tool"
).merge(
    resilience_summary,
    on="tool"
)


# 5. Sonuçları düzenle
mtra_df = mtra_df[
    [
        "tool",
        "stability_score",
        "fault_detection_score",
        "resilience_score",
        "efficiency_score"
    ]
]


# 6. Sonuçları göster ve kaydet
print("\n===== MTRA DÖRT BOYUTLU DEĞERLENDİRME =====\n")

print(mtra_df.round(4).to_string(index=False))

ANALYSIS_DIR.mkdir(parents=True, exist_ok=True)

mtra_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print(f"\nSonuçlar kaydedildi: {OUTPUT_FILE}")
