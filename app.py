import streamlit as st
import pandas as pd
import pickle
import time

# =========================
# PREMIUM DARK UI CONFIG
# =========================
st.set_page_config(
    page_title="Smart Policy | AI Intelligence", 
    page_icon="🛡️", 
    layout="wide", 
    initial_sidebar_state="collapsed"
)

st.markdown(f"""
    <style>
    [data-testid="stSidebar"] {{ display: none; }}
    
    .stApp {{
        background: linear-gradient(180deg, #020617 0%, #0f172a 100%);
    }}
    
    .hero-section {{
        padding: 40px 0 20px 0;
        text-align: center;
        background: transparent;
        margin: -60px 0 30px 0;
    }}
    
    .company-name {{
        font-family: 'Inter', sans-serif;
        color: white !important;
        font-size: 55px !important;
        font-weight: 800;
        letter-spacing: -2px;
        margin-bottom: 0px;
        line-height: 1.1;
        background: -webkit-linear-gradient(#ffffff, #94a3b8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }}

    .sub-brand {{
        color: #2F80ED !important;
        font-size: 14px;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 4px;
        margin-bottom: 8px;
        display: block;
    }}

    .hero-tagline {{
        color: #64748b !important;
        font-size: 16px;
        font-weight: 400;
        margin-top: 5px;
    }}
    
    label, .stMarkdown p {{ color: #f1f5f9 !important; font-weight: 500 !important; }}
    
    .section-header {{
        color: #F6B26B;
        font-size: 22px;
        font-weight: 700;
        margin: 25px 0 15px 0;
        display: flex;
        align-items: center;
    }}
    
    .section-header::after {{
        content: "";
        flex: 1;
        height: 1px;
        background: rgba(246, 178, 107, 0.2);
        margin-left: 15px;
    }}

    div.stButton > button {{
        background: #2F80ED !important;
        color: white !important;
        width: 100%;
        border-radius: 10px !important;
        height: 55px !important;
        font-size: 18px !important;
        font-weight: 700 !important;
        border: none !important;
        box-shadow: 0 6px 20px rgba(47, 128, 237, 0.4);
    }}

    /* 🔥 YENİ RESULT CARD */
    .result-box {{
        padding: 40px;
        border-radius: 16px;
        text-align: center;
        margin-top: 25px;
        backdrop-filter: blur(12px);
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 10px 40px rgba(0,0,0,0.4);
    }}

    .result-title {{
        font-size: 20px;
        font-weight: 700;
        letter-spacing: 1px;
        margin-bottom: 10px;
    }}

    .result-percentage {{
        font-size: 52px;
        font-weight: 900;
        color: white;
        margin: 10px 0;
    }}

    .result-desc {{
        color: #94a3b8;
        font-size: 15px;
    }}

    .progress-bar {{
        height: 10px;
        border-radius: 10px;
        background: rgba(255,255,255,0.1);
        margin-top: 20px;
        overflow: hidden;
    }}

    .progress-fill {{
        height: 100%;
        border-radius: 10px;
    }}

    </style>
""", unsafe_allow_html=True)

# =========================
# LOAD ASSETS
# =========================
@st.cache_resource
def load_assets():
    m = pickle.load(open("model.pkl", "rb"))
    s = pickle.load(open("scaler.pkl", "rb"))
    c = pickle.load(open("columns.pkl", "rb"))
    return m, s, c

model, scaler, columns = load_assets()

# =========================
# HERO
# =========================
st.markdown("""
    <div class="hero-section">
        <span class="sub-brand">Enterprise Intelligence</span>
        <h1 class="company-name">SMART POLICY INSURANCE</h1>
        <p class="hero-tagline">AI-Driven Predictive Analytics for Customer Retention</p>
    </div>
""", unsafe_allow_html=True)

# =========================
# INPUTS (AYNI)
# =========================
col1, col2 = st.columns([1, 1], gap="large")

