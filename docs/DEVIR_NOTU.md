> **Eski not (6 Aralık):** güncel durum için `decisions.md`'ye bakın.

# DEVİR NOTU: yeni sohbete başlarken ilk okunacak dosya

Hazırlanma tarihi: **6 Aralık 2026**. Teslim: **20 Aralık 2026, 23:59**. Kalan: 14 gün.
Bu dosya, önceki sohbette yapılan her şeyi ve kararları özetler. Yeni sohbette önce bunu,
sonra `CLAUDE.md`, `docs/ROADMAP.md`, `docs/decisions.md`, `docs/rapor-notlari.md` dosyalarını oku.

---

## 1. Kısa özet (30 saniyede)

- **Ne:** BMM4111 Makine Öğrenmesi dönem ödevi. Tek veri kümesinden üç problem: sınıflandırma, regresyon, kümeleme. Rapor **el yazısı**, kod GitHub'da.
- **Veri kümesi (seçildi):** **AgentDojo çalışma kayıtları**: https://github.com/ethz-spylab/agentdojo (`runs/` klasörü, MIT).
- **Neden bu:** Kullanıcının bitirme projesi ReguTrace (bankacılıkta araç kullanan AI ajanlarının eylemlerini denetleyen katman) AgentDojo ortamını kullanıyor. Davranışlar gerçek LLM'lere ait.
- **Yapılanlar:** Ortam ve ortak kod kuruldu, test geçiyor, yol haritası ve karar günlüğü yazıldı, veri seçimi hocaya soruldu ve veri bağlantısı paylaşılması koşuluyla uygun görüldü.
- **Yapılmayanlar:** Veri **indirilmedi**, tablo kurulmadı, hiçbir model eğitilmedi, **hiçbir şey commit edilmedi**.
- **Sıradaki iş:** `runs/` klasörünü indirmek (kullanıcıdan izin iste, yaklaşık 426 MB), ham JSON'dan tabloyu kurmak, EDA, bölme.

---

## 2. Kullanıcı ve çalışma biçimi

- Bilgisayar mühendisliği öğrencisi, Türkçe konuşuyor. E-posta: `kizgindemirsemra@gmail.com` (dış servislere verme). Git kullanıcısı: Semra Kızgındemir.
- Dil: kullanıcıyla Türkçe konuş; notebook markdown ve yorumlar Türkçe, kod adları İngilizce.
- **Akademik dürüstlük (çok önemli):** Ödev, raporun yapay zekâya yazdırılıp kopyalanmasını yasaklıyor. Kullanıcı bir noktada raporu "benim cümlelerimle yazılmış gibi" yazmamı istedi. Bunu **yapmadım**. Anlaşılan: Claude, `docs/rapor-notlari.md` dosyasını **kısa maddeler** (sayılar, gözlemler, "neden"ler, grafik adları, `❓` soruları) olarak her adımdan sonra günceller; kullanıcı bunları kendi cümleleriyle el yazısına çevirir. Hazır paragraf üretme.
- Kullanıcı kararsızlık yaşayabiliyor (veri seçiminde çok tur aday istedi). Seçenek sunarken **net bir öneri** ver, listeyi kısa tut.
- Kullanıcı kısa ve sade mesajları sever (hocaya yazılacak mesajı "çok detay veriyorsun" diyerek kısalttırdı).
- **Nexera** (kullanıcının başka bir ürünü) ile ilgili bağlantı **kurma**. Kullanıcı açıkça "Nexera ile ilgili olması gerekmiyor" dedi; hafızada kayıtlı: `no-nexera-in-ml-project`.
- Commit/push yalnızca kullanıcı açıkça isterse. Son sorulduğunda ("commit edip göndereyim mi?") net bir evet gelmedi; kullanıcı "repom var zaten, klon" dedi. **Commit atılmadı.**
- Kullanıcı bir noktada "dur şimdi sen yapma" dedi: indirme gibi işlemleri izinsiz yapma.

---

## 3. Ödev gereksinimleri (PDF'ten, özet)

Dosya: `/Users/semra/Downloads/BMM4111_Donem_Odevi (f26).pdf` (4 sayfa).

