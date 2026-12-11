# MTRA: Selenium ve Playwright Test Güvenilirliği Deneyi

Bu depo, "MTRA: Selenium ve Playwright Otomasyon Test Araçlarının Çok Boyutlu Test Güvenilirliği Yaklaşımıyla Değerlendirilmesi" makalesinin deney uygulamasını, test kodlarını, ham verilerini ve analiz çıktılarını içerir.

Yazarlar: Kevser Yurt, Dr. Hakan Kör

## Klasör yapısı

| Klasör | İçerik |
|---|---|
| `app/` | Deneyde kullanılan yerel Flask giriş uygulaması (`app.py`, `app_backup.py`) |
| `tests/` | Selenium ve Playwright test kodları (`selenium_tests/`, `playwright_tests/`) ve pytest ayarları |
| `mtra/` | MTRA hesaplama ve istatistik betikleri |
| `results/raw_data/` | Ham ölçüm verileri (CSV) |
| `results/analysis/` | Analiz çıktıları (CSV, Markdown) |
| `results/charts/` | Proje grafikleri |
| `verification/` | `verify_mtra.py`: ham CSV'lerden tüm temel sayıları bağımsız yeniden hesaplayan betik |

## Ortam

Python 3.12.13, Flask 3.1.3, pytest 9.2.0, Selenium 4.53.0, Playwright 1.65.2, pandas 3.1.1, SciPy 1.18.1, Matplotlib 3.11.2.
Deneyler tek bir Apple MacBook Air üzerinde, yerel uygulamaya (127.0.0.1:5001) karşı, tarayıcılar görünür modda çalıştırılarak yapılmıştır.

## Önemli notlar

- Ana deneyler (normal giriş, ana hata tespiti, ana dayanıklılık) uygulamanın ilk sürümüyle, ek deneyler genişletilmiş sürümüyle çalıştırılmıştır. Ayrıntılar için makalenin Sınırlılıklar bölümüne bakın.
- Ek deneyler (`*_additional.csv`) ana MTRA puanına dâhil değildir.
- MTRA, bu çalışmada tanımlanmış bir değerlendirme yaklaşımıdır; evrensel bir standart değildir.

## Sonuçları yeniden hesaplama

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pandas scipy matplotlib
python verification/verify_mtra.py . verification/out
```

Betik, ham CSV dosyalarından tüm temel sayıları bağımsız olarak yeniden hesaplar.

## Testleri çalıştırma

```bash
pip install flask pytest selenium playwright
playwright install chromium
python app/app.py        # ayrı bir terminalde
pytest tests/selenium_tests
pytest tests/playwright_tests
```

## Lisans

Kod MIT lisansı altındadır (bkz. `LICENSE`).
