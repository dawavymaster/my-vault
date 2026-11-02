---
title: 'MDN — WebTransportDatagramsWritable: sendGroup property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3e5316196c82550550dba925f14ba5f3a57c100d100d7277b39457a3b770e414
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 155
---

# MDN — WebTransportDatagramsWritable: sendGroup property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransport: createSendGroup() method](Web-API-WebTransport-createSendGroup--6255be74c2.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) · [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramswritable/sendgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramswritable/sendgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WebTransportDatagramsWritable.sendGroup`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`sendGroup`** property of the [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) interface represents the [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that this `WebTransportDatagramsWritable` is grouped under for the purposes of [sendOrder](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendOrder) prioritization.

Within a group, bytes queued for sending on streams and datagrams with a higher `sendOrder` are sent before any bytes from lower-priority ones.
Different groups are expected to be treated as equals for the purposes of bandwidth allocation — though the precise way bandwidth is divided between groups is implementation-defined.

## Value

A `WebTransportSendGroup` object, or `null` to specify the default send group.
The default value is `null`.

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if set to a `WebTransportSendGroup` that is associated with a different `WebTransport` object than this stream.

## Examples

### Basic usage

The example below creates a send group using the [WebTransport.createSendGroup()](Web-API-WebTransport-createSendGroup--6255be74c2.md) method, and then uses it with a `sendOrder` value, to prioritize the datagrams written to the stream relative to other streams and datagrams that are part of the same group:

```js
const sendGroup = transport.createSendGroup();

const writable = transport.datagrams.createWritable({
  sendGroup,
  sendOrder: 1,
});

console.log(writable.sendGroup === sendGroup); // true

const writer = writable.getWriter();
const data = new Uint8Array([65, 66, 67]);
await writer.ready;
writer.write(data).catch(() => {});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramsWritable/sendGroup)

## See also

- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
