import logging
import requests
import grpc
from typing import Any, Callable, Iterator
from jose import jwt, JWTError
from grpc_health.v1 import health_pb2


class HydraJwtInterceptor(grpc.ServerInterceptor):
    """
    Verifies incoming Bearer JWTs against Hydra’s JWKS (RS256), enforces
    issuer & audience, and supports unary & streaming RPCs.
    """

    def __init__(self, issuer: str, audience: str, jwks_refresh_interval_sec: int = 3600):
        """
        :param issuer: e.g. "https://hydra.example.com"
        :param audience: the 'aud' your services expect
        :param jwks_refresh_interval_sec: how often to re-fetch keys
        """
        self.issuer = issuer.rstrip("/")
        self.audience = audience
        self.jwks_uri = f"{self.issuer}/.well-known/jwks.json"
        self._jwks = {}
        self._jwks_last_refresh = 0
        self._jwks_refresh_interval = jwks_refresh_interval_sec

        self._refresh_jwks()  # initial fetch

    def _refresh_jwks(self) -> None:
        resp = requests.get(self.jwks_uri, timeout=5)
        resp.raise_for_status()
        self._jwks = resp.json()
        self._jwks_last_refresh = grpc.time.time()

    def _get_jwks(self) -> dict:
        now = grpc.time.time()
        if now - self._jwks_last_refresh > self._jwks_refresh_interval:
            try:
                self._refresh_jwks()
                logging.info("Hydra JWKS refreshed")
            except Exception as e:
                logging.error(f"Failed to refresh JWKS: {e}")
        return self._jwks

    def _validate_token(self, context: grpc.ServicerContext) -> None:
        md = dict(context.invocation_metadata() or [])
        auth = md.get("authorization", "")
        parts = auth.split()
        if len(parts) != 2 or parts[0].lower() != "bearer":
            context.abort(grpc.StatusCode.UNAUTHENTICATED,
                          "Authorization: Bearer <token> is required")

        token = parts[1]
        try:
            # jose.jwt.decode will select the correct JWK by 'kid'
            claims = jwt.decode(
                token,
                self._get_jwks(),
                algorithms=["RS256"],
                audience=self.audience,
                issuer=self.issuer,
            )
            logging.info(f"Authenticated sub={claims.get('sub')}")
        except JWTError as e:
            logging.error(f"JWT validation failed: {e}")
            context.abort(grpc.StatusCode.UNAUTHENTICATED,
                          "Invalid or expired token")

    def intercept_service(
        self,
        continuation: Callable[[grpc.HandlerCallDetails], grpc.RpcMethodHandler],
        handler_call_details: grpc.HandlerCallDetails
    ) -> grpc.RpcMethodHandler:

        method = handler_call_details.method
        # allow health checks through without auth
        if method in ("/grpc.health.v1.Health/Check", "/grpc.health.v1.Health/Watch"):
            return continuation(handler_call_details)

        handler = continuation(handler_call_details)
        if handler is None:
            return None

        # --- wrap by RPC type ---
        # unary → unary
        if not handler.request_streaming and not handler.response_streaming:
            def unary(request: Any, context: grpc.ServicerContext) -> Any:
                self._validate_token(context)
                return handler.unary_unary(request, context)
            return grpc.unary_unary_rpc_method_handler(
                unary,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        # unary → stream
        if not handler.request_streaming and handler.response_streaming:
            def unary_stream(request: Any, context: grpc.ServicerContext) -> Iterator[Any]:
                self._validate_token(context)
                yield from handler.unary_stream(request, context)
            return grpc.unary_stream_rpc_method_handler(
                unary_stream,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        # stream → unary
        if handler.request_streaming and not handler.response_streaming:
            def stream_unary(req_iter: Iterator[Any], context: grpc.ServicerContext) -> Any:
                self._validate_token(context)
                return handler.stream_unary(req_iter, context)
            return grpc.stream_unary_rpc_method_handler(
                stream_unary,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        # stream → stream
        if handler.request_streaming and handler.response_streaming:
            def stream_stream(req_iter: Iterator[Any], context: grpc.ServicerContext) -> Iterator[Any]:
                self._validate_token(context)
                yield from handler.stream_stream(req_iter, context)
            return grpc.stream_stream_rpc_method_handler(
                stream_stream,
                request_deserializer=handler.request_deserializer,
                response_serializer=handler.response_serializer,
            )

        return handler
