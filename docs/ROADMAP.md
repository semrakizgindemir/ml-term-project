# Yol Haritası: Sıfırdan Teslime

**Son teslim: 20 Aralık 2026, 23:59** (bugün 30 Kasım → 20 gün)
Teslim = el yazısı rapor (CamScanner PDF → Teams) + kâğıt asılları elden + GitHub reposu + 3–5 dk sözlü savunma.

> En kritik gerçek: **el yazısı rapor en az 4–5 gün sürer.** Kod 13 Aralık'ta bitmiş olmalı.

---

## Takvim

> **Güncelleme (6 Aralık):** Veri seçimi uzadığı için takvim kaydı. Veri: **AgentDojo çalışma kayıtları**
> (seçildi). Ayrıntılı durum ve kararlar: [`DEVIR_NOTU.md`](DEVIR_NOTU.md).

| Faz | Tarih | Çıktı | Bitti mi? |
|-----|-------|-------|-----------|
| 0. Ortam + veri seçimi | 30 Kas – 6 Ara | Repo iskeleti ✅, ortak kod ✅, veri seçildi ✅ (AgentDojo), hoca onayı ✅ | ✅ |
| A. Veri indirme + tablo kurma | 6 – 7 Ara | `runs/` indirildi (izinle, ~426 MB), ham JSON → tablo, `data/processed/` | ☐ |
| B. Veri tanıma (EDA) + bölme | 7 – 8 Ara | `01_eda.ipynb`, kapsam kararı (bankacılık / hepsi), hedefler, gruplu `split.json` | ☐ |
| C. Sınıflandırma | 8 – 10 Ara | `02_classification.ipynb`, tablo + karmaşıklık matrisi, ANN denemeleri | ☐ |
| D. Regresyon | 10 – 12 Ara | `03_regression.ipynb`, tablo + gerçek-tahmin grafiği | ☐ |
| E. Kümeleme | 11 – 12 Ara | `04_clustering.ipynb`, dirsek + silhouette, küme profilleri | ☐ |
| F. Denetim + temiz çalıştırma | 13 Ara | Sızıntı denetimi, Colab'da baştan sona çalışma, README final. **Kod bitiş.** | ☐ |
| G. El yazısı rapor | 14 – 18 Ara | Müsvedde → temize çekme, sayfa numaraları (kapak/veri tanıma/sızıntı sayfaları erken başlanabilir) | ☐ |
| H. Teslim + savunma provası | 19 Ara | PDF yüklendi, asıllar hazır; 20 Ara yedek gün | ☐ |

**Yedek plan:** Tablo 7 Aralık akşamına kadar kurulamaz ya da şartlar (≥ 8 anlamlı özellik) sağlanmazsa
Bank Account Fraud (Kaggle) ile devam; ortak kod aynen kullanılır.

---

## Faz 0: Veri kümesi seçimi (en önemli karar)

Ödevin koşulları: ≥ 8 özellik, ≥ 1000 gözlem, sayısal **ve** kategorik değişken,
sürekli bir regresyon hedefi, sınıflandırmaya uygun bir hedef, açık kaynak.

**Gizli koşul (çoğu kişi kaçırır):** Bir görevin hedefi diğer görevde özellik olamaz.
Yani iki hedef de (ve onlardan türeyen her şey) **tüm görevlerin X'inden** çıkarılacak.
Bu yüzden iki hedefi birbirinden **bağımsız anlamı olan** iki farklı sütun seçmek en temizi;
aynı sütunu hem regresyon hedefi hem eşikleyip sınıf hedefi yapmak zayıf görünür.

Seçim kontrol listesi:
- [ ] İki ayrı, doğal hedef var mı? (biri kategorik, biri sürekli)
- [ ] Hedefler çıkarıldıktan sonra hâlâ ≥ 8 anlamlı özellik kalıyor mu?
- [ ] Gerçek veri kalitesi sorunu var mı? (eksik / aykırı / tutarsız; raporda anlatacak bir şey olsun)
- [ ] Sınıf hedefi biraz dengesiz mi? (metrik tartışması için iyi malzeme)
- [ ] Alan bilgisi anlaşılır mı? (kümeleri "alan anlamıyla" yorumlayabilmelisin)
- [ ] Çok popüler/hazır çözümü bol değil mi? (sözlü savunmada kendi işin olduğu belli olsun)

Faz 0'ın sonunda README'ye veri adı, bağlantısı, lisansı ve indirme adımı yazılır,
`docs/decisions.md` doldurulmaya başlanır.

## Faz 1: Veri tanıma (`01_eda.ipynb`)

- Boyut, sütun tipleri, hangi sütun sayısal / kategorik (sayı ile kodlanmış kategorikler dikkat!).
- Eksik değer tablosu, aykırı değerler (IQR / kutu grafiği), tutarsızlıklar (negatif yaş, 0 boyut, yinelenen satır).
- Hedeflerin dağılımı: sınıf oranları, regresyon hedefinin çarpıklığı (log dönüşümü gerekir mi?).
- **Hedefle aşırı ilişkili sütun avı**: hedefin kendisinin başka bir kopyası olan sütun (sızıntı kaynağı) var mı?
- **Bölmeyi bir kez yap ve kaydet**: `train_test_split(stratify=y_cls, random_state=SEED)` →
  indeksleri `data/processed/split.json`'a yaz. Üç görev de aynı indeksleri kullanır.
