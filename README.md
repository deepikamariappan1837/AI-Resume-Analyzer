# 📄 AI-Powered Resume Analyzer and Job Recommendation System

### Turn your skills into career opportunities.

## 📌 Project Overview

The AI-Powered Resume Analyzer is a Python-based application that analyses uploaded resumes, identifies technical skills, calculates job match percentages, and recommends suitable job roles based on the candidate's skills.

## ✨ Features

- Upload resumes in PDF format.
- Extract text from resumes automatically.
- Detect technical skills.
- Recommend suitable job roles.
- Calculate job match percentages.
- Rank job recommendations by matching percentage.
- Display required and matching skills.
- Generate downloadable PDF analysis reports.
- Reset and start a new analysis.

## 🛠️ Technologies Used

- Python
- Streamlit
- PyPDF2
- ReportLab
- Regular Expressions

## 📂 Project Structure

```text
AI_Resume_Analyzer/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Execution

1. Install Python.
2. Open the project folder in VS Code.
3. Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

5. Open the local URL displayed in the terminal.

## 🎯 Project Objective

To simplify resume analysis and help candidates discover suitable job opportunities based on their existing skills.

## 👩‍💻 Developed Using

Python and Streamlit.

## 📸 Project Screenshots

### 1. Homepage
![Homepage](screenshots/homepage.png)

### 2. Detected Skills
![Detected Skills](screenshots/detected_skills.png)

### 3. Resume Analysis
![Resume Analysis](screenshots/resume_analysis.png)

### 4. Job Recommendations
![Job Recommendations](screenshots/job_recommendation.png)

### 5. PDF Report Download
![PDF Download](screenshots/pdf_download.png)
