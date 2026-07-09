import { useState } from "react";
import { KGResponse } from "../lib/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

export default function KgPage() {
  const [question, setQuestion] = useState("");
  const [result, setResult] = useState<KGResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function submit() {
    setError(null);
    setResult(null);
    try {
      const res = await fetch(`${API_URL}/kg/query`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ question }),
      });
      if (res.status === 422) {
<<<<<<< HEAD
        const body = await res.json();
        const detail = body.detail;
        if (detail && detail.supported_patterns) {
          setError(
            `Unsupported question. Try one of: ${detail.supported_patterns.join(", ")}`
          );
        } else {
          setError(`Validation error: ${JSON.stringify(detail)}`);
        }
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
      const data: KGResponse = await res.json();
      setResult(data);
    } catch {
      setError("Could not reach the backend.");
=======
        const detail = await res.json();
        setError(
          `Unsupported question. Supported patterns: ${detail.detail.supported_patterns.join(", ")}`,
        );
        return;
      }
      if (!res.ok) {
        setError("Unexpected backend error. Please try again.");
        return;
      }
      const data = (await res.json()) as KGResponse;
      setResult(data);
    } catch (err) {
      setError("Unexpected error. Please try again.");
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    }
  }

  const columns = result && result.rows.length > 0 ? Object.keys(result.rows[0]) : [];

  return (
    <main>
      <h1>Knowledge Graph — Recipe Query</h1>
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="e.g. Find Sichuan recipes"
      />
      <button onClick={submit} disabled={!question}>Ask</button>
<<<<<<< HEAD
      {error && <p role="alert">{error}</p>}
      {result && (
        <>
=======
      {error ? <p>{error}</p> : null}
      {result ? (
        <div>
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
          <pre>{result.cypher}</pre>
          <table>
            <thead>
              <tr>
<<<<<<< HEAD
                {columns.map((col) => (
                  <th key={col}>{col}</th>
=======
                {Object.keys(result.rows[0] || {}).map((key) => (
                  <th key={key}>{key}</th>
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
                ))}
              </tr>
            </thead>
            <tbody>
<<<<<<< HEAD
              {result.rows.map((row, i) => (
                <tr key={i} data-testid="kg-row">
                  {columns.map((col) => (
                    <td key={col}>{String(row[col])}</td>
=======
              {result.rows.map((row, rowIndex) => (
                <tr key={rowIndex} data-testid="kg-row">
                  {Object.values(row).map((value, cellIndex) => (
                    <td key={cellIndex}>{String(value)}</td>
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
<<<<<<< HEAD
        </>
      )}
=======
        </div>
      ) : null}
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    </main>
  );
}
