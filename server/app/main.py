from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from .questions import generate_questions, summarize_role
from .scoring import score_voice_answer

app = FastAPI(title="interview-prep")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)


class GenerateRequest(BaseModel):
    job_description: str = Field(min_length=20)
    count: int = Field(default=8, ge=1, le=20)


class ScoreRequest(BaseModel):
    question: str
    transcript: str
    keywords: list[str] | None = None


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/questions/generate")
def gen_questions(body: GenerateRequest):
    qs = generate_questions(body.job_description, body.count)
    return {"summary": summarize_role(body.job_description), "questions": qs}


@app.post("/answers/score")
def score_answer(body: ScoreRequest):
    return score_voice_answer(body.transcript, body.question, body.keywords)
