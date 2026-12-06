---
name: sizinti-denetimi
description: Bu projedeki notebook'ları ve src/mltp kodunu veri sızıntısı ve deney tasarımı hataları için denetler (ödev bölüm 3.4). Bir notebook bittiğinde, commit öncesinde, teslimden önce ya da kullanıcı "sızıntı var mı", "denetle", "kontrol et", "leakage" dediğinde kullan.
---

# Sızıntı ve Deney Tasarımı Denetimi

Amaç: ödevin 3.4 bölümündeki şartların kodda gerçekten sağlandığını kanıtlamak.
Varsayılan tavır şüphecidir: bir maddeyi ancak kodda kanıtını gördüysen "geçti" say.

## Adımlar

1. `notebooks/*.ipynb` ve `src/mltp/*.py` dosyalarını oku (notebook'ları kod hücreleriyle birlikte).
2. Aşağıdaki her maddeyi kontrol et; her biri için **dosya:hücre/satır** kanıtı göster.

### Kontrol listesi

| # | Kontrol | Nasıl bakılır |
|---|---------|---------------|
| S1 | Pipeline dışında `fit`, `fit_transform` yok (scaler, imputer, encoder, PCA, SelectKBest) | `fit_transform(` ve `.fit(` aramalarını tek tek incele; model `Pipeline` değilse bayrak kaldır |
| S2 | Bölme ön işlemeden önce | `train_test_split` veya `split.json` okuması, herhangi bir dönüşümden önce mi |
| S3 | Tüm görevler aynı `split.json` indekslerini kullanıyor | Her notebook'ta bölme kaynağı |
| S4 | İki hedef ve türevleri hiçbir X'te yok | X oluşturan `drop(columns=...)` satırları; hedefle |korelasyon| > 0.95 olan sütun var mı (EDA çıktısı) |
| S5 | Model seçimi yalnız eğitimde CV ile | `GridSearchCV`/`cross_val_score` yalnız `X_train` ile mi çağrılıyor |
| S6 | Test kümesi bir kez, en sonda | `X_test` kaç yerde geçiyor; seçimden önce test skoruna bakılıyor mu |
| S7 | Dengesiz sınıfta stratify | `stratify=` ve `StratifiedKFold` |
| S8 | Seed sabit | `set_seed()` çağrısı, tüm modellerde/CV'de `random_state=SEED`, `KFold(shuffle=True, random_state=SEED)` |
| S9 | Satır düzeyinde sızıntı | Yinelenen satırlar bölmeden önce mi temizlendi; aynı varlığa ait (ör. aynı kişi/ülke) satırlar hem eğitimde hem testte mi (gerekirse `GroupKFold`) |
| S10 | Kümeleme | Hedefler çıkarılmış mı; ölçekleme yapılmış mı |
| S11 | Yeniden üretilebilirlik | Notebook çıktıları mevcut mu; README adımları güncel mi |

3. İstenirse yeniden üretilebilirliği doğrula: `uv run pytest` ve
   `uv run jupyter nbconvert --to notebook --execute --output-dir /tmp/denetim notebooks/<ad>.ipynb`
   (asıl dosyaların üzerine yazma), iki çalıştırmada metriklerin aynı çıktığını karşılaştır.

## Çıktı biçimi

Önce tek satır sonuç: `GEÇTİ` / `SORUN VAR (n)`. Sonra tablo:

| # | Durum (✅/❌/⚠️) | Kanıt (dosya:yer) | Düzeltme |

En sonda: kullanıcının sözlü savunmada bu bölüm için söyleyebileceği **3 madde**
(raporda kendi cümleleriyle yazması için; hazır paragraf değil, madde).

Hiçbir düzeltmeyi kullanıcı onaylamadan uygulama.
