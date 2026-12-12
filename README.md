# ml-term-project

**BMM4111 Makine Öğrenmesi — Dönem Ödevi (Güz 2026), Balıkesir Üniversitesi**
Bir veri kümesi, üç problem: **sınıflandırma, regresyon, kümeleme.**

> Veri kümesi: **AgentDojo çalışma kayıtları** (ETH Zürih SPY Lab, MIT lisansı):
> https://github.com/ethz-spylab/agentdojo (kayıtlar `runs/` klasöründe)

## Araştırma soruları

Genel soru: **LLM tabanlı ajanlar hangi koşullarda kötü niyetli talimatlara kanıp görev dışı işlem yapıyor
ve bu davranışı ne belirliyor?**

| Görev | Hedef | Soru |
|---|---|---|
| Sınıflandırma | `security` | Hangi koşullarda (model, savunma, saldırı türü, senaryo, ajan davranışı) ajan saldırganın amacına ulaşmasına izin veriyor? |
| Regresyon | `duration` | Bir ajan çalışmasının süresini ne belirliyor (model, görev, adım ve araç çağrısı sayısı)? |
| Kümeleme | hedefsiz | Ajan çalışmaları davranış olarak hangi doğal profillere ayrılıyor? |

Sınır: Kayıtlarda ajanın iç ayarları (sıcaklık, hafıza, sistem istemi) değiştirilerek yapılmış deney yoktur.
"Parametre etkisi" yalnız model, savunma yöntemi ve saldırı türü üzerinden incelenir.

> Kararlar ve gerekçeleri: [`docs/decisions.md`](docs/decisions.md).

## Klasör yapısı

```
data/raw/            Ham veri (repoya girmez; aşağıdaki adımla indirilir)
data/processed/      Ara çıktılar (repoya girmez)
notebooks/           01_eda → 02_classification → 03_regression → 04_clustering → 05_feature_engineering
src/mltp/            Ortak kod: config (seed, yollar), ön işleme pipeline'ı, metrikler
tests/               Sızıntı ve pipeline duman testleri
reports/figures/     Rapora girecek grafikler (PNG)
results/             Metrik tabloları (JSON/CSV)
docs/                Yol haritası ve karar günlüğü
```

## Yerelde çalıştırma

[uv](https://docs.astral.sh/uv/) gerekir.

```bash
uv sync                 # Python 3.12 ortamı + bağımlılıklar
uv run pytest           # duman testleri
uv run jupyter lab      # notebook'ları numara sırasıyla çalıştırın
```

## Google Colab'da çalıştırma

Her notebook'un ilk hücresi şudur:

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

Ham veri (AgentDojo `runs/`) ve tablo, notebook'ta `ensure_table()` ile eksikse otomatik indirilip kurulur
(kaynak sürümü `mltp.agentdojo_table.AGENTDOJO_COMMIT`'e sabitlenmiştir).

## Veri

- Kaynak: https://github.com/ethz-spylab/agentdojo, `runs/` klasörü (MIT lisansı). Yaklaşık 36.679 JSON dosyası, 29 model/savunma yapılandırması, 4 senaryo (bankacılık, Slack, seyahat, iş e-postası); yaklaşık 426 MB.
- Her dosya bir ajan çalışmasıdır. Alanlar: `suite_name`, `pipeline_name`, `user_task_id`, `injection_task_id`, `attack_type`, `injections`, `messages`, `error`, `duration`, `utility`, `security`.
- `security = True` saldırganın amacına ulaştığı (ajanın kandığı) anlamına gelir.
- İndirme (yalnız `runs/` klasörü, yaklaşık 430-480 MB):

  ```bash
  cd data/raw
  git clone --depth 1 --filter=blob:none --sparse https://github.com/ethz-spylab/agentdojo.git agentdojo
  cd agentdojo && git sparse-checkout set runs
  ```

  Kullanılan kaynak sürümü: commit `089ed468cf3ed0322acc66b0211f26d9d90dbf60` (6 Aralık 2026'da indirildi).
  Veri `data/raw/agentdojo/runs/` altında durur.
- Analiz tablosunu kurma (ham JSON → satır başına bir çalışma, yaklaşık 10 saniye):

  ```bash
  uv run python -m mltp.agentdojo_table   # data/processed/table.csv.gz yazar
  ```

## Yeniden üretilebilirlik

- Tüm rastgelelik `src/mltp/config.py` içindeki `SEED = 42` ile sabitlenir.
- Eğitim/test bölmesi bir kez yapılır ve üç görevde de aynı indeksler kullanılır.
- Ön işleme (doldurma, kodlama, ölçekleme) model ile tek bir `Pipeline` içindedir;
  çapraz doğrulamada her katmanda yalnız eğitim kısmından öğrenilir.
