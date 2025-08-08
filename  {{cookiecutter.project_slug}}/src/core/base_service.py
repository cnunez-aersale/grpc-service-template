from grpc import Server


from abc import ABC, abstractmethod


class BaseService(ABC):
    @staticmethod
    @abstractmethod
    def register_service(server: Server) -> None:
        """
        All subclasses *must* implement this
        to bind themselves into the gRPC server.
        """
