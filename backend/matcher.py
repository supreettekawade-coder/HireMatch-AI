
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def match_jobs(candidate_skills, candidate_profile, jobs):

    results = []

    # Normalize candidate skills
    candidate = {
        skill.strip().lower()
        for skill in candidate_skills
        if skill.strip()
    }

    # Compare candidate with each job
    for job in jobs:

        required = {
            skill.strip().lower()
            for skill in job.get("required_skills", [])
            if skill.strip()
        }

        common = candidate & required
        missing = required - candidate

        if required:
            match_percentage = (
                len(common) / len(required)
            ) * 100
        else:
            match_percentage = 0

        results.append({
            "title": job.get("title", "Unknown Job"),
            "match_percentage": round(match_percentage, 2),
            "matching_skills": sorted(common),
            "missing_skills": sorted(missing)
        })

    # Compare candidate profile with complete job descriptions
    if jobs:

        job_descriptions = [
            " ".join([
                job.get("title", ""),
                job.get("description", ""),
                "Required skills: " + ", ".join(
                    job.get("required_skills", [])
                )
            ])
            for job in jobs
        ]

        candidate_text = candidate_profile or ""

        documents = [candidate_text] + job_descriptions

        try:
            vectorizer = TfidfVectorizer(
                stop_words="english",
                ngram_range=(1, 2)
            )

            tfidf_matrix = vectorizer.fit_transform(documents)

            similarity_scores = cosine_similarity(
                tfidf_matrix[0:1],
                tfidf_matrix[1:]
            )[0]

        except ValueError:
            similarity_scores = [0] * len(jobs)

        # Calculate final combined score
        for i, result in enumerate(results):

            text_similarity = similarity_scores[i] * 100

            result["text_similarity"] = round(
                text_similarity, 2
            )

            result["combined_score"] = round(
                0.7 * result["match_percentage"]
                + 0.3 * result["text_similarity"],
                2
            )

    # Sort candidates/jobs by combined score
    results.sort(
        key=lambda x: x.get("combined_score", 0),
        reverse=True
    )

    return results