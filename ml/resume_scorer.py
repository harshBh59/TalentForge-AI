"""
Resume scoring — a transparent, rule-based score (0-100) derived from
the parsed resume, plus human-readable feedback. Deliberately simple
and explainable rather than a black-box model.
"""

from __future__ import annotations

from config import SKILL_KEYWORDS

IDEAL_WORD_COUNT_RANGE = (350, 900)
IDEAL_SECTION_COUNT = 4  # e.g. summary, experience, education, skills


def score_resume(parsed: dict) -> tuple[float, str]:
    feedback_lines = []
    score = 0.0

    # --- Skills coverage (40 points) ---
    skill_count = len(parsed.get("skills", []))
    skill_points = min(skill_count / 8, 1.0) * 40
    score += skill_points
    if skill_count < 5:
        feedback_lines.append(
            f"Only {skill_count} recognized skills found — consider adding more "
            "role-relevant technical and soft skills."
        )
    else:
        feedback_lines.append(f"Good skill coverage: {skill_count} relevant skills detected.")

    # --- Contact completeness (10 points) ---
    contact_points = 0
    if parsed.get("email"):
        contact_points += 5
    else:
        feedback_lines.append("No email address detected — make sure it's clearly listed.")
    if parsed.get("phone"):
        contact_points += 5
    else:
        feedback_lines.append("No phone number detected.")
    score += contact_points

    # --- Length / depth (25 points) ---
    word_count = parsed.get("word_count", 0)
    low, high = IDEAL_WORD_COUNT_RANGE
    if word_count < low:
        length_points = (word_count / low) * 25
        feedback_lines.append("Resume looks short — add more detail on impact and results.")
    elif word_count > high:
        overflow_ratio = min((word_count - high) / high, 1.0)
        length_points = 25 * (1 - 0.5 * overflow_ratio)
        feedback_lines.append("Resume is quite long — consider trimming to the most relevant points.")
    else:
        length_points = 25
        feedback_lines.append("Resume length is in a good range.")
    score += length_points

    # --- Structure / sections (25 points) ---
    sections = parsed.get("sections", {})
    section_points = min(len(sections) / IDEAL_SECTION_COUNT, 1.0) * 25
    score += section_points
    if len(sections) < IDEAL_SECTION_COUNT:
        feedback_lines.append(
            "Consider using clear section headers (Summary, Experience, Education, Skills) "
            "to improve readability and ATS parsing."
        )

    score = round(min(score, 100.0), 1)
    feedback = " ".join(feedback_lines)
    return score, feedback


def missing_skills_for_role(current_skills: list[str], target_keywords: list[str]) -> list[str]:
    current = {s.lower() for s in current_skills}
    return [k for k in target_keywords if k.lower() not in current]
