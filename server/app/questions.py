from __future__ import annotations

import re

_CATEGORIES = {
    "backend": ["api", "database", "sql", "rest", "graphql", "microservice", "cache", "queue"],
    "frontend": ["react", "vue", "css", "ui", "accessibility", "browser", "dom"],
    "devops": ["docker", "kubernetes", "ci/cd", "deploy", "aws", "terraform", "monitoring"],
    "system": ["distributed", "consistency", "latency", "scale", "sharding", "cap theorem"],
    "behavioral": ["team", "conflict", "deadline", "mentor", "leadership", "communication"],
}


_TEMPLATES = {
    "backend": [
        "How would you design a {topic} API for this role?",
        "Walk me through debugging a slow {topic} query in production.",
        "What trade-offs would you consider when choosing {topic} here?",
    ],
    "frontend": [
        "How do you keep {topic} performant in a large React app?",
        "Describe how you'd test {topic} changes before shipping.",
        "What's your approach to {topic} when designs change mid-sprint?",
    ],
    "devops": [
        "How would you roll out {topic} without downtime?",
        "What alerts would you set up around {topic}?",
        "Tell me about a time {topic} broke prod and what you did.",
    ],
    "system": [
        "Sketch a system that handles {topic} at scale for this team.",
        "Where does {topic} show up in the architecture you'd propose?",
        "How do you reason about failure modes in {topic}?",
    ],
    "behavioral": [
        "Tell me about a situation involving {topic}.",
        "How do you handle {topic} when the team disagrees?",
        "Give an example where {topic} mattered in a past project.",
    ],
}


def _extract_topics(job_description: str) -> list[tuple[str, str]]:
    text = job_description.lower()
    found: list[tuple[str, str]] = []
    for cat, keywords in _CATEGORIES.items():
        for kw in keywords:
            if kw in text:
                found.append((cat, kw))
    if not found:
        found.append(("backend", "the stack mentioned in the posting"))
    return found


def generate_questions(job_description: str, count: int = 8) -> list[dict]:
    topics = _extract_topics(job_description)
    questions: list[dict] = []
    i = 0
    while len(questions) < count:
        cat, topic = topics[i % len(topics)]
        template = _TEMPLATES[cat][len(questions) % len(_TEMPLATES[cat])]
        questions.append(
            {
                "id": f"q{len(questions) + 1}",
                "category": cat,
                "topic": topic,
                "text": template.format(topic=topic),
            }
        )
        i += 1
    return questions


def summarize_role(job_description: str) -> str:
    lines = [ln.strip() for ln in job_description.splitlines() if ln.strip()]
    snippet = " ".join(lines[:3])
    snippet = re.sub(r"\s+", " ", snippet)
    return snippet[:200] + ("..." if len(snippet) > 200 else "")
