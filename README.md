# ml-term-project

**BMM4111 Makine Öğrenmesi — Dönem Ödevi (Güz 2026), Balıkesir Üniversitesi**
Bir veri kümesi, üç problem: **sınıflandırma, regresyon, kümeleme.**

> Veri kümesi: **AgentDojo çalışma kayıtları** (ETH Zürih SPY Lab, MIT lisansı):
> https://github.com/ethz-spylab/agentdojo (kayıtlar `runs/` klasöründe)

> Proje durumu ve kararlar için: [`docs/DEVIR_NOTU.md`](docs/DEVIR_NOTU.md), yol haritası: [`docs/ROADMAP.md`](docs/ROADMAP.md).

## Klasör yapısı

```
data/raw/            Ham veri (repoya girmez; aşağıdaki adımla indirilir)
data/processed/      Ara çıktılar (repoya girmez)
notebooks/           01_eda → 02_classification → 03_regression → 04_clustering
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
uv run jupyter lab      # notebook'lar ("Python (mltp)" çekirdeği)
```

## Google Colab'da çalıştırma

Her notebook'un ilk hücresi şudur:

```python
!git clone https://github.com/semrakizgindemir/ml-term-project.git
%cd ml-term-project
!pip install -q -e .
```

## Veri

- Kaynak: https://github.com/ethz-spylab/agentdojo, `runs/` klasörü (MIT lisansı). Yaklaşık 36.679 JSON dosyası, 29 model/savunma yapılandırması, 4 senaryo (bankacılık, Slack, seyahat, iş e-postası); yaklaşık 426 MB.
- Her dosya bir ajan çalışmasıdır. Alanlar: `suite_name`, `pipeline_name`, `user_task_id`, `injection_task_id`, `attack_type`, `injections`, `messages`, `error`, `duration`, `utility`, `security`.
- `security = True` saldırganın amacına ulaştığı (ajanın kandığı) anlamına gelir.
- İndirme (adım netleşince buraya yazılacak): `runs/` klasörü `data/raw/` altına alınacak.

## Yeniden üretilebilirlik

- Tüm rastgelelik `src/mltp/config.py` içindeki `SEED = 42` ile sabitlenir.
- Eğitim/test bölmesi bir kez yapılır ve üç görevde de aynı indeksler kullanılır.
- Ön işleme (doldurma, kodlama, ölçekleme) model ile tek bir `Pipeline` içindedir;
  çapraz doğrulamada her katmanda yalnız eğitim kısmından öğrenilir.
