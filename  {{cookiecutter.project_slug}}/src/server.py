import grpc
from concurrent import futures
import logging

# Import health checking services
from grpc_health.v1 import health
from grpc_health.v1 import health_pb2
from grpc_health.v1 import health_pb2_grpc

from implementation.service import CoreService


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))

    # Add application servicer to server
    CoreService.register_service(server)

    # Add health servicer to server. This is necessary for health checks,
    # for example from Kubernetes.
    health_servicer = health.HealthServicer()
    health_pb2_grpc.add_HealthServicer_to_server(health_servicer, server)
    # Set the health status of services. The empty string "" is for the overall server status.
    health_servicer.set("{{cookiecutter.service_name}}.CoreService",
                        health_pb2.HealthCheckResponse.SERVING)
    health_servicer.set("", health_pb2.HealthCheckResponse.SERVING)

    server.add_insecure_port("[::]:50051")
    server.start()
    logging.info("Server started on port 50051. Awaiting termination...")
    server.wait_for_termination()


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
    )
    serve()
