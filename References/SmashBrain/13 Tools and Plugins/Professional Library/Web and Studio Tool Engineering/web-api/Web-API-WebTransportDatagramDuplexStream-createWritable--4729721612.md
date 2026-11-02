---
title: 'MDN — WebTransportDatagramDuplexStream: createWritable() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/createWritable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7283b68cc85658073aea98574be871ea1b9e78ddd28426e83e3e588935213c2e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 449
---

# MDN — WebTransportDatagramDuplexStream: createWritable() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) · [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) · [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/createWritable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramduplexstream/createwritable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webtransportdatagramduplexstream/createwritable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebTransportDatagramDuplexStream.createWritable`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`createWritable()`** method of the [WebTransportDatagramDuplexStream](Web-API-WebTransportDatagramDuplexStream--ecb49ae508.md) interface returns a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) instance that can be used to write outgoing datagrams to the transport.

It should be used instead of the deprecated [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property where it is supported.

## Syntax

```js-nolint
createWritable()
createWritable(options)
```

### Parameters

- `options` *[optional]*
  - : An object that may have the following properties:
    - `sendGroup` *[optional]*
      - : A [WebTransportSendGroup](Web-API-WebTransportSendGroup--a339370318.md) that the returned stream's datagrams should be grouped under for the purposes of `sendOrder` prioritization, or `null` if they should be part of the default group.
        The default value is `null`.
    - `sendOrder` *[optional]*
      - : An integer value specifying the send priority of the returned stream's datagrams.
        Within the stream's `sendGroup`, bytes queued on higher-priority streams and datagrams are sent ahead of those from lower-priority ones.
        The default value is `0`.

### Return value

A [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) object, which extends [WritableStream](Web-API-WritableStream--fdacad6a88.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the transport's state is `"closed"` or `"failed"`.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `sendGroup` is specified (non-null) and is associated with a different `WebTransport`.

## Description

The **`createWritable()`** method is used to create a [WebTransportDatagramsWritable](Web-API-WebTransportDatagramsWritable--c895c5a6fb.md) instance for writing outgoing datagrams.

The method allows you to specify a `sendGroup` that defines the group of streams and datagrams that this stream belongs to, and a `sendOrder` that sets the relative priority of this stream within that group.
Within a group, bytes queued on higher-priority streams and datagrams are sent before any bytes from lower-priority ones.
Different groups are expected to be treated as equals for the purposes of bandwidth allocation — though the precise way bandwidth is divided between groups is implementation-defined.

The transmission is unreliable, meaning that even though you can define the priority order, there is no guarantee that every datagram will be sent, or that they will arrive in any particular order.

## Examples

### Basic usage

This code shows how you can use the `createWritable()` method to get a `WebTransportDatagramsWritable` and use it to send data.

First we define a function to wrap our stream creation code.
This first constructs a `WebTransport`, and uses it with `createWritable()` to create a writable stream.
Note that because `createWritable()` is not supported on all browsers, the code falls back to the [writable](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/writable) property for creating the writable.

`getWriter()` is then called on `writable` to create a writer.
Because datagram delivery is unreliable, queued outgoing datagrams that aren't sent in time are dropped.
For this reason, the code awaits the writer's [ready](https://developer.mozilla.org/en-US/docs/Web/API/WritableStreamDefaultWriter/ready) promise before each write, so that datagrams are only written once the underlying transport is ready to send them.
It also catches any errors from `write()`, since a rejection means that a particular datagram was not sent.

```js
async function sendDatagrams(url, datagrams, writableOptions = {}) {
  const wt = new WebTransport(url);
  await wt.ready;
  const writable =
    typeof wt.datagrams.createWritable === "function"
      ? wt.datagrams.createWritable(writableOptions)
      : wt.datagrams.writable;
  const writer = writable.getWriter();
  for (const bytes of datagrams) {
    await writer.ready;
    writer.write(bytes).catch(() => {});
  }
}
```

This code shows how you might use the above method, passing a `sendOrder` of `1` in the default send group:

```js
const url = "https://example.com/webtransport";
const datagrams = [new Uint8Array([65, 66, 67]), new Uint8Array([68, 69, 70])];
await sendDatagrams(url, datagrams, { sendOrder: 1 });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/createWritable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebTransportDatagramDuplexStream/createWritable)

## See also

- [Streams API](https://developer.mozilla.org/en-US/docs/Web/API/Streams%20API)
- [Using WebTransport](https://developer.chrome.com/docs/capabilities/web-apis/webtransport)
