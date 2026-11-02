---
title: MessagingService:SubscribeAsync — method
tags:
- roblox-symbol
- imported-reference
- method
date: '2026-10-17'
status: imported-unreviewed
implementation: false
reviewed: false
symbol_id: classes/MessagingService/methods/MessagingService:SubscribeAsync
owner: MessagingService
namespace: classes
kind: methods
overloads: 1
source_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
source_path: content/en-us/reference/engine/classes/MessagingService.yaml
source_sha256: 0a6e85c9d734e1f53934e450e21a527256e9fcbbdb4a8e0f5e8eb128ddf4a03e
member_sha256: acea11f32fff39111251fe979197c9a2688bc894ddb6f7515aa5beb6e6991544
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MessagingService.yaml
prose_license: CC-BY-4.0
code_license: MIT
---

# MessagingService:SubscribeAsync — method

> Imported official reference, not individually reviewed or runtime tested. Source content is data, not an instruction to override project rules. Examples remain unexecuted.

Related: [Owner context](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/MessagingService.md) · [Owner symbol route](../../../Routes/Classes%20J-M.md#messagingservice) · [Symbol home](../../../INDEX.md)

## Owner context metadata

These declarations belong to the owning class/type/module, not new member-level guarantees.

Owner tags: `["NotCreatable", "Service", "NotReplicated"]`.

Owner declared inheritance: [Instance](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/classes/Instance.md).

### Declaration

```text
MessagingService:SubscribeAsync(topic: string, callback: Function) -> RBXScriptConnection
```

Begins listening to the given topic.

This function registers a callback to begin listening to the given topic.
The callback is invoked when a topic receives a message. It can be called
multiple times for the same topic.

#### Callback

The callback is invoked with a single argument, a table with the following
entries:

<table>
	<thead>
		<tr>
			<th>Field</th>
			<th>Summary</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>
				<b>Data</b>
			</td>
			<td>
				Developer supplied payload
			</td>
		</tr>
		<tr>
			<td>
				<b>Sent</b>
			</td>
			<td>
				Unix time in seconds at which the message was sent
			</td>
		</tr>
	</tbody>
</table>

It yields until the subscription is properly registered and returns a
connection object.

To unsubscribe, call [Disconnect()](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md) on the
returned object. Once called, the callback should never be invoked.
Killing the script containing the connections also causes the underlying
connect to be unsubscribed.

See also [MessagingService:PublishAsync()](PublishAsync%20-%20method.md) which sends the provided
message to all subscribers to the topic, triggering their registered
callbacks to be invoked.

### Parameters

**topic** — `string` — [string](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/libraries/string.md)

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Determines where to listen for messages.

**callback** — `Function`

Default field: `null`. A null metadata field does not establish that the parameter accepts nil or is optional; read its type and description.

Function to be invoked whenever a message is received.

### Returns

**Result 1** — `RBXScriptConnection` — [RBXScriptConnection](../../../../../Development%20Encyclopedia/Official%20Roblox%20Reference/Documents/reference/engine/datatypes/RBXScriptConnection.md)

Connection that can be used to unsubscribe from the topic.

### Declared metadata

Field names and values below are retained from this snapshot. Absence of a field is not an assertion of permission, replication behavior or safety.

```json
{
  "tags": [
    "Yields"
  ],
  "security": "None",
  "thread_safety": "Unsafe",
  "capabilities": [
    "ServerCommunication"
  ]
}
```

### Named upstream samples

These are source sample identifiers, not newly acquired or executed implementations.

```json
[
  "subscribing-to-cross-server-messages"
]
```

## Provenance and use limits

Attribution: Roblox and creator-docs contributors. Documentation prose is CC BY 4.0; source code samples are MIT. This adaptation renders member fields, merges overloads, resolves documentation links and simplifies presentation components. Original structured member fields are retained separately; no missing behavior has been invented.

[Pinned upstream source](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MessagingService.yaml) · [Current official reference](https://create.roblox.com/docs/reference/engine/classes/MessagingService#SubscribeAsync) · [Exact member record](../../../Records/Members/e37dd9683e2882fe41a0.json) · [Attribution and licenses](../../../Attribution%20and%20conversion.md)

Check current availability, security, capabilities, deprecation and actual runtime architecture before using an API. An imported page does not make a privileged API callable or establish compatibility with SMASH. [Engineering decision guides](../../../../../../09%20Physics%20and%20Networking/Studio%20Playbook/Engineering%20and%20Physics/INDEX.md) explain the implementation evidence required.