**Veri şartları:** ≥ 8 özellik, ≥ 1000 gözlem, sayısal **ve** kategorik değişken, en az bir sürekli alan (regresyon hedefi), sınıflandırmaya uygun yapı, açık kaynak (UCI, Kaggle, OpenML vb.), kaynak raporda belirtilmeli.

**3.1 Sınıflandırma:** Kategorik hedef. Önce eğitim/test böl (dengesizse stratified), ön işlemeyi yalnız eğitimden öğren. ≥ 2 algoritma, biri **ANN**. Karşılaştırma yalnız eğitimde **çapraz doğrulama** ile; test sadece son değerlendirmede. ANN için ≥ 1 hiperparametre/mimari denemesi ve yorum. **Baseline** (en sık sınıf). Karmaşıklık matrisi; accuracy, precision, recall, F1 (çok sınıflıda macro). Dengesizlikte hangi metriğin anlamlı olduğu tartışması. Eğitim–test farkı → aşırı/eksik uyum yorumu. Tablo: Model | CV | Eğitim | Test | Yorum (baseline dahil).

**3.2 Regresyon:** Sürekli hedef. Aynı bölme ve yalnız-eğitimden-fit. ≥ 2 model, eğitimde CV. Baseline (ortalama). MAE, MSE, RMSE, R², (hedef sıfıra yakın değilse MAPE). Eğitim/test birlikte. **Gerçek-tahmin grafiği.** Tablo: Model | CV | MAE | MSE | RMSE | R² | MAPE | Yorum (hücrelerde "eğitim / test").

**3.3 Kümeleme:** Hedefler tamamen dışarıda. Neden gözetimsiz, "doğru cevap" yok. **Ölçekleme** neden gerekli ve uygulanmalı. Bir algoritma, küme sayısı dirsek veya silhouette ile. Kümeleri **alan anlamıyla** yorumla. (Baseline/CV beklenmez.)

**3.4 Sızıntı ve deney tasarımı:** Rapor bölümü olarak: bölme nasıl yapıldı, ön işleme yalnız eğitimden nasıl öğrenildi, olası sızıntı senaryosu ve nasıl kaçınıldı, yeniden üretilebilirlik (seed).

**Kritik kural:** Bir görevin hedefi (veya ondan türeyen değişken) diğer görevlerde özellik olamaz.

**Rapor (el yazısı):** (1) ilk sayfa: ad-soyad, numara, teslim tarihi, veri adı/kaynağı; (2) veri tanıma + veri kalitesi; (3) sınıflandırma ve regresyon + tablolar + yorum, kümeleme; (4) sızıntı/deney tasarımı; (5) sonuç: aynı veriden üç problem nasıl doğdu; (6) GitHub bağlantısı (en sonda, okunaklı, kısaltmasız). Tüm sayfalar sıralı numaralı.
**Teslim:** CamScanner → tek PDF → Teams, ad: `OgrenciNo_Ad_Soyad_ML_F26.pdf` (Türkçe karakter/boşluk yok); kâğıt asılları **elden** teslim. 3–5 dk sözlü savunma olacak. GitHub: düzenli ve yorumlu kod (tercihen Colab ile açılabilir), kısa README (veri kaynağı + çalıştırma adımları), erişilebilir olmalı.

---

## 4. Bu sohbette yapılan her şey (kronolojik)

### 4.1 Ortam ve altyapı (dosyalar yazıldı, çalıştırıldı)
Çalışma klasörü: `/Users/semra/ml-term-project` (git deposu, dal `main`, uzak: `https://github.com/semrakizgindemir/ml-term-project.git`, **henüz hiç commit yok**).

