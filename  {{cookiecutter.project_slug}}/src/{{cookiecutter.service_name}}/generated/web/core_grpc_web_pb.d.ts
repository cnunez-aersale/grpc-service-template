import * as grpcWeb from 'grpc-web';

import * as core_pb from './core_pb'; // proto import: "core.proto"


export class CoreClient {
  constructor (hostname: string,
               credentials?: null | { [index: string]: string; },
               options?: null | { [index: string]: any; });

  ping(
    request: core_pb.PingRequest,
    metadata: grpcWeb.Metadata | undefined,
    callback: (err: grpcWeb.RpcError,
               response: core_pb.PingResponse) => void
  ): grpcWeb.ClientReadableStream<core_pb.PingResponse>;

}

export class CorePromiseClient {
  constructor (hostname: string,
               credentials?: null | { [index: string]: string; },
               options?: null | { [index: string]: any; });

  ping(
    request: core_pb.PingRequest,
    metadata?: grpcWeb.Metadata
  ): Promise<core_pb.PingResponse>;

}

