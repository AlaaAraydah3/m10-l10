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
    }
  }

  return (
    <main>
      <h1>Knowledge Graph — Recipe Query</h1>
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="e.g. Find Sichuan recipes"
      />
      <button onClick={submit} disabled={!question}>Ask</button>
      {error ? <p>{error}</p> : null}
      {result ? (
        <div>
          <pre>{result.cypher}</pre>
          <table>
            <thead>
              <tr>
                {Object.keys(result.rows[0] || {}).map((key) => (
                  <th key={key}>{key}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {result.rows.map((row, rowIndex) => (
                <tr key={rowIndex} data-testid="kg-row">
                  {Object.values(row).map((value, cellIndex) => (
                    <td key={cellIndex}>{String(value)}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      ) : null}
    </main>
  );
}
