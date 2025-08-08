#!/bin/bash

# This script generates Python gRPC stubs from the .proto files.
# It takes the name of the proto file (e.g., <service-name>.proto) as an argument.

# Exit immediately if a command exits with a non-zero status.
set -e

# Read service name from environment or use a default. This is used to create
# the top-level package for the stubs, e.g., '<service-name>'.
SERVICE_NAME=${SERVICE_NAME:-{{cookiecutter.service_name}}}

# Define source and destination directories.
PROTO_DIR=src/protos
PYTHON_ROOT_PKG_DIR=src/${SERVICE_NAME}
GENERATED_DIR=${PYTHON_ROOT_PKG_DIR}/generated/python
WEB_GENERATED_DIR=${PYTHON_ROOT_PKG_DIR}/generated/web


# Ensure the output directory exists.
mkdir -p "${GENERATED_DIR}"
mkdir -p "${WEB_GENERATED_DIR}"

# Find all .proto files in the source directory.
PROTO_FILES=$(find "${PROTO_DIR}" -name "*.proto")
if [ -z "${PROTO_FILES}" ]; then
  echo "No .proto files found in ${PROTO_DIR}. Nothing to generate."
  exit 0
fi

echo "Generating Python stubs into ${GENERATED_DIR}..."
python -m grpc_tools.protoc \
  -I"${PROTO_DIR}" \
  --python_out="${GENERATED_DIR}" \
  --grpc_python_out="${GENERATED_DIR}" \
  ${PROTO_FILES}

# Create __init__.py files to make the generated directories Python packages.
# This creates the desired namespace: <service_name>.generated.python
touch "${PYTHON_ROOT_PKG_DIR}/__init__.py"
touch "${PYTHON_ROOT_PKG_DIR}/generated/__init__.py"

# Create the final __init__.py with a default version. This prevents build
# errors and will be overwritten by the CI/CD versioning step.
echo '__version__ = "0.0.0"' > "${GENERATED_DIR}/__init__.py"


# --- Post-process generated files ---
# Fix the import statements in the generated gRPC stub to be relative.
# This is necessary for the code to work correctly within a package structure.
sed -i 's/^import \(.*_pb2\)/from . import \1/' "${GENERATED_DIR}"/*_grpc.py

echo "Generating JavaScript/TypeScript stubs for gRPC-Web into ${WEB_GENERATED_DIR}..."

# Generate JS stubs for the web client.
# Note: This requires the 'protoc-gen-grpc-web' plugin to be installed and in your PATH.
# Download it from: https://github.com/grpc/grpc-web/releases
protoc \
  -I="${PROTO_DIR}" \
  --js_out=import_style=commonjs+dts,binary:"${WEB_GENERATED_DIR}" \
  --grpc-web_out=import_style=commonjs+dts,mode=grpcwebtext:"${WEB_GENERATED_DIR}" \
  ${PROTO_FILES}

echo "Stub generation complete."
