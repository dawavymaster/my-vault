---
title: 'MDN — RTCRtpSender: getParameters() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getParameters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a978674807c6bace5a26221afc2f8119cb83f77c99570103b730d73ca205fe81
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1206
---

# MDN — RTCRtpSender: getParameters() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md) · [RTCRtpReceiver: getParameters() method](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) · [RTCRtpSender: setParameters() method](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getParameters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/getparameters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/getparameters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpSender.getParameters`
- spec-urls: `['https://w3c.github.io/webrtc-pc/#dom-rtcrtpsender-getparameters', 'https://w3c.github.io/mst-content-hint/#dom-rtcdegradationpreference']`

## Reference text

The **`getParameters()`** method of the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) interface returns an object describing the current configuration for how the sender's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) will be encoded and transmitted to a remote [RTCRtpReceiver](Web-API-RTCRtpReceiver--f8b689419b.md).

## Syntax

```js-nolint
getParameters()
```

### Parameters

None.

### Return value

An object indicating the current configuration of the sender. <!-- RTCRtpSendParameters, derived from RTCRtpParameters -->

<!-- spec defines following in RTCRtpSendParameters -->

- `encodings`
  - : An array of objects, each specifying the parameters and settings for a single codec that could be used to encode the track's media.
    The properties of the objects include:
    - `active`
      - : `true` (the default) if the encoding is being sent, `false` if it is not being sent or used.

    - `codec` *[optional]*
      - : Selects the [media codec](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) that is used for this encoding's RTP stream.
        If not set, the user agent may select any codec negotiated for sending.
        <!-- RTCRtpCodec -->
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
          - : A string giving the format specific parameters provided by the local description.

    - `dtx` *[deprecated]* [Upstream template: Non-standard_Inline]
      - : Only used for an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `audio`, this property indicates whether or not discontinuous transmission is being used (a feature by which a phone is turned off or the microphone muted automatically in the absence of voice activity).
        The value is taken either `enabled` or `disabled`.

    - `maxBitrate`
      - : A positive integer indicating the maximum number of bits per second that the user agent is allowed to grant to tracks encoded with this encoding.
        Other parameters may further constrain the bit rate, such as the value of `maxFramerate`, or the bandwidth available for the transport or physical network.

        The value is computed using the standard Transport Independent Application Specific Maximum (TIAS) bandwidth as defined by [RFC 3890](https://www.rfc-editor.org/rfc/rfc3890.html); this is the maximum bandwidth needed without considering protocol overheads from IP, TCP or UDP, and so forth.

        Note that the bitrate can be achieved in a number of ways, depending on the media and encoding.
        For example, for video a low bit rate might be achieved by dropping frames (a bitrate of zero might allow just one frame to be sent), while for audio the track might have to stop playing if the bitrate is too low for it to be sent.

    - `maxFramerate`
      - : A value specifying the maximum number of frames per second to allow for this encoding.
    - `priority`
      - : A string indicating the priority of the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md), which may determine how the user agent allocates bandwidth between senders.
        Allowed values are `very-low`, `low` (default), `medium`, `high`.
    - `rid`
      - : A string which, if set, specifies an _RTP stream ID_ (_RID_) to be sent using the RID header extension.
        This parameter cannot be modified using [setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md).
        Its value can only be set when the transceiver is first created.
    - `scaleResolutionDownBy`
      - : Only used for senders whose track's [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `video`, this is a floating-point value specifying a factor by which to scale down the video during encoding.
        The default value, 1.0, means that the video will be encoded at its original size.
        A value of 2.0 scales the video frames down by a factor of 2 in each dimension, resulting in a video 1/4 the size of the original.
        The value must not be less than 1.0 (attempting to scale the video to a larger size will throw a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)).

- `transactionId`
  - : A string containing a unique ID.
    This value is used to ensure that [setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) can only be called to modify the parameters returned by a specific previous call to `getParameters()`.
    This parameter cannot be changed by the caller.
    <!-- spec defines following in RTCRtpParameters -->
- `codecs`
  - : An array of objects describing the [media codecs](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) that the sender has set as enabled, and is prepared to use.
    This parameter cannot be changed once initially set.

    Each codec object in the array may have the following properties: <!-- RTCRtpCodecParameters -->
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

    - `payloadType`
      - : The [RTP payload type](https://www.iana.org/assignments/rtp-parameters#rtp-parameters-1) used to identify this codec.

    - `sdpFmtpLine` *[optional]*
      - : A string giving the format specific parameters provided by the local description.

- `headerExtensions`
  - : An array of zero or more RTP header extensions, each identifying an extension supported by the sender or receiver. Header extensions are described in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html).
    This parameter cannot be changed once initially set.
- `rtcp`
  - : An object providing the configuration parameters used for [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) on the sender.
    This parameter cannot be changed.

    The object may have the following properties: <!-- RTCRtcpParameters -->
    - `cname`
      - : A read-only string giving the canonical name (CNAME) used by RTCP (e.g., in SDES messages).
    - `reducedSize`
      - : A read-only boolean that is `True` if reduced size RTCP is configured ([RFC 5506](https://www.rfc-editor.org/rfc/rfc5506.html)), and `False` if compound RTCP is specified ([RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)).

- `degradationPreference`
  - : Specifies the preferred way in which the WebRTC layer should handle optimizing performance in constrained-bandwidth situations. The possible values are:
    - `balanced`
      - : The default value. The browser will balance degradation of framerate and resolution.
    - `maintain-framerate`
      - : The browser will degrade resolution to maintain framerate.
    - `maintain-resolution`
      - : The browser will degrade framerate to maintain resolution.
    - `maintain-framerate-and-resolution`
      - : The browser will maintain framerate and resolution regardless of video quality, which may cause frames to be dropped before encoding if necessary so as not to overuse network and encoder resources. This setting is useful for applications that implement their own video encoding quality and performance optimization mechanism, and don't want the browser's own internal mechanism to interfere with it.

## Examples

This example gets the sender's current transaction ID; the transaction ID uniquely identifies the current set of parameters, to ensure that calls to [setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md) are always handled in the correct order, avoiding inadvertently overwriting parameters with older parameters.

```js
function getSenderTransactionID(sender) {
  let parameters = sender.getParameters();

  return parameters.transactionId;
}
```

In the same way, this code gets the canonical name (CNAME) being used for [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) on an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).

```js
function getRtpCNAME(sender) {
  let parameters = sender.getParameters();

  return parameters.rtcp.cname;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getParameters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/getParameters)

## See also

- [RTCRtpSender.setParameters()](Web-API-RTCRtpSender-setParameters--0ff54e0d6c.md)
- [RTCRtpReceiver.getParameters()](Web-API-RTCRtpReceiver-getParameters--eb81bd361c.md)
