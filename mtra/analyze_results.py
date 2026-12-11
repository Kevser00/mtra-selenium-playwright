
import pandas as pd
from pathlib import Path

# Proje klasörünü belirle
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Deney sonuçlarını oku
data_path = PROJECT_ROOT / "results" / "raw_data" / "repeated_results.csv"
df = pd.read_csv(data_path)

# Her araç için özet istatistikleri hesapla
summary = df.groupby("tool").agg(
    test_count=("duration_seconds", "count"),
    average_time=("duration_seconds", "mean"),
    std_deviation=("duration_seconds", "std"),
    min_time=("duration_seconds", "min"),
    max_time=("duration_seconds", "max"),
    successful_tests=("status", lambda x: (x == "PASSED").sum())
).round(4)

print("\n===== MTRA İLK DENEY ANALİZİ =====\n")
print(summary)

# Ortalama süre farkını hesapla
if "Selenium" in summary.index and "Playwright" in summary.index:
    selenium_time = summary.loc["Selenium", "average_time"]
    playwright_time = summary.loc["Playwright", "average_time"]

    difference = selenium_time - playwright_time
    percentage = (difference / selenium_time) * 100

    print("\n===== SÜRE KARŞILAŞTIRMASI =====")
    print(f"Ortalama süre farkı: {difference:.4f} saniye")
    print(f"Playwright süre avantajı: %{percentage:.2f}")
