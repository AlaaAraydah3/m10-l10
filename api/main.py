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
<<<<<<< HEAD
=======
import spacy
import weaviate
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
from sentence_transformers import SentenceTransformer

from .deps import get_embedder, get_generator, get_nlp, get_session, get_weaviate
from .kg import wrap_kg_query
<<<<<<< HEAD
from .m8_rag import load_generator
=======
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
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
<<<<<<< HEAD
from .nlp import extract_entities
from .rag import compose_rag
from .w9b_mapper import SUPPORTED_PATTERNS, UnsupportedQueryError

WEB_ORIGIN = os.environ.get("WEB_ORIGIN", "http://localhost:3000")
=======
from .m8_rag.generator import load_generator
from .rag import compose_rag
from .settings import Settings
from .w9b_mapper.shapes import SUPPORTED_PATTERNS
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a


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

<<<<<<< HEAD
    yield
=======
    On startup: open the Neo4j Bolt driver, construct the Weaviate
    client, load the spaCy `en_core_web_sm` pipeline, and load the
    flan-t5-base generator. Stash each on `app.state` so `Depends()`
    helpers can resolve them.
    """
    settings = Settings()
    app.state.neo4j_driver = GraphDatabase.driver(
        settings.neo4j_uri,
        auth=(settings.neo4j_user, settings.neo4j_password),
    )
    app.state.weaviate_client = weaviate.Client(settings.weaviate_url)
    app.state.nlp = spacy.load("en_core_web_sm")
    app.state.generator = load_generator()
    app.state.embedder = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )
    try:
        yield
    finally:
        app.state.neo4j_driver.close()
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a

    driver.close()


app = FastAPI(title="M10 Recipe Service", lifespan=lifespan)

<<<<<<< HEAD
app.add_middleware(
    CORSMiddleware,
    allow_origins=[WEB_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
=======
settings = Settings()
app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.web_origin],
    allow_methods=["GET", "POST", "OPTIONS"],
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    allow_headers=["*"],
)


@app.post("/extract", response_model=ExtractResponse)
def extract(req: ExtractRequest, nlp=Depends(get_nlp)):
<<<<<<< HEAD
    """Run spaCy NER on the input text; return entities ordered by `start`."""
=======
    """Run spaCy NER on the input text; return entities ordered by `start`.

    Returns ExtractResponse with entities sorted by `start` ascending.
    """
    from .nlp import extract_entities

>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    entities = extract_entities(req.text, nlp)
    return ExtractResponse(entities=entities)


@app.post("/kg/query", response_model=KGResponse)
def kg_query(req: KGRequest, session=Depends(get_session)):
<<<<<<< HEAD
    """Run the W9B mapper and execute the resulting Cypher."""
    try:
        cypher, params = wrap_kg_query(req.question)
    except UnsupportedQueryError:
        detail = UnsupportedQueryDetail(
            reason="unsupported_question",
            supported_patterns=list(SUPPORTED_PATTERNS),
        ).model_dump()
        raise HTTPException(status_code=422, detail=detail)

=======
    """Run the W9B mapper and execute the resulting Cypher.

    Returns KGResponse(cypher=..., rows=[r.data() for r in session.run(...)], count=len(rows)).
    UnsupportedQueryError → HTTPException(422, detail=UnsupportedQueryDetail(...).model_dump()).
    """
    from .w9b_mapper.errors import UnsupportedQueryError

    try:
        cypher, params = wrap_kg_query(req.question)
    except UnsupportedQueryError:
        detail = UnsupportedQueryDetail(
            reason="unsupported_question",
            supported_patterns=list(SUPPORTED_PATTERNS),
        ).model_dump()
        raise HTTPException(status_code=422, detail=detail)

>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
    result = session.run(cypher, **params)
    rows = [record.data() for record in result]
    return KGResponse(cypher=cypher, rows=rows, count=len(rows))


@app.post("/rag/answer", response_model=RAGResponse)
<<<<<<< HEAD
def rag_answer(
    req: RAGRequest,
    weaviate_client=Depends(get_weaviate),
    generator=Depends(get_generator),
    embedder=Depends(get_embedder),
):
    """Retrieve -> assemble -> generate -> cite -> grounding check."""
=======
def rag_answer(req: RAGRequest, weaviate_client=Depends(get_weaviate), generator=Depends(get_generator), embedder=Depends(get_embedder)):
    """Retrieve → assemble → generate → cite → grounding check.

    Returns RAGResponse with citations populated when a grounded answer
    is available, or the SENTINEL with empty citations when retrieval
    or citation extraction fails.
    """
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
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
<<<<<<< HEAD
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
=======
    detail = {"neo4j": "ok", "weaviate": "ok"}
    try:
        with session:
            session.run("RETURN 1")
    except Exception as exc:
        detail["neo4j"] = str(exc)
    try:
        if not weaviate_client.is_ready():
            raise RuntimeError("weaviate not ready")
    except Exception as exc:
        detail["weaviate"] = str(exc)

    if detail["neo4j"] != "ok" or detail["weaviate"] != "ok":
        raise HTTPException(status_code=503, detail=detail)
    return detail
>>>>>>> 89450523da69f3e88b5c834ec34b89993aa2639a
