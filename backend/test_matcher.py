from matcher import match_jobs

# Candidate information
candidate_skills = [
    "Python",
    "Pandas",
    "NumPy",
    "SQL",
    "Excel",
    "Git"
]

candidate_profile = """
I know Python, Pandas, NumPy, SQL, Excel and Git.
I am interested in Python programming and data analysis.
"""

# Available jobs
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

# Run matching engine
results = match_jobs(candidate_skills, candidate_profile, jobs)

# Display results
for job in results:
    print("\nJob:", job["title"])
    print("Skill Match:", job["match_percentage"], "%")
    print("Text Similarity:", job["text_similarity"], "%")
    print("Combined Score:", job["combined_score"])
    print("Matching Skills:", job["matching_skills"])
    print("Missing Skills:", job["missing_skills"])