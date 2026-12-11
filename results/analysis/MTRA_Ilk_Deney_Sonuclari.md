# MTRA – Selenium ve Playwright Test Otomasyon Araçlarının Çok Boyutlu Değerlendirilmesi

## 1. Çalışmanın Amacı

Bu çalışmanın amacı, Selenium ve Playwright test otomasyon araçlarını yalnızca test yürütme süresi veya başarılı test sayısı üzerinden değil, birden fazla performans boyutunu dikkate alarak değerlendirmektir.

Bu amaç doğrultusunda MTRA (Multi-dimensional Test Reliability Assessment) adı verilen çok boyutlu bir değerlendirme yaklaşımı önerilmektedir.

Çalışmada değerlendirilmesi planlanan boyutlar:

- **S – Test Stability:** Testlerin tekrarlı çalıştırmalarda kararlı sonuç üretmesi.
- **F – Fault Detection:** Enjekte edilen yazılım hatalarının tespit edilebilmesi.
- **R – Resilience:** Ağ, sunucu ve uygulama koşullarındaki değişikliklere dayanıklılık.
- **E – Execution Efficiency:** Testlerin yürütülme süresi ve zaman verimliliği.

Önerilen genel değerlendirme modeli:

\[
MTRA = w_sS+w_fF+w_rR+w_eE
\]

Burada ağırlıkların toplamı 1 olacak şekilde belirlenmesi planlanmaktadır. Ağırlıkların seçimi ve modelin doğrulanması sonraki deney ve analiz aşamalarında ele alınacaktır.

## 2. Deneysel Ortam

Deneyler macOS işletim sistemine sahip bir bilgisayar üzerinde gerçekleştirilmiştir.

| Bileşen | Kullanılan teknoloji |
|---|---|
| Programlama dili | Python 3.12.13 |
| Web uygulaması | Flask 3.1.3 |
| Test çerçevesi | Pytest 9.2.0 |
| Test otomasyon aracı 1 | Selenium 4.53.0 |
| Test otomasyon aracı 2 | Playwright 1.65.2 |
| Tarayıcı | Google Chrome / Chromium |
| Veri analizi | Pandas 3.1.1 |
| Görselleştirme | Matplotlib 3.11.2 |
| Deney sonuçları | CSV |

Testlerin gerçekleştirilebilmesi için Flask tabanlı yerel bir web uygulaması geliştirilmiştir. Uygulama üzerinde kullanıcı girişi, başarılı giriş kontrolü, hatalı kullanıcı adı ve hatalı şifre senaryoları oluşturulmuştur.

Ayrıca uygulamaya kontrollü hata senaryoları eklenerek test araçlarının bu hataları tespit etme performansı incelenmiştir.

## 3. Deney 1 – Normal Giriş Testleri

İlk deneyde her iki otomasyon aracıyla geçerli kullanıcı bilgileri kullanılarak giriş işlemi gerçekleştirilmiştir.

Test senaryosu:

- Kullanıcı adı: testuser
- Şifre: 12345
- Beklenen sonuç: Giriş başarılı!

Her araç için beş tekrarlı test gerçekleştirilmiştir.

| Ölçüm | Selenium | Playwright |
|---|---:|---:|
| Test sayısı | 5 | 5 |
| Başarılı test | 5 | 5 |
| Başarı oranı | %100 | %100 |
| Ortalama süre | 1,9325 sn | 0,9213 sn |
| Standart sapma | 0,9842 sn | 0,3588 sn |
| Minimum süre | 1,1767 sn | 0,7579 sn |
| Maksimum süre | 3,6460 sn | 1,5630 sn |

Bu değerler `repeated_results.csv` dosyasındaki ilk normal test ölçüm setinden elde edilen analiz sonuçlarıdır.

Analiz sonucunda Playwright'ın ortalama test yürütme süresi Selenium'a kıyasla yaklaşık %52,33 daha düşük bulunmuştur.

Her iki araç da bütün testleri başarıyla tamamlamıştır. Bu deneyde başarı oranları eşit olmasına rağmen yürütme süreleri arasında farklılık gözlenmiştir.

## 4. Deney 2 – Hatalı Giriş Senaryoları

İkinci deneyde geçersiz kullanıcı bilgileri kullanılarak uygulamanın hata mesajlarını doğru üretip üretmediği test edilmiştir.

İki senaryo kullanılmıştır:

| Senaryo | Girdi | Beklenen sonuç |
|---|---|---|
| Hatalı şifre | testuser / 11111 | Şifre hatalı! |
| Hatalı kullanıcı adı | yanlisuser / 12345 | Kullanıcı adı hatalı! |

Her senaryo her otomasyon aracıyla beş kez çalıştırılmıştır.

| Ölçüm | Selenium | Playwright |
|---|---:|---:|
| Toplam test | 10 | 10 |
| Başarılı test | 10 | 10 |
| Başarı oranı | %100 | %100 |

Bu deney, otomasyon araçlarının uygulamanın hatalı girişlere verdiği beklenen yanıtları doğrulayabildiğini göstermektedir.

Ancak bu senaryolar gerçek hata enjeksiyonu değildir. Bu nedenle sonuçlar doğrudan hata tespit başarısı olarak değerlendirilmemiştir.

## 5. Deney 3 – Kontrollü Hata Enjeksiyonu

Üçüncü deneyde uygulamaya kasıtlı olarak iki farklı hata türü eklenmiştir.

### 5.1. Hata senaryoları

**Hata 1 – Password Bypass**

Şifre kontrolünün atlanması ve doğru kullanıcı adı girildiğinde yanlış şifreyle de başarılı giriş yapılabilmesi.

**Hata 2 – Wrong Error Message**

