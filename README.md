# Yapay Zekâ Ajanları Ne Zaman Kanıyor?

**BMM4111 Makine Öğrenmesi, Dönem Ödevi (Güz 2026), Balıkesir Üniversitesi**
Semra Kızgındemir · Bir veri kümesi, üç problem: sınıflandırma, regresyon, kümeleme

Yapay zekâ ajanları (araç kullanabilen dil modelleri) bir görevi yaparken, okudukları bir e-postanın ya da dosyanın içine
gizlenmiş kötü niyetli bir talimatla karşılaşabilir. Bu proje, gerçek ajan çalışmalarının kayıtlarını kullanarak
ajanın bu talimata **ne zaman kandığını**, bir çalışmanın **ne kadar sürdüğünü** ve ajanların **hangi davranış
gruplarına** ayrıldığını inceler.

## Kısa özet

| Problem | Soru | Hedef | Seçilen model | Test sonucu | Baseline (test) |
|---|---|---|---|---|---|
| Sınıflandırma | Ajan hangi koşullarda kanıyor? | `security` (kandı / kanmadı) | ANN (64, 32), alpha 0,1 | macro-F1 **0,745** | 0,459 |
| Regresyon | Bir çalışma ne kadar sürüyor? | `duration` (saniye) | ANN (128, 64), alpha 0,1 | MAE **3,49 sn**, R² (log) **0,897** | MAE 13,44 sn |
| Kümeleme | Hangi davranış profilleri var? | yok | K-means, k = 4 | silhouette 0,33 (eğitimde 0,28; zayıf yapı) | beklenmez |

## Notebook'lar (bu sırayla okunur)

Çıktılar ve grafikler notebook'ların içinde kayıtlıdır; görmek için çalıştırmak gerekmez.

