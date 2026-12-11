import pandas as pd
import numpy as np
from scipy import stats

df = pd.read_csv(
    "results/raw_data/normal_login_30_each.csv"
)

playwright = df[df["tool"] == "Playwright"]["duration_seconds"]
selenium = df[df["tool"] == "Selenium"]["duration_seconds"]

# Welch t-testi
welch = stats.ttest_ind(
    playwright,
    selenium,
    equal_var=False
)

# Welch güven aralığı
n1, n2 = len(playwright), len(selenium)
m1, m2 = playwright.mean(), selenium.mean()
s1, s2 = playwright.std(ddof=1), selenium.std(ddof=1)

difference = m1 - m2
se = np.sqrt(s1**2 / n1 + s2**2 / n2)

df_welch = (
    (s1**2 / n1 + s2**2 / n2)**2 /
    ((s1**2 / n1)**2 / (n1 - 1) +
     (s2**2 / n2)**2 / (n2 - 1))
)

critical = stats.t.ppf(0.975, df_welch)
ci_low = difference - critical * se
ci_high = difference + critical * se

# Mann-Whitney U testi
mw = stats.mannwhitneyu(
    playwright,
    selenium,
    alternative="two-sided"
)

print("ORTALAMA SÜRELER")
print(f"Playwright: {m1:.4f} saniye")
print(f"Selenium:   {m2:.4f} saniye")

print("\nWELCH T-TESTİ")
print(f"t istatistiği: {welch.statistic:.4f}")
print(f"p değeri: {welch.pvalue:.6f}")
print(f"Ortalama farkı (Playwright - Selenium): {difference:.4f}")
print(f"%95 güven aralığı: [{ci_low:.4f}, {ci_high:.4f}]")

print("\nMANN-WHITNEY U TESTİ")
print(f"U istatistiği: {mw.statistic:.4f}")
print(f"p değeri: {mw.pvalue:.6f}")

print("\nMEDYANLAR")
print(f"Playwright: {playwright.median():.4f}")
print(f"Selenium:   {selenium.median():.4f}")
