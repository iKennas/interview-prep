from fastapi.testclient import TestClient

from app.main import app
from app.questions import generate_questions
from app.scoring import score_voice_answer

client = TestClient(app)

JOB = """
Senior Backend Engineer — Python, FastAPI, PostgreSQL, Docker.
You'll design APIs, improve CI/CD, and mentor junior devs.
"""


def test_generate_questions_finds_topics():
    qs = generate_questions(JOB, count=5)
    assert len(qs) == 5
    cats = {q["category"] for q in qs}
    assert "backend" in cats or "devops" in cats


def test_api_generate():
    r = client.post("/questions/generate", json={"job_description": JOB, "count": 4})
    assert r.status_code == 200
    data = r.json()
    assert len(data["questions"]) == 4
    assert data["summary"]


def test_score_empty_transcript():
    out = score_voice_answer("", "How do you design APIs?")
    assert out["score"] == 0.0


def test_score_with_example():
    text = (
        "When I built our billing API at my last job, for example, "
        "we used FastAPI with PostgreSQL and added caching for hot reads."
    )
    out = score_voice_answer(text, "How would you design a billing API?")
    assert out["score"] > 0.4
    assert out["words"] > 10


def test_api_score():
    r = client.post(
        "/answers/score",
        json={"question": "Tell me about Docker.", "transcript": "We used Docker in CI for reproducible builds."},
    )
    assert r.status_code == 200
    assert "score" in r.json()
