# 📄 AI Resume Screening System

An AI-based Resume Screening System that automatically compares multiple resumes with a given Job Description and ranks candidates based on their relevance.

The system uses **Natural Language Processing (NLP)** techniques such as **TF-IDF Vectorization** and **Cosine Similarity** to calculate the similarity between a Job Description and uploaded resumes.

---

## 🚀 Features

* Enter a Job Description
* Upload multiple Resume PDFs
* Extract text automatically from PDF resumes
* Convert resume and job description text into TF-IDF vectors
* Compare resumes with the Job Description
* Calculate Cosine Similarity scores
* Rank resumes based on similarity percentage
* Display resume ranking in a table
* Identify the best matching resume
* Download screening results as a CSV file

---

## 🧠 How It Works

The Resume Screening System follows the workflow below:

```text
Job Description
       │
       ▼
Upload Multiple Resume PDFs
       │
       ▼
Extract Resume Text
       │
       ▼
Create Document Collection
       │
       ▼
TF-IDF Vectorization
       │
       ▼
Cosine Similarity
       │
       ▼
Calculate Similarity Score
       │
       ▼
Rank Resumes
       │
       ▼
Display Best Matching Resume
```

### 1. Job Description Input

The recruiter enters the Job Description containing the required skills, technologies, experience, and job requirements.

### 2. Resume Upload

Multiple resumes can be uploaded in PDF format using the Streamlit interface.

### 3. PDF Text Extraction

The system uses **PyMuPDF (`fitz`)** to extract text from every uploaded resume.

### 4. TF-IDF Vectorization

TF-IDF converts the Job Description and resume text into numerical vectors.

It gives importance to relevant and meaningful words while reducing the importance of commonly occurring words.

### 5. Cosine Similarity

Cosine Similarity measures the similarity between the Job Description vector and each Resume vector.

The similarity score ranges from:

```text
0 → No Similarity
1 → Very High Similarity
```

The score is converted into a percentage for easier interpretation.

### 6. Resume Ranking

Resumes are sorted in descending order based on their similarity score.

The resume with the highest similarity score is selected as the **Best Match**.

---

## 🛠️ Technologies Used

| Technology   | Purpose                      |
| ------------ | ---------------------------- |
| Python       | Core Programming Language    |
| Streamlit    | Web Application Interface    |
| Scikit-learn | TF-IDF and Cosine Similarity |
| PyMuPDF      | PDF Text Extraction          |
| Pandas       | Data Processing and Ranking  |

---

## 📂 Project Structure

```text
resume-screening-system/
│
├── app.py
├── utils.py
└── README.md
```

### `app.py`

Contains the main Streamlit application and resume screening logic.

### `utils.py`

Contains utility functions used to extract text from uploaded PDF resumes.

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-repository-url>
```

### 2. Navigate to the Project Directory

```bash
cd resume-screening-system
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Run the Streamlit application using:

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 📦 Requirements

```text
streamlit
scikit-learn
pandas
pymupdf
```

---

## 📊 Resume Comparison Process

Suppose the Job Description requires:

```text
Python
Machine Learning
FastAPI
SQL
Git
```

The system compares the Job Description with each resume.

Example result:

| Rank | Resume       | Similarity |
| ---- | ------------ | ---------- |
| 1    | Resume_1.pdf | 91.40%     |
| 2    | Resume_3.pdf | 78.20%     |
| 3    | Resume_2.pdf | 54.60%     |

The resume with the highest similarity percentage is considered the best match.

---

## 🔍 Core Logic

```python
documents = [job_description] + resumes

vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(documents)

similarities = cosine_similarity(
    tfidf_matrix[0:1],
    tfidf_matrix[1:]
).flatten()
```

The Job Description is stored at index `0`, while all resumes are stored from index `1` onwards.

Cosine Similarity compares the Job Description vector with every Resume vector.

---

## 🔮 Future Enhancements

* Machine Learning-based Hire/Reject prediction
* Resume information parsing into JSON
* Skills extraction from resumes
* Education and experience extraction
* ATS score calculation
* Required and missing skills detection
* Integration with a trained ML model
* React frontend and FastAPI backend
* MongoDB database integration
* Recruiter dashboard
* Resume preview
* Candidate filtering
* AI-based resume recommendations
* Semantic similarity using BERT or Sentence Transformers

---

## 🎯 Project Objective

The main objective of this project is to automate the initial resume screening process and reduce the time required by recruiters to manually analyze multiple resumes.

The system helps identify candidates whose resumes are most relevant to the given Job Description.

---

## 👨‍💻 Author

**Siddharth Kanim**

AI / Machine Learning Developer

---

## ⭐ Support

If you find this project useful, consider giving the repository a ⭐ on GitHub.
