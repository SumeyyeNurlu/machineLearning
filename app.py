import streamlit as st
import pandas as pd
import joblib

# Sayfa ayarları
st.set_page_config(page_title="Banka Churn Tahmin Paneli", page_icon="💳", layout="centered")

st.title("💳 Banka Müşteri Terk (Churn) Tahmin Sistemi")
st.markdown("Müşteri davranış metriklerini girerek ayrılma riskini anlık hesaplayın.")

# 1. Modeli ve örnek veri şablonunu yükleme
@st.cache_resource
def load_model():
    return joblib.load('churn_model.pkl')

try:
    model = load_model()
except Exception as e:
    st.error("Model dosyası ('churn_model.pkl') bulunamadı! Lütfen aynı dizinde olduğundan emin olun.")
    st.stop()

# 2. Kullanıcı Giriş Alanları (Modelin en duyarlı olduğu kritik değişkenler)
st.subheader("📊 Müşteri Hareket Verileri")

col1, col2 = st.columns(2)

with col1:
    trans_ct = st.slider("Toplam İşlem Adedi (Son 12 Ay)", min_value=10, max_value=140, value=45)
    trans_amt = st.number_input("Toplam Harcama Tutarı ($)", min_value=500, max_value=20000, value=2500, step=100)
    inactive_months = st.slider("Hareketsiz Kalınan Ay Sayısı", min_value=0, max_value=6, value=2)

with col2:
    revolving_bal = st.number_input("Kredi Kartı Devreden Bakiye ($)", min_value=0, max_value=3000, value=0, step=50)
    ct_chng = st.slider("İşlem Değişim İvmesi (Q4 / Q1)", min_value=0.0, max_value=3.5, value=0.45, step=0.05)
    contacts = st.slider("Bankayla İletişim Sayısı (Son 12 Ay)", min_value=0, max_value=6, value=3)

# 3. Tahmin Butonu ve Hesaplama
if st.button("🚨 Müşteri Riskini Analiz Et", use_container_width=True):
    # Modelin beklediği tüm sütunları varsayılan ortalamalarla doldurup kritik sütunları kullanıcının girdileriyle güncelliyoruz
    input_data = pd.DataFrame([model.feature_names_in_], columns=model.feature_names_in_)
    # Sıfırlarla doldur
    for col in input_data.columns:
        input_data[col] = 0

    # Kullanıcı girdilerini yerleştir
    if 'Total_Trans_Ct' in input_data.columns: input_data['Total_Trans_Ct'] = trans_ct
    if 'Total_Trans_Amt' in input_data.columns: input_data['Total_Trans_Amt'] = trans_amt
    if 'Months_Inactive_12_mon' in input_data.columns: input_data['Months_Inactive_12_mon'] = inactive_months
    if 'Total_Revolving_Bal' in input_data.columns: input_data['Total_Revolving_Bal'] = revolving_bal
    if 'Total_Ct_Chng_Q4_Q1' in input_data.columns: input_data['Total_Ct_Chng_Q4_Q1'] = ct_chng
    if 'Contacts_Count_12_mon' in input_data.columns: input_data['Contacts_Count_12_mon'] = contacts

    # Tahmin
    churn_prob = model.predict_proba(input_data)[0][1]
    is_churn = churn_prob >= 0.50

    st.markdown("---")
    st.subheader("📈 Analiz Sonucu")

    # Risk gösterimi
    if is_churn:
        st.error(f"⚠️ **YÜKSEK RİSK: Müşteri Terk Eğiliminde!**")
        st.metric(label="Ayrılma Olasılığı", value=f"%{churn_prob * 100:.1f}")
        st.warning("Öneri: Müşteriye özel işlem hareketliliğini artırıcı harcama kampanyası tetiklenmeli.")
    else:
        st.success(f"✅ **DÜŞÜK RİSK: Müşteri Sadık (Kalan)**")
        st.metric(label="Ayrılma Olasılığı", value=f"%{churn_prob * 100:.1f}")
        st.info("Müşteri aktif ve sağlıklı bir kullanım profili sergiliyor.")



        #çalıştırmak için terminalde  
        #  streamlit run app.py