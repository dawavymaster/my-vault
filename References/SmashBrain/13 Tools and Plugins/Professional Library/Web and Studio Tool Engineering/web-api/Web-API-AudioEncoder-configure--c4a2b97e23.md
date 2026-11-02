---
title: 'MDN — AudioEncoder: configure() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/configure
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b5e190e3896e82709ee2b2ed3c011200180a6d38fe91d3b563d959c62920a9cd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 705
---

# MDN — AudioEncoder: configure() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioDecoder: configure() method](Web-API-AudioDecoder-configure--b4dec4a1b8.md) · [AudioEncoder: AudioEncoder() constructor](Web-API-AudioEncoder-AudioEncoder--082efb6a46.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [Codecs in common media types](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/configure) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioencoder/configure/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioencoder/configure/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AudioEncoder.configure`

## Reference text

*[secure context required]**[worker availability: see upstream page]*

The **`configure()`** method of the [AudioEncoder](Web-API-AudioEncoder-AudioEncoder--082efb6a46.md) interface enqueues a control message to configure the audio encoder for encoding chunks.

## Syntax

```js-nolint
configure(config)
```

### Parameters

- `config`
  - : A dictionary object containing the following members:
    - `codec`
      - : A string containing a [valid codec string](https://w3c.github.io/webcodecs/codec_registry.html#audio-codec-registry). See ["codecs" parameter](../web-media/Web-Media-Guides-Formats-codecs_parameter--4a168b8ecb.md) for details on codec string construction.
    - `sampleRate`
      - : An integer representing the number of frame samples per second.
    - `numberOfChannels`
      - : An integer representing the number of audio channels.
    - `bitrate` *[optional]*
      - : An integer representing the bitrate.
    - `bitrateMode` *[optional]*
      - : An enumerated value that defines the bitrate mode the encoder should use. Possible values are:
        - `"constant"`
          - : Forces an audio encoder to maintain the same bitrate, regardless of the audio content. This can be useful when a predictable bandwidth consumption is preferable.
        - `"variable"` (default)
          - : Allows an audio encoder to increase or lower its bitrate according to the content of the audio it is encoding, in order to preserve bandwidth/binary-size, while still maintaining a target quality. For example, an encoder might lower its bitrate when encoding silence, and revert to a full bitrate when encoding speech.

        Specific codec encoder implementations may use slightly different terminology (for example, CBR vs VBR for Opus), but they should all map to the general concept of "constant" versus "variable" bitrate.

    - `opus` *[optional]*
      - : Specifies codec configuration options specific to the Opus codec. Its value is an `OpusEncoderConfig` object, the possible properties of which are as follows:
        - `application` *[optional]*
          - : An enumerated value that specifies the encoder's intended application type. Possible values are:
            - `audio` (default)
              - : Process the signal faithfully to the original input.
            - `lowdelay`
              - : When processing the signal, configure the minimum possible encoding delay by disabling certain modes of operation.
            - `voip`
              - : Process signal for improved speech intelligibility.
        - `complexity` *[optional]*
          - : A number that defines the encoder's computational complexity, based on the aspects described in section [RFC6716, 2.1.5. — Complexity](https://www.rfc-editor.org/info/rfc6716/#section-2.1.5). The valid range is 0 to 10, with 10 representing the highest complexity. If no value is specified, the default value is platform-specific, with the specification recommending 5 for mobile platforms, and 9 for all other platforms.
        - `format` *[optional]*
          - : An enumerated value that specifies the format in which the encoder should output [EncodedAudioChunk](https://developer.mozilla.org/en-US/docs/Web/API/EncodedAudioChunk)s. Possible values are:
            - `opus` (default)
              - : Output `EncodedAudioChunk`s in Opus format. In this case, no metadata are necessary to decode the encoded audio stream.
            - `ogg`
              - : Output `EncodedAudioChunk`s in Ogg format. In this case, no metadata are necessary to decode the encoded audio stream. In this case, the metadata of the encoded audio stream are provided in the decoder configuration — via the [`description`](Web-API-AudioDecoder-configure--b4dec4a1b8.md) property of the config object passed into [AudioDecoder.configure()](Web-API-AudioDecoder-configure--b4dec4a1b8.md).
        - `frameDuration` *[optional]*
          - : A number that defines the frame duration, in microseconds, of `EncodedAudioChunk`s outputted by the encoder. If not specified, `frameDuration` defaults to `20000`.
        - `packetlossperc` *[optional]*
          - : A number that defines the encoder's expected packet loss percentage. The valid range is 0 to 100. If not specified, `packetlossperc` defaults to `0`.
        - `signal` *[optional]*
          - : An enumerated value that specifies the default value for the type of audio signal being encoded. Possible values are:
            - `auto` (default)
              - : The audio signal is not specified to be of a particular type.
            - `music`
              - : The audio signal is music.
            - `voice`
              - : The audio signal is voice or speech.
        - `usedtx` *[optional]*
          - : A boolean value that specifies whether the encoder uses Discontinuous Transmission (DTX), which reduces the bitrate during silence or background noise. When DTX is enabled, only one frame is encoded every 400 milliseconds. If not specified, `usedtx` defaults to `false`.
        - `useinbandfec` *[optional]*
          - : A boolean value that specifies whether the encoder provides Opus in-band Forward Error Correction (FEC). This results in packets that are determined to contain perceptually important speech information — such as onsets or transients — to be re-encoded at a lower bitrate and added to a subsequent packet. If not specified, `useinbandfec` defaults to `false`.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the provided `config` is invalid.
- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the [state](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/state) is `"closed"`.
- `NotSupportedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the provided `config` is valid but the user agent cannot provide a codec that can decode this profile.

## Examples

### Basic configuration example

The following example creates a new [AudioEncoder](Web-API-AudioEncoder-AudioEncoder--082efb6a46.md) and configures it with some of the available options.

```js
const init = {
  output: handleOutput,
  error(e) {
    console.log(e.message);
  },
};

let config = {
  codec: "mp3",
  sampleRate: 44100,
  numberOfChannels: 2,
  bitrate: 128_000, // 128 kbps
  bitrateMode: "constant",
};

let encoder = new AudioEncoder(init);
encoder.configure(config);
```

### Opus-specific configuration example

The following example creates a new [AudioEncoder](Web-API-AudioEncoder-AudioEncoder--082efb6a46.md) and configures it with Opus-specific options.

```js
const init = {
  output: handleOutput,
  error(e) {
    console.log(e.message);
  },
};

let opusConfig = {
  application: "voip",
  complexity: 9,
  signal: "voice",
  usedtx: true,
};

let config = {
  codec: "opus",
  sampleRate: 44100,
  numberOfChannels: 2,
  bitrate: 128_000,
  opus: opusConfig,
};

let encoder = new AudioEncoder(init);
encoder.configure(config);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/configure)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioEncoder/configure)
