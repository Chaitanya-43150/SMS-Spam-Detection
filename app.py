
import streamlit as st
import joblib

st.set_page_config(
    page_title="SMS Spam Detector",
    page_icon="📩",
    layout="centered"
)

# Load model and vectorizer
model = joblib.load("spam_model.pkl")
tfidf = joblib.load("tfidf_vectorizer.pkl")

# Title
st.title("📩 SMS Spam Detection")
st.write("Enter a message to check whether it is Spam or Ham.")

# Input
message = st.text_area("Enter your SMS message:")

if st.button("Check Message"):

    if message.strip():

        transformed = tfidf.transform([message])

        prediction = model.predict(transformed)[0]
        probabilities = model.predict_proba(transformed)[0]

        if prediction == 1:
            st.error("🚨 SPAM MESSAGE")
            st.write(
                f"Estimated Spam Probability: {probabilities[1]*100:.2f}%"
            )

        else:
            st.success("✅ HAM MESSAGE")
            st.write(
                f"Estimated Ham Probability: {probabilities[0]*100:.2f}%"
            )

    else:
        st.warning("Please enter a message!")
