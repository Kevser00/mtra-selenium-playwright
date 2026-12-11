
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
    / "mtra_composite_results.csv"
)


# Dört boyutun ağırlıkları
WEIGHTS = {
    "stability_score": 0.25,
    "fault_detection_score": 0.25,
    "resilience_score": 0.25,
    "efficiency_score": 0.25
}


# Ağırlık kontrolü
if not abs(sum(WEIGHTS.values()) - 1.0) < 1e-9:
    raise ValueError("Ağırlıkların toplamı 1 olmalıdır.")


# Boyut sonuçlarını oku
df = pd.read_csv(INPUT_FILE)


# Gerekli sütunları kontrol et
required_columns = ["tool"] + list(WEIGHTS.keys())

missing_columns = [
    column for column in required_columns
    if column not in df.columns
]

if missing_columns:
    raise ValueError(
        f"Eksik sütunlar bulundu: {missing_columns}"
    )


# Boyut puanlarının 0-100 aralığında olduğunu kontrol et
for column in WEIGHTS:
    if not df[column].between(0, 100).all():
        raise ValueError(
            f"{column} sütununda 0-100 dışında puan var."
        )


# Ağırlıklı toplamı hesapla
df["mtra_score"] = sum(
    df[column] * weight
    for column, weight in WEIGHTS.items()
)


# Sonuçları düzenle
result = df[
    ["tool", "stability_score",
     "fault_detection_score", "resilience_score",
     "efficiency_score", "mtra_score"]
]


# Sonuçları göster
print("\n===== MTRA EŞİT AĞIRLIKLI TOPLAM PUAN =====\n")
print(result.round(4).to_string(index=False))

print("\nKullanılan ağırlıklar:")

for dimension, weight in WEIGHTS.items():
    print(f"{dimension}: %{weight * 100:.0f}")


# Sonuçları kaydet
OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

result.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print(f"\nSonuçlar kaydedildi: {OUTPUT_FILE}")
