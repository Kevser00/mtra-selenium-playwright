import pandas as pd

df = pd.read_csv(
    "results/raw_data/normal_login_30_each.csv"
)

results = []

for tool, group in df.groupby("tool"):
    durations = group["duration_seconds"]

    average = durations.mean()
    std = durations.std(ddof=1)
    cv = std / average
    stability = 100 / (1 + cv)

    results.append({
        "tool": tool,
        "test_count": len(durations),
        "average_time": average,
        "std_deviation": std,
        "coefficient_of_variation": cv,
        "stability_score": stability
    })

result_df = pd.DataFrame(results)

output = "results/analysis/stability_analysis_30.csv"
result_df.to_csv(output, index=False)

print(result_df.round(4).to_string(index=False))
print("\nDosya kaydedildi:", output)
