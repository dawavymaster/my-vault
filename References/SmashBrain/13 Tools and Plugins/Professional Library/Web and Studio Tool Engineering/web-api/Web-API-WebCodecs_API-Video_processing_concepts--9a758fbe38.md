---
title: MDN — Video processing concepts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 029d1c7420ff5f50378090e35ef716992dc5983809793c00ea27f25159fc1833
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1310
---

# MDN — Video processing concepts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) · [WebCodecs API](Web-API-WebCodecs_API--48ebf29e08.md) · [Codec selection](Web-API-WebCodecs_API-Codec_selection--0eb4aa4ea4.md) · [Using the WebCodecs API](Web-API-WebCodecs_API-Using_the_WebCodecs_API--54e2d6b315.md) · [Web video codec guide](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webcodecs_api/video_processing_concepts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/webcodecs_api/video_processing_concepts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — WebCodecs API](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts)

Before working with the WebCodecs API, it is helpful to understand some foundational concepts around how video works, how it is compressed, and how video files are structured.
This guide covers the key concepts: video frames, codecs, encoding and decoding, containers, and muxing and demuxing.

## Video frames

A video is a sequence of images displayed in rapid succession. Each image in the sequence is called a **video frame**, and each frame has an associated timestamp indicating when it should be displayed.

[Source image: Video Frames](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/video-frames.png)

Each pixel in a video frame is represented by a set of numeric color channel values. Uncompressed, a single 4K frame (~8 million pixels) is approximately 25 MB. At 30 frames per second, one hour of uncompressed 4K video would be over 3 TB, which is impractically large for storage or streaming.

Codecs were developed in order to compress video, typically by 1-2 orders of magnitude, to be able to practically store and stream video content given typical device network and storage constraints.

## Codecs

A **codec** (short for encode/decode) is an algorithm for compressing and decompressing video data. Codecs reduce file size dramatically — typically by a factor of 100 or more through a variety of different techniques. While there are a number of video codecs used within the browser, such as `vp9`, `av1` and `h264`, they all apply some form of the following techniques:

### Spatial compression

Codecs selectively remove high-frequency detail from each frame — fine textures and sharp edges that are less perceptible to the human eye.

[Source image: Throwing away high detail information](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/dct.png)

The amount of detail removed is controlled by two things: the **bitrate**, which determines how much data the output stream uses, and the **codec string**, which specifies the profile and level that govern the encoding logic. Higher bitrates and more capable profiles preserve more detail at the cost of larger file sizes. The following shows the tradeoff between quality and bitrate, using baseline `vp9` on a 1080p video:

[Source image: Bitrate ladder](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/bitrate-ladder.png)

### Temporal compression

Successive frames in a video are typically visually similar to one another. Instead of encoding each video frame as an independent image, video codecs calculate the difference between frames, and encode just the frame differences in a compact binary representation. Codecs typically use a number of techniques such as motion compensation to reduce the amount of data required to encode frame differences.

[Source image: Frame differences](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/frame-diff.png)
Codecs will then store the first video frame in a sequence as a key frame, and then store subsequent frames as just frame differences (called delta frames).

[Source image: Key frames vs delta frames](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/key-frames.png)

Videos are typically encoded with key frames at regular intervals. To construct the full current frame for display of a given delta frame, you have to decode the previous key frame and all the subsequent delta frames (in order) up to the current delta frame.
In WebCodecs, the `EncodedVideoChunk` interface has a `type` property, which can take the value `"key"` or `"delta"` to indicate whether or not the chunk represents a key frame or a delta frame.

Because delta frames depend on all previous frames since the last key frame, a decoder cannot start decoding from an arbitrary point in a video — it must always start from a key frame. This has two practical implications: **seeking** to a specific timestamp requires finding the nearest preceding key frame and decoding every frame in order up to the target, and **error recovery** requires skipping forward to the next key frame before resuming decoding.

When encoding with a `VideoEncoder`, it is possible to determine when to set a frame as a key frame or a delta frame by using the `keyFrame` parameter in the encoder method.

```js
encoder.encode(frame, { keyFrame: true });
```

## Encoding and decoding

### Codec compatibility

