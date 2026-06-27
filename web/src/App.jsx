import { useState } from "react";

const API = import.meta.env.DEV ? "/api" : "http://localhost:8000";

export default function App() {
  const [job, setJob] = useState(
    "Backend engineer with Python, FastAPI, PostgreSQL, and Docker experience."
  );
  const [questions, setQuestions] = useState([]);
  const [summary, setSummary] = useState("");
  const [loading, setLoading] = useState(false);
  const [active, setActive] = useState(null);
  const [transcript, setTranscript] = useState("");
  const [score, setScore] = useState(null);

  async function generate() {
    setLoading(true);
    setScore(null);
    try {
      const r = await fetch(`${API}/questions/generate`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ job_description: job, count: 6 }),
      });
      const data = await r.json();
      setQuestions(data.questions);
      setSummary(data.summary);
      setActive(data.questions[0]?.id ?? null);
    } finally {
      setLoading(false);
    }
  }

  async function scoreAnswer() {
    const q = questions.find((x) => x.id === active);
    if (!q) return;
    const r = await fetch(`${API}/answers/score`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question: q.text, transcript }),
    });
    setScore(await r.json());
  }

  const current = questions.find((q) => q.id === active);

  return (
    <div style={{ fontFamily: "system-ui", maxWidth: 720, margin: "2rem auto", padding: "0 1rem" }}>
      <h1>interview-prep</h1>
      <p>Paste a job description, get practice questions, type a voice-answer stub.</p>

      <textarea
        rows={6}
        style={{ width: "100%", marginBottom: 8 }}
        value={job}
        onChange={(e) => setJob(e.target.value)}
      />
      <button onClick={generate} disabled={loading}>
        {loading ? "Generating…" : "Generate questions"}
      </button>

      {summary && <p style={{ color: "#555" }}>{summary}</p>}

      {questions.length > 0 && (
        <div style={{ display: "flex", gap: "1.5rem", marginTop: "1.5rem" }}>
          <ul style={{ listStyle: "none", padding: 0, flex: 1 }}>
            {questions.map((q) => (
              <li key={q.id} style={{ marginBottom: 8 }}>
                <button
                  type="button"
                  onClick={() => { setActive(q.id); setScore(null); }}
                  style={{ fontWeight: active === q.id ? 700 : 400 }}
                >
                  [{q.category}] {q.text.slice(0, 48)}…
                </button>
              </li>
            ))}
          </ul>

          <div style={{ flex: 2 }}>
            {current && (
              <>
                <h3>{current.text}</h3>
                <textarea
                  rows={5}
                  style={{ width: "100%" }}
                  placeholder="Pretend this is your spoken answer…"
                  value={transcript}
                  onChange={(e) => setTranscript(e.target.value)}
                />
                <button onClick={scoreAnswer} style={{ marginTop: 8 }}>Score answer</button>
                {score && (
                  <pre style={{ background: "#f4f4f4", padding: 12, marginTop: 12 }}>
                    {JSON.stringify(score, null, 2)}
                  </pre>
                )}
              </>
            )}
          </div>
        </div>
      )}
    </div>
  );
}
