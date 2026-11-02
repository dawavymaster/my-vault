---
title: WebStreamClientType — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-enum
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/enums/WebStreamClientType.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WebStreamClientType.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WebStreamClientType

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/enums/WebStreamClientType.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Specifies what type of streaming to use when creating a
[WebStreamClient](../classes/WebStreamClient.md).


Specifies what type of streaming to use when creating a
[WebStreamClient](../classes/WebStreamClient.md).


## Items

### SSE

Traditional Server-Sent Events (SSE) client. Requires `text/event-stream`
to be returned in the `Content-Type` header. Messages in the stream will
follow the
[event stream format](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events#event_stream_format).


**Value:** 0

### RawStream

General purpose HTTP streaming client. It can connect to any server that
provides streaming data transfer (e.g.
[chunked encoding](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Transfer-Encoding)).
It provides no guarantees about the stream format.


**Value:** 1

### WebSocket

[WebSocket](https://en.wikipedia.org/wiki/WebSocket) client that provides
a bidirectional communication channel over a TCP connection.


**Value:** 2

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20enums.md) · [Reference home](../../../../INDEX.md)
