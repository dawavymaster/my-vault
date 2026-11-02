---
title: 'MDN — RTCRtpTransceiver: setCodecPreferences() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/setCodecPreferences
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 384eda4cdc356734de0349b3865e85945a7373fc311ce4fc4a4e525f81ec8458
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 904
---

# MDN — RTCRtpTransceiver: setCodecPreferences() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) · [RTCPeerConnection: createAnswer() method](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md) · [RTCPeerConnection: createOffer() method](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) · [RTCPeerConnection: negotiationneeded event](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/setCodecPreferences) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/setcodecpreferences/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtptransceiver/setcodecpreferences/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpTransceiver.setCodecPreferences`

## Reference text

The **`setCodecPreferences()`** method of the [RTCRtpTransceiver](Web-API-RTCRtpTransceiver--f1e27d90c7.md) interface is used to set the codecs that the transceiver allows for decoding _received_ data, in order of decreasing preference.

The preferences set using this method influence what codecs are negotiated with the remote peer for encoding the data that it sends, including those used for retransmission, redundancy, and forward error correction.
Codecs that are not included in the preferences list will not be part of the negotiation.
Note that the preferences used by this transceiver for _sending_ content depend on the preferences of the remote peer.

The recommended way to set codec preferences is to first get the array of codecs that are actually supported for decoding received data, then reorder them your in decreasing preference order.
This ensures that the array is ordered as required, does not contain any unsupported codecs, and also that it also contains codecs that are needed for retransmission, redundancy, and forward error correction.

The specified set of codecs will be used for all future connections that include this transceiver until this method is called again.

When preparing to open an [RTCPeerConnection](Web-API-RTCPeerConnection--b0bba0765f.md) the codecs should be set using `setCodecPreferences()` _before_ calling either [RTCPeerConnection.createOffer()](Web-API-RTCPeerConnection-createOffer--49560c7fe9.md) or [createAnswer()](Web-API-RTCPeerConnection-createAnswer--cb4e8eaf38.md), as these initiate the negotiation (and will use codec parameters from the [user agent's](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) default configuration by default).

The codecs can be changed when you have an ongoing communication, but you need to first call `setCodecPreferences()` and then kick off a new negotiation.
A WebRTC application will already have code for this in the [`negotiationneeded` event handler](Web-API-RTCPeerConnection-negotiationneeded_event--7a93f5c42b.md).
Note however that at time of writing the event is not automatically fired when you call `setCodecPreferences()`, so you will have to call `onnegotiationneeded` yourself.

A guide to codecs supported by WebRTC—and each codec's positive and negative characteristics—can be found in [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md).

## Syntax

```js-nolint
setCodecPreferences(codecs)
```

### Parameters

- `codecs`
  - : An array of objects, each providing the parameters for one of the transceiver's supported [media codecs](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md), ordered by preference.
    If `codecs` is empty, the codec configurations are all returned to the user agent's defaults.

    > [!NOTE]
    > Any codecs not included in `codecs` will not be considered during the process of negotiating a connection.
    > This lets you prevent the use of codecs you don't wish to use.

    Each codec object in the array has the following properties:
    - `channels` *[optional]*
      - : A positive integer indicating the number of channels supported by the codec.
        For example, for audio codecs a value of 1 specifies monaural sound, while 2 indicates stereo.

    - `clockRate`
      - : A positive integer specifying the codec's clock rate in Hertz (Hz).
        The clock rate is the rate at which the codec's RTP timestamp advances.
        Most codecs have specific values or ranges of values they permit.
        The IANA maintains a [list of codecs and their parameters](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-1), including their clock rates.

    - `mimeType`
      - : A string indicating the codec's MIME media type and subtype, specified as a string of the form `"type/subtype"`.
        The MIME type strings used by RTP differ from those used elsewhere.
        IANA maintains a [registry of valid MIME types](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-2).
        Also see [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) for details about potential codecs that might be referenced here.

    - `sdpFmtpLine` *[optional]*
      - : A string giving the format specific parameters field from the `a=fmtp` line in the [SDP](https://developer.mozilla.org/en-US/docs/Glossary/SDP) which corresponds to the codec, if the field is present.
        If there is no parameters field, this property is left out.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `codecs` list includes one or more codecs which are not supported by the [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) associated with the transceiver.
- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The `codecs` list only contains entries for RTX, RED, FEC or Comfort Noise, or is an empty set.
    The codecs must always contain a codec for the media.

## Examples

### Creating the array of preferred codecs

The recommended way to set codec preferences is to first get the array of codecs that are actually supported for decoding received data, then reorder the list in decreasing preference order.

It is important to start with the list of codecs that are supported (and not a hardcoded list of your preferred codecs), because you if you include any that aren't supported by the associated [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) the browser will throw an `InvalidAccessError` exception when you call the `setCodecPreferences()` method.
In addition, the array has to include appropriate codecs for retransmission, redundancy, and forward error correction, and starting with the list of supported codecs ensures that these are present.

You can get the codecs supported for decoding data using the [RTCRtpReceiver.getCapabilities()](Web-API-RTCRtpReceiver-getCapabilities_static--3b86fc9d18.md) static method as shown:

```js
const availReceiveCodecs = transceiver.receiver.getCapabilities("video").codecs;
```

To reorder the codecs array to our preferred order, we can use the sorting function below to sort on MIME type (this comes from [setCodecPreferences is now in all browsers!](https://blog.mozilla.org/webrtc/cross-browser-support-for-choosing-webrtc-codecs/) on blog.mozilla.org (2024)).

```js
function sortByMimeTypes(codecs, preferredOrder) {
  return codecs.sort((a, b) => {
    const indexA = preferredOrder.indexOf(a.mimeType);
    const indexB = preferredOrder.indexOf(b.mimeType);
    const orderA = indexA >= 0 ? indexA : Number.MAX_VALUE;
    const orderB = indexB >= 0 ? indexB : Number.MAX_VALUE;
    return orderA - orderB;
  });
}
```

The method takes the list of supported codecs, and an array containing the preferred MIME types, in decreasing order, and returns the array sorted in place.
The code below shows how this is used, assuming that you have already set up a peer connection (`peerConnection`):

```js
// Get supported codecs the sort using preferred codecs
const supportedCodecs = RTCRtpReceiver.getCapabilities("video").codecs;
const preferredCodecs = ["video/H264", "video/VP8", "video/VP9"];
const sortedCodecs = sortByMimeTypes(supportedCodecs, preferredCodecs);

// Get transceiver for connection and set the preferences
const [transceiver] = peerConnection.getTransceivers();
transceiver.setCodecPreferences(sortedCodecs); // <---
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/setCodecPreferences)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpTransceiver/setCodecPreferences)

## See also

- [setCodecPreferences is now in all browsers!](https://blog.mozilla.org/webrtc/cross-browser-support-for-choosing-webrtc-codecs/) on blog.mozilla.org (2024)
- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md)
- [Introduction to the Real-time Transport Protocol (RTP)](Web-API-WebRTC_API-Intro_to_RTP--9be582bb26.md)
- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
