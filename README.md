## Banka Müşteri Terk (Churn) Analizi Proje Özeti

### 1. Problem ve Amaç

Bankacılık kredi kartı müşteri portföyündeki kayıpları (churn) önceden tespit etmek, müşteri kayıp maliyetini düşürmek ve proaktif elde tutma stratejileri geliştirmek amacıyla uçtan uca makine öğrenmesi hattı kurulmuştur.

---

### 2. Veri ve Ön İşleme

* **Veri Profili:** Toplam 10.127 müşteri kaydı üzerinde çalışılmıştır.
* **Sınıf Dengesizliği:** Veri setinin yaklaşık %84'ü mevcut (sadık), %16'sı ise terk eden müşterilerden oluşmaktadır. Bu nedenle model başarısında yalın doğruluk (Accuracy) yerine azınlık sınıfını yakalamayı hedefleyen **Recall**, **Precision** ve **F1-Score** metrikleri temel alınmıştır.
* **Hazırlık:** Eksik veriler ve alakasız indeks sütunları temizlenmiş, kategorik değişkenler One-Hot Encoding ile dönüştürülmüş ve veri dağılımı korunarak tabakalı (Stratified) yaklaşımla ayrılmıştır.

---

### 3. Öne Çıkan Davranışsal Bulgular

Modelin karar mekanizmasında en belirleyici 3 öznitelik şunlar olmuştur:

* **`Total_Trans_Ct` (Toplam İşlem Adedi):** Düşük işlem sayısı ayrılmanın en güçlü göstergesi.
* **`Total_Trans_Amt` (Toplam Harcama Tutarı):** Harcama hacmindeki gerileme churn riskini doğrudan tetikliyor.
* **`Total_Ct_Chng_Q4_Q1` (Kullanım İvmesi):** Son çeyrekteki kart kullanım sıklığının önceki döneme kıyasla düşüş göstermesi, müşterinin hizmeti bırakma hazırlığında olduğunu gösteren en kritik erken uyarı sinyali.

---

### 4. Model Performans Karşılaştırması
| Model | Recall (Terk Edenler) | Precision (Terk Edenler) | F1-Score | ROC-AUC |
| :--- | :--- | :--- | :--- | :--- |
| Random Forest (Varsayılan) | %77.54 | %92.31 | 0.8428 | 0.9834 |
| Random Forest (Dengelenmiş) | %84.31 | %86.71 | 0.8549 | 0.9845 |
| Gradient Boosting (Dengelenmiş) | **%91.69** | **%89.49** | **0.9058** | **0.9927** |
* Sınıf ağırlıklandırması (`class_weight='balanced'`) uygulanması, kaçırılan müşteri oranını dramatik şekilde azaltmıştır.
* **Gradient Boosting**, terk eden müşterilerin **%91.69'unu** başarıyla tespit ederek en yüksek ayrıştırma gücüne (`ROC-AUC = 0.9927`) ulaşmış ve nihai model olarak seçilmiştir.

![Confusion Matrices](confusion_matrices.png)

---

### 5. İş Birimi İçin Aksiyon Önerileri

* **Erken Uyarı Eşiği:** Bir müşterinin `Total_Ct_Chng_Q4_Q1` ivme oranı 0.50'nin altına indiğinde ve son 1 yılda 2 aydan fazla inaktiflik oluştuğunda otomatik riskli müşteri bildirimi tetiklenmelidir.
* **Müdahale Stratejisi:** Bakiye sıfırlanıp kart atıl duruma düşmeden önce müşteriye özel işlem adedini artırıcı kampanyalar (ör. harcadıkça kazan, dönemsel indirimler) sunulmalıdır.
