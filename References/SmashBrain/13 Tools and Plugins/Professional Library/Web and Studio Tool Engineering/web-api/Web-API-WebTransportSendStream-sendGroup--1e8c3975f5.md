---
title: 'MDN — WebTransportSendStream: sendGroup property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendGroup
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8cb4adde9c07b9cfddea5981907e42e031184a5110d350beb39f7a5ffed5995f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 151
---

# MDN — WebTransportSendStream: sendGroup property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransport: createSendGroup() method](Web-API-WebTransport-createSendGroup--6255be74c2.md) · [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) · [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendGroup) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendstream/sendgroup/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportsendstream/sendgroup/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.WebTransportSendStream.sendGroup`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`sendGroup`** property of the [WebTransportSendStream](Web-API-WebTransportSendStream--44466f5ab2.md) interface represents the [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that this stream is grouped under for the purposes of [sendOrder](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendOrder) prioritization.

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

The example below creates a send group using the [WebTransport.createSendGroup()](Web-API-WebTransport-createSendGroup--6255be74c2.md) method, and then uses it with a `sendOrder` value, to prioritize the stream relative to other streams and datagrams that are part of the same group:

```js
const sendGroup = transport.createSendGroup();

const stream = await transport.createUnidirectionalStream({
  sendGroup,
  sendOrder: 1,
});

console.log(stream.sendGroup === sendGroup); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendGroup)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendGroup)

## See also

- [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md)
- [WebTransportSendStream.sendOrder](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportSendStream/sendOrder)
- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
