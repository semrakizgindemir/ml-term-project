# Ders notları ↔ proje eşlemesi

Ders slaytları repoda yok (telifli, yerel). Konum: `/Users/semra/Downloads/OneDrive_1_06.12.2026/`
(`Slayt Turkce/`, `Slides English/`, `Ek Yardimci Kaynaklar/`). Aşağıda yalnız **hangi slayt hangi adımımıza
karşılık geliyor** ve hocanın vurguladığı şeyler var; slayt içeriği kopyalanmadı.

## Hocanın vurguladıkları (slayt başlıklarından)
- **Sızıntı:** "Önce tüm veriyi ölçekle" yanlış (Veri_On_Isleme_w2, s.22–23: doğru fit → transform sırası). Bizim `Pipeline` yaklaşımımızın dersteki karşılığı.
- **Stratified bölme** (w2, s.24) ve train/validation/test'in farklı amaçları (s.21).
- **Metrik seçimi problemin parçası:** "Hangi hatanın maliyeti yüksek?" (w2, s.25). Karmaşıklık matrisi, accuracy, precision, recall, F1, ROC-AUC (s.26–30). Bizim "kanmış ajanı kaçırmak mı, yanlış alarm mı" sorumuzun dersteki hâli.
- **Dengesiz sınıf:** "Hep NO de, %99 doğruluk al" örneği; precision/recall/F-ölçütü (imbalanced_classes, s.4–10). Bizim baseline %84 accuracy ama recall 0 örneğimizle aynı mantık. Deste SMOTE de geçiyor (s.11 sonrası; henüz okunmadı).
- **Regresyon metrikleri:** MAE, MSE, RMSE, R² (w2, s.31–32).
- **Aşırı/eksik uyum ve çapraz doğrulama:** chap3_overfitting (s.7, 27–29).
- **ANN:** perceptron → çok katmanlı ağ, aktivasyon, gradient descent, backpropagation, tasarım sorunları (chap4_ann, s.10–20). Kuramsal; hiperparametre deneyini kendimiz yorumlayacağız.
- **Kümeleme:** K-means (ilk merkezlerin önemi, K-means++, sınırlılıklar: farklı boyut/yoğunluk/küre dışı şekil), kümeleme geçerliliği: cohesion/separation, **silhouette**, doğru küme sayısını belirleme (chap7, s.16–40, 78–92).

## Adımlarımıza eşleme
| Proje adımı | Ders kaynağı |
|---|---|
| Ön işleme, one-hot, ölçekleme, eksik/aykırı | Veri_On_Isleme_w2 s.7–13 |
| Bölme ve sızıntı (3.4) | w2 s.21–24 |
| Sınıflandırma metrikleri, dengesizlik | w2 s.25–30, imbalanced_classes |
| ANN denemesi | chap4_ann |
| Model seçimi, CV, aşırı uyum | chap3_overfitting s.16–18, 27–29 |
| Regresyon metrikleri | w2 s.31–33 |
| Kümeleme, k seçimi, silhouette | chap7 |

## Rapor ve savunmada ders diliyle kullanılacak terimler
Karmaşıklık matrisi (TP, FP, FN, TN), Kesinlik (precision), Duyarlılık (recall), F-ölçütü, doğruluk (accuracy),
aşırı uyum (overfitting), eksik uyum (underfitting), çapraz doğrulama, veri sızıntısı (data leakage), ölçekleme
(standardization/normalization).

## Projeye etkisi
- Metrik tablosuna PR-AUC'nin yanında **ROC-AUC** da eklenir (derste işlenmiş, hoca tanıyor).
- Dengesizlik için ek bir yöntem denenecekse (`class_weight="balanced"` ya da SMOTE) **yalnız CV'nin eğitim katmanında**
  uygulanmalı (Pipeline içinde), aksi hâlde sızıntı olur. Zorunlu değil, zaman kalırsa ekstra.
- Kümelemede derste işlenen K-means sınırlılıkları (farklı boyut, yoğunluk) yorumda anılır; silhouette ve dirsek birlikte okunur.
