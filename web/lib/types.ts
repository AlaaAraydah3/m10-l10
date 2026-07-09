// TypeScript interfaces -- mirror api/models.py exactly.
//
// Field name drift between these interfaces and the Pydantic shapes is
// silent: the page renders nothing because the destructure fails.
// Use snake_case here for any field that is snake_case in the Pydantic
// model -- do not camelCase.

export interface Entity {
  text: string;
  label: string;
  start: number;
  end: number;
}

export interface ExtractResponse {
  entities: Entity[];
}

export interface KGResponse {
  cypher: string;
<<<<<<< HEAD
  rows: Record<string, unknown>[];
=======
  rows: Array<Record<string, unknown>>;
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
  count: number;
}

export interface Citation {
  chunk_id: number;
  score: number;
}

export interface RAGResponse {
  answer: string;
  citations: Citation[];
  confidence: number;
}
