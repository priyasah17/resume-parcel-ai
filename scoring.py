"""Pure helpers for resume/job match scores (kept Streamlit-free for tests)."""


def validate_score(score: float) -> float:
    """Return score if it is a valid match percentage, else raise."""
    if not 0 <= score <= 100:
        raise ValueError("AI returned a score outside 0–100.")
    return score


def skill_match_percent(required_skills, resume_skills) -> int:
    """Percentage of required skills present in the resume (case-insensitive)."""
    if not required_skills:
        return 100
    resume = {s.strip().lower() for s in resume_skills}
    matched = sum(1 for s in required_skills if s.strip().lower() in resume)
    return round(matched / len(required_skills) * 100)
