import grpc
import jwt
import logging
from typing import Any, Callable, Iterator

class JwtInterceptor(grpc.ServerInterceptor):
    """
    Intercepts all RPCs (including streaming) and enforces Bearer-JWT auth,
    except for the built-in health checks.
    """

    def __init__(self, secret_key: str):
        self._secret_key = secret_key

    def _validate_token(self, context: grpc.ServicerContext) -> None:
        """Abort the call if the JWT is missing/invalid."""
        md = dict(context.invocation_metadata())
        auth = md.get("authorization")
        if not auth:
            logging.warning("No authorization header")
            context.abort(grpc.StatusCode.UNAUTHENTICATED, "Authorization token is required")

        parts = auth.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            context.abort(grpc.StatusCode.UNAUTHENTICATED, "Invalid authorization header")

        token = parts[1]
        try:
            decoded = jwt.decode(token, self._secret_key, algorithms=["HS256"])
            logging.info(f"Authenticated sub={decoded.get('sub')}")
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError) as e:
            logging.error(f"JWT validation error: {e}")
            context.abort(grpc.StatusCode.UNAUTHENTICATED, "Invalid or expired token")

    def intercept_service(
        self,
        continuation: Callable[[grpc.HandlerCallDetails], grpc.RpcMethodHandler],
        handler_call_details: grpc.HandlerCallDetails
    ) -> grpc.RpcMethodHandler:

        method = handler_call_details.method
        # allow health checks through
        if method in ("/grpc.health.v1.Health/Check", "/grpc.health.v1.Health/Watch"):
            return continuation(handler_call_details)

        handler = continuation(handler_call_details)
        if handler is None:
            return None

        # Wrap each kind of handler to inject our validation first:
        if not handler.request_streaming and not handler.response_streaming:
            # unary → unary
            def wrapped_unary(request: Any, context: grpc.ServicerContext) -> Any:
                self._validate_token(context)
                return handler.unary_unary(request, context)
            return grpc.unary_unary_rpc_method_handler(
                wrapped_unary,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        if not handler.request_streaming and handler.response_streaming:
            # unary → stream
            def wrapped_unary_stream(request: Any, context: grpc.ServicerContext) -> Iterator[Any]:
                self._validate_token(context)
                yield from handler.unary_stream(request, context)
            return grpc.unary_stream_rpc_method_handler(
                wrapped_unary_stream,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        if handler.request_streaming and not handler.response_streaming:
            # stream → unary
            def wrapped_stream_unary(request_iterator: Iterator[Any], context: grpc.ServicerContext) -> Any:
                self._validate_token(context)
                return handler.stream_unary(request_iterator, context)
            return grpc.stream_unary_rpc_method_handler(
                wrapped_stream_unary,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        if handler.request_streaming and handler.response_streaming:
            # stream → stream
            def wrapped_stream_stream(request_iterator: Iterator[Any], context: grpc.ServicerContext) -> Iterator[Any]:
                self._validate_token(context)
                yield from handler.stream_stream(request_iterator, context)
            return grpc.stream_stream_rpc_method_handler(
                wrapped_stream_stream,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        # Fallback to default if somehow none matched
        return handler
