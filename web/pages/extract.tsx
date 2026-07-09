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
      const data: ExtractResponse = await res.json();
      setResult(data);
    } catch {
      setError("Could not reach the backend.");
=======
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
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    }
  }

  return (
    <main>
      <h1>Extract — Named Entity Recognition</h1>
      <textarea value={text} onChange={(e) => setText(e.target.value)} />
      <button onClick={submit} disabled={!text}>Extract</button>
<<<<<<< HEAD
      {error && <p role="alert">{error}</p>}
      {result && (
        <ul>
          {result.entities.map((ent, i) => (
            <li key={i} data-testid="entity-span">
              <strong>{ent.text}</strong> ({ent.label}) [{ent.start}-{ent.end}]
            </li>
          ))}
        </ul>
      )}
=======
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
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    </main>
  );
}
