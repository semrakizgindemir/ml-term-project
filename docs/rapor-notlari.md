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
- Eksik değerler:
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
