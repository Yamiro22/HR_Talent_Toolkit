def score_candidate_against_job(candidate_skills: str, job_description: str) -> float:
    """
    Returns a simple % match score based on keyword overlap.
    Lowercase, split into words, compare intersections.
    """
    if not candidate_skills or not job_description:
        return 0.0

    cand_tokens = {w.strip().lower() for w in candidate_skills.replace(",", " ").split()}
    job_tokens = {w.strip().lower() for w in job_description.replace(",", " ").split()}

    if not cand_tokens:
        return 0.0

    overlap = cand_tokens.intersection(job_tokens)
    score = (len(overlap) / len(cand_tokens)) * 100
    return round(score, 2)
