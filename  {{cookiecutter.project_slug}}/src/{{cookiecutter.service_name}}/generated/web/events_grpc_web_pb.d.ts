import * as grpcWeb from 'grpc-web';

import * as events_pb from './events_pb'; // proto import: "events.proto"


export class EventServiceClient {
  constructor (hostname: string,
               credentials?: null | { [index: string]: string; },
               options?: null | { [index: string]: any; });

  ping(
    request: events_pb.PingRequest,
    metadata: grpcWeb.Metadata | undefined,
    callback: (err: grpcWeb.RpcError,
               response: events_pb.PingResponse) => void
  ): grpcWeb.ClientReadableStream<events_pb.PingResponse>;

  streamEvents(
    request: events_pb.StreamEventsRequest,
    metadata?: grpcWeb.Metadata
  ): grpcWeb.ClientReadableStream<events_pb.Event>;

}

export class EventServicePromiseClient {
  constructor (hostname: string,
               credentials?: null | { [index: string]: string; },
               options?: null | { [index: string]: any; });

  ping(
    request: events_pb.PingRequest,
    metadata?: grpcWeb.Metadata
  ): Promise<events_pb.PingResponse>;

  streamEvents(
    request: events_pb.StreamEventsRequest,
    metadata?: grpcWeb.Metadata
  ): grpcWeb.ClientReadableStream<events_pb.Event>;

}

