# CLAUDE.md

BMM4111 Makine Öğrenmesi dönem ödevi: tek veri kümesi üzerinde sınıflandırma, regresyon ve kümeleme.
Ödev metninin özeti ve takvim: `docs/ROADMAP.md`. Kararlar: `docs/decisions.md`.
**Son teslim: 20 Aralık 2026.** Kod 13 Aralık'ta bitmiş olmalı.

## Dil
- Kullanıcıyla Türkçe konuş. Notebook markdown hücreleri ve kod yorumları Türkçe; değişken/fonksiyon adları İngilizce.

## Değişmez kurallar (ödevin notlandırdığı şeyler)
1. **Sızıntı yok.** Her `fit` yalnız eğitim verisinde. İmputer, encoder, scaler daima
   `mltp.preprocessing.make_pipeline` ile modelle aynı `Pipeline` içinde. Pipeline dışında
   `fit_transform` yazma; test verisine `fit` asla çağrılmaz.
2. **Tek bölme.** Eğitim/test bölmesi bir kez yapılır, indeksler `data/processed/split.json`
   dosyasına yazılır; üç görev de bu dosyayı okur. Stratify sınıflandırma hedefine göre **ve grup = `task_group`** (`suite/user_task_id`): aynı görev
   eğitim ve testte birlikte bulunmaz (karar günlüğü, 6 Aralık).
3. **Hedefler X'te yok.** Sınıflandırma hedefi, regresyon hedefi ve onlardan türeyen her sütun
   üç görevin hiçbirinin X'inde bulunmaz. Kümelemede ikisi de çıkarılır.
4. **Test kümesi son ana kadar kapalı.** Model ve hiperparametre seçimi yalnız eğitim kümesinde
   çapraz doğrulama ile (`StratifiedGroupKFold` / `GroupKFold`, grup = `task_group`, `CV_FOLDS`). Test yalnız seçilen modelin
   son değerlendirmesinde bir kez kullanılır.
5. **Seed.** Tüm rastgelelik `mltp.config.SEED`; her notebook başta `set_seed()` çağırır,
   her modele `random_state=SEED` verilir.
6. **Baseline her zaman var.** `DummyClassifier(most_frequent)`, `DummyRegressor(mean)`.
7. **ANN zorunlu.** Sınıflandırmada en az bir `MLPClassifier` ve en az bir hiperparametre/mimari denemesi.
8. Sabit değerler, yollar `mltp.config` içinden gelir; notebook'ta sabit yol yazılmaz.

## Rapor ve akademik dürüstlük
- Rapor **el yazısıyla, öğrencinin kendi cümleleriyle** yazılır. Rapora kopyalanacak hazır
  paragraf/metin üretme. Yardım şekli: kavramı açıkla, sonuçları yorumlamasına soru sorarak
  yardım et, madde madde not çıkar, `docs/decisions.md`'yi güncelle.
- **Rapor notlarını Claude tutar.** Her görev adımı bittiğinde (EDA bulgusu, model sonucu,
  karar, grafik) `docs/rapor-notlari.md` dosyasının ilgili bölümünü kullanıcı istemeden güncelle:
  kısa maddeler halinde sayılar, gözlemler, kararların "neden"i, grafik dosya adları ve
  "kendine sor" soruları. Paragraf ya da kullanıcının ağzından yazılmış cümle değil; kullanıcı
  bunları kendi cümleleriyle rapora çevirir. Bir gerekçeyi veya yorumu bilmiyorsan uydurma,
  kullanıcıya sor ve cevabını madde olarak ekle.
- Kullanıcı her adımı sözlü savunabilmeli: önemli bir kod adımında "neden" sorusunun cevabını
  kısa bir markdown hücresiyle notebook'a koy.

## Notebook düzeni
- Sıra: `01_eda` → `02_classification` → `03_regression` → `04_clustering`.
- İlk hücre Colab kurulum hücresidir (README'deki); ikinci hücre importlar + `set_seed()`.
- Çıktılar notebook'ta **kalsın** (GitHub'da değerlendirici görebilsin); commit öncesi "Restart & Run all".
- Grafikler `save_fig()` ile `reports/figures/`'a, metrik tabloları `save_json()` ile `results/`'a.
- Grafiklerde eksen başlıkları ve başlık Türkçe, okunaklı; renk körü dostu palet.

## Komutlar
- Kurulum: `uv sync`
- Test: `uv run pytest`
- Lint: `uv run ruff check src tests`
- Notebook'ları baştan çalıştırma: `uv run jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb`

## Git
- Ham veri (`data/raw`) ve model dosyaları commit edilmez.
- Küçük, anlamlı commitler; mesajlar Türkçe olabilir.
