
from statistics import mean, stdev


def calculate_rate(success_count, total_count):
    """
    Başarı oranını 0-100 aralığında hesaplar.
    Fault Detection ve Resilience için kullanılır.
    """

    if total_count <= 0:
        raise ValueError("Toplam test sayısı sıfırdan büyük olmalıdır.")

    if not 0 <= success_count <= total_count:
        raise ValueError("Başarılı test sayısı geçersiz.")

    return (success_count / total_count) * 100


def calculate_stability(durations):
    """
    Test sürelerinin tutarlılığını değişim katsayısıyla ölçer.

    CV = standart sapma / ortalama
    S = 100 / (1 + CV)

    Daha yüksek puan, daha tutarlı süreleri ifade eder.
    """

    if len(durations) < 2:
        raise ValueError("Stability için en az iki ölçüm gereklidir.")

    if any(duration <= 0 for duration in durations):
        raise ValueError("Test süreleri sıfırdan büyük olmalıdır.")

    average = mean(durations)
    standard_deviation = stdev(durations)

    coefficient_of_variation = standard_deviation / average

    stability_score = 100 / (1 + coefficient_of_variation)

    return {
        "average": average,
        "standard_deviation": standard_deviation,
        "coefficient_of_variation": coefficient_of_variation,
        "score": stability_score
    }


def calculate_efficiency(tool_average, best_average):
    """
    Araçların yürütme verimliliğini karşılaştırır.

    En düşük ortalama süreye sahip araç 100 puan alır.
    """

    if tool_average <= 0 or best_average <= 0:
        raise ValueError("Ortalama süreler sıfırdan büyük olmalıdır.")

    if best_average > tool_average:
        raise ValueError(
            "En iyi ortalama süre, araç ortalamasından büyük olamaz."
        )

    return (best_average / tool_average) * 100
