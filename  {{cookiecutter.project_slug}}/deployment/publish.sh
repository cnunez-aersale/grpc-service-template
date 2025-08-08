#!/bin/bash

# This script builds and publishes the Python gRPC stubs package.
# It is designed to be run from any directory within the project.
#
# Prerequisites:
# 1. Python packaging tools installed:
#    pip install --upgrade build setuptools wheel twine
# 2. Your package repository credentials configured (e.g., in ~/.pypirc for PyPI).

# Exit immediately if a command exits with a non-zero status.
set -e

# --- Argument Parsing ---
# The script requires three arguments to configure the package.
if [ "$#" -ne 3 ]; then
    echo "ERROR: Incorrect number of arguments." >&2
    echo "Usage: $0 <org_name> <service_name> <pypi_repository_name>" >&2
    echo "Example: $0 microsuave ai-microservice microsuave-repo" >&2
    exit 1
fi

# Assign arguments to variables and export them so they are available to child processes,
# specifically the 'python -m build' command which invokes setup.py.
export ORG_NAME="$1"
export SERVICE_NAME="$2"
PYPI_REPOSITORY_NAME="$3"

# Navigate to the project root (which is the parent of this script's directory)
# to ensure all paths are resolved correctly.
cd "$(dirname "$0")/.."

# --- Script ---
echo "STEP 1: Ensuring gRPC stubs are up-to-date..."
# The generate script now automatically finds all proto files.
./generate.sh
echo "Stubs generated successfully."
echo

echo "STEP 2: Cleaning up old build artifacts..."
rm -rf dist/ build/ *.egg-info src/*.egg-info
echo "Cleanup complete."
echo

echo "STEP 3: Building the package (source distribution and wheel)..."
# The 'build' command reads setup.py, finds the source files in 'src/',
# and creates the final package files (wheel and sdist) in the 'dist/' directory.
python3 -m build
echo "Build complete. Artifacts are in the 'dist/' directory."
echo

echo "STEP 4: Verifying the package with twine..."
twine check dist/*
echo "Verification successful."
echo

echo "STEP 5: Ready to publish to your configured repository!"
echo "Ensure your ~/.pypirc file is configured correctly for '${PYPI_REPOSITORY_NAME}'."
echo
echo "To upload to the '${PYPI_REPOSITORY_NAME}' repository, run:"
echo "    twine upload --repository ${PYPI_REPOSITORY_NAME} dist/*"