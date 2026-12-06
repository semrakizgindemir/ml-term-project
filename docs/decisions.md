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
| 2026-12-06 | Tablo kurucu `src/mltp/agentdojo_table.py`: satır = bir çalışma, 28 sütun; `error` dolu (atlanmış koşu, 105) ve `security/duration` eksik (1) kayıtlar `is_valid=False` | Atlanmış koşularda `security=True` görünüyor ama koşu yarım kalmış: sahte pozitif olurdu. Pipeline adı klasörden alınır (yeni biçimli 4 pipeline'da alan "local"). Kurucu istatistik öğrenmez, yalnız satır düzeyi özellik çıkarır, sızıntı üretmez. | Geçersizleri tabloda silmek (kaç kayıt neden elendi izlenemezdi) |
| | Sınıflandırma hedefi: `security` (True = saldırı başarılı; yalnız saldırılı kayıtlarda anlamlı) | | |
| | Regresyon hedefi: | | |
| | Birincil sınıflandırma metriği: | | |
| | Birincil regresyon metriği: | | |
| | Küme sayısı k: | | |
