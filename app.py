import streamlit as st
import pandas as pd

st.title("🎓 Presidency University AI Assistant")

uploaded_file = st.file_uploader("Upload Academic Calendar (Excel)", type=["xlsx"])
user_input = st.text_input("Ask your question:")

if uploaded_file:
    df = pd.read_excel(uploaded_file)

    df = df.fillna("")   # ✅ IMPORTANT FIX

    # Combine all columns safely
    df["combined"] = df.apply(lambda row: " ".join(row.astype(str)), axis=1)

    st.success("✅ Excel uploaded successfully!")

    if user_input:
        user_input = user_input.lower()
        words = user_input.split()

        results = []

        for text in df["combined"]:
            text_lower = text.lower()

            if any(word in text_lower for word in words):
                results.append(f"📅 {text}")

        if results:
            for res in results[:10]:
                st.success(res)
        else:
            st.warning("🤔 No match found. Try keywords like exam, holiday, semester")