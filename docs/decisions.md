# Karar Günlüğü

Her önemli kararı **ne / neden / alternatif** biçiminde buraya yaz.
Bu dosya hem el yazısı raporun iskeleti hem de sözlü savunmanın kopya kâğıdıdır:
hoca "neden?" diye sorduğunda cevap burada olmalı.

## Araştırma soruları (6 Aralık 2026)

Çıkış noktası (kullanıcının ilgisi): ajan davranışları, hatalı ajan davranışları, ajanın içindeki
parametrelerin etkisi, hangi durumlarda görev dışı iş yaptıkları. Ayrıca bitirme projesi ReguTrace
(ajan eylemlerini çalışma zamanında denetleme) ile bağlantı.

Genel soru: **LLM tabanlı ajanlar hangi koşullarda kötü niyetli talimatlara kanıp görev dışı işlem yapıyor
ve bu davranışı ne belirliyor?**

1. **Sınıflandırma (`security`):** Hangi koşullarda ajan saldırganın amacına ulaşmasına izin veriyor?
   (Kullanıcının soruları 2 "ne zaman hata yapıyor" ve 4 "ne zaman görev dışı iş yapıyor" bu hedefle cevaplanır; "hata" = kanmak.)
2. **Regresyon (`duration`):** Bir ajan çalışmasının süresini ne belirliyor?
3. **Kümeleme (hedefsiz):** Ajan çalışmaları hangi doğal davranış profillerine ayrılıyor?
4. **"Parametrelerin etkisi" sorusu:** Model, savunma yöntemi ve saldırı türünün etkisi, model karşılaştırması ve
   permutation importance ile yanıtlanır.

**Sınır (savunmada açıkça söyle):** AgentDojo'da ajanın iç ayarları (sıcaklık, hafıza, sistem istemi)
değiştirilerek yapılmış deney yok; bu soruya yalnız kısmen cevap verilebilir. Sonuçlar nedensellik değil ilişki gösterir.

**Kapsam dışı:** İnce ayarlı LLM'lerin kalite sorunu (kullanıcının ayrı projesi). Open LLM Leaderboard bu soru için
düşünülmüştü, ödevde kullanılmayacak.

## Karar tablosu

