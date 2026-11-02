---
title: MDN — MediaStreamTrackProcessor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a556d0a8418fc6ba5e1f6e7b12c19bd728df5ad326d74c0c357248ac5781a023
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 225
---

# MDN — MediaStreamTrackProcessor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Insertable Streams for MediaStreamTrack API](Web-API-Insertable_Streams_for_MediaStreamTrack_API--6d5b6f921d.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md) · [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackprocessor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mediastreamtrackprocessor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MediaStreamTrackProcessor`

## Reference text

*[worker availability: see upstream page]*

> [!WARNING]
> Browsers differ on which global context they expose this interface in (e.g., only window in some browsers and only dedicated worker in others), making them incompatible. Keep this in mind when comparing support.

The **`MediaStreamTrackProcessor`** interface of the [Insertable Streams for MediaStreamTrack API](Web-API-Insertable_Streams_for_MediaStreamTrack_API--6d5b6f921d.md) consumes a video [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) object's source and generates a stream of [VideoFrame](Web-API-VideoFrame--d42de6f1b7.md) objects.

## Constructor

- [MediaStreamTrackProcessor()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor/MediaStreamTrackProcessor)
  - : Creates a new `MediaStreamTrackProcessor` object.
- [window.MediaStreamTrackProcessor()](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor/MediaStreamTrackProcessor) *[experimental]* [Upstream template: Non-standard_Inline]
  - : Creates a new `MediaStreamTrackProcessor` object on the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread) that can process both video and audio.

## Instance properties

- [MediaStreamTrackProcessor.discardedFrames](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor/discardedFrames) *[read-only]* *[experimental]*
  - : A number indicating how many frames have been dropped by the processor.
- [MediaStreamTrackProcessor.readable](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor/readable) *[read-only]*
  - : Returns a [ReadableStream](Web-API-ReadableStream--7dbce3b88a.md).
- [MediaStreamTrackProcessor.totalFrames](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor/totalFrames) *[read-only]* *[experimental]*
  - : A number indicating how many frames have been received by the processor in total.

## Examples

The following example is from the article [Unbundling MediaStreamTrackProcessor and VideoTrackGenerator](https://blog.mozilla.org/webrtc/unbundling-mediastreamtrackprocessor-and-videotrackgenerator/). It [transfers](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) a camera [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) to a worker for processing. The worker creates a pipeline that applies a sepia tone filter to the video frames and mirrors them. The pipeline culminates in a [VideoTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackGenerator) whose [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) is transferred back and played. The media now flows in real time through the transform off the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread).

```js
const stream = await navigator.mediaDevices.getUserMedia({ video: true });
const [track] = stream.getVideoTracks();
const worker = new Worker("worker.js");
worker.postMessage({ track }, [track]);
const { data } = await new Promise((r) => {
  worker.onmessage = r;
});
video.srcObject = new MediaStream([data.track]);
```

worker.js:

```js
onmessage = async ({ data: { track } }) => {
  const vtg = new VideoTrackGenerator();
  self.postMessage({ track: vtg.track }, [vtg.track]);
  const { readable } = new MediaStreamTrackProcessor({ track });
  await readable
    .pipeThrough(new TransformStream({ transform }))
    .pipeTo(vtg.writable);
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackProcessor)

## See also

- [VideoTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackGenerator)
- [Insertable streams for MediaStreamTrack](https://developer.chrome.com/docs/capabilities/web-apis/mediastreamtrack-insertable-media-processing) on developer.chrome.com
  > [!NOTE]
  > This article was written before the API was restricted to workers and video. Beware its use of the non-standard version of `MediaStreamTrackProcessor` which blocks on the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread).
