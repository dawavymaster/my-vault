---
title: 'MDN — RTCError: RTCError() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCError/RTCError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e209e1b6ea5cd2d493a78efdef4eb1838ce21f1fd1b5d03e73b2691af3cda486
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 392
---

# MDN — RTCError: RTCError() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) · [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/RTCError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/rtcerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcerror/rtcerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.RTCError.RTCError`

## Reference text

*[worker availability: see upstream page]*

The **`RTCError()`** constructor creates and returns a new [RTCError](Web-API-RTCError--bc0954bbcc.md) object instance.

## Syntax

```js-nolint
new RTCError(options)
new RTCError(options, message)
```

### Parameters

- `options`
  - : An object providing the details of the specific error in an `RTCErrorEvent`.
    The object has the following properties:
    - `errorDetail`
      - : A string specifying the WebRTC-specific error code identifying the type of error that occurred.
        This will be one of:
        - `data-channel-failure`
          - : The connection's [RTCDataChannel](Web-API-RTCDataChannel--672000652b.md) has failed.
        - `dtls-failure`
          - : The negotiation of the [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) connection failed, or the connection was terminated with a fatal error.
            The error's [message](https://developer.mozilla.org/en-US/docs/Web/API/DOMException/message) contains details about the nature of the error.
            - If a fatal error is _received_, set [`receivedAlert`](#receivedalert) to the value of the received DTLS alert.
            - If a fatal error was _sent_, set [`sentAlert`](#sentalert) to the alert's value.
        - `fingerprint-failure`
          - : The remote certificate for the [RTCDtlsTransport](Web-API-RTCDtlsTransport--8bb381387e.md) didn't match any of the fingerprints listed in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) message.
            If the remote peer can't match the local certificate against the provided fingerprints, this error doesn't occur, though this situation may result instead in a `dtls-failure` error.
        - `hardware-encoder-error`
          - : The hardware encoder doesn't support the given configuration parameters.
        - `hardware-encoder-not-available`
          - : The hardware encoder resources required to accomplish the requested operation aren't available.
        - `sctp-failure`
          - : The [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) negotiation has failed, or the connection has terminated with a fatal error.
            The SCTP cause code should be set in [`sctpCauseCode`](#sctpcausecode).
            SCTP error cause codes 1-13 are defined in the SCTP specification: [RFC 4960](https://www.rfc-editor.org/rfc/rfc4960.html).
        - `sdp-syntax-error`
          - : The SDP syntax is invalid.
            The SDP message line number at which the error was detected should be set in [`sdpLineNumber`](#sdplinenumber).

    - `receivedAlert` *[optional]*
      - : A positive integer value indicating a fatal [DTLS](https://developer.mozilla.org/en-US/docs/Glossary/DTLS) error that was received from the network.
        Only set if the `errorDetail` string is `dtls-failure`.

    - `sctpCauseCode` *[optional]*
      - : An integer specifying the [SCTP](https://developer.mozilla.org/en-US/docs/Glossary/SCTP) cause code that indicates the cause of the failed SCTP negotiation.
        This should only be set if `errorDetail` is `sctp-failure`.

    - `sdpLineNumber` *[optional]*
      - : An integer identifying the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) message line number at which a syntax error occurred.
        Only set if `errorDetail` is `sdp-syntax-error`.
    - `sentAlert` *[optional]*
      - : A positive integer indicating a fatal DTLS error that was sent out by this device.
        Only set if `errorDetail` is `dtls-failure`.

- `message` *[optional]*
  - : A string for the error message.
    Defaults to the empty string (`""`).

### Return value

A newly-created [RTCError](Web-API-RTCError--bc0954bbcc.md) object instance.

## Usage notes

This constructor does not do complete validation of the specified `candidateInfo` object or string.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/RTCError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCError/RTCError)
