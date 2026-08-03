import streamlit as st
import os
from document_reader import extract_text
from summarizer import summarize_meeting

st.set_page_config(page_title="Meeting Notes Summarizer", page_icon="📝")
st.title("📝 Meeting Notes Summarizer")
st.write("Upload a meeting transcript to get a summary, action items, and deadlines.")

uploaded_file = st.file_uploader("Upload transcript", type=["pdf", "docx", "txt"])

if uploaded_file:
    os.makedirs("uploads", exist_ok=True)
    file_path = f"uploads/{uploaded_file.name}"
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    transcript_text = extract_text(file_path)

    if st.button("Summarize"):
        with st.spinner("Reading transcript..."):
            result = summarize_meeting(transcript_text)
        st.markdown(result)