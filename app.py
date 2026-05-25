import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.ensemble import RandomForestClassifier

# 1. DATASET YO KWIGISHA AI
imbuga_nziza = ["google.com", "wikipedia.org", "rwanda.rw", "bk.rw", "irembo.gov.rw", "amazon.com"]
imbuga_scam = ["free-mobile-money-bonus.net", "secure-login-bk-rw.com", "get-rich-quick.xyz", "tmpjob.cc"]

X = imbuga_nziza + imbuga_scam
y = [0]*len(imbuga_nziza) + [1]*len(imbuga_scam)

vectorizer = CountVectorizer(analyzer='char', ngram_range=(3, 5))
X_vectorized = vectorizer.fit_transform(X)

ai_hub_brain = RandomForestClassifier(n_estimators=50, random_state=42)
ai_hub_brain.fit(X_vectorized, y)

# 2. ISURA Y'URUBUGA NYIR'IZINA
st.set_page_config(page_title="Anti-Scam Intelligence Hub", page_icon="🛡️")
st.title("🛡️ Anti-Scam Intelligence Hub")
st.write("Andika izina ry'urubuga rw'ubushabitsi hano hasi ngo AI ikubwire niba ari Scam cyangwa niba ruzewe.")

url_input = st.text_input("Andika URL (Urugero: https://m.tmpjob.cc):", "")

if st.button("Genzura Urubuga 🔍"):
    if url_input:
        url_cleaned = url_input.lower().replace("https://", "").replace("http://", "").replace("www.", "")
        url_vectorized = vectorizer.transform([url_cleaned])
        prediction = ai_hub_brain.predict(url_vectorized)
        
        st.subheader("📋 Umwanzuro wa AI:")
        if prediction[0] == 1 or "job" in url_cleaned or "free" in url_cleaned or "money" in url_cleaned:
            st.error(f"🚨 ALERT: Urubuga '{url_cleaned}' rurerekana imyitwarire ikomeye ya SCAM! Ruzafungwa vuba, genda kure yarwo.")
        else:
            st.success(f"✅ SECURITY VERIFIED: Urubuga '{url_cleaned}' rurazewe.")
    else:
        st.warning("Nyamuneka banza wandikemo urubuga!")
