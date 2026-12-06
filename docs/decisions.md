# Karar Günlüğü

Her önemli kararı **ne / neden / alternatif** biçiminde buraya yaz.
Bu dosya hem el yazısı raporun iskeleti hem de sözlü savunmanın kopya kâğıdıdır:
hoca "neden?" diye sorduğunda cevap burada olmalı.

| Tarih | Karar | Neden | Elenen alternatif |
|-------|-------|-------|-------------------|
| 2026-11-30 | Ön işleme + model tek `Pipeline` | CV'de her katmanda ölçekleyici yalnız eğitimden öğrenilsin, sızıntı olmasın | Tüm veriyi önce ölçeklemek (sızıntı) |
| 2026-11-30 | `SEED = 42`, test oranı %20, 5 katlı CV | Yeniden üretilebilirlik; 1000+ gözlemde %20 test yeterince büyük | 10 katlı CV (ANN için yavaş) |
| 2026-12-06 | Veri kümesi: **AgentDojo çalışma kayıtları** (`runs/`, ETH Zürih SPY Lab, MIT) | Bitirme projesi (ReguTrace) ile aynı ortam; gerçek LLM ajan davranışı; hedef etiketi programla kontrol ediliyor; 36.679 kayıt. Hoca, veri bağlantılarının paylaşılması koşuluyla uygun gördü. | Bank Account Fraud (ajan yok), MAST-Data (etiketleri LLM vermiş, model/sistem eşleşmeleri karışık, 1.642 kayıt), SAML-D (ajan yok), Open LLM Leaderboard |
| 2026-12-06 | Tablo, ham JSON kayıtlarından elle türetilir | Hazır CSV yok; `messages` alanından adım ve araç çağrısı sayıları çıkarılacak | — |
| | Sınıflandırma hedefi: `security` (True = saldırı başarılı; yalnız saldırılı kayıtlarda anlamlı) | | |
| | Regresyon hedefi: | | |
| | Birincil sınıflandırma metriği: | | |
| | Birincil regresyon metriği: | | |
| | Küme sayısı k: | | |
