"""FastAPI application - recipe service.

This module wires the path operations, lifespan, and CORS middleware.
"""
import os
from contextlib import asynccontextmanager

import spacy
import weaviate
from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from neo4j import GraphDatabase
from sentence_transformers import SentenceTransformer

from .deps import get_embedder, get_generator, get_nlp, get_session, get_weaviate
from .kg import wrap_kg_query
from .m8_rag import load_generator
from .models import (
    Entity,
    ExtractRequest,
    ExtractResponse,
    HealthResponse,
    KGRequest,
    KGResponse,
    RAGRequest,
    RAGResponse,
    ReadyDetail,
    UnsupportedQueryDetail,
)
from .nlp import extract_entities
from .rag import compose_rag
from .w9b_mapper import SUPPORTED_PATTERNS, UnsupportedQueryError

WEB_ORIGIN = os.environ.get("WEB_ORIGIN", "http://localhost:3000")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Process-scoped resource setup and teardown."""
    neo4j_uri = os.environ.get("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.environ.get("NEO4J_USER", "neo4j")
    neo4j_password = os.environ.get("NEO4J_PASSWORD", "")
    weaviate_url = os.environ.get("WEAVIATE_URL", "http://localhost:8080")

    driver = GraphDatabase.driver(neo4j_uri, auth=(neo4j_user, neo4j_password))
    weaviate_client = weaviate.Client(weaviate_url)
    nlp = spacy.load("en_core_web_sm")
    generator = load_generator()
    embedder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

    app.state.neo4j_driver = driver
    app.state.weaviate_client = weaviate_client
    app.state.nlp = nlp
    app.state.generator = generator
    app.state.embedder = embedder

    yield

    driver.close()


app = FastAPI(title="M10 Recipe Service", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[WEB_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/extract", response_model=ExtractResponse)
def extract(req: ExtractRequest, nlp=Depends(get_nlp)):
    """Run spaCy NER on the input text; return entities ordered by `start`."""
    entities = extract_entities(req.text, nlp)
    return ExtractResponse(entities=entities)


@app.post("/kg/query", response_model=KGResponse)
def kg_query(req: KGRequest, session=Depends(get_session)):
    """Run the W9B mapper and execute the resulting Cypher."""
    try:
        cypher, params = wrap_kg_query(req.question)
    except UnsupportedQueryError:
        detail = UnsupportedQueryDetail(
            reason="unsupported_question",
            supported_patterns=list(SUPPORTED_PATTERNS),
        ).model_dump()
        raise HTTPException(status_code=422, detail=detail)

    result = session.run(cypher, **params)
    rows = [record.data() for record in result]
    return KGResponse(cypher=cypher, rows=rows, count=len(rows))


@app.post("/rag/answer", response_model=RAGResponse)
def rag_answer(
    req: RAGRequest,
    weaviate_client=Depends(get_weaviate),
    generator=Depends(get_generator),
    embedder=Depends(get_embedder),
):
    """Retrieve -> assemble -> generate -> cite -> grounding check."""
    result = compose_rag(req.question, embedder, weaviate_client, generator, k=req.k)
    return RAGResponse(**result)


@app.get("/healthz", response_model=HealthResponse)
def healthz():
    """Liveness probe. Must NOT touch Neo4j or Weaviate."""
    return HealthResponse(status="ok")


@app.get("/readyz")
def readyz(session=Depends(get_session), weaviate_client=Depends(get_weaviate)):
    """Readiness probe.

    Returns 200 only if `RETURN 1` against Neo4j AND `client.is_ready()`
    against Weaviate both succeed. Otherwise 503 with structured detail
    naming which backend failed.
    """
    try:
        session.run("RETURN 1 AS ok")
        neo4j_status = "ok"
    except Exception:
        neo4j_status = "error"

    try:
        weaviate_status = "ok" if weaviate_client.is_ready() else "error"
    except Exception:
        weaviate_status = "error"

    detail = ReadyDetail(neo4j=neo4j_status, weaviate=weaviate_status).model_dump()

    if neo4j_status == "ok" and weaviate_status == "ok":
        return detail
    raise HTTPException(status_code=503, detail=detail)