- EDA'da yapılan dönüşümler veriye **uygulanmaz**; sadece gözlem. Uygulama pipeline içinde olur.

## Faz 2: Sınıflandırma (`02_classification.ipynb`)

1. Problem tanımı: gözlem nedir, X nedir, y nedir, y neden kategorik.
2. Baseline: `DummyClassifier(strategy="most_frequent")`.
3. Model 1: klasik güçlü bir model (ör. Lojistik Regresyon veya Random Forest).
4. Model 2: **ANN** (`MLPClassifier`). En az bir deneme: gizli katman boyutu, `alpha` (L2), öğrenme oranı.
   `GridSearchCV` yalnız eğitim kümesinde, `StratifiedKFold(5)`.
5. Tablo: Model | CV | Eğitim | Test | Yorum (birincil metrik: dengesizse macro-F1).
6. Karmaşıklık matrisi, accuracy / precision / recall / F1 (macro).
7. Eğitim–test farkı → aşırı/eksik uyum yorumu.

## Faz 3: Regresyon (`03_regression.ipynb`)

1. Aynı bölme, aynı pipeline mantığı.
2. Baseline: `DummyRegressor(strategy="mean")`.
3. Model 1: Ridge / Lineer Regresyon (yorumlanabilir), Model 2: Random Forest / Gradient Boosting veya `MLPRegressor`.
4. MAE, MSE, RMSE, R², (hedef sıfırdan uzaksa) MAPE; hücreler "eğitim / test" biçiminde.
5. Gerçek-tahmin grafiği + artık (residual) grafiği.

## Faz 4: Kümeleme (`04_clustering.ipynb`)

1. İki hedef de çıkarılır; yalnız özellikler.
2. Ölçekleme şart (K-Means Öklid uzaklığı kullanır; büyük ölçekli sütun baskın olur).
3. K-Means, k = 2…10 için dirsek (inertia) **ve** silhouette; k'yı ikisine birlikte bakarak seç.
4. Küme profilleri: her kümenin ortalama özellikleri → alan diliyle isim ver ("genç, düşük gelirli…").
5. PCA ile 2B görselleştirme.

## Faz 5: Sızıntı denetimi + temiz çalıştırma

- [ ] Hiçbir `fit` / `fit_transform` test verisinde çağrılmıyor (ön işleme hep Pipeline içinde).
- [ ] Test kümesi sadece en sonda, seçilen model için bir kez kullanıldı.
- [ ] İki hedef ve türevleri hiçbir X'te yok.
- [ ] Seed her yerde sabit; Colab'da "Restart & Run all" aynı sayıları veriyor.
- [ ] `uv run pytest` yeşil, README çalıştırma adımları güncel, repo **public**.

## Faz 6–7: Rapor ve teslim

- Rapor bölümleri: kapak (ad, no, tarih, veri adı/kaynağı) → veri tanıma → sınıflandırma → regresyon
  → kümeleme → sızıntı ve deney tasarımı → sonuç → GitHub linki (tam URL, kısaltma yok).
- Metni **kendi cümlelerinle** yaz; kaynak `docs/decisions.md` ve notebook çıktıları.
- Önce müsvedde, sonra temize çek; her sayfaya numara.
- Tarama: CamScanner → tek PDF → `OgrenciNo_Ad_Soyad_ML_F26.pdf` (Türkçe karakter yok).
- Teams'e yükle, kâğıt asıllarını elden teslim et.
- Savunma provası: aşağıdaki soruları sesli cevapla.

---

## "Güzel iş" farkı yaratacak ekstralar (zaman kalırsa, öncelik sırasıyla)

1. **Kasıtlı sızıntı deneyi**: ölçekleyiciyi tüm veriye fit edip (veya hedefle türetilmiş bir sütunu X'e koyup)
   skorun nasıl şiştiğini sayıyla göster. 3.4 bölümünü çok güçlendirir.
2. **ANN öğrenme eğrileri**: katman boyutu / `alpha`'ya göre eğitim–doğrulama skoru (`validation_curve`).
3. CV sonuçlarını **ortalama ± standart sapma** olarak raporlamak.
4. Permutation importance: model neye bakıyor?
5. Kümeleme sonrası, kümelerin sınıf hedefiyle örtüşmesine **sadece yorum için** bakmak (kümelemeye girmeden).

## Sözlü savunma soru bankası

- Ölçekleyiciyi neden yalnız eğitimden fit ettin? Test dahil olsaydı ne olurdu?
- Sızıntı bu projede nerede oluşabilirdi? Nasıl engelledin?
- Neden stratified bölme? Neden bu metrik (accuracy değil de F1)?
- Baseline'ın anlamı ne? Modelin ondan ne kadar iyi?
- Eğitim 0.98 test 0.80 olsa ne dersin? ANN'de bunu ne düzeltir?
- Kümelemede neden "doğru cevap" yok? k'yı nasıl seçtin?
- R² negatif çıksa ne demek? MAPE neden bazen kullanılamaz?
