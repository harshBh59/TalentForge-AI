"""
Interview answer evaluation.
Uses a local HuggingFace sentiment pipeline for tone, plus a simple
keyword-overlap heuristic for relevance to the question asked.
"""

from __future__ import annotations

import functools
import re

from transformers import pipeline

from config import SENTIMENT_MODEL, INTERVIEW_QUESTIONS

STOPWORDS = {
    "the", "a", "an", "and", "or", "to", "of", "in", "on", "for", "is",
    "are", "was", "were", "be", "with", "you", "your", "i", "me", "my",
    "how", "what", "tell", "about", "do", "did", "that", "this",
}


@functools.lru_cache(maxsize=1)
def _load_sentiment_pipeline():
    return pipeline("sentiment-analysis", model=SENTIMENT_MODEL)


def get_questions_for_role(role: str) -> list[str]:
    role = (role or "general").lower().strip()
    return INTERVIEW_QUESTIONS.get(role, INTERVIEW_QUESTIONS["general"])


def _keywords(text: str) -> set[str]:
    words = re.findall(r"[a-zA-Z']+", text.lower())
    return {w for w in words if w not in STOPWORDS and len(w) > 2}


def relevance_score(question: str, answer: str) -> float:
    """Rough relevance heuristic: keyword overlap + answer length bonus.
    Returns a score from 0-100. Not a substitute for a real semantic model,
    but useful as a fast local signal.
    """
    q_words = _keywords(question)
    a_words = _keywords(answer)
    if not a_words:
        return 0.0

    overlap = len(q_words & a_words) / max(len(q_words), 1)
    length_bonus = min(len(answer.split()) / 80, 1.0)  # reward substantive answers
    score = (0.4 * overlap + 0.6 * length_bonus) * 100
    return round(min(score, 100.0), 1)


def evaluate_answer(question: str, answer: str) -> dict:
    if not answer or not answer.strip():
        return {
            "sentiment_label": "NEUTRAL",
            "sentiment_score": 0.0,
            "relevance_score": 0.0,
            "overall_score": 0.0,
        }

    sentiment_pipe = _load_sentiment_pipeline()
    result = sentiment_pipe(answer[:512])[0]  # truncate for model max length

    rel_score = relevance_score(question, answer)
    # Weight relevance heavier than tone — a confident but off-topic answer
    # should not score well.
    overall = round(0.75 * rel_score + 0.25 * (result["score"] * 100), 1)

    return {
        "sentiment_label": result["label"],
        "sentiment_score": round(result["score"], 3),
        "relevance_score": rel_score,
        "overall_score": overall,
    }