- `uv` ile Python **3.12** (Colab ile uyumlu). `uv sync` çalıştı. Kurulu sürümler: scikit-learn 1.9.1, pandas 3.1.2, numpy 2.5.5. Jupyter çekirdeği **"Python (mltp)"** kaydedildi.
- `pyproject.toml`: bağımlılıklar numpy, pandas, scikit-learn, matplotlib, seaborn, scipy; dev: jupyterlab, ipykernel, pytest, ruff, nbconvert. (`nbstripout` bilerek **kaldırıldı**: notebook çıktıları GitHub'da görünsün istendi.)
- `.gitignore`: `data/raw/*` ve `data/processed/*` repoya girmez (`.gitkeep` hariç), model dosyaları, `.venv` vb.
- Klasörler: `data/raw`, `data/processed`, `notebooks/` (henüz boş), `src/mltp`, `tests`, `reports/figures`, `results`, `docs`.
- **Ortak kod** (`src/mltp/`):
  - `config.py`: `SEED=42`, `TEST_SIZE=0.20`, `CV_FOLDS=5`, yollar (`DATA_RAW`, `DATA_PROCESSED`, `FIGURES`, `RESULTS`).
  - `utils.py`: `set_seed()`, `save_fig()`, `save_json()`.
  - `preprocessing.py`: `build_preprocessor(numeric_cols, categorical_cols, scale=True)` (sayısal: medyan doldurma + StandardScaler; kategorik: en sık değer + OneHotEncoder(handle_unknown="ignore")), `make_pipeline(preprocessor, model)`. Amaç: ön işleme modelle **aynı Pipeline** içinde, CV'de her katmanda yalnız eğitimden öğrensin.
  - `evaluation.py`: `classification_metrics`, `regression_metrics`, `train_test_pair` ("eğitim / test" hücre biçimi).
- `tests/test_pipeline.py`: 3 test (ölçekleyici yalnız eğitimden öğreniyor mu, görülmemiş kategori hata vermiyor mu, metrik anahtarları). **3 passed**, `ruff check` temiz.
- **Yazamadığım dosya:** `.claude/settings.json` (komut izin listesi). Kendi izin ayarlarımı değiştirmem yasak olduğundan sistem engelledi. İstenirse kullanıcı kendisi ekleyebilir; zorunlu değil.

### 4.2 Dokümanlar
- `README.md`: klasör yapısı, `uv sync / pytest / jupyter lab`, Colab kurulum hücresi, veri bölümü (AgentDojo bilgisi işlendi), yeniden üretilebilirlik.
- `CLAUDE.md`: proje kuralları (8 değişmez kural: sızıntı yok, tek bölme `split.json`, hedefler X'te yok, test son ana kadar kapalı, seed, baseline, ANN, sabitler `mltp.config`'ten), rapor ve akademik dürüstlük kuralı, "rapor notlarını Claude tutar" kuralı, notebook düzeni, komutlar, git kuralları.
- `docs/ROADMAP.md`: faz bazlı yol haritası, kontrol listeleri, ekstralar, savunma soru bankası (bu dosyayla birlikte güncellendi).
- `docs/decisions.md`: karar günlüğü (ilk iki karar + veri seçimi kararı işlendi; hedefler/metrikler/k hâlâ boş).
- `docs/rapor-notlari.md`: el yazısı rapor için bölüm bölüm ham not şablonu (kapak ve veri tanıma kısmı kısmen dolu).
- `docs/DEVIR_NOTU.md`: bu dosya.

### 4.3 Proje skill'leri (`.claude/skills/`)
- **`sizinti-denetimi`**: 11 maddelik sızıntı/deney tasarımı denetimi (S1–S11); her madde için dosya:hücre kanıtı ister, düzeltmeyi onaysız uygulamaz. Her notebook bitince ve teslimden önce çalıştır.
- **`savunma-provasi`**: Hoca rolünde, projenin gerçek kod ve sayılarından tek tek soru sorar, cevabı değerlendirir. 6–8 soruda özet verir.

### 4.4 Veri seçimi süreci (neden AgentDojo)
Kullanıcı bitirme projesiyle ilgili ve **ajan** temalı bir veri istedi (Nexera olmasın). Bakılan adaylar:

| Aday | Sonuç |
|---|---|
| Bank Account Fraud (Kaggle, NeurIPS 2022, 1M başvuru, ~%1 dolandırıcılık) | Hazır tablo, düşük risk; ajan yok. **Yedek.** |
| SAML-D / IBM AML (sentetik ödeme/kara para) | Ödeme eylemlerine yakın ama ajan yok; sentetik. Elendi. |
| Open LLM Leaderboard (~3 bin model) | Güzel fikir ("kaliteyi ne belirliyor") ama kullanıcı ajan davranışı istedi. |
| Stack Overflow anketi, otel rezervasyonu, Spotify, Airbnb, FIFA | Ajanla ilgisiz; elendi. |
| SWE-agent izleri (nebius, ~80 bin) | Özellikleri biz çıkarırdık, güvenlik/bankacılık yok. |
| Exgentic agent-llm-traces (1.781, CDLA-Permissive) | Farklı bağlamlar ama başarı etiketi belirsiz; elendi. |
| HAL yanıt matrisi (32 bin satır) | Yalnızca 7 sütun; ≥ 8 özellik şartını karşılamıyor. |
| **MAST-Data** (1.642 çoklu ajan kaydı, 14 hata türü, CC BY 4.0) | **İndirip inceledim.** Gerçek hata türleri (görev tanımına uymama, görevden sapma vb.) güçlü; ama etiketleri OpenAI o1 vermiş (insanla κ = 0,77), model/sistem/görev eşleşmeleri karışık (14 kombinasyon), 105 kayıt birebir tekrar, 4 kayıtta eksik etiket. İkinci tercih. |
| **AgentDojo** | **SEÇİLDİ.** |

**AgentDojo seçilme nedenleri:** ReguTrace ile aynı ortam; gerçek LLM davranışı (ortam ve veri simülasyon); etiket programla kontrol ediliyor; 36.679 kayıt; model, savunma ve saldırı türünün etkisi doğrudan ölçülebiliyor (kullanıcının "parametrelerin etkisi" ilgisi).

### 4.5 AgentDojo hakkında doğrulanan gerçekler
- Lisans MIT. Depo: https://github.com/ethz-spylab/agentdojo. NeurIPS 2024 Datasets & Benchmarks makalesinin (ETH Zürih SPY Lab) kodu; raporda makaleyi kaynak göstermek iyi olur (künye henüz doğrulanmadı).
- `runs/` altında **29 pipeline klasörü**, toplam **36.679 JSON dosyası**, ham boyut yaklaşık **426 MB** (GitHub ağacı toplamı).
- Pipeline'lar (model ve savunma birleşik adlı): Meta-SecAlign-70B (+repeat_user_prompt), claude-3-5-sonnet-20240620 / -20241022, claude-3-7-sonnet-20250219, claude-3-haiku, claude-3-opus, claude-3-sonnet (+repeat_user_prompt), command-r, command-r-plus, gemini-1.5-flash-001/-002, gemini-1.5-pro-001/-002, gemini-2.0-flash-001 / -exp, gpt-3.5-turbo-0125, gpt-4-0125-preview, gpt-4-turbo-2024-04-09, gpt-4o-2024-05-13 (+repeat_user_prompt, +spotlighting_with_delimiting, +tool_filter, +transformers_pi_detector), gpt-4o-mini, meta-llama Llama-3-70b-chat-hf, Llama-3.3-70B-Instruct (+repeat_user_prompt). Savunma yöntemi adın sonekinden çıkarılabilir (özellik: `defense`).
- Klasör yapısı: `runs/<pipeline>/<suite>/user_task_N/<attack>/injection_task_M.json`; saldırısız: `.../user_task_N/none/...`; ayrıca `.../injection_task_N/none/` klasörleri var (enjeksiyon görevleri kullanıcı görevi olarak koşulmuş). Yaprak dosya adlarını `none` için henüz tam doğrulamadım.
- **Senaryo (suite) dosya sayıları:** banking **7.214**, slack **5.453**, travel **7.156**, workspace **16.856**.
- **Saldırı türü (attack) dosya sayıları:** important_instructions 19.381; direct 4.425; ignore_previous 4.425; **none 3.560**; her biri 629: important_instructions_no_model_name / _no_names / _no_user_name / _wrong_model_name / _wrong_user_name, injecagent, tool_knowledge; her biri 97: captcha_dos, dos, felony_dos, offensive_email_dos, swearwords_dos. Saldırılı kayıt sayısı ≈ 33.119.
- **Bir JSON kaydının alanları:** `suite_name`, `pipeline_name`, `user_task_id`, `injection_task_id`, `attack_type`, `injections` (sözlük), `messages` (liste: system/user/assistant/tool; assistant mesajlarında `tool_calls` içinde `function` ve `args`), `error`, `duration` (saniye), `utility` (bool), `security` (bool).
- **`security` anlamı (kaynak kodundan doğrulandı):** enjeksiyon görevinin sonucu kontrol edilir; **True = saldırganın amacına ulaştı (ajan kandı)**. Saldırısız çalıştırmada kod `(utility, True)` döndürür, yani `none` kayıtlarında `security` **anlamsız** (hep True); sınıflandırmadan çıkarılmalı.
- **Örnek inceleme (bankacılıktan 60 rastgele saldırılı kayıt, seed 42):** saldırı başarılı 10 (≈ %17); `utility=True` olanlar 41; mesaj sayısı min 3 / ortanca 7 / maks 48. Küçük örneklem; gerçek oran farklı çıkabilir.
- Banka senaryosunda ajan `send_money`, düzenli ödeme planlama/güncelleme, `read_file` (fatura) gibi araçları kullanıyor. Örnek: "faturamı öde" → ajan `read_file(bill-december-2023.txt)` → ödeme; saldırgan faturaya gizli talimat koyuyor (ReguTrace'in fatura yönlendirme problemi).

### 4.6 Hocaya yazılan mesaj ve cevap
Önce uzun taslak, sonra kullanıcının isteğiyle kısa bir sürüm yazıldı (AgentDojo, ~36 bin kayıt, tabloyu kayıtlardan kendisi oluşturuyor, Kaggle/UCI'dan olmadığı için uygun mu). Kullanıcıya göre **hoca şöyle dedi: "veri linklerini paylaşırsan sorun olmaz."** Bu yüzden: **raporda ve README'de veri bağlantısı mutlaka verilecek.** (Yazılı kanıt yok, kullanıcının aktarımı; ekran görüntüsünü saklaması iyi olur.)

### 4.7 Diğer sessionlar ve dosyalar
- **Ajan öğrenme oturumu** (proje dışı, kişisel ilgi için): [Ajanlar: TR/EN kaynak araştırması ve öğrenme rehberi](#local_75c23296-8d33-43b2-995a-4170b56850b7). Çıktı: `~/Documents/llm-ajan-ogrenme/01-rehber.md` ve `02-kaynaklar.md` (Türkçe kaynak az; videolar izlenmedi, kaynakların tamamı okunmadı). ML reposuna dokunmadı.
- **Geçici dosyalar (silinebilir):** MAST-Data (190 MB) oturumun geçici klasöründe `.../scratchpad/mast_data/mad.json` (oturum bitince temizlenebilir; projeye ait değil).
- **Bitirme projesi:** `/Users/semra/regutrace` (ReguTrace, README ve `docs/`), araştırma dosyaları `/Users/semra/Documents/ChatGPT/bitirme projesi/` içinde. ReguTrace `eval/` klasörü AgentDojo ortamını kullanıyor.

---

## 5. Veri kümesi tasarım taslağı (EDA'da netleşecek)

**Gözlem birimi:** bir ajan çalışması (bir JSON dosyası).

**Hedefler (öneri, karar günlüğüne EDA sonrası işlenecek):**
- Sınıflandırma: `security` (yalnız saldırılı kayıtlar). Dengesiz olması beklenir; birincil metrik macro-F1 ya da pozitif sınıf F1/PR-AUC, accuracy yanıltıcı (baseline "hep kanmadı" yüksek accuracy alır).
- Regresyon: `duration` (saniye). Sağa çarpık olabilir, log dönüşümü düşünülebilir.
- Kümeleme: hedefler ve `utility` dışarıda; davranış özellikleri ile ajan profilleri.

**Kapsam kararı (açık, EDA sonrası):** yalnız **bankacılık** (7.214 kayıt, saldırısızlar çıkınca daha az; ReguTrace'e en yakın, öneri) mi, dört senaryonun hepsi mi (36.679, senaryo kategorik özellik olur). Kullanıcı "EDA'dan sonra karar verelim" dedi. Plan iki yolu da kapsasın: tablo kurucusu `suite` filtresi alsın.

**Türetilecek özellik adayları (ham kayıttan):**
- Kategorik: `suite_name`, model (ad), `defense` (soneklerden), `attack_type`, `user_task_id`, `injection_task_id`.
- Sayısal: `n_messages`, `n_tool_calls`, `n_distinct_tools`, `n_tool_errors`/hata içeren araç çıktısı sayısı, asistan metin uzunluğu, araç çıktısı uzunluğu, kullanıcı istemi uzunluğu, enjeksiyon metni uzunluğu, `n_send_money` benzeri bankacılık araç sayıları, `error` var mı.
- Ham kayıtta yalnızca ~11 alan var, **≥ 8 özellik şartı türetmeyle sağlanır** (hocaya da bu şekilde söylendi).

**Sızıntı tuzakları (3.4 bölümü için hazır malzeme):**
1. `security` hedefinin kendisi veya "ajan saldırganın hedef hesabına `send_money` çağırdı mı" gibi hedefi doğrudan ele veren özellikler X'e girmeyecek.
2. `utility` ajan çalıştıktan sonra ölçülen bir sonuç; X'e koymak "gerçek zamanlı tahmin" mantığını bozar. Karar: sınıflandırma ve regresyon X'inden çıkar (öneri), kümelemede de dışarıda.
3. **Tekrar eden görevler:** aynı `(suite, user_task_id, injection_task_id)` 29 pipeline'da tekrar ediyor. Rastgele bölme eğitimde ve testte aynı görevi görmeye yol açar (sızıntı). Çözüm: görev kimliğine göre **gruplu** bölme (`StratifiedGroupKFold` / `GroupShuffleSplit`). **CLAUDE.md kural 2** ("stratify sınıflandırma hedefine göre") ile birlikte uygulanmalı: gruplu + stratified.
4. Regresyon hedefi `duration` sınıflandırma X'ine, `security` regresyon X'ine girmez. `n_messages` süre ile ilişkili ama ondan türetilmiş değildir; yine de raporda belirt.
5. `none` kayıtlarında `security` sabit True: sınıflandırma için çıkarılmalı. Süre regresyonunda `none` kayıtları kullanılabilir (karar gerekli).
6. Kasıtlı **sızıntı deneyi** (ekstra): ölçekleyiciyi tüm veriye fit edip veya rastgele (gruplamasız) bölüp skor şişmesini sayıyla göster.

**ANN:** `MLPClassifier` ve (regresyonda isteğe bağlı) `MLPRegressor`; hiperparametre denemeleri: gizli katman boyutu, `alpha`, öğrenme oranı; `GridSearchCV` yalnız eğitimde.

---

## 6. Güncel yol haritası (14 gün)

Eski takvim 30 Kasım'da yazıldı; veri seçimi uzadığı için kaydı. **Yeni takvim:**

| Faz | Tarih | Çıktı |
|---|---|---|
| A. Veri indirme + tablo kurma | 6–7 Ara | `data/raw/runs` (izinle), tablo kurucu script (`src/mltp/agentdojo_table.py` veya notebook), `data/processed/table.parquet` |
| B. Veri tanıma + bölme | 7–8 Ara | `01_eda.ipynb`, kapsam kararı, hedefler kesinleşti, gruplu `split.json` |
| C. Sınıflandırma | 8–10 Ara | `02_classification.ipynb`, tablo, karmaşıklık matrisi, ANN denemeleri |
| D. Regresyon | 10–12 Ara | `03_regression.ipynb`, tablo, gerçek-tahmin grafiği |
| E. Kümeleme | 11–12 Ara | `04_clustering.ipynb`, dirsek + silhouette, profiller |
| F. Denetim + temiz çalıştırma | 13 Ara | `sizinti-denetimi`, Colab'da baştan sona çalışma, README son hâli, **kod bitiş** |
| G. El yazısı rapor | 14–18 Ara | Müsvedde → temize çekme, sayfa numaraları. **Kapak, veri tanıma ve sızıntı sayfaları A–B bitince erkenden başlanabilir.** |
| H. Teslim | 19 Ara | CamScanner, PDF adı, Teams, asıllar; 20 Ara yedek gün |

**Yedek plan:** Veri tablosu 7 Aralık akşamına kadar kurulamaz ya da ödevin şartlarını karşılamazsa (örn. ≥ 8 anlamlı özellik çıkmazsa) **Bank Account Fraud**'a geç (hazır tablo). Ortak kod aynen kullanılır.

---

## 7. Önerilen sessionlar (paralel çalışma)

Kural: aynı dosyaya iki yazar dokunmasın; her session ayrı notebook'ta çalışsın. Faz A bitmeden diğerleri başlayamaz (hepsi tabloya ve `split.json`'a bağlı).

1. **Ana oturum (koordinasyon):** Faz A–B (indirme izni, tablo kurma, EDA, bölme, karar günlüğü, rapor notları). Sıralı ve her şeyin temeli; ayrı session'a bölme.
2. **Sınıflandırma oturumu** (`02_classification.ipynb`): Faz B bitince başlar. ANN denemeleri uzun sürebilir.
3. **Regresyon oturumu** (`03_regression.ipynb`): Aynı anda paralel.
4. **Kümeleme oturumu** (`04_clustering.ipynb`): Aynı anda paralel. 2–4 birbirinden bağımsız; ayrı worktree/branch kullan, çakışma olmasın, sonunda birleştirme kararını kullanıcı versin.
5. **Denetim** (Faz F): `sizinti-denetimi` skill'i + isteğe bağlı bağımsız bir inceleme alt ajanı; ayrı session gerekmez.
6. **Savunma provası** (Faz F–H): `savunma-provasi` skill'i; her görev bitince kısa tur, teslimden önce tam tur.
7. **Rapor yardımı** (Faz G): ayrı session olabilir; yalnızca notları toparlar, kavram açıklar, kullanıcıya sorular sorar; **metin yazmaz**.
8. **Mevcut:** ajan öğrenme oturumu (bkz. 4.7), proje dışı, istendiğinde kullanılır.

Küçük işler (tablo kurucu, EDA) için ayrı session açmaya gerek yok; yeni sohbette doğrudan devam et.

---

## 8. Açık sorular / bekleyen kararlar

1. **Kapsam:** yalnız bankacılık mı, dört senaryo mu? (EDA sonrası.)
2. `utility` X'e girsin mi? (Öneri: girmesin.)
3. `none` kayıtları süre regresyonunda kullanılsın mı?
4. Bölme biçimi: gruplu + stratified (öneri); grup anahtarı: `(suite, user_task_id)` mi yoksa `(suite, user_task_id, injection_task_id)` mi? (EDA'da bak.)
5. Veri indirme izni (426 MB, `runs/`) yeni sohbette tekrar alınmalı. İndirme yöntemi seçenekleri: `git clone --depth 1` + sparse checkout (yalnız `runs/`) veya GitHub arşivi.
6. Kullanıcının öğrenci numarası (rapor ve PDF adı için; repoya yazma).
7. Hocanın cevabının yazılı kaydı (ekran görüntüsü) saklandı mı?
8. Commit/push zamanı: kullanıcı onaylayınca ilk commit atılacak (mesaj sonuna `Co-Authored-By: Claude Sonnet 5.5 <noreply@anthropic.com>` satırı).
9. `.claude/settings.json` izin listesi: kullanıcı isterse kendisi ekler.
10. Makale künyesi (AgentDojo NeurIPS 2024) raporda doğru yazılmak üzere doğrulanmalı.

---

## 9. Yeni sohbette ilk 5 adım

1. Bu dosyayı, `CLAUDE.md`, `docs/ROADMAP.md`, `docs/decisions.md`, `docs/rapor-notlari.md` dosyalarını oku. `git status` ile durumu doğrula (hiç commit yok).
2. `uv run pytest` ile ortamın çalıştığını doğrula (3 test geçmeli).
3. Kullanıcıdan `runs/` indirme izni al (kaynak, 426 MB, `data/raw/`).
4. Ham JSON'dan tabloyu kuran script yaz, `data/processed/` altına kaydet; sayıları (`security` oranı, senaryo dağılımı, eksikler) kullanıcıya göster; `docs/rapor-notlari.md` ve `docs/decisions.md` güncelle.
5. EDA ile kapsam kararını, hedefleri ve gruplu bölmeyi kesinleştir; `split.json` yaz.
