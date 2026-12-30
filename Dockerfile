FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgomp1 \
    curl \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml ./

COPY src/vora_adip/__init__.py ./src/vora_adip/
COPY src/vora_adip/app/ ./src/vora_adip/app/
COPY src/vora_adip/pipelines/__init__.py src/vora_adip/pipelines/runtime_paths.py ./src/vora_adip/pipelines/
COPY src/vora_adip/pipelines/models/__init__.py src/vora_adip/pipelines/models/favorita_bundle_inference.py ./src/vora_adip/pipelines/models/

RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir . && \
    rm -rf build src/*.egg-info

EXPOSE 8000

# Preserve model volume ownership when Fargate mounts it.
RUN mkdir -p /models && chown 10001:10001 /models
VOLUME ["/models"]
USER 10001:10001

CMD ["uvicorn", "vora_adip.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
