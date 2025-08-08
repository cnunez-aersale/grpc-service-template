
import logging

from core.base_service import BaseService
from {{cookiecutter.service_name}}.generated.python import core_pb2, core_pb2_grpc

class CoreService(BaseService, core_pb2_grpc.CoreServicer):
    """
    CoreService is a gRPC barebones basic service exposing a ping method.
    It implements the CoreServicer interface defined in core_pb2_grpc.py.
    """

    def Ping(self, request, context):
        logging.info("SERVER: Received Ping")
        return core_pb2.PingResponse(message="OK")

    @staticmethod
    def register_service(server):
        core_pb2_grpc.add_CoreServicer_to_server(
            CoreService(), server
        )
        logging.info("EventsStreamer registered")
