MTRA: Selenium ve Playwright Test Güvenilirliği Deneyi

Bu depo, "MTRA: Evaluating the Selenium and Playwright test automation tools with a multi-dimensional test reliability approach" (MTRA: Selenium ve Playwright Otomasyon Test Araçlarının Çok Boyutlu Test Güvenilirliği Yaklaşımıyla Değerlendirilmesi) makalesinin deney uygulamasını, test kodlarını, ham verilerini ve analiz çıktılarını içerir.

English summary: This repository contains the local Flask application, the Selenium and Playwright test code, the raw measurements (CSV), and the MTRA calculation scripts used in the paper. The code comments and script outputs are in Turkish.

Yazarlar: Kevser Yurt, Dr. Hakan Kör

Klasör yapısı
Klasör	İçerik
app/	Deneyde kullanılan yerel Flask giriş uygulaması: app.py (genişletilmiş sürüm), app_backup.py (ilk sürüm)
tests/	Selenium ve Playwright test kodları (selenium_tests/, playwright_tests/) ve pytest ayarları
mtra/	MTRA hesaplama ve istatistik betikleri
results/raw_data/	Ham ölçüm verileri (CSV)
results/analysis/	Analiz çıktıları (CSV, Markdown)
results/charts/	Proje grafikleri
Ortam

Python 3.12.13, Flask 3.1.3, pytest 9.2.0, Selenium 4.53.0, Playwright 1.65.2, pandas 3.1.1, SciPy 1.18.1, Matplotlib 3.11.2.

Deneyler tek bir Apple MacBook Air üzerinde, yerel uygulamaya (127.0.0.1:5001) karşı, tarayıcılar görünür modda çalıştırılarak yapılmıştır.

Önemli notlar
Ana deneyler (normal giriş, ana hata tespiti, ana dayanıklılık) uygulamanın ilk sürümüyle, ek deneyler genişletilmiş sürümüyle çalıştırılmıştır. Ayrıntılar için makalenin Sınırlılıklar (Limitations) bölümüne bakın.
Ek deneyler (*_additional.csv) ana MTRA puanına dâhil değildir.
MTRA, bu çalışmada tanımlanmış bir değerlendirme yaklaşımıdır; evrensel bir standart değildir.
Sonuçları yeniden hesaplama

Komutları deponun ana klasöründe ve bu sırayla çalıştırın; her adım bir öncekinin çıktısını kullanabilir:

bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas scipy matplotlib
python mtra/analyze_stability_30.py
python mtra/analyze_mtra.py
python mtra/calculate_composite.py
python mtra/sensitivity_analysis.py
python mtra/statistical_analysis_30.py
Betik	Hesapladığı
analyze_stability_30.py	Normal giriş süreleri, değişim katsayısı (CV) ve Stability puanları
analyze_mtra.py	Dört boyutun puanları (Stability, Fault Detection, Resilience, Execution Efficiency)
calculate_composite.py	Eşit ağırlıklı MTRA puanları
sensitivity_analysis.py	Ağırlık duyarlılık analizi
statistical_analysis_30.py	Welch t-testi, %95 güven aralığı ve Mann–Whitney U testi

Ek deneylerin istatistiksel karşılaştırmaları results/analysis/additional_statistical_comparison.csv ve results/analysis/additional_statistical_comparison_holm.csv dosyalarındadır. Bu karşılaştırmaların hesaplama betiği ile bütün sayısal sonuçları ham verilerden yeniden hesaplayan doğrulama betiği, istek üzerine yazarlardan temin edilebilir.

Testleri çalıştırma
bash
pip install flask pytest selenium playwright
playwright install chromium
python app/app.py        # ayrı bir terminalde
pytest tests/selenium_tests
pytest tests/playwright_tests
Lisans

Kod MIT lisansı altındadır (bkz. LICENSE).