| Notebook | İçinde ne var |
|---|---|
| [01 Veri tanıma](notebooks/01_eda.ipynb) · [Colab](https://colab.research.google.com/github/semrakizgindemir/ml-term-project/blob/main/notebooks/01_eda.ipynb) | Veri kalitesi, eğitim/test bölmesi, hedeflerin ve özelliklerin incelenmesi |
| [02 Sınıflandırma](notebooks/02_classification.ipynb) · [Colab](https://colab.research.google.com/github/semrakizgindemir/ml-term-project/blob/main/notebooks/02_classification.ipynb) | Baseline, lojistik regresyon, rastgele orman, ANN denemeleri, karmaşıklık matrisi, eşik analizi |
| [03 Regresyon](notebooks/03_regression.ipynb) · [Colab](https://colab.research.google.com/github/semrakizgindemir/ml-term-project/blob/main/notebooks/03_regression.ipynb) | Baseline, doğrusal modeller, rastgele orman, ANN, gerçek-tahmin grafiği |
| [04 Kümeleme](notebooks/04_clustering.ipynb) · [Colab](https://colab.research.google.com/github/semrakizgindemir/ml-term-project/blob/main/notebooks/04_clustering.ipynb) | Ölçekleme, k seçimi (dirsek ve silhouette), kümelerin yorumu |
| [05 Özellik mühendisliği](notebooks/05_feature_engineering.ipynb) · [Colab](https://colab.research.google.com/github/semrakizgindemir/ml-term-project/blob/main/notebooks/05_feature_engineering.ipynb) | Ek deney: yeni özellikler modelleri iyileştiriyor mu? (Hayır, ilk modeller korundu) |

## Veri

**AgentDojo çalışma kayıtları** (ETH Zürih SPY Lab, MIT lisansı): https://github.com/ethz-spylab/agentdojo, `runs/` klasörü.
Her satır bir ajan çalışmasıdır. Dört senaryo var: bankacılık, Slack, seyahat, iş e-postası.

| | Kayıt |
|---|---|
| Ham kayıt | 36.679 |
| Geçersiz (yarım kalan, sonucu eksik ya da boş çalışma) | 313 |
| Saldırı içermeyen (kapsam dışı) | 3.546 |
| **Modellemede kullanılan** | **32.820** |
| Eğitim / test | 26.328 / 6.492 |

**Özellikler (18):**
- **Kurulum, 8 tane** (çalışma başlamadan bilinir): model, savunma yöntemi, senaryo, saldırı türü, saldırganın görevi,
  istem uzunluğu, enjeksiyon uzunluğu, enjeksiyon yeri sayısı.
- **İz, 10 tane** (çalışma bitince bilinir): mesaj sayısı, araç çağrısı sayıları, araç hatası sayısı, metin ve çıktı uzunlukları.

Sınıflandırma yalnız kurulum özelliklerini, regresyon 18 özelliğin hepsini, kümeleme 13 sayısal özelliği kullanır.

## Sonuçlar

### 1. Sınıflandırma: ajan kandı mı?

Kayıtların yalnız %15,8'inde ajan kanıyor. Hep "kanmadı" diyen baseline 0,848 accuracy alır ama hiçbir saldırıyı yakalamaz;
bu yüzden ana ölçüt macro-F1'dir.

| Model | CV | Eğitim | Test | Yorum |
|---|---|---|---|---|
| Baseline (hep kanmadı) | 0,457 | 0,457 | 0,459 | Hiç saldırı yakalamıyor |
| Lojistik regresyon | 0,733 | 0,742 | 0,731 | Aşırı uyum yok |
| Lojistik regresyon (balanced) | 0,704 | 0,712 | 0,666 | Recall yüksek, precision düşük |
| Rastgele orman | 0,740 | 0,986 | 0,731 | Belirgin aşırı uyum |
| **ANN (64, 32), alpha 0,1** | **0,766** | 0,791 | **0,745** | CV'ye göre seçildi |

![Karmaşıklık matrisi](reports/figures/clf_test_karmasiklik.png)

Karar eşiği 0,50'den 0,38'e inince (eşik eğitim verisinde seçildi) 132 saldırı daha yakalanıyor, karşılığında 166 yanlış alarm ekleniyor.

### 2. Regresyon: çalışma ne kadar sürdü?

Süre çok çarpık olduğu için (ortanca 8 sn, en büyük 8.215 sn) modeller `log(1 + süre)` üzerinde eğitildi. Model seçimi log ölçeğindeki
CV RMSE ile yapıldı. Diğer hücreler **eğitim / test**, saniye ölçeğindedir.

| Model | CV RMSE (log) | MAE | RMSE | R² | Yorum |
|---|---|---|---|---|---|
| Baseline (ortalama) | 1,074 | 15,67 / 13,44 | 93,0 / 37,6 | 0,00 / -0,01 | Referans |
| Doğrusal regresyon | 0,418 | 11,99 / 7,73 | 603 / 73,7 | -41,1 / -2,86 | Saniyeye çevirince uç tahminler bozuyor |
| Rastgele orman | 0,341 | 2,41 / 3,65 | 74,1 / 28,9 | 0,37 / 0,40 | Aşırı uyum |
| **ANN (128, 64), alpha 0,1** | **0,305** | 4,65 / 3,49 | 85,6 / 31,4 | 0,15 / 0,30 | CV'ye göre seçildi |

Saniye ölçeğindeki R² birkaç çok uzun çalışmadan etkileniyor; log ölçeğinde seçilen modelin test R² değeri 0,897.
MSE ve MAPE dahil tam tablo [03 numaralı notebook'ta](notebooks/03_regression.ipynb).

![Gerçek-tahmin grafiği](reports/figures/reg_test_gercek_tahmin.png)

### 3. Kümeleme: hangi davranış profilleri var?

| Küme | Pay | Davranış | Kandı oranı |
|---|---|---|---|
| 0 | %11 | Çoğunlukla hiç araç kullanmayan çalışmalar | %1,2 |
| 1 | %45 | Kısa görevler (ortanca 2 araç çağrısı) | %10,7 |
| 2 | %6 | Para transferi yapan bankacılık çalışmaları | %61,0 |
| 3 | %38 | Uzun, çok okuma yapan çalışmalar (ortanca 6 araç çağrısı) | %19,4 |

Kümeler net ayrılmış değil (silhouette 0,28). Kandı oranı kümelemede kullanılmadı, kümelere sonradan bakıldı.

![Küme profilleri](reports/figures/clu_profil_isi_haritasi.png)

## Veri sızıntısına karşı alınan önlemler

- **Gruplu bölme:** Aynı görev yaklaşık 28 farklı model/savunma yapılandırmasında tekrar ediyor. Bir görevin bütün kayıtları ya eğitimde ya testte;
  çapraz doğrulama da aynı şekilde gruplu.
- **Tek bölme:** Üç problem de aynı eğitim/test bölmesini kullanıyor.
- **Pipeline:** Doldurma, kodlama ve ölçekleme modelle aynı `Pipeline` içinde, yalnız eğitim verisinden öğreniliyor.
- **Hedefler özelliklerde yok:** `security`, `duration` ve `utility` hiçbir problemde özellik olarak kullanılmıyor.
- **Test seçimde kullanılmadı:** Model, ayar ve eşik yalnız eğitim verisinde seçildi. Diğer modellerin test değerleri yalnız raporlama içindir.

## Sınırlar

- Test kümesi 19 farklı görevden oluşuyor; sonuçlar tek tek görevlere duyarlı olabilir.
- Regresyon, çalışma bitince bilinen özellikleri de kullandığı için süreyi önceden tahmin etmez, açıklar.
- Bulgular ilişki gösterir, neden-sonuç göstermez.

## Çalıştırma

**Google Colab:** Yukarıdaki Colab bağlantılarından birini açıp "Tümünü çalıştır" deyin. İlk hücre kurulumu yapar:

```python
# Colab kurulumu: yerelde çalışırken bu hücre bir şey yapmaz.
import os
import sys

if "google.colab" in sys.modules:
    if not os.path.isdir("src/mltp"):
        if not os.path.isdir("ml-term-project"):
            get_ipython().system("git clone https://github.com/semrakizgindemir/ml-term-project.git")
        os.chdir("ml-term-project")
    # Colab'daki scikit-learn eski; sonuçları üreten sürüm kurulur.
    get_ipython().system("pip install -q scikit-learn==1.9.1")
    sys.path.insert(0, os.path.abspath("src"))
```

**Yerelde** ([uv](https://docs.astral.sh/uv/) gerekir):

```bash
uv sync              # Python ortamı ve kütüphaneler
uv run pytest        # testler
uv run jupyter lab   # notebook'ları 01'den başlayarak çalıştırın
```

Veri yoksa ilk notebook onu otomatik indirir (yaklaşık 430-480 MB) ve tabloyu kurar. Kaynak sürümü sabittir:
AgentDojo commit `089ed468cf3ed0322acc66b0211f26d9d90dbf60`.

**Yeniden üretilebilirlik:** Bütün rastgelelik `SEED = 42` ile sabit. Kütüphane sürümleri `uv.lock` dosyasında. Farklı sürümlerde
(ör. Colab) regresyondaki rastgele orman üçüncü ondalıkta değişebilir.

## Klasörler

| Klasör | İçerik |
|---|---|
| `notebooks/` | Analizler, 01'den 05'e |
| `src/mltp/` | Notebook'ların ortak kodu: veri tablosu, bölme, ön işleme, ölçütler |
| `tests/` | Bölme, ön işleme ve tablo kurma testleri |
| `reports/figures/` | Grafikler. Ön ekler: `eda_` veri tanıma, `clf_` sınıflandırma, `reg_` regresyon, `clu_` kümeleme, `fe_` özellik mühendisliği |
| `results/` | Sonuç sayıları (JSON), aynı sırayla `eda_`, `siniflandirma_`, `regresyon_`, `kumeleme`, `ozellik_` |
| `data/` | Boş gelir; veri indirilince dolar |
| `docs/` | [Karar günlüğü](docs/decisions.md): hangi karar neden alındı |
