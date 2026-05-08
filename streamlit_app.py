import streamlit as st
import requests

st.title("Document Extraction System")

doc_type = st.selectbox(
    "Select Document Type",
    ["aadhaar"]
)

uploaded_file = st.file_uploader(
    "Upload Document"
)

if uploaded_file:

    files = {
        "file": uploaded_file.getvalue()
    }

    response = requests.post(
        f"http://127.0.0.1:8000/extract/{doc_type}",
        files=files
    )

    st.json(response.json())
