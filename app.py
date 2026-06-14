import streamlit as st
from PyPDF2 import PdfReader

st.title("PDF Retrieval Chatbot")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    pdf = PdfReader(uploaded_file)

    text = ""
    for page in pdf.pages:
        if page.extract_text():
            text += page.extract_text()

    query = st.text_input("Ask a question")

    if query:
        if query.lower() in text.lower():
            st.success("Relevant information found in document.")
        else:
            st.warning("No relevant information found.")
            query = st.text_input("Ask a question")
            if query:
                words = query.lower().split()
                found = False
                for word in words:
                    if word in text.lower():
                        found = True
                        break
                    if found:
                        st.success("Relevant information found in document.")
                    else:
                        st.warning("No relevant information found.")