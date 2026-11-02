---
title: MessagingService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/MessagingService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MessagingService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# MessagingService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/MessagingService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

Allows servers of the same experience to communicate with each other.


**MessagingService** allows servers of the same experience to communicate with
each other in real time, typically within 1-2 seconds, using topics. Topics
are developer‑defined strings (1–80 characters) that servers use to send and
receive messages.

Delivery is best effort and not guaranteed. Make sure to architect your
experience so delivery failures are not critical.

[Cross-Server Messaging](../../../cloud-services/cross-server-messaging.md)
explores how to communicate between servers in greater detail.

If you want to publish ad-hoc messages to live game servers, or publish across
experiences, you can use the
[Open Cloud APIs](../../../cloud/guides/usage-messaging.md).

#### Limitations

Note that these limits are subject to change.

<table>
	<thead>
		<tr>
			<th>Limit</th>
			<th>Maximum</th>
		</tr>
	</thead>
	<tbody>
		<tr>
			<td>
				<b>Size of message</b>
			</td>
			<td>
				1kB
			</td>
		</tr>
		<tr>
			<td>
				<b>Messages sent per game server</b>
			</td>
			<td>
				 600 + 240 * (number of players in this game server) per minute
			</td>
		</tr>
		<tr>
			<td>
				<b>Messages received per topic</b>
			</td>
			<td>
				(40 + 80 * number of servers) per minute
			</td>
		</tr>
		<tr>
			<td>
				<b>Messages received for entire game</b>
			</td>
			<td>
				 (400 + 200 * number of servers) per minute
			</td>
		</tr>
    <tr>
			<td>
				<b>Subscriptions allowed per game server</b>
			</td>
			<td>
				 20 + 8 * (number of players in this game server)
			</td>
		</tr>
    <tr>
			<td>
				<b>Subscribe requests per game server</b>
			</td>
			<td>
				 240 requests per minute
			</td>
		</tr>
	</tbody>
</table>


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service", "NotReplicated"]

**Memory Category:** Instances

## Methods

### MessagingService:PublishAsync

Invokes the supplied callback whenever a message is pushed to the topic.


This function sends the provided message to all subscribers to the topic,
triggering their registered callbacks to be invoked.

Yields until the message is received by the backend.


**Parameters**

- topic (`string`): Determines where the message is sent.


- message (`Variant`): The data to include in the message.


**Returns**

- result (`()`): 

**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["ServerCommunication"]

### MessagingService:SubscribeAsync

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

To unsubscribe, call [Disconnect()](../datatypes/RBXScriptConnection.md) on the
returned object. Once called, the callback should never be invoked.
Killing the script containing the connections also causes the underlying
connect to be unsubscribed.

See also [MessagingService:PublishAsync()](MessagingService.md) which sends the provided
message to all subscribers to the topic, triggering their registered
callbacks to be invoked.


**Code Samples:** ["subscribing-to-cross-server-messages"]

**Parameters**

- topic (`string`): Determines where to listen for messages.


- callback (`Function`): Function to be invoked whenever a message is received.


**Returns**

- result (`RBXScriptConnection`): Connection that can be used to unsubscribe from the topic.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["ServerCommunication"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20J-M.md#messagingservice) — 2 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
