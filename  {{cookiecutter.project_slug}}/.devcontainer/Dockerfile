# Start from the official Python base image specified in the original devcontainer.json
FROM mcr.microsoft.com/devcontainers/python:1-3.12-bullseye

# Avoid prompts from apt during installation
ENV DEBIAN_FRONTEND=noninteractive

# Install protoc, curl, and other necessary tools
RUN apt-get update && apt-get install -y \
    protobuf-compiler \
    curl \
    gnupg \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Install the protoc-gen-grpc-web plugin
# Using ARGs allows for easier version management and multi-platform builds
ARG GRPC_WEB_VERSION=1.5.0
ARG TARGETARCH=amd64
RUN if [ "$TARGETARCH" = "amd64" ]; then export ARCH="x86_64"; else export ARCH="aarch64"; fi && \
    wget https://github.com/grpc/grpc-web/releases/download/${GRPC_WEB_VERSION}/protoc-gen-grpc-web-${GRPC_WEB_VERSION}-linux-${ARCH} && \
    mv protoc-gen-grpc-web-${GRPC_WEB_VERSION}-linux-${ARCH} /usr/local/bin/protoc-gen-grpc-web && \
    chmod +x /usr/local/bin/protoc-gen-grpc-web

# Install Node.js v20 (replicating the dev container feature)
# Using the official NodeSource repository is a reliable method
RUN mkdir -p /etc/apt/keyrings && \
    curl -fsSL https://deb.nodesource.com/gpgkey/nodesource-repo.gpg.key | gpg --dearmor -o /etc/apt/keyrings/nodesource.gpg && \
    echo "deb [signed-by=/etc/apt/keyrings/nodesource.gpg] https://deb.nodesource.com/node_20.x nodistro main" | tee /etc/apt/sources.list.d/nodesource.list && \
    apt-get update && apt-get install -y nodejs && \
    apt-get clean && rm -rf /var/lib/apt/lists/*

# Set the working directory for the project
WORKDIR /workspaces/Lab

# Copy dependency definition files first to leverage Docker layer caching
COPY requirements.txt ./
# Copy dependency definition files first to leverage Docker layer caching
COPY requirements-dev.txt ./

# Install Python dependencies
RUN pip3 install --no-cache-dir -r requirements.txt \
    && pip3 install --no-cache-dir -r requirements-dev.txt

# Copy the rest of the application code into the container
COPY . .