For codecs to be useful, you have to be able to both encode video (turn raw video into compressed binary data) with a codec, and to be able to decode the same video (turn the compressed binary data back into raw video frames) with the same codec. The video industry has therefore coalesced around a handful of standard codecs such as `vp9`, `h264`, `hevc` and `av1`.

Applications that primarily create video content (e.g., video editing tools), and therefore primarily encode video, typically choose a video codec for encoding in order to maximize compatibility with video player software.

Applications that primarily consume video content (e.g., video player software) and therefore primarily decode video will typically try to support as many codecs as possible.

Applications that control both encoding and decoding (e.g., a video streaming website) have much more flexibility on codec choice, and can therefore choose codecs based on factors such as cost and encoding speed.

### Encoding is expensive

Encoding is significantly more computationally expensive than decoding, typically by 1-2 orders of magnitude. Video conferencing applications will often use older codecs such as `vp8` because, although it results in lower quality video for the same bitrate, it is also less computationally expensive than newer codecs like `vp9`.

### Hardware acceleration

Most consumer devices include specialized hardware specifically designed to encode and decode video. Leveraging these specialized chips for encoding and decoding is called hardware acceleration, and can speed up encoding tasks by 2 orders of magnitude compared to standard CPU-based encoding.

H.264 and H.265 encoding are most commonly hardware accelerated, while hardware-accelerated encoding of VP9 and AV1 is less common. Hardware-accelerated decoding is broadly available for all major codecs, though AV1 decode acceleration is still more limited given its relative newness.

One of the key advantages of the WebCodecs API is the ability to use hardware accelerated encoding, making applications like video editing and high-performance streaming practical on consumer devices.

## Containers

Codecs only deal with encoding raw media data into a binary compressed form and vice-versa. A video file, such as a WebM, MP4 or MKV file, contains both metadata such as track information, duration etc., and encoded media data.

[Source image: Containers](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/containers.png)

Each type of video file has its own container spec, such as the [WebM spec](https://w3c.github.io/mse-byte-stream-format-webm/) and the [MP4 Spec](https://github.com/alfg/quick-dive-into-mp4), which specifies how metadata and encoded media should be formatted and stored within the file stream.

A given container format can actually support a variety of different codecs. Here are the most common containers and the codecs they support:

| Container     | Video codecs           | Audio codecs         |
| ------------- | ---------------------- | -------------------- |
| MP4 (.mp4)    | H.264, H.265, AV1      | AAC, MP3, Opus       |
| WebM (.webm)  | VP8, VP9, AV1          | Vorbis, Opus         |
| MKV (.mkv)    | H.264, H.265, VP9, AV1 | AAC, MP3, Opus, FLAC |
| MPEG-TS (.ts) | H.264, H.265           | AAC, MP3             |
| OGG (.ogg)    | Theora                 | Vorbis, Opus         |

A video player needs to both follow the container spec to extract metadata and encoded chunks (called demuxing), and decode the encoded video/audio in order to play the video file.

While the [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md) handles both demuxing and decoding, and primarily supports MP4 and WebM formats, the WebCodecs API does not deal with container formats.

To play a video with WebCodecs, it is necessary to both demux the file (typically using a demuxing library) and then decode the encoded chunks.

[Source image: Demuxing](https://developer.mozilla.org/en-US/docs/Web/API/WebCodecs_API/Video_processing_concepts/decoder-demuxer.png)

Likewise, to write a video file with WebCodecs it is necessary to also follow the container spec, writing metadata and placing the encoded chunks at the correct position in the output file stream. This is called muxing, and is not handled natively by the WebCodecs API, instead requiring a third-party library like [Mediabunny](https://mediabunny.dev/).

See the [Muxing and Demuxing](Web-API-WebCodecs_API--48ebf29e08.md) section on the WebCodecs API overview page for library options for demuxing and muxing.

## See also

- [Video Codec Guide](../web-media/Web-Media-Guides-Formats-Video_codecs--cec72b0291.md)
- [WebCodecs API](Web-API-WebCodecs_API--48ebf29e08.md)
- [Using the WebCodecs API](Web-API-WebCodecs_API-Using_the_WebCodecs_API--54e2d6b315.md)
- [Codec selection](Web-API-WebCodecs_API-Codec_selection--0eb4aa4ea4.md)
