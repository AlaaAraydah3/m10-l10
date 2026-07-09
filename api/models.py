"""Pydantic request/response models for the recipe service.

These are the typed-boundary contracts. They must mirror the TypeScript
interfaces in `web/lib/types.ts` exactly - drift produces silent render
failures in the Next.js frontend.
"""
from typing import List, Literal

from pydantic import BaseModel, Field


# --- /extract --------------------------------------------------------

class ExtractRequest(BaseModel):
<<<<<<< HEAD
    """Request body for POST /extract."""
=======
    """Request body for POST /extract.

    The request field has a length constraint that gates 422 on empty
    or oversized input.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    text: str = Field(..., min_length=1, max_length=5000)


class Entity(BaseModel):
<<<<<<< HEAD
    """A single named-entity span."""
=======
    """A single named-entity span.

    Field names must match the corresponding TypeScript Entity
    interface in `web/lib/types.ts` exactly.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    text: str
    label: str
    start: int
    end: int


class ExtractResponse(BaseModel):
<<<<<<< HEAD
    """Response body for POST /extract."""
=======
    """Response body for POST /extract.

    Per the Evaluation Methodology, the returned list is ordered by
    start offset ascending.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    entities: List[Entity]


# --- /kg/query -------------------------------------------------------

class KGRequest(BaseModel):
<<<<<<< HEAD
    """Request body for POST /kg/query."""
=======
    """Request body for POST /kg/query.

    The question field has a length constraint.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    question: str = Field(..., min_length=1, max_length=500)


class KGResponse(BaseModel):
    """Response body for POST /kg/query."""
    cypher: str
    rows: List[dict]
    count: int


class UnsupportedQueryDetail(BaseModel):
    """Structured detail returned on 422 from /kg/query."""
    reason: Literal["unsupported_question"]
    supported_patterns: List[str]


# --- /rag/answer -----------------------------------------------------

class RAGRequest(BaseModel):
<<<<<<< HEAD
    """Request body for POST /rag/answer."""
    question: str = Field(..., min_length=1, max_length=500)
    k: int = Field(default=4, ge=1, le=10)


class Citation(BaseModel):
    """One citation: chunk id and retrieval score."""
=======
    """Request body for POST /rag/answer.

    The question field has a length constraint; `k` is a bounded
    integer with a default.
    """
    question: str = Field(..., min_length=1, max_length=500)
    k: int = Field(4, ge=1, le=10)


class Citation(BaseModel):
    """One citation: chunk id and retrieval score.

    Field names must match the TypeScript Citation interface.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    chunk_id: int
    score: float


class RAGResponse(BaseModel):
<<<<<<< HEAD
    """Response body for POST /rag/answer."""
=======
    """Response body for POST /rag/answer.

    Grounding contract: when `answer` is not the empty-retrieval
    sentinel, `len(citations) > 0` is required.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    answer: str
    citations: List[Citation]
    confidence: float


# --- Health / readiness ---------------------------------------------

class HealthResponse(BaseModel):
    """Liveness response."""
<<<<<<< HEAD
    status: str
=======
    status: Literal["ok"]
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a


class ReadyDetail(BaseModel):
    """Readiness detail naming each backend's status."""
    neo4j: str
    weaviate: str
