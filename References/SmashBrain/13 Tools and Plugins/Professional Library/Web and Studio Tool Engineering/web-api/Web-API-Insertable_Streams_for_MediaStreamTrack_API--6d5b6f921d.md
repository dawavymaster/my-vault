---
title: MDN — Insertable Streams for MediaStreamTrack API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: afcf5f2402b76e0a5e45479f313c656ed0625751370e73a51196bfbab2bea593
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
upstream_status:
- experimental
---

# MDN — Insertable Streams for MediaStreamTrack API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) · [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) · [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md) · [Transferable objects](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [WritableStream](Web-API-WritableStream--fdacad6a88.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/insertable_streams_for_mediastreamtrack_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/insertable_streams_for_mediastreamtrack_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.VideoTrackGenerator`
- spec-urls: `https://w3c.github.io/mediacapture-transform/`

## Reference text

[MDN DefaultAPISidebar — Insertable Streams for MediaStreamTrack API](https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API)[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API)*[worker availability: see upstream page]*

The **Insertable Streams for MediaStreamTrack API** provides a way to process the video frames of a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) as they are consumed.

## Concepts and Usage

When processing real-time video, you sometimes want to insert visual elements or otherwise process the stream of video frames. For example, an application might include two tracks that need to be combined, such as a weather map and video of a presenter explaining the map. Or, you may want to do processing on a track to blur backgrounds, or introduce other elements (such as adding funny hats to people, and so on). The APIs described here provide direct access to the video stream, allowing you to manipulate it in real time.

To ensure optimal performance, the APIs are only available in [dedicated workers](Web-API-DedicatedWorkerGlobalScope--c75a0b4001.md) (unless otherwise stated).

## Interfaces

- [MediaStreamTrackProcessor](Web-API-MediaStreamTrackProcessor--e7da6f5fd0.md) *[experimental]*
  - : Consumes a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) object's source and produces a stream of video frames.
- [VideoTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackGenerator) *[experimental]*
  - : Creates a [WritableStream](Web-API-WritableStream--fdacad6a88.md) that acts as a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) video source.
- [MediaStreamTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/MediaStreamTrackGenerator) *[experimental]* [Upstream template: Non-standard_Inline]
  - : Creates a [WritableStream](Web-API-WritableStream--fdacad6a88.md) that acts as a [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) source for either video or audio. Only available on the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread).

## Examples

The following example is from the article [Unbundling MediaStreamTrackProcessor and VideoTrackGenerator](https://blog.mozilla.org/webrtc/unbundling-mediastreamtrackprocessor-and-videotrackgenerator/). It [transfers](Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) a camera [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) to a worker for processing. The worker creates a pipeline that applies a sepia tone filter to the video frames and mirrors them. The pipeline culminates in a [VideoTrackGenerator](https://developer.mozilla.org/en-US/docs/Web/API/VideoTrackGenerator) whose [MediaStreamTrack](Web-API-MediaStreamTrack--2bb1ac6396.md) is transferred back and played. The media now flows in real time through the transform off the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread).

```js
const stream = await navigator.mediaDevices.getUserMedia({ video: true });
const [track] = stream.getVideoTracks();
const worker = new Worker("worker.js");
worker.postMessage({ track }, [track]);
const { data } = await new Promise((r) => (worker.onmessage = r));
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Insertable_Streams_for_MediaStreamTrack_API)
