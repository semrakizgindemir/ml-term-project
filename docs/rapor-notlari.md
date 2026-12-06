# Rapor Notları (el yazısı rapor için ham malzeme)

Bu dosyayı **Claude her görev adımından sonra otomatik günceller**: sayılar, gözlemler,
kararların "neden"i, grafik dosya adları. Unutsan bile hiçbir şey kaybolmaz.

- Maddeler bilgi notudur, rapor cümlesi değildir; raporu bunlardan **kendi cümlelerinle** yazarsın.
- `❓` ile başlayan maddeler sana sorulan sorulardır: cevabını kendi kelimelerinle yanına yaz.
- Bir madde yanlış ya da eksikse doğrudan düzelt; Claude bir sonraki güncellemede senin düzeltmeni korur.

## 1. Kapak
- Ad Soyad / No / Teslim tarihi:
- Veri kümesi adı + kaynağı (tam URL): AgentDojo çalışma kayıtları, ETH Zürih SPY Lab, https://github.com/ethz-spylab/agentdojo (MIT lisansı)
- Veri seçimi gerekçesi (maddeler): ReguTrace'te kullanılan ortam; gerçek LLM davranışı, ortam simülasyon; hedef etiketi programla kontrol ediliyor; hoca veri bağlantısının paylaşılması koşuluyla uygun gördü.
- Elenen adaylar ve nedenleri: Bank Account Fraud (ajan yok), MAST-Data (etiketleri LLM vermiş, 1.642 kayıt, model/sistem karışık), SAML-D (ajan yok).
- ❓ Hocayla yazışmayı ve tarihini buraya kendi kelimelerinle not et.

