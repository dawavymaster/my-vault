---
title: 'MDN — RTCDataChannel: error event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/error_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4b7e5c097c5d9c1ecc3468c46efb661a544fc78830e6907918027b77c21f3fb5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — RTCDataChannel: error event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: close event](Web-API-RTCDataChannel-close_event--15691a96ab.md) · [RTCDataChannel: message event](Web-API-RTCDataChannel-message_event--c49fe13d38.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/error_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/error_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdatachannel/error_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.RTCDataChannel.error_event`

## Reference text

A WebRTC `error` event is sent to an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) object's `onerror` event handler when an error occurs on the data channel.

The [RTCErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent) object provides details about the error that occurred; see that article for details.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("error", (event) => { })

onerror = (event) => { }
```

## Event type

An [RTCErrorEvent](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent). Inherits from [Event](Web-API-Event--dafe6b375e.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/error_event)

## Examples

```js
// Strings for each of the SCTP cause codes found in RFC
// 4960, section 3.3.10:
// https://datatracker.ietf.org/doc/html/rfc4960#section-3.3.10

const sctpCauseCodes = [
  "No SCTP error",
  "Invalid stream identifier",
  "Missing mandatory parameter",
  "Stale cookie error",
  "Sender is out of resource (i.e., memory)",
  "Unable to resolve address",
  "Unrecognized SCTP chunk type received",
  "Invalid mandatory parameter",
  "Unrecognized parameters",
  "No user data (SCTP DATA chunk has no data)",
  "Cookie received while shutting down",
  "Restart of an association with new addresses",
  "User-initiated abort",
  "Protocol violation",
];

dc.addEventListener("error", (ev) => {
  const err = ev.error;

  console.error("WebRTC error: ", err.message);

  // Handle specific error detail types

  switch (err.errorDetail) {
    case "sdp-syntax-error":
      console.error("    SDP syntax error in line ", err.sdpLineNumber);
      break;
    case "idp-load-failure":
      console.error(
        "    Identity provider load failure: HTTP error ",
        err.httpRequestStatusCode,
      );
      break;
    case "sctp-failure":
      if (err.sctpCauseCode < sctpCauseCodes.length) {
        console.error("    SCTP failure: ", err.sctpCauseCode);
      } else {
        console.error("    Unknown SCTP error");
      }
      break;
    case "dtls-failure":
      if (err.receivedAlert) {
        console.error("    Received DTLS failure alert: ", err.receivedAlert);
      }
      if (err.sentAlert) {
        console.error("    Sent DTLS failure alert: ", err.receivedAlert);
      }
      break;
  }

  // Add source file name and line information

  console.error(
    "    Error in file ",
    err.filename,
    " at line ",
    err.lineNumber,
    ", column ",
    err.columnNumber,
  );
});
```

The received event provides details in an [RTCError](Web-API-RTCError--bc0954bbcc.md) object called [error](https://developer.mozilla.org/en-US/docs/Web/API/RTCErrorEvent/error); `RTCError` is an extension of the [DOMException](Web-API-DOMException--e2b088cb9e.md) interface. The error's [name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name) is `RTCError` and the [message](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/message) is an error string specified by the WebRTC layer.

Error information is output to the console using [console.error()](Web-API-console-error_static--3cb0cf764e.md). The `message` string is always output, as is information about the source file's name, line number, and column number at which the error occurred.

In addition, however, depending on the value of [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md), additional information may be output. Each error type has a different set of information output. For example, an SDP syntax error displays the line number of the error within the SDP, and an SCTP error displays a message corresponding to the SCTP cause code. Other error types similarly output appropriate information.

You can also set up an event handler for `error` events using the `RTCDataChannel` interface's `onerror` event handler property:

```js
dc.onerror = (ev) => {
  const err = ev.error;

  // …
};
```

> [!NOTE]
> Since `RTCError` is not one of the legacy errors, the value of [RTCError.code](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/code) is always 0.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/error_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDataChannel/error_event)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [A simple RTCDataChannel example](Web-API-WebRTC_API-Simple_RTCDataChannel_sample--76cf895c2b.md)
- Related events: [open](Web-API-RTCDataChannel-open_event--1a8744f78c.md), [message](Web-API-RTCDataChannel-message_event--c49fe13d38.md), and [close](Web-API-RTCDataChannel-close_event--15691a96ab.md)
