# --- Stage 1: Builder ---
FROM python:3.10-bookworm AS builder

ARG ORG_NAME={{cookiecutter.organization_name}}
ARG SERVICE_NAME={{cookiecutter.service_name}}

ENV ORG_NAME=${ORG_NAME} \
  SERVICE_NAME=${SERVICE_NAME} \
  PYTHONDONTWRITEBYTECODE=1 \
  PYTHONUNBUFFERED=1

WORKDIR /app

# 1) Install only the PEP517 frontend
RUN pip install --no-cache-dir build

# 2) Copy pyproject, setup.py, readme, and all your source—
#    including src/generated with your pre‑built stubs.
COPY pyproject.toml setup.py README.md ./
COPY src/ ./src/

# 3) Build the wheel
RUN python3 -m build

# --- Stage 2: Final Production Image ---
FROM python:3.10-slim-bookworm

ARG GRPC_HEALTH_PROBE_VERSION=0.4.28
ARG TARGETARCH=amd64

# grpc-health-probe for your HEALTHCHECK
RUN apt-get update \
  && apt-get install -y --no-install-recommends curl \
  && curl -fsSL \
  https://github.com/grpc-ecosystem/grpc-health-probe/releases/download/v${GRPC_HEALTH_PROBE_VERSION}/grpc_health_probe-linux-${TARGETARCH} \
  -o /bin/grpc-health-probe \
  && chmod +x /bin/grpc-health-probe \
  && apt-get purge -y --auto-remove curl \
  && rm -rf /var/lib/apt/lists/*

ENV PYTHONDONTWRITEBYTECODE=1 \
  PYTHONUNBUFFERED=1

WORKDIR /app

# non‑root user
RUN addgroup --system app \
  && adduser  --system --ingroup app app

# server requirements
COPY requirements.txt ./

# Copy the application code and the built wheel from the builder stage.
# The wheel contains the gRPC stubs, while the server, implementation,
# and core directories contain the service's business logic.
COPY --from=builder --chown=app:app /app/dist/*.whl ./
COPY --from=builder --chown=app:app /app/src/server.py ./
COPY --from=builder --chown=app:app /app/src/core/ ./core/
COPY --from=builder --chown=app:app /app/src/implementation/ ./implementation/


# Install the wheel and its runtime dependencies
ARG EXTRA_INDEX_URL="https://{{cookiecutter.organization_name}}:{{cookiecutter.access_token}}@pkgs.dev.azure.com/{{cookiecutter.organization_name}}/_packaging/{{cookiecutter.feed}}/pypi/simple/"
RUN pip install --no-cache-dir --extra-index-url ${EXTRA_INDEX_URL} *.whl \
  && pip install --no-cache-dir -r requirements.txt

# Healthcheck
HEALTHCHECK --interval=30s --timeout=5s \
  CMD grpc_health_probe -addr=localhost:50051 || exit 1

EXPOSE 50051
USER app

# Run the server module, which was copied into the WORKDIR.
CMD ["python", "-m", "server"]
