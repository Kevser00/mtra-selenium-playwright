
import pandas as pd
import statistics
import math
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]

INPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "raw_data"
    / "repeated_results.csv"
)

OUTPUT_FILE = (
    PROJECT_ROOT
    / "results"
    / "analysis"
    / "statistical_analysis.csv"
)


# Normal başarılı giriş testlerini oku
df = pd.read_csv(INPUT_FILE)

df = df[
    (df["test_name"].str.contains(
        "test_successful_login",
        na=False
    ))
    & (df["status"] == "PASSED")
].copy()


# Beş ölçüm için %95 güven aralığı
# Serbestlik derecesi 4 için t kritik değeri: 2.776
T_CRITICAL = 2.776

results = []

for tool, group in df.groupby("tool"):

    durations = group["duration_seconds"].tolist()

    count = len(durations)

    if count < 2:
        raise ValueError(
            f"{tool} için yeterli ölçüm bulunamadı."
        )

    average = statistics.mean(durations)
    std_dev = statistics.stdev(durations)

    standard_error = std_dev / math.sqrt(count)

    margin_of_error = T_CRITICAL * standard_error

    lower_bound = average - margin_of_error
    upper_bound = average + margin_of_error

    results.append({
        "tool": tool,
        "test_count": count,
        "average_time": average,
        "std_deviation": std_dev,
        "standard_error": standard_error,
        "confidence_95_lower": lower_bound,
        "confidence_95_upper": upper_bound
    })


summary = pd.DataFrame(results)

print("\n===== İSTATİSTİKSEL DEĞERLENDİRME =====\n")

print(summary.round(4).to_string(index=False))


OUTPUT_FILE.parent.mkdir(
    parents=True,
    exist_ok=True
)

summary.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8"
)

print(f"\nSonuçlar kaydedildi: {OUTPUT_FILE}")
