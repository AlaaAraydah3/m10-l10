import { useState } from "react";
import { RAGResponse } from "../lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function RagPage() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState<RAGResponse | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function submit() {
    setError(null);
    setResult(null);
    setLoading(true);
    try {
      const res = await fetch(`${API_URL}/rag/answer`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question, k: 4 }),
      });
      if (res.status === 422) {
        setError("Validation failed. Please check your question.");
        return;
      }
      if (res.status === 503) {
        setError("Backend not ready. Try again later.");
        return;
      }
      if (!res.ok) {
        setError("Unexpected backend error. Please try again.");
        return;
      }
      const data = (await res.json()) as RAGResponse;
      setResult(data);
    } catch (err) {
      setError("Unexpected error. Please try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main>
      <h1>RAG — Cited Answer</h1>
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask a recipe question..."
      />
      <button onClick={submit} disabled={!question || loading}>
        {loading ? "Loading..." : "Ask"}
      </button>
      {error ? <p>{error}</p> : null}
      {result ? (
        <div>
          <p>{result.answer}</p>
          <div>
            {result.citations.map((citation, index) => (
              <span key={index} data-testid="citation-marker">
                [{citation.chunk_id}] score: {citation.score.toFixed(2)}
              </span>
            ))}
          </div>
          <p>Confidence: {result.confidence.toFixed(2)}</p>
        </div>
      ) : null}
    </main>
  );
}
