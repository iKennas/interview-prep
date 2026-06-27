from __future__ import annotations

import re


def score_voice_answer(transcript: str, question: str, keywords: list[str] | None = None) -> dict:
    """Offline stub scorer: length + keyword overlap + simple structure."""
    text = transcript.strip()
    if not text:
        return {"score": 0.0, "feedback": "No speech detected.", "words": 0}

    words = text.split()
    length_score = min(len(words) / 120.0, 1.0) * 0.4

    kws = keywords or _keywords_from_question(question)
    hits = sum(1 for k in kws if k.lower() in text.lower())
    keyword_score = (hits / max(len(kws), 1)) * 0.4

    has_example = 0.2 if re.search(r"\b(for example|when i|at my|we built)\b", text, re.I) else 0.0
    total = round(length_score + keyword_score + has_example, 3)

    feedback = []
    if len(words) < 40:
        feedback.append("Try a longer answer with a concrete example.")
    if hits == 0 and kws:
        feedback.append(f"Mention topics like: {', '.join(kws[:3])}.")
    if not has_example:
        feedback.append("Add a short story from past work.")

    return {
        "score": total,
        "feedback": " ".join(feedback) if feedback else "Solid structure for a practice run.",
        "words": len(words),
        "keywords_hit": hits,
    }


def _keywords_from_question(question: str) -> list[str]:
    stop = {"how", "what", "would", "you", "the", "a", "an", "for", "this", "role", "me", "through"}
    tokens = [t.strip("?,.") for t in question.lower().split()]
    return [t for t in tokens if t not in stop and len(t) > 3][:5]
