import { useState } from "react";
import { RAGResponse } from "../lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const CITATION_PATTERN = /\[(\d+)\]/g;

function renderAnswerWithCitations(answer: string) {
  const parts: React.ReactNode[] = [];
  let lastIndex = 0;
  let match: RegExpExecArray | null;
  CITATION_PATTERN.lastIndex = 0;
  while ((match = CITATION_PATTERN.exec(answer)) !== null) {
    if (match.index > lastIndex) {
      parts.push(answer.slice(lastIndex, match.index));
    }
    parts.push(
      <sup key={match.index} data-testid="citation-marker">
        {match[0]}
      </sup>
    );
    lastIndex = match.index + match[0].length;
  }
  if (lastIndex < answer.length) {
    parts.push(answer.slice(lastIndex));
  }
  return parts;
}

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
<<<<<<< HEAD
        const body = await res.json();
        setError(`Validation error: ${JSON.stringify(body.detail)}`);
        return;
      }
      if (res.status === 503) {
        setError("The backend is starting up -- please try again in a moment.");
        return;
      }
      if (!res.ok) {
        setError(`Unexpected error (${res.status}).`);
        return;
      }
      const data: RAGResponse = await res.json();
      setResult(data);
    } catch {
      setError("Could not reach the backend.");
=======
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
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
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
<<<<<<< HEAD
      <button onClick={submit} disabled={!question}>Ask</button>
      {loading && <p>Thinking…</p>}
      {error && <p role="alert">{error}</p>}
      {result && (
        <div>
          <p>{renderAnswerWithCitations(result.answer)}</p>
          <p>Confidence: {result.confidence.toFixed(2)}</p>
          {result.citations.length > 0 && (
            <ul>
              {result.citations.map((c) => (
                <li key={c.chunk_id}>
                  Source {c.chunk_id} (score {c.score.toFixed(2)})
                </li>
              ))}
            </ul>
          )}
        </div>
      )}
=======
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
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    </main>
  );
}