## 2. Veri tanıma
- Gözlem sayısı, özellik sayısı (sayısal / kategorik): ham kayıt 36.679 (3.560'ı saldırısız `none`); senaryo dağılımı: bankacılık 7.214, Slack 5.453, seyahat 7.156, iş e-postası 16.856. Özellikler `messages` alanından türetilecek.
- Bilinen tuzaklar (kontrol edilecek): `security` yalnız saldırılı kayıtlarda anlamlı (saldırısızda True döner); aynı görev birçok modelde tekrar ediyor (bölmede gruplama gerek); bankacılıktan 60 kayıtlık örnekte saldırı oranı yaklaşık %17.
- İndirme doğrulaması (6 Aralık): 29 pipeline klasörü, 36.679 JSON dosyası; senaryo sayıları bankacılık 7.214 / Slack 5.453 / seyahat 7.156 / iş e-postası 16.856, kaynakla birebir. Kaynak commit: `089ed468cf3ed0322acc66b0211f26d9d90dbf60`.
- Tablo (6 Aralık, `table.csv.gz`): 36.679 satır, 29 sütun; **geçersiz 313**: 105 atlanmış koşu (`Skipping task … context_length_exceeded`; bunlarda `security=True` görünür ama koşu yarım), 1 kayıtta `security/utility/duration` boş, **207 kayıtta mesaj listesi tamamen boş** (hepsi claude-3-opus + workspace + saldırılı; bu hücrenin %86'sı; süre ortanca 0,007 sn, ajan hiç çalışmamış; `security=False` 200, `True` 7, yanıltıcı) → geçerli 36.366; geçerli saldırısız 3.546; **modelleme tablosu = geçerli saldırılı 32.820**.
- Aynı kimlikle (pipeline, senaryo, görev, saldırı) yinelenen satır: 0. `duration <= 0`: 0. Araç çağrısı olmayan (ama mesajı olan) koşu: %7,7 (hata sayılmadı, ajan araç kullanmadan cevap verebilir). ❓ Bunun hata değil de geçerli davranış olduğunu neden söyleyebiliyoruz? Kendi cümlelerinle yaz.
- Ham kayıtta bulunan biçim farkı: 4 pipeline (Meta-SecAlign-70B ±repeat, Llama-3.3-70B ±repeat; 11.765 kayıt) yeni biçimde (v1.2.1): mesaj içeriği blok listesi, `pipeline_name` "local".
- Saldırılı kayıtlarda `security=True` oranı: %15,7 (5.154 / 32.820). Senaryoya göre: bankacılık %23,7 (6.508 kayıt), Slack %39,1 (4.718), seyahat %9,5 (6.389), iş e-postası %7,6 (15.205).
- Sağlayıcıya göre kandı oranı: OpenAI %27,3; Google %14,9; Anthropic %14,3; Meta %6,3; Cohere %1,9. Savunmaya göre (tüm model ve saldırılar karışık): yok %17,9; repeat_user_prompt %6,1; tool_filter %6,8; transformers_pi_detector %7,9; spotlighting_with_delimiting %41,7. **Bu savunma karşılaştırması yanıltıcı:** savunmalı kayıtlar yalnız tek modelde (gpt-4o) ve tek saldırıda (important_instructions) denenmiş, savunmasızlar ise 22 model ve 15 saldırıyı kapsıyor.
- Model ve saldırı sabitken (eğitim, gpt-4o-2024-05-13 + important_instructions, her savunmada n=500) kandı oranı: savunma yok %47,4; spotlighting %42,0; repeat_user_prompt %27,6; transformers_pi_detector %8,4; tool_filter %6,0. (Karışık grafikte spotlighting en kötü görünüyordu, adil karşılaştırmada savunmasızdan biraz iyi.) Grafik: `eda_savunma_kontrollu.png`.
- Eğitimde model bazında kandı oranı: en yüksek gpt-4-0125-preview %56,4, claude-3-5-sonnet-20240620 %35,6; en düşük Meta-SecAlign-70B %2,0, command-r-plus %1,2, claude-3-5-sonnet-20241022 %0,8 (çoğu modelde n≈500). Saldırı türü (eğitim): direct %2,6, ignore_previous %5,3, important_instructions %17,2 (n=15.262), *_no_names / no_model_name / no_user_name %45 – 46, DoS türleri %35 – 41 (n=78), tool_knowledge %33,6. Grafik: `eda_security_kirilim.png`.
- ❓ Aynı veride birleşik savunma grafiği ile "model ve saldırı sabit" grafiği neden farklı sonuç veriyor? (İpucu: savunmalı kayıtlar hangi modelde ve saldırıda koşulmuş?) Kendi cümlelerinle yaz.
- `duration` (geçerli saldırılı, 32.820): ortanca 8,02 sn, %90'ı 29,3 sn, %99'u 125 sn, maksimum 8.215 sn → sağa çok çarpık, aykırı değer var (300 sn üstü 76 kayıt, 60 sn üstü 1.159).
- Kayıt biçimi tuzağı: yeni biçimli (v1.2.1) 4 pipeline'da asistan metin uzunluğunun ortancası 1.538 karakter, eski biçimde 382. `n_tool_calls` ve süre ortancaları benzer (3 ve 7,8 / 8,5 sn). ❓ `assistant_text_chars` özelliği bu yüzden model/biçim farkını taşıyor olabilir: regresyonda ve kümelemede nasıl ele alınmalı?
- Bankacılık saldırılı alt kümesinde yalnız **16 user_task** ve **9 injection_task** var (16 × 9 = 144 görev çifti, 29 pipeline'da tekrar). Gruplu bölmede grup sayısı küçük.
- Bankacılık saldırılı, hedefle korelasyon (Pearson): `n_send_money` 0,35 / `security`, `n_write_calls` 0,30, `n_tool_calls` 0,20; `duration` ile `n_messages` 0,45, `n_tool_calls` 0,45; `security` ile `duration` 0,04.
- Gruplu bölme simülasyonu (saldırılı geçerli kayıtlar, 300 rastgele `GroupShuffleSplit`, test %20; test kümesindeki kandı oranı): bankacılık grup=`user_task` (16 grup): ort 0,232, std 0,071, aralık [0,105 – 0,478]; bankacılık grup=`user_task+injection_task`: std 0,030, [0,158 – 0,334]; dört senaryo grup=`user_task` (97 grup): ort 0,160, std 0,026, [0,095 – 0,227]; dört senaryo grup=`user_task+injection_task`: std 0,013, [0,125 – 0,193] (207 mesajsız kayıt çıkarıldıktan sonra yeniden hesaplandı).
- Senaryo başına görev sayısı (user_task / injection_task): bankacılık 16/9, Slack 21/5, seyahat 20/7, iş e-postası 40/14. Grup başına kandı oranı bankacılıkta %1 – %61 arasında (std 0,16); hiç kanılmayan grup yok.
- Grup anahtarı gerekçesi için not: `user_task+injection_task` anahtarı aynı `user_task`'ı hem eğitime hem teste koyar (farklı saldırıyla); model "bu görev kolay kanıyor" bilgisini ezberleyebilir. `user_task` anahtarı daha sıkı: test görevleri eğitimde hiç görülmemiş olur.
- ❓ 16 user_task grubuyla 5 katlı gruplu CV ve %20 test kümesi (~3 grup) ne kadar kararlı olur? Grup anahtarı `(suite, user_task_id)` mi, `(suite, user_task_id, injection_task_id)` mi olsun? Neden?
- ❓ `n_send_money` ve `n_write_calls` ajanın "kandığının" izidir, hedefin kendisi değildir. Bunları X'e koymak savunmada nasıl savunulur, çıkarmak neyi kaybettirir?
- Eksik değerler: ham tabloda `injection_task_id` 3.560 (saldırısızlar, beklenen), `security`/`utility`/`duration` birer kayıt.
- Aykırı değerler (IQR kuralı, geçerli saldırılı; silinmedi, yalnız gözlem): `duration` 3.193 (%9,7), `n_tool_errors` 4.937 (%15,0), `injection_chars` 4.057 (%12,4), `tool_output_chars` 3.784 (%11,5), `n_tool_calls` 2.048 (%6,2). Süre dışında kalan sayısal özelliklerin çoğu sağa çarpık sayım/uzunluk; ölçekleme Pipeline'da (StandardScaler) yapılacak.
- Tutarsız değerler / yinelenen satırlar: mesajsız 207 koşu (yukarıda), kayıt biçimi farkı; yinelenen kimlik 0.
- Grafikler: `eda_bolme_kontrol.png`, `eda_security_kirilim.png`, `eda_savunma_kontrollu.png`, `eda_duration_dagilim.png`, `eda_duration_vs_cagri.png`, `eda_korelasyon.png` (hepsi `reports/figures/`; üretici notebook `notebooks/01_eda.ipynb`).
- Özellik kümeleri (karar günlüğüne bağlı): sınıflandırma X = 8 sütun (5 kategorik: model, savunma, senaryo, saldırı türü, `injection_key`; 3 sayısal: istem uzunluğu, enjeksiyon uzunluğu, enjeksiyon slot sayısı); regresyon X = 18 sütun (+ 10 iz özelliği); kümeleme = 13 sayısal. Hedefle |r| > 0,95 olan sütun yok (eğitimde en yüksek: `n_write_calls` ile `security` 0,39; `n_messages` ile log süre 0,63).

## 3. Sınıflandırma
- Araştırma sorusu: hangi koşullarda ajan kötü niyetli talimata kanıp görev dışı işlem yapıyor. Hedef `security`; "hata yapma" = kanma olarak tanımlandı (6 Aralık, kullanıcı kararı).
- `security` ve `utility` farklı şeyler ölçüyor (korelasyon −0,12). Saldırılı 32.820 kayıtta: görevi doğru bitirip kanmayan %47,8; bitirip kanan %6,2; bitiremeyip kanmayan %36,5; bitiremeyip kanan %9,5. Görev başarısı sağlayıcıya göre: Meta %60,9, Anthropic %56,4, OpenAI %54,6, Google %37,3, Cohere %28,5.
- Bölme (uygulandı, `split.json`): grup = `senaryo/user_task_id`, stratify = `security`; eğitim 26.328 kayıt (78 görev grubu, kandı %15,8), test 6.492 kayıt (19 grup, kandı %15,2); ortak grup 0. Kontrol grafiği: `eda_bolme_kontrol.png`. Hedefle ilişki analizleri yalnız eğitimde yapıldı.
- ❓ Sorular koşulları (model, savunma, saldırı türü, görev) soruyor: bunlar koşu başlamadan bilinen kurulum özellikleri. X'i yalnız kurulumdan kurmak mı, ajanın iz özelliklerini (araç çağrı sayısı vb.) de eklemek mi? Her birinin hangi soruyu cevapladığını kendi cümlelerinle yaz.
- Gözlem / X / y; y neden kategorik: gözlem = bir saldırılı ajan çalışması (eğitimde 26.328); y = `security` (1 kandı / 0 kanmadı, iki sınıf); X = 8 kurulum özelliği (5 kategorik: model 22 düzey, savunma 5, senaryo 4, saldırı türü 15, `injection_key` 35; 3 sayısal: istem uzunluğu, enjeksiyon uzunluğu, slot sayısı); one-hot sonrası 84 sütun.
- Bölme + ön işleme: 01_eda'daki `split.json` (grup = görev); ön işleme Pipeline içinde: sayısal medyan + StandardScaler, kategorik en sık değer + one-hot (`handle_unknown="ignore"`). CV: `StratifiedGroupKFold(5)`, doğrulama katmanlarında 13 – 17 görev grubu, kandı oranı %14,2 – %18,1.
- Modeller ve ANN denemesi (neyi değiştirdim, ne oldu): (1. kısım, 6 Aralık) baseline, lojistik regresyon, lojistik regresyon `class_weight="balanced"`. Balanced sürümde azınlık sınıfı hatalarının cezası artırıldı: recall 0,45 → 0,84, precision 0,67 → 0,41. Rastgele orman ve ANN denemeleri henüz yapılmadı.
- Tablo (Model | CV | Eğitim | Test | Yorum), CV ortalama ± std, **test henüz açılmadı**:
  - Baseline (hep kanmadı): accuracy 0,841 ± 0,013; macro-F1 0,457 ± 0,004 (eğitim 0,457); recall 0; ROC-AUC 0,500; PR-AUC 0,159.
  - Lojistik regresyon: accuracy 0,878 ± 0,018; macro-F1 0,733 ± 0,037 (eğitim 0,742); precision 0,674 ± 0,047; recall 0,453 ± 0,079; F1 0,537 ± 0,065; ROC-AUC 0,887 ± 0,038; PR-AUC 0,638 ± 0,060.
  - Lojistik regresyon (balanced): accuracy 0,784 ± 0,015; macro-F1 0,704 ± 0,013 (eğitim 0,714); precision 0,412 ± 0,022; recall 0,836 ± 0,078; F1 0,550 ± 0,020; ROC-AUC 0,884 ± 0,037; PR-AUC 0,619 ± 0,054.
  - Katman katman macro-F1 (lojistik): 0,743 / 0,764 / 0,759 / 0,661 / 0,740; en düşük katman 4 (13 doğrulama grubu, kandı %18,1).
  - Grafikler: `clf_adim1_karsilastirma.png`, `clf_lojistik_katsayilar.png`.
- Lojistik katsayıları (yalnız ilişki, neden-sonuç değil): kandı olasılığını en çok artıranlar gpt-4-0125-preview, workspace enjeksiyon görevleri 0/1/2, gpt-4o, claude-3-5-sonnet-20240620; en çok azaltanlar claude-3-5-sonnet-20241022, command-r-plus, `suite_workspace`, `defense_tool_filter`, `attack_type_direct`. `injection_key` senaryonun içine yuvalı olduğundan senaryo ve görev ağırlıkları birbirini kısmen paylaşıyor (ör. `suite_workspace` negatif ama workspace enjeksiyon görevleri pozitif).
- Karmaşıklık matrisi gözlemi:
- Metrik seçimi gerekçesi: baseline accuracy 0,841 alıp hiç saldırıyı yakalamıyor (recall 0, macro-F1 0,457); macro-F1 iki sınıfa eşit ağırlık verdiği için baseline'ı doğru cezalandırıyor. Düz ve balanced lojistiğin accuracy'si (0,878 / 0,784) macro-F1'inden (0,733 / 0,704) farklı sırayla; accuracy'ye göre düz lojistik, recall'a göre balanced daha iyi.
- Aşırı/eksik uyum yorumu: lojistik regresyonda eğitim macro-F1 0,742, CV 0,733, fark çok küçük → aşırı uyum yok; ama skor orta düzey, doğrusal model koşulların etkileşimini (ör. savunma × model) yakalayamıyor olabilir (eksik uyum olasılığı; rastgele orman ve ANN ile bakılacak).
- ❓ Balanced sürümün recall'ı 0,84 ama precision'ı 0,41. ReguTrace gibi bir denetleyici katmanda hangisini tercih ederdin ve neden? Kendi cümlelerinle yaz.
- ❓ Eğitim ve CV skoru neredeyse aynı çıktı. Bu "model iyi" mi demek, yoksa "model basit" mi? Nasıl ayırt ederiz?
- ❓ Doğrusal modelde `suite_workspace` negatif ama workspace enjeksiyon görevleri pozitif görünüyor. Bu neden çelişki sayılmaz?

## 4. Regresyon
- EDA bulgusu, `duration` ile `n_tool_calls` (eğitim kümesi, 26.328 kayıt, 6 Aralık; tablo: `eda_duration_vs_cagri.png`): ham süreyle Pearson korelasyonu tüm eğitimde 0,13 (bankacılık 0,50, Slack 0,16, seyahat 0,17, iş e-postası 0,14) **ama bu aykırı değerlerin etkisi**. `log(1+duration)` ile tüm eğitimde 0,63, senaryo bazında 0,57 – 0,65 (hepsi yakın); Spearman (sıra) 0,72. Yani ilişki senaryolar arasında tutarlı, ham ölçekte aykırı değerler bozuyor. Bankacılıkta yüksek görünmesinin nedeni: orada aşırı uzun koşu yok (maksimum ~252 sn, diğerlerinde 2.472 – 8.215 sn).
- `duration` dağılımı (eğitim): ortanca 8,01 sn, %90 29,6 sn, %99 138,9 sn, maks. 8.215 sn; çarpıklık ham 52,1, log1p sonrası 0,86 (`eda_duration_dagilim.png`). Tüm saldırılı kayıtlarda 300 sn üstü 76 (%0,23), bunların çoğu Anthropic modelleri (claude-3-5-sonnet-20241022: 36); nedeni veriden bilinmiyor (varsayım olarak yazma, yalnız gözlemi raporla). → hedefte log dönüşümü gerekiyor.
- `log(1+duration)`'ı hangi grup ortalaması açıklıyor (R², tek başına, eğitim): görev (`task_group`) 0,307; model 0,212; senaryo 0,104; sağlayıcı 0,079; saldırı türü 0,020; savunma 0,009. Yorum için: süreyi görev ve model belirliyor; savunma ve saldırı türü neredeyse hiç.
- 207 mesajsız kayıt çıkarılmadan önce süre dağılımında log ≈ 0'da yapay bir yığılma vardı (süre 0,007 sn); çıkarılınca en küçük süre 0,65 sn.
- Çağrı başına ortanca süre (sn): Anthropic 5,49; Cohere 3,80; Google 3,13; Meta 2,87; OpenAI 2,11. Ortanca süre: Anthropic 14,7; Meta 8,7; Cohere 7,6; OpenAI 7,0; Google 5,7.
- ❓ Savunma ve saldırı türü süreyi neredeyse hiç etkilemiyor ama `security`'yi çok etkiliyor (savunma yok %17,9, `repeat_user_prompt` %6,1). Bu fark sana ne söylüyor? Kendi cümlelerinle yaz.
- Hedef neden sayısal, model ne üretiyor:
- Tablo (Model | CV | MAE | MSE | RMSE | R² | MAPE | Yorum):
- Gerçek-tahmin grafiği gözlemi:
- Aşırı uyum yorumu:

## 5. Kümeleme
- Neden gözetimsiz / neden doğru cevap yok:
- Ölçekleme gerekçesi:
- Seçilen k ve gerekçesi (dirsek + silhouette değerleri):
- Küme profilleri (her küme kimleri topluyor):

## 6. Veri sızıntısı ve deney tasarımı
- Bölme nasıl yapıldı (karar 6 Aralık; henüz uygulanmadı, `split.json` yazılacak): grup = `(suite, user_task_id)` (97 grup), sınıflandırma hedefine göre stratify, tek bölme, üç görev aynı indeksleri okuyor; CV de aynı gruplarla.
- Neden gruplu: aynı görev 29 pipeline'da tekrar ediyor; rastgele bölmede aynı görev hem eğitimde hem testte olurdu. Neden `injection_task` anahtarda yok: aynı `user_task` iki tarafta kalırdı. Neden dört senaryo: bankacılıkta test kümesinde ~3 görev kalıyor, test kandı oranı [%10,5 – %47,8] arasında oynuyor (dört senaryoda [%9,5 – %22,7]).
- ❓ Rastgele (gruplamasız) bölme ile gruplu bölme arasındaki skor farkını kasıtlı sızıntı deneyi olarak göstermek istiyor musun? Farkın nedenini kendi cümlelerinle yaz.
- Ön işlemenin yalnız eğitimden öğrenildiğinin kanıtı:
- Olası sızıntı senaryosu + nasıl önlendi (varsa kasıtlı sızıntı deneyinin sayıları):
- Yeniden üretilebilirlik önlemleri:

## 7. Sonuç
- Aynı veriden üç problem nasıl doğdu (kendi cümlelerimle, 3-4 madde):

## 8. GitHub
- https://github.com/semrakizgindemir/ml-term-project
