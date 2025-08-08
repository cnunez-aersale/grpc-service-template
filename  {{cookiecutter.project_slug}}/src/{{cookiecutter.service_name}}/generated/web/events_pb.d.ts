import * as jspb from 'google-protobuf'

import * as google_protobuf_timestamp_pb from 'google-protobuf/google/protobuf/timestamp_pb'; // proto import: "google/protobuf/timestamp.proto"


export class Pool extends jspb.Message {
  getPoolId(): string;
  setPoolId(value: string): Pool;

  getPoolNumber(): number;
  setPoolNumber(value: number): Pool;

  getPoolName(): string;
  setPoolName(value: string): Pool;

  getPoolRaces(): number;
  setPoolRaces(value: number): Pool;

  getLegs(): number;
  setLegs(value: number): Pool;

  getUnordered(): boolean;
  setUnordered(value: boolean): Pool;

  getCombine(): number;
  setCombine(value: number): Pool;

  getQuick(): boolean;
  setQuick(value: boolean): Pool;

  getStringValue(): boolean;
  setStringValue(value: boolean): Pool;

  getWheel(): boolean;
  setWheel(value: boolean): Pool;

  getBox(): boolean;
  setBox(value: boolean): Pool;

  getPowerBox(): boolean;
  setPowerBox(value: boolean): Pool;

  getLeading(): boolean;
  setLeading(value: boolean): Pool;

  getKeyWheel(): boolean;
  setKeyWheel(value: boolean): Pool;

  getKeyBox(): boolean;
  setKeyBox(value: boolean): Pool;

  getSingleBetMinimum(): string;
  setSingleBetMinimum(value: string): Pool;

  getMultipleBetMinimum(): string;
  setMultipleBetMinimum(value: string): Pool;

  getWagerMinimum(): string;
  setWagerMinimum(value: string): Pool;

  getMaximum(): string;
  setMaximum(value: string): Pool;

  getParlay(): boolean;
  setParlay(value: boolean): Pool;

  getProbables(): boolean;
  setProbables(value: boolean): Pool;

  getWbMaximum(): string;
  setWbMaximum(value: string): Pool;

  getMultiple(): boolean;
  setMultiple(value: boolean): Pool;

  getAutoBet(): boolean;
  setAutoBet(value: boolean): Pool;

  getSegmented(): boolean;
  setSegmented(value: boolean): Pool;

  getStraight(): boolean;
  setStraight(value: boolean): Pool;

  getFractional(): boolean;
  setFractional(value: boolean): Pool;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Pool.AsObject;
  static toObject(includeInstance: boolean, msg: Pool): Pool.AsObject;
  static serializeBinaryToWriter(message: Pool, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Pool;
  static deserializeBinaryFromReader(message: Pool, reader: jspb.BinaryReader): Pool;
}

export namespace Pool {
  export type AsObject = {
    poolId: string,
    poolNumber: number,
    poolName: string,
    poolRaces: number,
    legs: number,
    unordered: boolean,
    combine: number,
    quick: boolean,
    stringValue: boolean,
    wheel: boolean,
    box: boolean,
    powerBox: boolean,
    leading: boolean,
    keyWheel: boolean,
    keyBox: boolean,
    singleBetMinimum: string,
    multipleBetMinimum: string,
    wagerMinimum: string,
    maximum: string,
    parlay: boolean,
    probables: boolean,
    wbMaximum: string,
    multiple: boolean,
    autoBet: boolean,
    segmented: boolean,
    straight: boolean,
    fractional: boolean,
  }
}

export class Entry extends jspb.Message {
  getName(): string;
  setName(value: string): Entry;

  getScratch(): boolean;
  setScratch(value: boolean): Entry;

  getJockey(): string;
  setJockey(value: string): Entry;

  getWeight(): string;
  setWeight(value: string): Entry;

  getTrainer(): string;
  setTrainer(value: string): Entry;

  getOwner(): string;
  setOwner(value: string): Entry;

  getPosition(): string;
  setPosition(value: string): Entry;

