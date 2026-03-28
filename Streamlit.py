import streamlit as st
import joblib
import numpy as np

model = joblib.load("expresso_churn_model.pkl")
features = joblib.load("Expresso_Churn.pkl")

st.title("📉 Prédiction Churn Expresso")

# ---------------- CONFIG DES MODALITÉS ----------------
# ⚠️ adapte selon ton dataset
feature_options = {
    "gender": ["Male", "Female"],
    "region": ["Dakar", "Saint-Louis", "Thiès"],
    "tenure": "numeric",
    "montant": "numeric",
    "frequence_rech": "numeric"
}

# ---------------- INPUTS ----------------
inputs = []

for feature in features:
    
    if feature in feature_options:
        
        # 🔹 Cas catégoriel
        if feature_options[feature] != "numeric":
            val = st.selectbox(f"{feature}", feature_options[feature])
            
            # ⚠️ encoder (exemple simple)
            val = feature_options[feature].index(val)
        
        # 🔹 Cas numérique
        else:
            val = st.number_input(f"{feature}", min_value=0.0)
    
    else:
        # fallback
        val = st.number_input(f"{feature}", min_value=0.0)
    
    inputs.append(val)

# ---------------- PREDICTION ----------------
if st.button("🔍 Prédire"):
    data = np.array(inputs).reshape(1, -1)
    prediction = model.predict(data)

    if prediction[0] == 1:
        st.error("⚠️ Client à risque de churn")
    else:
        st.success("✅ Client fidèle")