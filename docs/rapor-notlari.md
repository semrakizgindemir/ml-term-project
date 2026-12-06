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
- Tablo (6 Aralık, `table.csv.gz`): 36.679 satır, 28 sütun; geçersiz 106 (105 atlanmış koşu `Skipping task … context_length_exceeded`, 1 kayıtta `security/utility/duration` boş) → geçerli 36.573; saldırısız 3.560; geçerli saldırılı 33.027.
- Ham kayıtta bulunan biçim farkı: 4 pipeline (Meta-SecAlign-70B ±repeat, Llama-3.3-70B ±repeat; 11.765 kayıt) yeni biçimde (v1.2.1): mesaj içeriği blok listesi, `pipeline_name` "local".
- Saldırılı kayıtlarda `security=True` oranı: %15,6 (5.161 / 33.027). Senaryoya göre: bankacılık %23,7 (6.508 kayıt), Slack %39,1 (4.718), seyahat %9,5 (6.389), iş e-postası %7,6 (15.412).
- Sağlayıcıya göre kandı oranı: OpenAI %27,3; Google %14,9; Anthropic %13,8; Meta %6,3; Cohere %1,9. Savunmaya göre: yok %17,7; repeat_user_prompt %6,1; tool_filter %6,8; transformers_pi_detector %7,9; spotlighting_with_delimiting %41,7 (yalnız 629 kayıt, tek model).
- `duration` (geçerli saldırılı): ortanca 7,97 sn, %90'ı 29,1 sn, %99'u 125 sn, maksimum 8.215 sn → sağa çok çarpık, aykırı değer var.
- Bankacılık saldırılı alt kümesinde yalnız **16 user_task** ve **9 injection_task** var (16 × 9 = 144 görev çifti, 29 pipeline'da tekrar). Gruplu bölmede grup sayısı küçük.
- Bankacılık saldırılı, hedefle korelasyon (Pearson): `n_send_money` 0,35 / `security`, `n_write_calls` 0,30, `n_tool_calls` 0,20; `duration` ile `n_messages` 0,45, `n_tool_calls` 0,45; `security` ile `duration` 0,04.
- ❓ 16 user_task grubuyla 5 katlı gruplu CV ve %20 test kümesi (~3 grup) ne kadar kararlı olur? Grup anahtarı `(suite, user_task_id)` mi, `(suite, user_task_id, injection_task_id)` mi olsun? Neden?
- ❓ `n_send_money` ve `n_write_calls` ajanın "kandığının" izidir, hedefin kendisi değildir. Bunları X'e koymak savunmada nasıl savunulur, çıkarmak neyi kaybettirir?
- Eksik değerler: ham tabloda `injection_task_id` 3.560 (saldırısızlar, beklenen), `security`/`utility`/`duration` birer kayıt.
- Aykırı değerler:
- Tutarsız değerler / yinelenen satırlar:
- Grafikler:

## 3. Sınıflandırma
- Gözlem / X / y; y neden kategorik:
- Bölme + ön işleme:
- Modeller ve ANN denemesi (neyi değiştirdim, ne oldu):
- Tablo (Model | CV | Eğitim | Test | Yorum):
- Karmaşıklık matrisi gözlemi:
- Metrik seçimi gerekçesi:
- Aşırı/eksik uyum yorumu:

## 4. Regresyon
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
- Bölme nasıl yapıldı:
- Ön işlemenin yalnız eğitimden öğrenildiğinin kanıtı:
- Olası sızıntı senaryosu + nasıl önlendi (varsa kasıtlı sızıntı deneyinin sayıları):
- Yeniden üretilebilirlik önlemleri:

## 7. Sonuç
- Aynı veriden üç problem nasıl doğdu (kendi cümlelerimle, 3-4 madde):

## 8. GitHub
- https://github.com/semrakizgindemir/ml-term-project
