---
title: HttpService:CreateWebStreamClient — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/HttpService/methods/HttpService:CreateWebStreamClient
owner: HttpService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/HttpService.yaml
source_sha256: ad954b84482e5a4f7af6fbd112a17cf3b497dd97c8430756b97e05382d483ee6
member_sha256: 4d7565cba2f6e8023205dc99b687ef4e91fd042cff7bdd6e905ccb3ab7a003b9
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# HttpService:CreateWebStreamClient — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/HttpService.md) · [Owner symbol route](../../../Routes/Classes%20G-I.md#httpservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
HttpService:CreateWebStreamClient(streamClientType: WebStreamClientType, requestOptions: Dictionary) -> WebStreamClient
```

Creates a client that opens a persistent connection to stream data.

This method creates a client that establishes a long-lived connection to
servers utilizing various streaming technologies, such as
[Server-Sent Events (SSE)](https://developer.mozilla.org/en-US/docs/Web/API/Server-sent_events/Using_server-sent_events).
After the connection is established, the client fires signals that you can
connect callback functions to with [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md). Use
these callbacks to process messages as soon as they arrive, as well as
respond to open, close, and error events.

There is a limit of four total clients allowed at one time. Close streams
that you no longer need with [WebStreamClient:Close()](../WebStreamClient/Close%20-%20method.md). When the
stream is no longer needed, you should disconnect any associated
[RBXScriptConnections](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) to avoid memory leaks.

This method is available in Studio only. If you use it inside scripts,
make sure to remove any references before publishing the experience. We
encourage you to create plugins with this feature for reusability and ease
of use.

### Parameters

**streamClientType** — `WebStreamClientType` — [WebStreamClientType](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/enums/WebStreamClientType.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

The type of streaming connection to intiialize the client with.

**requestOptions** — `Dictionary`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

A dictionary containing information to be requested from the server.
It is identical to `requestOptions` in
[HttpService:RequestAsync()](RequestAsync%20-%20method.md).

### Returns

**Result 1** — `WebStreamClient` — [WebStreamClient](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/WebStreamClient.md)

A stateful client that emits events in the stream lifecycle.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "Network"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "HttpService-CreateSSEWebStreamClient",
  "HttpService-CreateRawStreamWebStreamClient"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/HttpService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/HttpService#CreateWebStreamClient) · [Exact member record](../../../Records/Members/38ffe19fca940f0b5938.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