Yanlış şifre girildiğinde uygulamanın kullanıcıya hatalı biçimde "Giriş başarılı!" mesajı göstermesi.

Testlerde doğru uygulama davranışı referans alınmış ve gerçek yanıtın beklenen sonuçtan farklı olup olmadığı kontrol edilmiştir.

### 5.2. Deney sonuçları

Her hata türü her otomasyon aracıyla beş kez test edilmiştir.

| Hata türü | Selenium | Playwright |
|---|---:|---:|
| Password Bypass | 5/5 | 5/5 |
| Wrong Error Message | 5/5 | 5/5 |
| Toplam tespit | 10/10 | 10/10 |
| Hata tespit oranı | %100 | %100 |

Hata tespit oranı şu şekilde hesaplanmıştır:

\[
F=\frac{\text{Tespit edilen hata sayısı}}{\text{Toplam hata denemesi}}\times100
\]

Her iki otomasyon aracı da oluşturulan iki hata türünü bütün tekrarlarında tespit etmiştir.

Bu deney kapsamında Selenium ve Playwright arasında hata tespit oranı bakımından fark gözlenmemiştir.

### 5.3. Hata tespit deneylerinin yürütme süreleri

| Ölçüm | Selenium | Playwright |
|---|---:|---:|
| Test sayısı | 10 | 10 |
| Ortalama süre | 1,6308 sn | 0,8054 sn |
| Standart sapma | 0,8076 sn | 0,1077 sn |
| Minimum süre | 0,8362 sn | 0,7585 sn |
| Maksimum süre | 3,8201 sn | 1,1106 sn |

Hata tespit deneyinde Playwright'ın ortalama yürütme süresi Selenium'dan yaklaşık %50,62 daha düşük bulunmuştur.

Selenium ölçümlerinde daha yüksek bir süre değişkenliği gözlenmiştir. Özellikle 3,8201 saniyelik ölçüm bu değişkenliği artırmaktadır. Bu değer veri setinden çıkarılmamıştır.

## 6. İlk Deneylerin Genel Karşılaştırması

| Değerlendirme ölçütü | Selenium | Playwright |
|---|---:|---:|
| Normal giriş test başarısı | %100 | %100 |
| Hatalı giriş test başarısı | %100 | %100 |
| Enjekte edilen hataları tespit | %100 | %100 |
| Normal test ortalama süresi | 1,9325 sn | 0,9213 sn |
| Hata tespit testi ortalama süresi | 1,6308 sn | 0,8054 sn |

İlk deney sonuçları, iki aracın da oluşturulan test senaryolarını başarıyla tamamladığını göstermektedir. Buna karşılık Playwright, hem normal giriş testlerinde hem de hata tespit testlerinde daha düşük ortalama yürütme süresine ulaşmıştır.

Hata tespit oranlarının eşit olması, değerlendirmede yalnızca hata tespit başarısının yeterli olmayabileceğini; yürütme süresi ve test kararlılığı gibi diğer ölçütlerin de dikkate alınması gerektiğini göstermektedir.

## 7. Mevcut Çalışmanın Sınırlılıkları

Bu sonuçlar ön çalışma niteliğindedir. Henüz genel bir otomasyon aracı üstünlüğü ortaya koymak için yeterli değildir.

Başlıca sınırlılıklar:

1. Deneyler yerel bir Flask uygulaması üzerinde gerçekleştirilmiştir.
2. Normal giriş testi beş tekrarla sınırlandırılmıştır.
3. Hata enjeksiyonunda yalnızca iki hata türü kullanılmıştır.
4. Testler tek bir bilgisayar ve tarayıcı ortamında gerçekleştirilmiştir.
5. Ağ ve sunucu gecikmesi altında dayanıklılık henüz ölçülmemiştir.
6. Test kararlılığı için ayrı ve açık bir puanlama modeli henüz oluşturulmamıştır.
7. Ölçümlerin farklı çalıştırmalarda ve farklı koşullarda doğrulanması gerekmektedir.

## 8. Sonraki Araştırma Aşamaları

Çalışmanın devamında aşağıdaki aşamaların gerçekleştirilmesi planlanmaktadır:

- Ağ gecikmesi ve sunucu gecikmesi deneylerinin gerçekleştirilmesi.
- Değişen koşullar altında testlerin başarı ve başarısızlık durumlarının incelenmesi.
- Test süreleri ve tekrarlar arasındaki değişkenliğin analiz edilmesi.
- S, F, R ve E ölçütlerinin 0–100 aralığında normalleştirilmesi.
- MTRA ağırlıklarının belirlenmesi ve duyarlılık analizinin gerçekleştirilmesi.
- Sonuçların grafiklerle karşılaştırılması.
- Elde edilen bulguların literatürle karşılaştırılması.

## 9. Ön Sonuç

Gerçekleştirilen ilk üç deney, Selenium ve Playwright'ın aynı test senaryolarındaki davranışlarını karşılaştırmak için başlangıç niteliğinde bir veri seti oluşturmuştur.

Her iki araç da normal giriş, hatalı giriş ve kontrollü hata enjeksiyonu senaryolarında beklenen test sonuçlarını elde etmiştir. Yürütme süresi bakımından ise mevcut ölçümlerde Playwright daha düşük ortalama değerlere ulaşmıştır.

Bununla birlikte, MTRA yaklaşımının temel amacı yalnızca en hızlı aracı belirlemek değildir. Test kararlılığı, hata tespit başarısı, değişen koşullara dayanıklılık ve yürütme verimliliğini birlikte değerlendirerek daha kapsamlı bir karşılaştırma sunmaktır.

Bu nedenle mevcut bulgular ön sonuç olarak değerlendirilmekte ve diğer deney boyutlarının tamamlanması beklenmektedir.