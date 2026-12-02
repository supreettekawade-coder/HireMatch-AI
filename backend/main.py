import pymupdf
from fastapi import UploadFile, File, Form, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI
from pydantic import BaseModel

from backend.matcher import match_jobs

# Create FastAPI application
app = FastAPI(
    title="HireMatch AI",
    description="AI-powered Job Matching System",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Define the candidate information we expect
class CandidateRequest(BaseModel):
    candidate_skills: list[str]
    candidate_profile: str


# Sample jobs
jobs = [
    {
        "title": "Python Developer",
        "required_skills": ["Python", "SQL", "Git"],
        "description": "Develop applications using Python, SQL and Git."
    },
    {
        "title": "Data Analyst",
        "required_skills": ["Python", "SQL", "Pandas", "Excel"],
        "description": "Analyze data using Python, Pandas, SQL and Excel."
    },
    {
        "title": "Web Developer",
        "required_skills": ["HTML", "CSS", "JavaScript"],
        "description": "Build websites using HTML, CSS and JavaScript."
    }
]


def explain_match(result):

    matching = result["matching_skills"]
    missing = result["missing_skills"]

    if matching and missing:
        explanation = (
            f"Candidate matches {len(matching)} required skills: "
            f"{', '.join(matching)}. "
            f"Missing skills: {', '.join(missing)}."
        )

    elif matching and not missing:
        explanation = (
            f"Candidate matches all required skills: "
            f"{', '.join(matching)}."
        )

    else:
        explanation = (
            "Candidate does not match any of the required skills."
        )

    return explanation


# Home route
@app.get("/")
def home():
    return {
        "message": "Welcome to HireMatch AI Backend!",
        "status": "Running successfully"
    }


# Job matching route
@app.post("/match")
def get_job_matches(candidate: CandidateRequest):

    results = match_jobs(
        candidate.candidate_skills,
        candidate.candidate_profile,
        jobs
    )

    for result in results:
        result["explanation"] = explain_match(result)


    return {
        "candidate_skills": candidate.candidate_skills,
        "job_recommendations": results
    }



@app.post("/screen-candidates")
async def screen_candidates(
    job_title: str = Form(...),
    experience: str = Form(""),
    education: str = Form(""),
    skills: str = Form(...),
    description: str = Form(""),
    resumes: list[UploadFile] = File(...)
):
    required_skills = [
        skill.strip()
        for skill in skills.split(",")
        if skill.strip()
    ]

    if not resumes:
        raise HTTPException(
            status_code=400,
            detail="Please upload at least one resume."
        )

    job = {
        "title": job_title,
        "required_skills": required_skills,
        "description": (
            f"{description} Experience: {experience}. "
            f"Education: {education}. "
            f"Required skills: {', '.join(required_skills)}"
        )
    }

    screened_candidates = []

    for resume in resumes:
        if not resume.filename.lower().endswith(".pdf"):
            continue

        try:
            pdf_bytes = await resume.read()

            with pymupdf.open(stream=pdf_bytes, filetype="pdf") as pdf:
                resume_text = "\n".join(
                    page.get_text()
                    for page in pdf
                ).strip()

            if not resume_text:
                screened_candidates.append({
                    "file_name": resume.filename,
                    "error": "No readable text found in this PDF."
                })
                continue

            # Find required skills mentioned in the resume
            resume_text_lower = resume_text.lower()

            candidate_skills = [
                skill for skill in required_skills
                if skill.lower() in resume_text_lower
            ]

            # Reuse the existing matching engine
            results = match_jobs(
                candidate_skills,
                resume_text,
                [job]
            )

            result = results[0]

            screened_candidates.append({
                "file_name": resume.filename,
                "candidate_skills": candidate_skills,
                "match_percentage": result["match_percentage"],
                "text_similarity": result["text_similarity"],
                "combined_score": result["combined_score"],
                "matching_skills": result["matching_skills"],
                "missing_skills": result["missing_skills"],
                "explanation": explain_match(result)
            })

        except Exception as error:
            screened_candidates.append({
                "file_name": resume.filename,
                "error": str(error)
            })