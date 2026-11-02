---
title: 'MDN — RTCRtpSender: dtmf property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/dtmf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 92c9dfd6158c858e55481268b9cc939ef7522efb736f2ad9c60a10c7b9a1e2d1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — RTCRtpSender: dtmf property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) · [RTCDTMFSender: insertDTMF() method](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: getSenders() method](Web-API-RTCPeerConnection-getSenders--4ea4448812.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [WebRTC API](Web-API-WebRTC_API--69874c4967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/dtmf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/dtmf/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/dtmf/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.RTCRtpSender.dtmf`

## Reference text

The read-only **`dtmf`** property on the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) interface returns an [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) you can use to send [DTMF](https://developer.mozilla.org/en-US/docs/Glossary/DTMF) tones on this sender's audio track.

## Value

An [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md) if this is an audio sender, or `null` if it isn't.

Each audio sender gets its own `RTCDTMFSender` when it's created, so a connection sending two audio tracks has two of them.
Senders for video tracks return `null`.

A non-`null` `dtmf` doesn't mean you can send tones yet.
Tones travel in the RTP stream alongside the audio, so the sender must be connected and sending, and the two peers must have negotiated the `audio/telephone-event` codec.
Check [canInsertDTMF](https://developer.mozilla.org/en-US/docs/Web/API/RTCDTMFSender/canInsertDTMF) for that, or handle the `InvalidStateError` that [insertDTMF()](Web-API-RTCDTMFSender-insertDTMF--9acadd3974.md) throws.

## Examples

### Sending tones on an audio track

This example adds a microphone track to a connection, then sends a dial string once the connection is up.
`addTrack()` returns the `RTCRtpSender` for the track, so there's no need to search for it.

```js
const pc = new RTCPeerConnection(configuration);

async function dial(tones) {
  const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
  const [track] = stream.getAudioTracks();
  const sender = pc.addTrack(track, stream);

  // The track is an audio track, so the sender has a DTMF sender
  const dtmfSender = sender.dtmf;

  dtmfSender.addEventListener("tonechange", (event) => {
    if (event.tone === "") {
      console.log("Finished sending tones.");
    } else {
      console.log(`Sent tone: ${event.tone}`);
    }
  });

  pc.addEventListener("connectionstatechange", () => {
    if (pc.connectionState === "connected" && dtmfSender.canInsertDTMF) {
      dtmfSender.insertDTMF(tones);
    }
  });
}
```

### Finding the audio senders on a connection

Because only audio senders have a `dtmf` object, you can use the property to pick them out of [RTCPeerConnection.getSenders()](Web-API-RTCPeerConnection-getSenders--4ea4448812.md):

```js
const audioSenders = pc.getSenders().filter((sender) => sender.dtmf);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/dtmf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/dtmf)

## See also

- [RTCDTMFSender](Web-API-RTCDTMFSender--08297d9797.md)
- [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)
- [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Using DTMF with WebRTC](Web-API-WebRTC_API-Using_DTMF--677c8de1dd.md)
