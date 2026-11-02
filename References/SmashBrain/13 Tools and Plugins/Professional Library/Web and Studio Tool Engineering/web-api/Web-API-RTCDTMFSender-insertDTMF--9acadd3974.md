---
title: 'MDN — RTCDTMFSender: insertDTMF() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/insertDTMF
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 62b14a92f1d173f22358db84fa60915528e95a9e45b3dba48a8325f89fcef611
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 397
---

# MDN — RTCDTMFSender: insertDTMF() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md) · [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/insertDTMF) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/insertdtmf/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/insertdtmf/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCDTMFSender.insertDTMF`

## Reference text

The **`insertDTMF()`** method of the [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) interface sends [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tones to the remote peer over the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md).

Tones are sent asynchronously. Every time a tone starts or ends, a [`tonechange`](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/tonechange_event) event is sent to the `RTCDTMFSender`.

You can call `insertDTMF()` at any time while the connection is active. Each call to `insertDTMF()` replaces any pending tones in the `toneBuffer`.
You can abort sending queued tones by specifying an empty string (`""`) as the set of tones to play.
Since `insertDTMF()` replaces the tone buffer, in order to add to the DTMF tones being played, it is necessary to call `insertDTMF()` with a string containing both the remaining tones (stored in the `toneBuffer`) and the new tones appended together.

## Syntax

```js-nolint
insertDTMF(tones)
insertDTMF(tones, duration)
insertDTMF(tones, duration, interToneGap)
```

### Parameters

- `tones`
  - : A string containing the DTMF codes to be transmitted to the recipient.
    Specifying an empty string as the `tones` parameter clears the tone buffer, aborting any currently queued tones.
    A comma character `,` in the string inserts a two-second delay. For example `"12,34"` will send tones for `1` and `2`, pause for two seconds, and then send `3` and `4`. Multiple commas add a longer delay, so `,,` will add four seconds.
- `duration` *[optional]*
  - : The amount of time, in milliseconds, that each DTMF tone should last.
    This value must be between 40 ms and 6000 ms (6 seconds), inclusive. The default is 100 ms.
- `interToneGap` *[optional]*
  - : The length of time, in milliseconds, to wait between tones.
    The browser will enforce a minimum value of 30 ms (that is, if you specify a lower value, 30 ms will be used instead). The default is 70 ms.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the DTMF tones cannot be sent because the track has been stopped or is in a read-only or inactive state.
- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if one or more of the characters in `tones` is not valid DTMF (`0-9`, `A-Z`, `#`, or `,`).

## Examples

### Using insertDTMF to send DTMF tones

This example shows how to use the `insertDTMF()` method to send tones over a WebRTC connection.

The code first checks if the `canInsertDTMF` property is defined, and if so, uses it to check whether inserting DTMF tones is supported.
If the feature is supported, `insertDTMF()` is called to insert a tone.

```js
if (sender.dtmf.canInsertDTMF) {
  const duration = 500;
  sender.dtmf.insertDTMF("1234", duration);
} else {
  console.log("DTMF function not available");
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/insertDTMF)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/insertDTMF)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
