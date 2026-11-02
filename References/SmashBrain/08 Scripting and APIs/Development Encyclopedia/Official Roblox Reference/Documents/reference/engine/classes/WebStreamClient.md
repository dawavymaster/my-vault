---
title: WebStreamClient — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/WebStreamClient.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WebStreamClient.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# WebStreamClient

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/WebStreamClient.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Maintains a streaming connection.


Maintains a streaming connection. To process stream events as they arrive,
connect callback functions to each event using
[RBXScriptSignal:Connect()](../datatypes/RBXScriptSignal.md).


**Inherits:** [Object](Object.md)

**Tags:** ["NotCreatable", "NotReplicated"]

**Memory Category:** Instances

## Properties

### WebStreamClient.ConnectionState

The current [WebStreamClientState](../enums/WebStreamClientState.md) of the client.


The current [WebStreamClientState](../enums/WebStreamClientState.md) of the client.


**Type:** WebStreamClientState

**Tags:** ["ReadOnly", "NotReplicated"]

**Security:** {"read": "None", "write": "None"}

**Thread Safety:** ReadSafe

**Category:** Data

**Serialization:** {"can_load": false, "can_save": true}

**Capabilities:** ["Network"]

## Methods

### WebStreamClient:Close

Closes the client, aborting the ongoing request.


Closes the client, aborting the ongoing request. If successful, fires the
[WebStreamClient.Closed](WebStreamClient.md) event.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

### WebStreamClient:Send

Enqueues data to be transmitted to the server over the streaming
connection.


Enqueues data to be transmitted to the server over the connection. Only
works on clients created with [WebStreamClientType.WebSocket](../enums/WebStreamClientType.md). For
other client types it does nothing.


**Parameters**

- data (`string`): Text string to send to the server.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Network"]

## Events

### WebStreamClient.Closed

Fires when the streaming connection is closed, either by the server or by
a call to [WebStreamClient:Close()](WebStreamClient.md).


Fires when the server closes the connection succesfully or the user calls
[WebStreamClient:Close()](WebStreamClient.md)


**Security:** None

**Capabilities:** ["Network"]

### WebStreamClient.Error

Fires if an error is received while establishing the connection or during
the connection lifetime.


Fires if an error is received while establishing the connection or during
the connection lifetime.


**Parameters**

- responseStatusCode (`int`): The standard HTTP error status code (e.g., 404, 500).


- errorMessage (`string`): A descriptive message containing details about the error.


**Security:** None

**Capabilities:** ["Network"]

### WebStreamClient.MessageReceived

Fires each time a message is received from the server.


Fires each time a message is received from the server. The format differs
based on the [WebStreamClientType](../enums/WebStreamClientType.md).


**Parameters**

- message (`string`): The message data payload received from the server stream.


**Security:** None

**Capabilities:** ["Network"]

### WebStreamClient.Opened

Fires when the a connection is successfully established between the client
and server, allowing for events to begin streaming.


Fires when the a connection is successfully established between the client
and server, allowing for events to begin streaming. Provides any response
headers in raw format, which can be used for validation.


**Parameters**

- responseStatusCode (`int`): The standard HTTP success status code (e.g., 200).


- headers (`string`): The raw HTTP response headers from the server.


**Security:** None

**Capabilities:** ["Network"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20T-Z.md#webstreamclient) — 5 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
