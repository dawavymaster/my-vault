---
title: 'MDN — WebSocket: close() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b6367054885982b561a51bc367d33c195105eae2331c4cc69f07d0c931b08f8a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 319
---

# MDN — WebSocket: close() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [WebSocket](Web-API-WebSocket--6fd54fcb38.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/close/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/websocket/close/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.WebSocket.close`

## Reference text

*[worker availability: see upstream page]*

The **`WebSocket.close()`** method closes the
[WebSocket](Web-API-WebSocket--6fd54fcb38.md) connection or connection attempt, if any. If the connection is
already `CLOSED`, this method does nothing.

> [!NOTE]
> The process of closing the connection begins with a [closing handshake](https://www.rfc-editor.org/info/rfc6455/#section-1.4), and the `close()` method does not discard previously-sent messages before starting that closing handshake; even if the user agent is still busy sending those messages, the handshake will only start after the messages are sent.

## Syntax

```js-nolint
close()
close(code)
close(code, reason)
```

### Parameters

- `code` *[optional]*
  - : An integer [WebSocket connection close code](https://www.rfc-editor.org/info/rfc6455/#section-7.1.5) value indicating a reason for closure:
    - If unspecified, a close code for the connection is automatically set: to `1000` for a normal closure, or otherwise to [another standard value in the range `1001`-`1015`](https://www.rfc-editor.org/info/rfc6455/#section-7.4.1) that indicates the actual reason the connection was closed.
    - If specified, the value of this `code` parameter overrides the automatic setting of the close code for the connection, and instead sets a custom code.
      The value must be an integer: either `1000`, or else a custom code of your choosing in the range `3000`-`4999`. If you specify a `code` value, you should also specify a [`reason`](#reason) value.

- `reason` *[optional]*
  - : A string providing a custom [WebSocket connection close reason](https://www.rfc-editor.org/info/rfc6455/#section-7.1.6) (a concise human-readable prose explanation for the closure). The value must be no longer than 123 bytes (encoded in UTF-8).

    > [!NOTE]
    > Because [UTF-8 uses two to four bytes](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) to encode any non-[ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters, a 123-character `reason` value containing non-ASCII characters would exceed the 123-byte limit.

    If you specify a `reason` value, you should also specify a [`code`](#code) value.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if [`code`](#code) is neither an integer equal to `1000` nor an integer in the range `3000` – `4999`.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the UTF-8-encoded [`reason`](#reason) value is longer than 123 bytes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket/close)

## See also

- [RFC 6455](https://www.rfc-editor.org/info/rfc6455/) (the WebSocket Protocol specification)
