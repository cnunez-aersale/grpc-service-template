"""A setuptools based setup module for the {{cookiecutter.service_name}} gRPC stubs."""

from setuptools import setup, find_packages
import pathlib
import os
import re

here = pathlib.Path(__file__).parent.resolve()

# Get the long description from the README file
long_description = (here / "README.md").read_text(encoding="utf-8")

# --- Get package metadata from environment variables ---
# This allows the package to be built for different services and organizations
# without changing the source code.
org_name = os.getenv("ORG_NAME", "{{cookiecutter.organization_name}}")
service_name = os.getenv("SERVICE_NAME", "{{cookiecutter.service_name}}")
package_name = f"{org_name}-{service_name}-grpc-stubs"

# --- Get package version from __init__.py ---
# This is updated by the CI/CD pipeline.


def get_version():
    """Read version from src/{{cookiecutter.service_name}}/generated/python/__init__.py"""
    # The path is now dynamic based on the service_name
    version_file = here / "src" / service_name / "generated" / "python" / "__init__.py"
    try:
        content = version_file.read_text(encoding="utf-8")
        match = re.search(r"^__version__ = ['\"]([^'\"]*)['\"]", content, re.M)
        if match:
            return match.group(1)
    except FileNotFoundError:
        print(f"WARNING: Version file not found at {version_file}")
    raise RuntimeError(f"Unable to find version string in {version_file}")


author_name = os.getenv("PACKAGE_AUTHOR", org_name.capitalize())
author_email = os.getenv("PACKAGE_AUTHOR_EMAIL", f"dev@{org_name}.com")

# --- Dynamically get the required grpcio version ---
# This makes the setup more robust by reading the required version directly
# from the generated gRPC stub files.
grpc_version = "1.0.0"  # Default/fallback version
try:
    grpc_stub_dir = here / "src" / service_name / "generated" / "python"
    # Find any _grpc.py file to read the version from
    stub_files = list(grpc_stub_dir.glob("*_pb2_grpc.py"))
    if not stub_files:
        raise FileNotFoundError

    stub_content = stub_files[0].read_text(encoding="utf-8")
    match = re.search(r"GRPC_GENERATED_VERSION = '([\d.]+)'", stub_content)
    if match:
        grpc_version = match.group(1)
except (FileNotFoundError, IndexError):
    print("WARNING: Could not find generated gRPC stubs to determine grpcio version.")
    print("WARNING: Run './generate.sh' first. Using a fallback version for now.")

setup(
    name=package_name,
    version=get_version(),
    description=f"Generated Python gRPC stubs for the {service_name} service",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/example/your-repo",  # TODO: Update with your repo URL
    author=author_name,
    author_email=author_email,
    # For a list of valid classifiers, see https://pypi.org/classifiers/
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Apache Software License",  # Assuming Apache 2.0
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Operating System :: OS Independent",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords=f"grpc, protobuf, stubs, {org_name}, {service_name}",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    python_requires=">=3.8, <4",
    # The version of grpcio should match the one used to generate the stubs.
    # See {{cookiecutter.service_name}}_pb2_grpc.py for the GRPC_GENERATED_VERSION.
    install_requires=[
        f"grpcio>={grpc_version}",
        "protobuf>=3.20.0",
    ],
    project_urls={
        "Bug Reports": "https://github.com/example/your-repo/issues",  # TODO: Update
        "Source": "https://github.com/example/your-repo/",  # TODO: Update
    },
)
