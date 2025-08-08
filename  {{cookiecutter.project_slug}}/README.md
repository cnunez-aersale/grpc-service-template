# gRPC service with packaged and published python and typescript Stubs

This project is a Cookiecutter template for generating, packaging, and publishing Python gRPC stubs for any service.

**Important:** After generating a new project from this template, you **must** manually run the stub generation script (`./generate.sh`) to create the initial gRPC stubs. You should re-run this script any time your `.proto` definitions change.

The package name and metadata are configured dynamically, making it highly reusable.

## Stub Generation Process

This template uses Protocol Buffers (`.proto` files) to define your gRPC service. The `generate.sh` script automates the process of generating Python stubs from these `.proto` files.

**Steps:**

1.  **Define your service:** Create or modify `.proto` files in the root directory of your project. These files define the service methods, request messages, and response messages.
2.  **Run the generation script:** Execute `./generate.sh` from the project root. This script uses the `protoc` compiler and the gRPC plugin to generate Python code from your `.proto` files. The generated code will be placed in the `generated/python` directory.
3.  **Import and use the stubs:** Import the generated modules in your Python code to access the gRPC stubs.

**Important Considerations:**

- The `generate.sh` script will overwrite any existing files in the `generated/python` directory.
- Always regenerate the stubs after modifying your `.proto` files to ensure your code is up-to-date.

## Installation

You can install the generated package from your configured Python repository. The package name will follow the format `{{cookiecutter.organization_name}}-{{cookiecutter.service_name}}-grpc-stubs`.

```bash
# Replace with the name you built the package with
pip install {{cookiecutter.organization_name}}-{{cookiecutter.service_name}}-grpc-stubs
```

## Usage

```python
from {{cookiecutter.service_name}}.generated.python import core_pb2, core_pb2_grpc

# ... use the stubs
```
