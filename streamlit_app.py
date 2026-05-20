import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/upload-pdf/"


st.set_page_config(
    page_title="AI Document Insight Generator",
    layout="wide"
)


st.title("AI Document Insight Generator")

st.write(
    "Upload PDFs and generate insights using Generative AI"
)


uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)


if uploaded_file is not None:

    st.success("PDF Uploaded Successfully")

    if st.button("Analyze Document"):

        with st.spinner("Analyzing document..."):

            files = {
                "file": (
                    uploaded_file.name,
                    uploaded_file,
                    "application/pdf"
                )
            }

            try:

                response = requests.post(
                    API_URL,
                    files=files
                )

                result = response.json()

                if "error" in result:

                    st.error(result["error"])

                else:

                    st.subheader("File Name")
                    st.write(result["filename"])

                    

                    st.subheader("AI Analysis")
                    st.write(result["ai_analysis"])

            except Exception as e:

                st.error(f"Connection Error: {str(e)}")