  getMedication(): string;
  setMedication(value: string): Entry;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Entry.AsObject;
  static toObject(includeInstance: boolean, msg: Entry): Entry.AsObject;
  static serializeBinaryToWriter(message: Entry, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Entry;
  static deserializeBinaryFromReader(message: Entry, reader: jspb.BinaryReader): Entry;
}

export namespace Entry {
  export type AsObject = {
    name: string,
    scratch: boolean,
    jockey: string,
    weight: string,
    trainer: string,
    owner: string,
    position: string,
    medication: string,
  }
}

export class Runner extends jspb.Message {
  getRunnerId(): number;
  setRunnerId(value: number): Runner;

  getEntriesList(): Array<Entry>;
  setEntriesList(value: Array<Entry>): Runner;
  clearEntriesList(): Runner;
  addEntries(value?: Entry, index?: number): Entry;

  getScratch(): boolean;
  setScratch(value: boolean): Runner;

  getOdds(): string;
  setOdds(value: string): Runner;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Runner.AsObject;
  static toObject(includeInstance: boolean, msg: Runner): Runner.AsObject;
  static serializeBinaryToWriter(message: Runner, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Runner;
  static deserializeBinaryFromReader(message: Runner, reader: jspb.BinaryReader): Runner;
}

export namespace Runner {
  export type AsObject = {
    runnerId: number,
    entriesList: Array<Entry.AsObject>,
    scratch: boolean,
    odds: string,
  }
}

export class Details extends jspb.Message {
  getPoolsList(): Array<Pool>;
  setPoolsList(value: Array<Pool>): Details;
  clearPoolsList(): Details;
  addPools(value?: Pool, index?: number): Pool;

  getRunnersList(): Array<Runner>;
  setRunnersList(value: Array<Runner>): Details;
  clearRunnersList(): Details;
  addRunners(value?: Runner, index?: number): Runner;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Details.AsObject;
  static toObject(includeInstance: boolean, msg: Details): Details.AsObject;
  static serializeBinaryToWriter(message: Details, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Details;
  static deserializeBinaryFromReader(message: Details, reader: jspb.BinaryReader): Details;
}

export namespace Details {
  export type AsObject = {
    poolsList: Array<Pool.AsObject>,
    runnersList: Array<Runner.AsObject>,
  }
}

export class Metadata extends jspb.Message {
  getScratches(): string;
  setScratches(value: string): Metadata;

  getLive(): string;
  setLive(value: string): Metadata;

  getPools(): string;
  setPools(value: string): Metadata;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Metadata.AsObject;
  static toObject(includeInstance: boolean, msg: Metadata): Metadata.AsObject;
  static serializeBinaryToWriter(message: Metadata, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Metadata;
  static deserializeBinaryFromReader(message: Metadata, reader: jspb.BinaryReader): Metadata;
}

export namespace Metadata {
  export type AsObject = {
    scratches: string,
    live: string,
    pools: string,
  }
}

export class Event extends jspb.Message {
  getId(): string;
  setId(value: string): Event;

  getProduct(): string;
  setProduct(value: string): Event;

  getSportGroupId(): string;
  setSportGroupId(value: string): Event;

  getSportId(): string;
  setSportId(value: string): Event;

  getLeagueId(): string;
  setLeagueId(value: string): Event;

  getEventDate(): google_protobuf_timestamp_pb.Timestamp | undefined;
  setEventDate(value?: google_protobuf_timestamp_pb.Timestamp): Event;
  hasEventDate(): boolean;
  clearEventDate(): Event;

  getEventTime(): google_protobuf_timestamp_pb.Timestamp | undefined;
  setEventTime(value?: google_protobuf_timestamp_pb.Timestamp): Event;
  hasEventTime(): boolean;
  clearEventTime(): Event;

  getEventId(): string;
  setEventId(value: string): Event;

  getEventName(): string;
  setEventName(value: string): Event;

  getEventStatus(): string;
  setEventStatus(value: string): Event;

  getDetails(): Details | undefined;
  setDetails(value?: Details): Event;
  hasDetails(): boolean;
  clearDetails(): Event;

  getRaceId(): number;
  setRaceId(value: number): Event;

  getRaceStatus(): string;
  setRaceStatus(value: string): Event;

  getTrackType(): string;
  setTrackType(value: string): Event;

  getCurrent(): boolean;
  setCurrent(value: boolean): Event;

