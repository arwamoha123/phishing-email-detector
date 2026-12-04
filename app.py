import re
import joblib
import pandas as pd
import streamlit as st

URGENT_WORDS = ["urgent", "verify", "suspended", "password", "click",
                "confirm", "limited", "winner", "free", "account"]

model = joblib.load("linear_svm.pkl")


def extract_features(text):
    lower = text.lower()
    num_urls = len(re.findall(r"https?://\S+|www\.\S+", text))
    ip_urls = re.findall(r"https?://\d+\.\d+\.\d+\.\d+\S*", text)
    found_words = [w for w in URGENT_WORDS if w in lower]
    urgent_count = sum(lower.count(w) for w in URGENT_WORDS)
    urgent_density = urgent_count / (len(text) + 1) * 1000

    row = pd.DataFrame([{
        "text": text,
        "num_urls": num_urls,
        "has_ip_url": int(len(ip_urls) > 0),
        "urgent_density": urgent_density,
    }])
    return row, num_urls, ip_urls, found_words


st.set_page_config(page_title="Phishing Email Detector", page_icon="🛡️")
st.title("🛡️ Phishing Email Detector")
st.write("Paste an email below to check whether it looks like a phishing attempt.")

email = st.text_area("Email text", height=250)

if st.button("Check email"):
    if not email.strip():
        st.warning("Please paste an email first.")
    else:
        row, num_urls, ip_urls, found_words = extract_features(email)
        prediction = model.predict(row)[0]
        score = model.decision_function(row)[0]

        if prediction == 1:
            st.error(f"⚠️ Phishing detected (model score: {score:.2f})")
        else:
            st.success(f"✅ Looks safe (model score: {score:.2f})")

        st.subheader("Red flags")
        flags = []
        if ip_urls:
            flags.append(f"Link uses a raw IP address instead of a domain: {', '.join(ip_urls)}")
        if found_words:
            flags.append(f"Urgent or tempting words: {', '.join(found_words)}")
        if num_urls:
            flags.append(f"Number of links in the email: {num_urls}")

        if flags:
            for f in flags:
                st.write("• " + f)
        else:
            st.write("No obvious red flags found.")

        st.caption("Score above 0 = phishing, below 0 = safe. The further from 0, the more confident the model.")