---
title: 'MDN — RTCRtpSender: setParameters() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setParameters
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12ccc627142b43ebad08311bc0d76be503c43edc0efac9de81b5692b08423b4d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1877
---

# MDN — RTCRtpSender: setParameters() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrack: applyConstraints() method](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) · [RTCError](Web-API-RTCError--bc0954bbcc.md) · [RTCError: errorDetail property](Web-API-RTCError-errorDetail--7d8986af45.md) · [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setParameters) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/setparameters/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/rtcrtpsender/setparameters/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.RTCRtpSender.setParameters`
- spec-urls: `['https://w3c.github.io/webrtc-pc/#dom-rtcrtpsender-setparameters', 'https://w3c.github.io/mst-content-hint/#dom-rtcdegradationpreference']`

## Reference text

The **`setParameters()`** method of the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) interface applies changes the configuration of sender's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track), which is the [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) for which the `RTCRtpSender` is responsible.

In other words, `setParameters()` updates the configuration of the [RTP](https://developer.mozilla.org/en-US/docs/Glossary/RTP) transmission as well as the encoding configuration for a specific outgoing media track on the [WebRTC](Web-API-WebRTC_API--69874c4967.md) connection.

## Syntax

```js-nolint
setParameters(parameters)
```

### Parameters

- `parameters`
  - : A parameters object previously obtained by calling the same sender's [getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md) method, with the desired changes to the sender's configuration parameters.
    These parameters include potential codecs that could be use for encoding the sender's [track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track).
    The available parameters are:
    - `encodings`
      - : An array of objects, each specifying the parameters for a single codec that could be used to encode the track's media.
        The properties of the objects include:
        - `active`
          - : Setting this value `true` (the default) causes this encoding to be sent, while `false` stops it from being sent and used (but does not cause the SSRC to be removed).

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
          - : Only used for an [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md) whose [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `audio`, this property indicates whether or not to use discontinuous transmission (a feature by which a phone is turned off or the microphone muted automatically in the absence of voice activity).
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
            This parameter cannot be modified using `setParameters()`.
            Its value can only be set when the transceiver is first created.

        - `scaleResolutionDownBy`
          - : Only used for senders whose track's [kind](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrack/kind) is `video`, this is a floating-point value specifying a factor by which to scale down the video during encoding.
            The default value, 1.0, means that the video will be encoded at its original size.
            A value of 2.0 scales the video frames down by a factor of 2 in each dimension, resulting in a video 1/4 the size of the original.
            The value must not be less than 1.0 (attempting to scale the video to a larger size will throw a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)).

    - `transactionId`
      - : A string containing a unique ID.
        This ID is set in the previous [getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md) call, and ensures that the parameters originated from a previous call to [getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md).
        <!-- spec defines following in RTCRtpParameters -->
    - `codecs`
      - : An array of objects describing the [media codecs](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md) from which the sender will choose.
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
      - : An array of zero or more RTP header extensions, each identifying an extension supported by the sender.
        Header extensions are described in [RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html).
        This parameter cannot be changed.
    - `rtcp`
      - : An object providing the configuration parameters used for [RTCP](https://developer.mozilla.org/en-US/docs/Glossary/RTCP) on the sender.
        This parameter cannot be changed.

        The object may have the following properties: <!-- RTCRtcpParameters -->
        - `cname`
          - : A read-only string giving the canonical name (CNAME) used by RTCP (e.g., in SDES messages).
        - `reducedSize`
          - : A read-only boolean that is `True` if reduced size RTCP is configured ([RFC 5506](https://www.rfc-editor.org/rfc/rfc5506.html)), and `False` if compound RTCP is specified ([RFC 3550](https://www.rfc-editor.org/rfc/rfc3550.html)).

    - `degradationPreference` *[optional]*
      - : Specifies the preferred way in which the WebRTC layer should handle optimizing performance in constrained-bandwidth situations. The possible values are:
        - `balanced`
          - : The default value. The browser will balance degradation of framerate and resolution.
        - `maintain-framerate`
          - : The browser will degrade resolution to maintain framerate.
        - `maintain-resolution`
          - : The browser will degrade framerate to maintain resolution.
        - `maintain-framerate-and-resolution`
          - : The browser will maintain framerate and resolution regardless of video quality, which may cause frames to be dropped before encoding if necessary so as not to overuse network and encoder resources. This setting is useful for applications that implement their own video encoding quality and performance optimization mechanism, and don't want the browser's own internal mechanism to interfere with it.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves when the [RTCRtpSender.track](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/track) property is updated with the given parameters.

### Exceptions

If an error occurs, the returned promise is rejected with the appropriate exception from the list below.

- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if one of the following problems is detected:
    - The number of encodings specified in the `parameters` object's `encodings` property does not match the number of encodings currently listed for the `RTCRtpSender`.
      You cannot change the number of encoding options after the sender has been created.
    - The order of the specified `encodings` has changed from the current list's order.
    - An attempt has been made to alter a property that cannot be changed after the sender is first created.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if the transceiver, of which the `RTCRtpSender` is a part, is not running or has no parameters to set.
- `OperationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Returned if an error occurs that does not match the ones specified here.
- [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Returned if the value specified for `scaleResolutionDownBy` option is less than 1.0 — which would result in scaling up rather than down, which is not allowed; or if one or more of the specified `encodings` [`maxFramerate`](#maxframerate) values is less than 0.0.

In addition, if a WebRTC error occurs while configuring or accessing the media, an [RTCError](Web-API-RTCError--bc0954bbcc.md) is thrown with its [errorDetail](Web-API-RTCError-errorDetail--7d8986af45.md) set to `hardware-encoder-error`.

## Description

It's important to keep in mind that you can't create the `parameters` object yourself and expect it to work.
Instead, you _must_ first call [getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md), modify the received parameters object, then pass that object into `setParameters()`.
WebRTC uses the parameters object's `transactionId` property to ensure that when you set parameters, your changes are based on the most recent parameters rather than an out-of-date configuration.

## Examples

One use case for `setParameters()` is to try to reduce network bandwidth used in constrained environments by altering the resolution and/or bit rate of the media being transmitted by the [RTCRtpSender](Web-API-RTCRtpSender--5e942e1d3a.md).

Currently, some browsers have limitations on their implementations that may cause issues.
For that reason, two examples are given here.
The first shows how to use `setParameters()` when all browsers fully support the parameters being used, while the second example demonstrates workarounds to help solve limitations in browsers with incomplete support for the [`maxBitrate`](#maxbitrate) and [`scaleResolutionDownBy`](#scaleresolutiondownby) parameters.

### By the specification

Once all browsers implement the spec fully, this implementation of `setVideoParams()` will do the job. This demonstrates how everything _should_ work.
You should probably use the second example, below, for now.
But this is a clearer demonstration of the basic concept of first fetching the parameters, then altering them, then setting them.

```js
async function setVideoParams(sender, height, bitrate) {
  const scaleRatio = sender.track.getSettings().height / height;
  const params = sender.getParameters();

  params.encodings[0].scaleResolutionDownBy = Math.max(scaleRatio, 1);
  params.encodings[0].maxBitrate = bitrate;
  await sender.setParameters(params);
}
```

In calling this function, you specify a sender, as well as the height you wish to scale the sender's video to, as well as a maximum bitrate to permit the sender to transmit.
A scaling factor for the size of the video, `scaleRatio`, is computed.
Then the sender's current parameters are fetched using [getParameters()](Web-API-RTCRtpSender-getParameters--01de4e3762.md).

The parameters are then altered by changing the first `encodings` object's [`scaleResolutionDownBy`](#scaleresolutiondownby) and [`maxBitrate`](#maxbitrate) to the calculated scaling factor and the specified maximum `bitrate`.

The changed parameters are then saved by calling the sender's `setParameters()` method.

### Currently compatible implementation

As mentioned above, the previous example shows how things are meant to work.
Unfortunately, there are implementation issues preventing this in many browsers right now.
For that reason, if you want to be compatible with iPhone and other devices running Safari, and with Firefox, use code more like this:

```js
async function setVideoParams(sender, height, bitrate) {
  const scaleRatio = sender.track.getSettings().height / height;
  const params = sender.getParameters();

  // If encodings is null, create it
  params.encodings ??= [{}];
  params.encodings[0].scaleResolutionDownBy = Math.max(scaleRatio, 1);
  params.encodings[0].maxBitrate = bitrate;
  await sender.setParameters(params);

  // If the newly changed value of scaleResolutionDownBy is 1,
  // use applyConstraints() to be sure the height is constrained,
  // since scaleResolutionDownBy may not be implemented

  if (sender.getParameters().encodings[0].scaleResolutionDownBy === 1) {
    await sender.track.applyConstraints({ height });
  }
}
```

The differences here:

- If `encodings` is `null`, we create it, in order to ensure that we can then set the parameters successfully without crashing.
- If, after setting the parameters, the value of `scaleResolutionDownBy` is still 1, we call the sender's track's [applyConstraints()](Web-API-MediaStreamTrack-applyConstraints--207be8176d.md) method to constrain the track's height to `height`.
  This compensates for an unimplemented `scaleResolutionDownBy` (as is the case in Safari as of this writing).

This code will cleanly fall back and work the normal way if the browser fully implements the used features.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setParameters)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/RTCRtpSender/setParameters)

## See also

- [WebRTC API](Web-API-WebRTC_API--69874c4967.md)
- [Codecs used by WebRTC](../web-media/Web-Media-Guides-Formats-WebRTC_codecs--a50817c881.md)
- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