  getPostTime(): google_protobuf_timestamp_pb.Timestamp | undefined;
  setPostTime(value?: google_protobuf_timestamp_pb.Timestamp): Event;
  hasPostTime(): boolean;
  clearPostTime(): Event;

  getNumberOfRunners(): number;
  setNumberOfRunners(value: number): Event;

  getProgram(): boolean;
  setProgram(value: boolean): Event;

  getOddsFlag(): boolean;
  setOddsFlag(value: boolean): Event;

  getRaceType(): string;
  setRaceType(value: string): Event;

  getSurface(): string;
  setSurface(value: string): Event;

  getDistance(): string;
  setDistance(value: string): Event;

  getPurse(): string;
  setPurse(value: string): Event;

  getSex(): string;
  setSex(value: string): Event;

  getAge(): string;
  setAge(value: string): Event;

  getClaim(): string;
  setClaim(value: string): Event;

  getLiveRange(): string;
  setLiveRange(value: string): Event;

  getPoolList(): string;
  setPoolList(value: string): Event;

  getChecksum(): string;
  setChecksum(value: string): Event;

  getProvider(): string;
  setProvider(value: string): Event;

  getMetadata(): Metadata | undefined;
  setMetadata(value?: Metadata): Event;
  hasMetadata(): boolean;
  clearMetadata(): Event;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): Event.AsObject;
  static toObject(includeInstance: boolean, msg: Event): Event.AsObject;
  static serializeBinaryToWriter(message: Event, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): Event;
  static deserializeBinaryFromReader(message: Event, reader: jspb.BinaryReader): Event;
}

export namespace Event {
  export type AsObject = {
    id: string,
    product: string,
    sportGroupId: string,
    sportId: string,
    leagueId: string,
    eventDate?: google_protobuf_timestamp_pb.Timestamp.AsObject,
    eventTime?: google_protobuf_timestamp_pb.Timestamp.AsObject,
    eventId: string,
    eventName: string,
    eventStatus: string,
    details?: Details.AsObject,
    raceId: number,
    raceStatus: string,
    trackType: string,
    current: boolean,
    postTime?: google_protobuf_timestamp_pb.Timestamp.AsObject,
    numberOfRunners: number,
    program: boolean,
    oddsFlag: boolean,
    raceType: string,
    surface: string,
    distance: string,
    purse: string,
    sex: string,
    age: string,
    claim: string,
    liveRange: string,
    poolList: string,
    checksum: string,
    provider: string,
    metadata?: Metadata.AsObject,
  }
}

export class StreamEventsRequest extends jspb.Message {
  getName(): string;
  setName(value: string): StreamEventsRequest;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): StreamEventsRequest.AsObject;
  static toObject(includeInstance: boolean, msg: StreamEventsRequest): StreamEventsRequest.AsObject;
  static serializeBinaryToWriter(message: StreamEventsRequest, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): StreamEventsRequest;
  static deserializeBinaryFromReader(message: StreamEventsRequest, reader: jspb.BinaryReader): StreamEventsRequest;
}

export namespace StreamEventsRequest {
  export type AsObject = {
    name: string,
  }
}

export class PingRequest extends jspb.Message {
  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): PingRequest.AsObject;
  static toObject(includeInstance: boolean, msg: PingRequest): PingRequest.AsObject;
  static serializeBinaryToWriter(message: PingRequest, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): PingRequest;
  static deserializeBinaryFromReader(message: PingRequest, reader: jspb.BinaryReader): PingRequest;
}

export namespace PingRequest {
  export type AsObject = {
  }
}

export class PingResponse extends jspb.Message {
  getMessage(): string;
  setMessage(value: string): PingResponse;

  serializeBinary(): Uint8Array;
  toObject(includeInstance?: boolean): PingResponse.AsObject;
  static toObject(includeInstance: boolean, msg: PingResponse): PingResponse.AsObject;
  static serializeBinaryToWriter(message: PingResponse, writer: jspb.BinaryWriter): void;
  static deserializeBinary(bytes: Uint8Array): PingResponse;
  static deserializeBinaryFromReader(message: PingResponse, reader: jspb.BinaryReader): PingResponse;
}

export namespace PingResponse {
  export type AsObject = {
    message: string,
  }
}