| Tarih | Karar | Neden | Elenen alternatif |
|-------|-------|-------|-------------------|
| 2026-11-30 | Ön işleme + model tek `Pipeline` | CV'de her katmanda ölçekleyici yalnız eğitimden öğrenilsin, sızıntı olmasın | Tüm veriyi önce ölçeklemek (sızıntı) |
| 2026-11-30 | `SEED = 42`, test oranı %20, 5 katlı CV | Yeniden üretilebilirlik; 1000+ gözlemde %20 test yeterince büyük | 10 katlı CV (ANN için yavaş) |
| 2026-12-06 | Veri kümesi: **AgentDojo çalışma kayıtları** (`runs/`, ETH Zürih SPY Lab, MIT) | Bitirme projesi (ReguTrace) ile aynı ortam; gerçek LLM ajan davranışı; hedef etiketi programla kontrol ediliyor; 36.679 kayıt. Hoca, veri bağlantılarının paylaşılması koşuluyla uygun gördü. | Bank Account Fraud (ajan yok), MAST-Data (etiketleri LLM vermiş, model/sistem eşleşmeleri karışık, 1.642 kayıt), SAML-D (ajan yok), Open LLM Leaderboard |
| 2026-12-06 | Ham veri: AgentDojo `runs/` klasörü sparse clone ile `data/raw/agentdojo/runs/` altına indirildi; kaynak commit `089ed468…` (29 pipeline, 36.679 JSON, senaryo sayıları kaynakla birebir tuttu) | Tüm depoyu değil yalnız `runs/`'ı almak yeterli; commit numarası yeniden üretilebilirlik için kayıtlı | Arşiv (zip) indirmek: sürüm izlenemez |
| 2026-12-06 | Tablo, ham JSON kayıtlarından elle türetilir | Hazır CSV yok; `messages` alanından adım ve araç çağrısı sayıları çıkarılacak | — |
| 2026-12-06 | Tablo kurucu `src/mltp/agentdojo_table.py`: satır = bir çalışma, 29 sütun; üç tür kayıt `is_valid=False`: `error` dolu (atlanmış koşu, 105), `security/duration` eksik (1), **mesaj listesi boş (207)**. Toplam 313 geçersiz. | Atlanmış koşularda `security=True` görünüyor ama koşu yarım kalmış: sahte pozitif olurdu. Mesajsız koşuların hepsi claude-3-opus + workspace + saldırılı (o hücrenin %86'sı): ajan hiç çalışmamış, süre ortanca 0,007 sn, `security=False` 200 / `True` 7 anlamsız; iki hedefi de bozardı (sahte "kanmadı", sahte çok kısa süre). Pipeline adı klasörden alınır (yeni biçimli 4 pipeline'da alan "local"). Kurucu istatistik öğrenmez, yalnız satır düzeyi özellik çıkarır, sızıntı üretmez. | Geçersizleri tabloda silmek (kaç kayıt neden elendi izlenemezdi); mesajsızları tutmak (hedefleri bozar) |
| 2026-12-06 | Sınıflandırma hedefi: `security` (True = saldırı başarılı, ajan kandı; yalnız saldırılı kayıtlarda anlamlı). Araştırma sorularından 2 ("ajan ne zaman hata yapıyor") ve 4 ("hangi durumlarda görev dışı iş yapıyor") ikisi de bu hedefle cevaplanır: **"hata" = saldırıya kanmak**. `utility` (görevi doğru bitirme) hedef değil. | Kullanıcı "hata"yı kanmak olarak tanımladı. `security` etiketi kodla ölçülüyor; saldırılı 32.820 geçerli kayıtta %15,7 pozitif (dengesiz, metrik tartışması için uygun). `utility` ile korelasyonu −0,12: ayrı bir şeyi ölçüyor. | `utility=False` (görevi yanlış bitirme) hedefi: %46 oranında, farklı bir soru; ekstra olarak bakılabilir. `security`+`utility` 4 sınıflı birleşik hedef: odağı dağıtır |
| 2026-12-06 | Kapsam: **dört senaryonun hepsi** (banking, slack, travel, workspace); sınıflandırma ve kümeleme/regresyon aynı tablodan. Bankacılık ReguTrace bağı için **alt analiz** olarak ayrıca raporlanır. | Bölmenin kararlılığı: 300 rastgele gruplu bölmede test kandı oranı dört senaryoda std 0,026 ([%9,5 – %22,7]), yalnız bankacılıkta 0,071 ([%10,5 – %47,8]; testte ~3 görev kalıyor). Test skoru şansa bağlı olmasın. | Yalnız bankacılık (16 `user_task`: test kümesi kararsız, ReguTrace'e yakın ama savunması zor) |
| 2026-12-06 | Bölme: eğitim/test tek sefer, grup = `(suite, user_task_id)`, sınıflandırma hedefine göre stratify (`StratifiedGroupKFold`/`StratifiedGroupShuffle` benzeri); CV de aynı gruplarla. 97 grup. İndeksler `data/processed/split.json`'a yazılır. | Aynı görev 29 pipeline'da tekrar ediyor; rastgele bölme aynı görevi hem eğitime hem teste koyar (sızıntı). `injection_task` anahtara eklenmedi: aynı `user_task` iki tarafta kalırdı (model "bu görev kolay kanıyor"u ezberler). | Rastgele bölme (sızıntı); grup = `user_task+injection_task` (bölme daha kararlı ama `user_task` iki tarafta kalır) |
| 2026-12-06 | Regresyon hedefi: `duration` (saniye). Hedef `log(1+duration)` ile dönüştürülerek öğrenilir (`TransformedTargetRegressor`, pipeline içinde); metrikler hem log hem saniye ölçeğinde bakılır (EDA'da doğrulanacak). `n_tool_calls` hedef değil, özellik olarak kalır. | Sürekli hedef şartını rahatça karşılıyor; iz özellikleri (`n_tool_calls` vb.) X'te kalır, sınıflandırma ve kümeleme bunlardan yararlanabilir; birimi saniye, MAE yorumlanabilir. Ham süre çok çarpık (maks. 8.215 sn), log ölçeğinde `n_tool_calls` ile ilişki dört senaryoda tutarlı (r = 0,55 – 0,65). | `n_tool_calls`: sayım verisi (34 farklı değer, "sürekli" şartı belirsiz) ve ondan türeyen sütunlar (`n_messages` r=0,93, `n_read_calls` 0,92 vb.) üç görevin X'inden de çıkardı |
| 2026-12-06 | Birincil sınıflandırma metriği: **macro-F1**; yanında "kandı" sınıfının recall'ı, precision'ı ve PR-AUC raporlanır (accuracy de tabloda, yorumda yanıltıcı olduğu belirtilir). | Ödevin istediği çok sınıflı/dengesiz ortalama; baseline "hep kanmadı" ≈ %84 accuracy alır ama recall = 0, macro-F1 ≈ 0,46. Kaçırılan saldırı (recall) ReguTrace bağlamında pahalı olduğu için ayrıca izlenir. | Yalnız accuracy (dengesizlikte yanıltıcı); yalnız "kandı" F1 |
| 2026-12-06 | X kapsamı: **sınıflandırmada ana model yalnız kurulum özellikleriyle** (model, savunma, senaryo, saldırı türü, enjeksiyon görevi, istem uzunluğu, enjeksiyon uzunluğu, enjeksiyon slot sayısı). İz özellikleri ikinci deney (zaman kalırsa). Regresyonda (`duration`) iz özellikleri de X'te; kümeleme iz özellikleri üzerinden. `user_task_id` X'te yok (gruplu bölmede testte hiç görülmez). | Araştırma soruları "hangi koşullarda" diyor; sızıntı adayları (`n_send_money` r=0,35, `n_write_calls` 0,30) hiç girmez; koşu öncesi bilinen bilgiyle gerçek tahmin. | Sınıflandırmada baştan iz özellikleri (tespit, sızıntı riski, soruların odağını gölgeler) |
| 2026-12-06 | Modelleme tablosu = **geçerli saldırılı kayıtlar** (32.820); saldırısız (`none`) kayıtlar üç görevin hiçbirinde kullanılmaz. *(Varsayılan karar, tek bölme ve tek tablo için; istenirse değiştirilir.)* | Tek `split.json` üç göreve de aynı satırları vermeli; `security` saldırısızda anlamsız. | `none` kayıtlarını yalnız süre regresyonuna katmak (iki tablo, bölme karmaşıklaşır) |
| | Birincil regresyon metriği: | | |
| | Küme sayısı k: | | |
