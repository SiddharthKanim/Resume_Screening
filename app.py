import streamlit as st
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from utils import extract_text_from_pdf

st.set_page_config(
    page_title="AI Resume Screening",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening System")

st.markdown("---")

# Job Description

job_description = st.text_area(
    "Paste Job Description",
    height=250,
    placeholder="Paste Job Description Here..."
)

uploaded_files = st.file_uploader(
    "Upload Multiple Resume PDFs",
    type=["pdf"],
    accept_multiple_files=True
)

if st.button("Screen Resumes"):

    if job_description == "":
        st.warning("Please enter Job Description.")
        st.stop()

    if len(uploaded_files) == 0:
        st.warning("Please upload resumes.")
        st.stop()

    resumes = []
    names = []

    progress = st.progress(0)

    for i, pdf in enumerate(uploaded_files):

        text = extract_text_from_pdf(pdf)

        resumes.append(text)
        names.append(pdf.name)

        progress.progress((i + 1) / len(uploaded_files))

    documents = [job_description] + resumes

    vectorizer = TfidfVectorizer(stop_words="english")

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:]
    ).flatten()

    result = pd.DataFrame({
        "Resume": names,
        "Similarity Score": similarities
    })

    result["Similarity (%)"] = (result["Similarity Score"] * 100).round(2)

    result = result.sort_values(
        by="Similarity Score",
        ascending=False
    ).reset_index(drop=True)

    result.index = result.index + 1

    st.success("Screening Completed")

    st.subheader("Ranking")

    st.dataframe(
        result[["Resume", "Similarity (%)"]],
        use_container_width=True
    )

    csv = result.to_csv(index=False).encode()

    st.download_button(
        "Download Result CSV",
        csv,
        "ranking.csv",
        "text/csv"
    )

    st.markdown("---")

    st.subheader("Top Resume")

    st.metric(
        "Best Match",
        result.iloc[0]["Resume"],
        result.iloc[0]['Similarity (%)'] 
    )