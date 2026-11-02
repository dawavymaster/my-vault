---
title: 'MDN — VideoEncoder: configure() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/configure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 66007ad8aaae4c41b6d1b398e4e0727a16d68b541707022df6e86d7561853ed8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 429
---

# MDN — VideoEncoder: configure() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [VideoEncoder: VideoEncoder() constructor](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) · [VideoEncoder: encode() method](Web-API-VideoEncoder-encode--f23b2ed01c.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/configure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/configure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/videoencoder/configure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.VideoEncoder.configure`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`configure()`** method of the [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) interface changes the [state](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/state) of the encoder to "configured" and asynchronously prepares the encoder to accept [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md)s for encoding with the specified parameters. If the encoder doesn't support the specified parameters or can't be initialized for other reasons an error will be reported via the error callback provided to the [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) constructor.

If the [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) has been previously configured, the new configuration will not be applied until all previous tasks have completed.

## Syntax

```js-nolint
configure(config)
```

### Parameters

- `config`
  - : A dictionary object containing the following members:
    - `codec`
      - : A string containing a [valid codec string](https://w3c.github.io/webcodecs/codec_registry.html#video-codec-registry). See ["codecs" parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) for details on codec string construction.
    - `width` *[optional]*
      - : An integer representing the width of each output [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) in pixels, before any ratio adjustments.
    - `height` *[optional]*
      - : An integer representing the height of each output [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) in pixels, before any ratio adjustments.
    - `displayWidth` *[optional]*
      - : An integer representing the intended display width of each output [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) in pixels when displayed.
    - `displayHeight` *[optional]*
      - : An integer representing the vertical dimension of each output [EncodedVideoChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedVideoChunk) in pixels when displayed.
    - `hardwareAcceleration`
      - : A hint that configures the hardware acceleration method of this codec. One of:
        - `"no-preference"`
        - `"prefer-hardware"`
        - `"prefer-software"`
    - `bitrate`
      - : An integer containing the average bitrate of the encoded video in units of bits per second.
    - `framerate`
      - : An integer containing the expected frame rate in frames per second.
    - `alpha`
      - : A string indicating whether the alpha component of the `VideoFrame` inputs should be kept or discarded prior to encoding. One of:
        - `"discard"` (default)
        - `"keep"`
    - `scalabilityMode`
      - : A string containing an encoding scalability mode identifier as defined in [WebRTC](https://w3c.github.io/webrtc-svc/#scalabilitymodes*).
    - `bitrateMode` *[optional]*
      - : A string containing a bitrate mode. One of:
        - `"constant"`
          - : The encoder will target constant bitrate.
        - `"variable"` (default)
          - : The encoder will target a variable bitrate, allowing more space to be used for complex signals and less space for less complex signals.
        - `"quantizer"`
          - : The encoder will disregard the `bitrate` option and instead it will use codec-specific quantizer values specified for each frame in the `options` parameter to [VideoEncoder.encode()](Web-API-VideoEncoder-encode--f23b2ed01c.md).
    - `latencyMode` *[optional]*
      - : A string containing a value that configures the latency behavior of this codec. One of:
        - `"quality"` (default)
          - : The encoder should optimize for encoding quality.
        - `"realtime"`
          - : The encoder should optimize for low latency and may even drop frames to honor `framerate`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the provided `config` is invalid.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [state](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/state) is `"closed"`.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `config` is valid but the user agent cannot provide a codec that can decode this profile.

## Examples

The following example creates a new [VideoEncoder](Web-API-VideoEncoder-VideoEncoder--6033bc9ae0.md) and configures it with some of the available options.

```js
const init = {
  output: handleChunk,
  error(e) {
    console.log(e.message);
  },
};

let config = {
  codec: "vp8",
  width: 640,
  height: 480,
  bitrate: 2_000_000, // 2 Mbps
  framerate: 30,
};

let encoder = new VideoEncoder(init);
encoder.configure(config);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/configure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/configure)

## See also

- [VideoEncoder.isConfigSupported()](https://developer.mozilla.org/en-US/docs/Web/API/VideoEncoder/isConfigSupported)
- [Codec String Support Table](https://webcodecsfundamentals.org/datasets/codec-support-table/)
