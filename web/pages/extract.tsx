import { useState } from "react";
import { ExtractResponse } from "../lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function ExtractPage() {
  const [text, setText] = useState("");
  const [result, setResult] = useState<ExtractResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function submit() {
    setError(null);
    setResult(null);
    try {
      const res = await fetch(`${API_URL}/extract`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text }),
      });
      if (res.status === 422) {
        setError("Validation error: please enter 1-5000 characters.");
        return;
      }
      if (res.status === 503) {
        setError("Backend not ready. Try again later.");
        return;
      }
      const data = (await res.json()) as ExtractResponse;
      setResult(data);
    } catch (err) {
      setError("Unexpected error. Please try again.");
    }
  }

  return (
    <main>
      <h1>Extract — Named Entity Recognition</h1>
      <textarea value={text} onChange={(e) => setText(e.target.value)} />
      <button onClick={submit} disabled={!text}>Extract</button>
      {error ? <p>{error}</p> : null}
      {result ? (
        <div>
          {result.entities.map((entity, index) => (
            <span key={index} data-testid="entity-span">
              {entity.text} ({entity.label})
            </span>
          ))}
        </div>
      ) : null}
    </main>
  );
}