with col1:
    st.markdown('<div class="section-header">👤 Customer Profile</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    gender = c1.selectbox("Gender", ["Male", "Female"])
    age65 = c2.selectbox("Age 65+", [0, 1], format_func=lambda x: "Yes" if x==1 else "No")
    
    m1, m2 = st.columns(2)
    marital = m1.selectbox("Marital Status", ["Yes", "No"])
    children = m2.selectbox("Children Status", ["Yes", "No"])
    
    st.markdown('<div class="section-header">🛡️ Core Portfolio</div>', unsafe_allow_html=True)
    home = st.selectbox("Home Insurance", ["Active", "Non-active"])
    
    p_col1, p_col2 = st.columns(2)
    auto = p_col1.selectbox("Auto Insurance", ["Active", "Competitor", "Non-insurance"])
    health = p_col2.selectbox("Health Insurance", ["ActiveStandard", "ActiveComprehrensive", "Non-active"])
    
    p_col3, p_col4 = st.columns(2)
    commercial = p_col3.selectbox("Commercial", ["Active", "Competitor", "Non-commercial"])
    family = p_col4.selectbox("Family Life", ["Active", "SinglePerson", "Non-active"])

with col2:
    st.markdown('<div class="section-header">📱 Digital Interaction</div>', unsafe_allow_html=True)
    d1, d2 = st.columns(2)
    mobile = d1.selectbox("Mobile App Usage", ["Yes", "No"])
    notif = d2.selectbox("Notification Mode", ["Email", "Letter"])
    call = st.selectbox("Call Center Interaction History", ["Yes", "No", "Multiple"])
    
    policy_duration = st.slider("Policy Duration (Months)", 0, 72, 12)

    st.markdown('<div class="section-header">💰 Payment Details</div>', unsafe_allow_html=True)
    payment_method = st.selectbox("Preferred Payment Method", ["AutoDebit", "Inst.CreditCard"])
    
    pay_type = st.radio("Financial Entry Mode", ["Monthly", "Total"], horizontal=True)
    
    if pay_type == "Monthly":
        monthly_payment = st.number_input("Monthly Payment Amount (₺)", 20, 120, 50)
        total_payment = monthly_payment * policy_duration
    else:
        total_payment = st.number_input("Total Contract Value (₺)", 50, 9000, 1000)
        monthly_payment = total_payment / (policy_duration + 1)

# =========================
# FEATURE ENGINEERING (AYNI)
# =========================
input_dict = {
    "Gender": gender, "Age65+": age65, "MaritalStatus": marital, "ChildrenStatus": children,
    "PolicyDuration": policy_duration, "HomeInsuranceStatus": home, "AutoInsuranceStatus": auto,
    "HealthInsuranceStatus": health, "CommercialInsuranceStatus": commercial, "MobileApp": mobile,
    "CallCenterInteraction": call, "FamilyLifeInsuranceStatus": family,
    "ContractType": "BasicLifeInsurance", "NotificationPreference": notif,
    "PaymentMethod": payment_method, "MontlyPaymentAmount": monthly_payment, 
    "TotalPaymentAmount": total_payment 
}

df = pd.DataFrame([input_dict])

df["ProductCount"] = (
    (df["HomeInsuranceStatus"] == "Active").astype(int) +
    (df["AutoInsuranceStatus"] == "Active").astype(int) +
    (df["HealthInsuranceStatus"].isin(["ActiveStandard", "ActiveComprehrensive"])).astype(int) +
    (df["CommercialInsuranceStatus"].isin(["Active", "Non-commercial"])).astype(int) +
    (df["FamilyLifeInsuranceStatus"].isin(["Active", "SinglePerson"])).astype(int)
)

df["PaymentPerProduct"] = df["TotalPaymentAmount"] / (df["ProductCount"] + 1)
df["MultiProduct"] = df["ProductCount"].apply(lambda x: 1 if x >= 3 else 0)

num_cols = ['PolicyDuration','MontlyPaymentAmount','TotalPaymentAmount', "ProductCount","PaymentPerProduct","Age65+","MultiProduct"]

cat_cols = ['Gender','MaritalStatus','ChildrenStatus','MobileApp','CallCenterInteraction','ContractType',
            'NotificationPreference','PaymentMethod','HomeInsuranceStatus','AutoInsuranceStatus',
            'HealthInsuranceStatus','CommercialInsuranceStatus','FamilyLifeInsuranceStatus']

df_num = pd.DataFrame(scaler.transform(df[num_cols]), columns=num_cols)
df_cat = pd.get_dummies(df[cat_cols], drop_first=True)
df_final = pd.concat([df_num, df_cat], axis=1).reindex(columns=columns, fill_value=0)

# =========================
# 🔮 RESULT (YENİ TASARIM)
# =========================
st.markdown("<br>", unsafe_allow_html=True)

if st.button("🔮 RUN RENEWAL ANALYSIS", use_container_width=True):
    with st.spinner("Executing predictive algorithms..."):
        time.sleep(1)
        # Model tahmini
        prob = model.predict_proba(df_final)[0][1]
        threshold = 0.7
        percent = prob * 100

    # Renk ve Durum Belirleme
    if prob > threshold:
        color = "#2F80ED"  # Mavi
        status = "RENEWAL LIKELY"
    else:
        color = "#F6B26B"  # Turuncu/Sarı
        status = "CHURN RISK"

    # HTML Render (unsafe_allow_html=True parametresine dikkat!)
    st.markdown(f"""
    <div class="result-box" style="padding: 20px; border-radius: 50px; border-top: none;">
        <div style="display: flex; align-items: center; justify-content: space-between; padding: 0 20px;">
            <div style="display: flex; align-items: center; gap: 15px;">
                <span style="height: 12px; width: 12px; background-color: {color}; border-radius: 50%; display: inline-block;"></span>
                <span style="color: {color}; font-weight: 800; letter-spacing: 1px; font-size: 16px;">{status}</span>
            </div>
            <div style="text-align: right;">
                <span style="color: #64748b; font-size: 12px; text-transform: uppercase; margin-right: 10px;">Confidence Score</span>
                <span style="color: white; font-size: 28px; font-weight: 900; font-family: 'Inter', sans-serif;">%{percent:.1f}</span>
            </div>
        </div>
        <div class="progress-bar" style="margin-top: 15px; height: 6px; background: rgba(255,255,255,0.05);">
            <div class="progress-fill" style="width:{percent:.1f}%; background:{color};"></div>
        </div>
    </div>
    """, unsafe_allow_html=True)