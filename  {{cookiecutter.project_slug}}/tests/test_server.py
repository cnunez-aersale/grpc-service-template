import logging
import pytest

from {{cookiecutter.service_name}}.generated.python import core_pb2, core_pb2_grpc

from server import CoreService  # adjust import to your module path


# 1️⃣ Provide the servicer instance
@pytest.fixture(scope="module")
def grpc_servicer():
    return CoreService()


# 2️⃣ Tell pytest-grpc how to register our servicer
@pytest.fixture(scope="module")
def grpc_add_to_server():
    return core_pb2_grpc.add_CoreServicer_to_server


# 3️⃣ Provide a stub against the in-process channel
@pytest.fixture(scope="module")
def grpc_stub(grpc_channel):
    return core_pb2_grpc.CoreStub(grpc_channel)


def test_ping_returns_ok(grpc_stub):
    """Ping should return a PingResponse with message 'OK'."""
    # If you added a 'name' field to PingRequest, include it here:
    req = core_pb2.PingRequest()
    resp = grpc_stub.Ping(req)
    assert isinstance(resp, core_pb2.PingResponse)
    assert resp.message == "OK"


def test_ping_logs_request(grpc_stub, caplog):
    """Ping should log that it received a request."""
    caplog.set_level(logging.INFO)
    req = core_pb2.PingRequest()
    grpc_stub.Ping(req)
    assert "SERVER: Received Ping" in caplog.text