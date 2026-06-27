# interview-prep

Paste a job description, get a set of tailored interview questions, and
practice answers with a simple voice-transcript scorer (stub — no mic required,
just type what you'd say).

Built for my own loop before a backend role search. The question generator is
rule-based off keywords in the posting; scoring is offline heuristics, not an
LLM bill.

## Backend

```bash
cd server
pip install -r requirements.txt
uvicorn app.main:app --reload
```

- `POST /questions/generate` – `{ job_description, count? }`
- `POST /answers/score` – `{ question, transcript, keywords? }`

## Frontend

```bash
cd web
npm install
npm run dev
```

Vite proxies `/api` to the FastAPI server in dev.

## Tests

```bash
pip install -r server/requirements.txt pytest httpx
pytest server -q
```

## License

MIT
