---
title: 'MDN — RTCDTMFSender: toneBuffer property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/toneBuffer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 908f7c93665e11344032a8f7fc486ef02c769ba6547a2420f938a728bca3cde6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 335
---

# MDN — RTCDTMFSender: toneBuffer property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [RTCDTMFSender: insertDTMF() method](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/toneBuffer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/tonebuffer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcdtmfsender/tonebuffer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCDTMFSender.toneBuffer`

## Reference text

The **`toneBuffer`** read-only property of the [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) interface returns a string containing a list of the [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tones currently queued for sending to the remote peer over the [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md). To place tones into the buffer, call [insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md).

Tones are removed from the string as they're played, so only upcoming tones are listed.

## Value

A string listing the tones to be played. If the string is empty,
there are no tones pending.

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if a character is not a DTMF tone character (`0-9`, `A-D`, `#`, or `,`).

### Tone buffer format

The tone buffer is a string which can contain any combination of the characters that
are permitted by the DTMF standard.

#### DTMF tone characters

- The digits 0-9
  - : These characters represent the digit keys on a telephone keypad.
- The letters A-D
  - : These characters represent the "A" through "D" keys which are part of the DTMF
    standard but not included on most telephones. These are _not_ interpreted as
    digits. Lower-case "a"-"d" automatically gets converted to upper-case.
- The pound/hash sign ("#") and the asterisk ("\*")
  - : These correspond to the similarly-labeled keys which are typically on the bottom row
    of the telephone keypad.
- The comma (",")
  - : This character instructs the dialing process to pause for two seconds before sending
    the next character in the buffer.

> [!NOTE]
> All other characters are unrecognized and will cause
> [insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) to throw an
> `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md).

#### Using tone buffer strings

For example, if you're writing code to control a voicemail system by sending DTMF
codes, you might use a string such as `"*,1,5555"`. In this example, we would send `"*"` to
request access to the VM system, then, after a pause, send a "1" to start playback of
voicemail messages, then after a pause, dial "5555" as a PIN number to open the
messages.

Setting the tone buffer to an empty string (`""`) cancels any pending DTMF
codes.

## Example

tbd

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/toneBuffer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/toneBuffer)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)
- [RTCDTMFSender.insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
