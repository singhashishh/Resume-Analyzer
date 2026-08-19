# 📄 Resume Analyzer & Job Description Matcher

<div align="center">

### 🚀 AI-Powered Resume Analysis & Job Matching

**Upload Resume → Extract Information → Compare with Job Description → Get ATS Match Score & Insights**

</div>

---

## 📌 Overview

**Resume Analyzer** is an AI-powered application that analyzes resume PDFs and compares them with a given Job Description (JD).

The application uses **Groq LLM + LangChain** to extract structured resume information and generate useful recruitment insights such as:

- 👤 Candidate information
- 🎓 Education
- 💼 Experience
- 🛠️ Technical skills
- 📊 ATS match score
- ✅ Matched skills
- ❌ Missing skills
- 💡 Strengths and gaps
- 📝 Recruiter summary

The project was built to explore practical applications of **Generative AI, LLMs, structured outputs, prompt engineering, and Streamlit**.

---

## ✨ Features

### 📄 Resume Parsing

- Upload a resume in PDF format
- Extract candidate name
- Extract email and phone number
- Extract education
- Extract experience
- Extract technical skills

### 🤖 AI-Powered Structured Extraction

The application uses:

- **Groq LLM**
- **LangChain**
- **Pydantic**
- **Prompt Engineering**
- Structured AI outputs

Instead of returning unstructured text, the model converts the resume into structured data.

### 📊 Job Description Matching

Compare a resume with a Job Description and generate:

- ATS Match Score
- Matched Skills
- Missing Skills
- Strengths
- Gaps
- Recruiter Summary

### 📥 Export Results

Users can download:

- Parsed Resume JSON
- Job Description Match JSON

---

## 🧠 How It Works

```text
Resume PDF
    │
    ▼
PyPDFLoader
    │
    ▼
Resume Text Extraction
    │
    ▼
LangChain Prompt
    │
    ▼
Groq LLM
    │
    ▼
Structured Resume Data
    │
    ├───────────────┐
    │               │
    ▼               ▼
Resume         Job Description
    │               │
    └───────┬───────┘
            ▼
      AI Resume Matcher
            │
            ▼
      ATS Match Analysis
            │
            ▼
    Streamlit Dashboard
```

---

## 🛠️ Tech Stack

| Category | Technology |
|---|---|
| Language | Python |
| LLM | Groq |
| AI Framework | LangChain |
| Data Validation | Pydantic |
| PDF Processing | PyPDF / PyPDFLoader |
| Web Framework | Streamlit |
| Environment | Python Dotenv |

---

## 📂 Project Structure

```text
Resume-Analyzer/
│
├── images/
│   ├── frontend_web.png
│   └── code_web.png
│
├── main.py
├── matcher.py
├── models.py
├── parser.py
├── prompts.py
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

> 🔐 API keys and local files are intentionally excluded from the repository.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/singhashishh/Resume-Analyzer.git
cd Resume-Analyzer
```

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv .venv
```

Activate it:

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

⚠️ **Never commit your `.env` file or expose your API key publicly.**

---

# ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run main.py
```

Alternatively:

```bash
python -m streamlit run main.py
```

The application will open in your browser.

---

# 📖 Application Workflow

### Step 1 — Upload Resume

Upload your resume PDF through the Streamlit interface.

↓

### Step 2 — Extract Resume

The PDF is processed and converted into text.

↓

### Step 3 — AI Analysis

LangChain sends the extracted content to the Groq LLM.

↓

### Step 4 — Structured Resume

The model extracts structured information using Pydantic models.

↓

### Step 5 — Add Job Description

Paste the Job Description you want to compare against.

↓

### Step 6 — Resume Matching

The AI compares the resume with the JD.

↓

### Step 7 — Generate Insights

The application generates:

- Match Score
- Matched Skills
- Missing Skills
- Strengths
- Gaps
- Recruiter Summary

↓

### Step 8 — Export Results

Download the generated analysis as JSON.

---

# 📊 Example Output

### Parsed Resume

```json
{
  "name": "John Doe",
  "email": "john@gmail.com",
  "phone_number": "9876543210",
  "skills": [
    "Python",
    "SQL",
    "LangChain"
  ]
}
```

### JD Match Result

```json
{
  "match_score": 87,
  "matched_skills": [
    "Python",
    "SQL"
  ],
  "missing_skills": [
    "Docker",
    "FastAPI"
  ],
  "summary": "Candidate is a strong fit for the role."
}
```

---

# 📸 Application Preview

## 🌐 Frontend

<p align="center">
  <img src="images/frontend_web.png" alt="Resume Analyzer Frontend" width="900">
</p>

## 💻 Project

<p align="center">
  <img src="images/code_web.png" alt="Resume Analyzer Code" width="900">
</p>

---

# 🎯 What I Learned

Through this project, I explored and implemented:

- Generative AI application development
- Prompt Engineering
- LangChain
- Groq API integration
- Structured LLM outputs
- Pydantic models
- PDF text extraction
- Resume parsing
- ATS-style resume matching
- Streamlit application development
- Environment variable management
- JSON data processing

---

# 🚀 Future Improvements

Some features I plan to explore:

- [ ] DOCX resume support
- [ ] OCR for scanned resumes
- [ ] Resume improvement suggestions
- [ ] Skill-gap visualization
- [ ] More detailed ATS analysis
- [ ] Multiple resume comparison
- [ ] Cover Letter Generator
- [ ] Interview Question Generator
- [ ] LinkedIn Profile Analysis
- [ ] Job recommendation system

---

# 🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository
2. Create a new branch
3. Make your changes
4. Commit your changes
5. Push the branch
6. Open a Pull Request

---

# ⭐ If You Like This Project

If you find **Resume Analyzer** useful or interesting, consider giving the repository a ⭐.

It helps the project get more visibility and motivates further development.

---

<div align="center">

### Built with Python, LangChain, Groq & Streamlit

**Made by Ashish Singh**

⭐ Keep Building • Keep Learning • Keep Improving

</div>
