---
title: 'MDN — RTCEncodedAudioFrame: getMetadata() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/getMetadata
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 22347225134dd788a7b2c1a70e2518070b12616c023d50d4afba8a6bb9dae1e5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 528
---

# MDN — RTCEncodedAudioFrame: getMetadata() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Performance: timeOrigin property](Web-API-Performance-timeOrigin--5950c71a45.md) · [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/getMetadata) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedaudioframe/getmetadata/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcencodedaudioframe/getmetadata/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCEncodedAudioFrame.getMetadata`

## Reference text

*[worker availability: see upstream page]*

The **`getMetadata()`** method of the [RTCEncodedAudioFrame](Web-API-RTCEncodedAudioFrame--7062473c3b.md) interface returns an object containing the metadata associated with the frame.

This includes information about the frame, such as the audio encoding used, the synchronization source and contributing sources, and the sequence number (for incoming frames).

## Syntax

```js-nolint
getMetadata()
```

### Parameters

None.

### Return value

An object with the following properties:

- `audioLevel`
  - : A number representing the audio level of this frame.
    The value is between 0 and 1 inclusive (linear), where 1.0 represents 0 dBov ([decibels relative to full scale (DBFS)](https://en.wikipedia.org/wiki/DBFS)), 0 represents silence, and 0.5 represents approximately 6 dB SPL change in the [sound pressure level](https://en.wikipedia.org/wiki/Sound_pressure#Sound_pressure_level) from 0 dBov.
    The value is converted from the -127 to 0 range specified in [RFC6464](https://www.rfc-editor.org/info/rfc6464/) via the equation `10^(-rfc_level/20)`.
    If the RFC6464 header extension is not present in the received packets of the frame, `audioLevel` will be `undefined`.
- `captureTime`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the capture time of the frame relative to [Performance.timeOrigin](Web-API-Performance-timeOrigin--5950c71a45.md).
- `contributingSources`
  - : An [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) of sources (ssrc) that have contributed to the frame.
    Consider the case of a conferencing application that combines audio from multiple users.
    The `synchronizationSource` would include the ssrc of the application, while `contributingSources` would include the ssrc values of all the individual audio sources.
- `mimeType`
  - : A string containing the [MIME type](https://developer.mozilla.org/en-US/docs/Glossary/MIME%20type) of the codec used, such as "audio/opus".
- `payloadType`
  - : A positive integer value in the range from 0 to 127 that describes the format of the RTP payload.
    The mappings of values to formats is defined in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html), and more specifically [Section 6: Payload Type Definitions](https://www.rfc-editor.org/info/rfc3551/#section-6) of [RFC 3551](https://www.rfc-editor.org/rfc/rfc3551.html).
- `receiveTime`
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) indicating the timestamp of the last received packet of an incoming frame (from an [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)) used to produce this media frame, relative to [Performance.timeOrigin](Web-API-Performance-timeOrigin--5950c71a45.md).
- `rtpTimestamp`
  - : A positive integer that reflects the sampling instant of the first octet in the RTP data packet (see [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)).
- `sequenceNumber`
  - : The sequence number of an incoming audio frame (not used for outgoing frames) that can be used for reconstructing the original send-order of frames.
    This is number between 0 and 32767.
    Note that while numbers are allocated sequentially when sent, they will overflow at 32767 and restart back at 0.
    Therefore to compare two frame sequence numbers, in order to determine whether one is assumed to be after another, you must use [serial number arithmetic](https://en.wikipedia.org/wiki/Serial_number_arithmetic). <!-- [RFC1982] -->
- `synchronizationSource`
  - : A positive integer value indicating the synchronization source ("ssrc") of the stream of RTP packets that are described by this frame.
    A source might be something like a microphone, or a mixer application that combines multiple sources.
    All packets from the same source share the same time source and sequence space, and so can be ordered relative to each other.
    Note that two frames with the same value refer to the same source.

## Examples

### Getting frame metadata

This example [WebRTC encoded transform](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md) implementation shows how you might get the frame metadata in a `transform()` function and log it.

```js
addEventListener("rtctransform", (event) => {
  const transform = new TransformStream({
    async transform(encodedFrame, controller) {
      // Get the metadata and log
      const frameMetaData = encodedFrame.getMetadata();
      console.log(frameMetaData);

      // Enqueue the frame without modifying
      controller.enqueue(encodedFrame);
    },
  });
  event.transformer.readable
    .pipeThrough(transform)
    .pipeTo(event.transformer.writable);
});
```

The resulting object from a local microphone might look like the one shown below.
Note that there are no contributing sources because there is just one source, and no `sequenceNumber` because this is an outgoing frame.

```json
{
  "captureTime": 19745.400000000373,
  "contributingSources": [],
  "mimeType": "audio/opus",
  "payloadType": 111,
  "rtpTimestamp": 1786045165,
  "synchronizationSource": 3365032712,
  "audioLevel": 0.001584893192461114
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/getMetadata)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCEncodedAudioFrame/getMetadata)

## See also

- [Using WebRTC Encoded Transforms](Web-API-WebRTC_API-Using_Encoded_Transforms--2d871082da.md)
