---
title: MDN — RTCError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f2646931c67168304e992d537c7b98654ee1b16100acd489806938e79296eec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — RTCError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDataChannel: error event](Web-API-RTCDataChannel-error_event--a2139e54a0.md) · [RTCError: RTCError() constructor](Web-API-RTCError-RTCError--166e3e7f18.md) · [RTCError: errorDetail property](Web-API-RTCError-errorDetail--7d8986af45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.RTCError`

## Reference text

*[worker availability: see upstream page]*

The **`RTCError`** interface of the [WebRTC API](Web-API-WebRTC_API--69874c4967.md) describes an error which has occurred while handling RTC operations.
It's based upon the standard [DOMException](Web-API-DOMException--e2b088cb9e.md) interface that describes general DOM errors.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError)

## Constructor

- [RTCError()](Web-API-RTCError-RTCError--166e3e7f18.md)
  - : Creates and returns a new `RTCError` object instance.

## Instance properties

_Also inherits properties from its parent interface, [DOMException](Web-API-DOMException--e2b088cb9e.md)._

- [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md) *[read-only]*
  - : A string specifying the WebRTC-specific error code identifying the type of error that occurred.
- [receivedAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/receivedAlert) *[read-only]*
  - : A positive integer value indicating the fatal [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) error received from the network.
    Only valid if the `errorDetail` string is `dtls-failure`.
    If `null`, no DTLS error was received.
- [sctpCauseCode](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sctpCauseCode) *[read-only]*
  - : An integer specifying the [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) cause code indicating the cause of the failed SCTP negotiation.
    Set if `errorDetail` is `sctp-failure`.
    `null` if the error isn't an SCTP error.
- [sdpLineNumber](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sdpLineNumber) *[read-only]*
  - : An integer identifying the line number of the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) on which the syntax error occurred.
    Set if `errorDetail` is `sdp-syntax-error`.
    `null` if the error isn't an SDP syntax error.
- [sentAlert](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/sentAlert) *[read-only]*
  - : A positive integer indicating the fatal DTLS error that was sent out by this device.
    Set if `errorDetail` is `dtls-failure`.
    If `null`, no DTLS error was transmitted.

> [!NOTE]
> All `RTCError` objects have their [name](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/name) set to `OperationError`.

## Examples

### Basic usage

In this example, a handler is established for an [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md)'s [error](Web-API-RTCDataChannel-error_event--a2139e54a0.md) event.

```js
dataChannel.addEventListener("error", (event) => {
  let error = event.error; // event.error is an RTCError

  if (error.errorDetail === "sdp-syntax-error") {
    let errLine = error.sdpLineNumber;
    let errMessage = error.message;

    let alertMessage = `A syntax error occurred interpreting line ${errLine} of the SDP: ${errMessage}`;
    showMyAlertMessage("Data Channel Error", alertMessage);
  } else {
    terminateMyConnection();
  }
});
```

If the error is an SDP syntax error—as indicated by the [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md) property being set to `sdp-syntax-error`— a message string is constructed to present the error message and line number within the SDP message where the error occurred.
This message is then displayed using a function called `showMyAlertMessage()`, which stands in for whatever output mechanism this code might use.

Any other error is treated as terminal, causing a `terminateMyConnection()` function to be called.

The above example uses [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md) to add the handler for `error` events.
You can also use the `RTCDataChannel` object's [onerror](Web-API-RTCDataChannel-error_event--a2139e54a0.md) event handler property, like this:

```js
dataChannel.onerror = (event) => {
  let error = event.error;

  /* and so forth */
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError)
