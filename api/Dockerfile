# Lab 10 -- backend Dockerfile.
#
# Build context is the repo root (see docker-compose.yml: context: .,
# dockerfile: api/Dockerfile) so the api/ package's relative imports
# (`from .models import Entity`) resolve when uvicorn loads it as
# `api.main:app`. `requirements.txt` at the repo root is kept in sync
# with `api/requirements.txt` so this layer can be copied and cached
# before the rest of the source, without depending on the api/
# directory existing yet.
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir --timeout=180 --retries=15 -r requirements.txt
RUN pip install --no-cache-dir --timeout=180 --retries=15 https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.7.1/en_core_web_sm-3.7.1-py3-none-any.whl

COPY . .

EXPOSE 8000

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
