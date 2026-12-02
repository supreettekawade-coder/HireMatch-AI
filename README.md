
# HireMatch AI

An AI-powered job matching and resume screening system that helps job seekers discover suitable job opportunities and recruiters identify relevant candidates based on their skills and profiles.

## Project Overview

HireMatch AI is a college-level prototype designed to simplify the recruitment process using Natural Language Processing (NLP) and machine learning techniques.

The system provides two main modules:
- **Job Seeker:** Matches candidate skills and profile information with available job opportunities.
- **Recruiter:** Allows recruiters to create job requirements, upload multiple resumes, and screen candidates based on their suitability.


## Key Features

### Job Seeker Module
- Enter candidate skills and profile information.
- Get job recommendations based on skill matching.
- View skill match percentage and text similarity scores.
- Identify matching and missing skills.

### Recruiter Module
- Create job requirements.
- Upload multiple PDF resumes.
- Automatically extract resume text.
- Screen and rank candidates based on matching scores.
- View candidate analysis.
- Export screening results as a CSV file.

### Matching Engine
- TF-IDF vectorization for text comparison.
- Cosine similarity for measuring textual similarity.
- Skill overlap analysis.
- Combined matching score using skill matching and text similarity.


## Technology Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- FastAPI
- Uvicorn

### Machine Learning & NLP
- Scikit-learn
- TF-IDF Vectorization
- Cosine Similarity

### Resume Processing
- PyMuPDF
- PDF text extraction

### Development Tools
- Visual Studio Code
- Git
- GitHub


## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/supreettekawade-coder/HireMatch-AI.git
cd HireMatch-AI
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r backend/requirements.txt
```

### 5. Start the Backend Server

```bash
python -m uvicorn backend.main:app
```

### 6. Open the Frontend

Open `index.html` using VS Code Live Server.

### 7. Access API Documentation

Open the following URL in your browser:

http://127.0.0.1:8000/docs

## Project Status

Currently developed as a college-level prototype. The core Job Seeker and Recruiter workflows, resume screening, and candidate analysis features have been implemented and tested.
