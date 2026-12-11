import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_FILE = (
    PROJECT_ROOT
    / "results"
    / "raw_data"
    / "normal_login_30_each.csv"
)

CHART_FILE = (
    PROJECT_ROOT
    / "results"
    / "charts"
    / "normal_comparison.png"
)

# Güncel 30 tekrarlı verileri oku
df = pd.read_csv(DATA_FILE)

# Her araç için ortalama ve standart sapma
summary = (
    df.groupby("tool")["duration_seconds"]
    .agg(["count", "mean", "std"])
    .reindex(["Playwright", "Selenium"])
)

print("\nNORMAL LOGIN TEST SÜRESİ ANALİZİ")
print(summary.round(4).to_string())

# Grafik
plt.figure(figsize=(8, 5))

plt.bar(
    summary.index,
    summary["mean"],
    yerr=summary["std"],
    capsize=6
)

plt.title(
    "Mean Execution Time: Selenium vs. Playwright"
)
plt.xlabel("Test Automation Tool")
plt.ylabel("Mean Execution Time (seconds)")

plt.tight_layout()

CHART_FILE.parent.mkdir(parents=True, exist_ok=True)

plt.savefig(
    CHART_FILE,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nGrafik kaydedildi: {CHART_FILE}")
