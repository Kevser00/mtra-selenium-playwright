
import pandas as pd
from pathlib import Path

from metrics import (
    calculate_stability,
    calculate_efficiency
)


PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT
    / "results"
    / "raw_data"
    / "repeated_results.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "stability_analysis.csv"
)


# Ham veriyi oku
df = pd.read_csv(DATA_FILE)

# Yalnızca normal başarılı giriş testlerini seç
df = df[
    (df["test_name"].str.contains("test_successful_login", na=False))
    & (df["status"] == "PASSED")
].copy()


if df.empty:
    raise ValueError("Normal başarılı giriş testlerine ait veri bulunamadı.")


results = []

for tool, group in df.groupby("tool"):

    durations = group["duration_seconds"].tolist()

    stability = calculate_stability(durations)

    results.append({
        "tool": tool,
        "test_count": len(durations),
        "average_time": stability["average"],
        "std_deviation": stability["standard_deviation"],
        "coefficient_of_variation": stability[
            "coefficient_of_variation"
        ],
        "stability_score": stability["score"]
    })


summary = pd.DataFrame(results)

# Aynı deney grubundaki en düşük ortalama süreyi bul
best_average = summary["average_time"].min()

# Execution Efficiency puanlarını hesapla
summary["efficiency_score"] = summary["average_time"].apply(
    lambda value: calculate_efficiency(value, best_average)
)


print("\n===== MTRA STABILITY VE EFFICIENCY ANALİZİ =====\n")
print(summary.round(4).to_string(index=False))


OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

summary.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

print(f"\nAnaliz kaydedildi: {OUTPUT_FILE}")
