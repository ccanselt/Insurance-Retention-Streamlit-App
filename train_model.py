import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from catboost import CatBoostClassifier

# =========================
# 1. DATA LOAD
# =========================
df = pd.read_csv("Insuranceretention_Eng.csv")

# =========================
# 2. FEATURE ENGINEERING
# =========================
df["RenewalBinary"] = (df["PolicyRenewalStatus"] == "Yes").astype(int)

df["ProductCount"] = (
    (df["HomeInsuranceStatus"] == "Active").astype(int) +
    (df["AutoInsuranceStatus"] == "Active").astype(int) +
    (df["HealthInsuranceStatus"].isin(["ActiveStandard", "ActiveComprehrensive"])).astype(int) +
    (df["CommercialInsuranceStatus"].isin(["Active", "Non-commercial"])).astype(int) +
    (df["FamilyLifeInsuranceStatus"].isin(["Active", "SinglePerson"])).astype(int)
)

df["PaymentPerProduct"] = df["TotalPaymentAmount"] / (df["ProductCount"] + 1)

df["MultiProduct"] = (df["ProductCount"] >= 3).astype(int)

# =========================
# 3. FEATURES
# =========================
X = df.drop(["RenewalBinary", "PolicyRenewalStatus"], axis=1)
y = df["RenewalBinary"]

categorical_cols = [
    'Gender','MaritalStatus','ChildrenStatus','MobileApp',
    'CallCenterInteraction','RecentTreatmentType','SurgeryHistory',
    'ContractType','NotificationPreference','PaymentMethod',
    'HomeInsuranceStatus','AutoInsuranceStatus',
    'HealthInsuranceStatus','CommercialInsuranceStatus',
    'FamilyLifeInsuranceStatus'
]

numerical_cols = [
    'PolicyDuration','MontlyPaymentAmount','TotalPaymentAmount',
    'ProductCount','PaymentPerProduct','Age65+','MultiProduct'
]

# =========================
# 4. SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# =========================
# 5. SCALER
# =========================
scaler = StandardScaler()

X_train_num = scaler.fit_transform(X_train[numerical_cols])
X_test_num = scaler.transform(X_test[numerical_cols])

X_train_num = pd.DataFrame(X_train_num, columns=numerical_cols, index=X_train.index)
X_test_num = pd.DataFrame(X_test_num, columns=numerical_cols, index=X_test.index)


# =========================
# 6. ENCODING
# =========================
X_train_cat = pd.get_dummies(X_train[categorical_cols], drop_first=True)
X_test_cat = pd.get_dummies(X_test[categorical_cols], drop_first=True)

X_train_cat, X_test_cat = X_train_cat.align(X_test_cat, join="left", axis=1, fill_value=0)

# =========================
# 7. FINAL DATA
# =========================
X_train_final = pd.concat([X_train_num, X_train_cat], axis=1)
X_test_final = pd.concat([X_test_num, X_test_cat], axis=1)

# =========================
# 8. MODEL
# =========================
model = CatBoostClassifier(verbose=False)
model.fit(X_train_final, y_train)

# =========================
# 9. SAVE EVERYTHING
# =========================
import pickle

# modeli kaydet
pickle.dump(model, open("model.pkl", "wb"))

# scaler kaydet
pickle.dump(scaler, open("scaler.pkl", "wb"))

# kolonları kaydet
pickle.dump(X_train_final.columns.tolist(), open("columns.pkl", "wb"))

print("Model kaydedildi ✅")
