---
title: MDN — DataCue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataCue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5068594b51cf4d9d9e8412b3f09e348668594fe5bc96c0aa217f0408a0e13386
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 248
upstream_status:
- experimental
---

# MDN — DataCue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue: DataCue() constructor](Web-API-DataCue-DataCue--0409d02780.md) · [DataCue: type property](Web-API-DataCue-type--595f1c44d8.md) · [DataCue: value property](Web-API-DataCue-value--dbb5dd4697.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataCue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.DataCue`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DataCue)

The **`DataCue`** interface represents a cue that associates arbitrary timed data with an audio or video media resource, or exposes timed data from a media resource to web pages. It extends the [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) interface with a [value](Web-API-DataCue-value--dbb5dd4697.md) property that can hold any data type, and a [type](Web-API-DataCue-type--595f1c44d8.md) property that identifies the kind of data.

Unlike [VTTCue](Web-API-VTTCue--0e2a0fd6af.md), which is designed for displaying subtitle and caption text, `DataCue` is intended for non-rendered timed metadata. Use cases include dynamic content replacement, ad insertion, presentation of supplemental content alongside audio or video, or more generally, triggering application logic at specific points on the media timeline.

Some user agents may also automatically generate `DataCue` objects for in-band timed metadata carried within media streams, such as ID3 tags in [HTTP Live Streaming (HLS)](../web-media/Web-Media-Guides-Audio_and_video_delivery-Setting_up_adaptive_str--8474af2824.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue)

## Constructor

- [DataCue()](Web-API-DataCue-DataCue--0409d02780.md) *[experimental]*
  - : Creates a new `DataCue` object.

## Instance properties

_This interface also inherits properties from [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)._

- [DataCue.type](Web-API-DataCue-type--595f1c44d8.md) *[read-only]* *[experimental]*
  - : A string identifying the type of the cue's [value](Web-API-DataCue-value--dbb5dd4697.md), typically using reverse-domain notation (e.g., `"org.mp4ra"`, `"org.id3"`).
- [DataCue.value](Web-API-DataCue-value--dbb5dd4697.md) *[experimental]*
  - : The data payload associated with the cue. Can be any type.

## Instance methods

_This interface has no methods of its own but inherits methods from [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)._

## Examples

### Associating timed metadata with a video

The following example creates a metadata [TextTrack](Web-API-TextTrack--1961cb5b31.md) on a video element and adds `DataCue` objects containing geolocation coordinates. When each cue becomes active during playback, its [enter](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/enter_event) event fires, allowing the page to react — for example, by updating a map view.

```html
<video controls src="video.mp4"></video>
```

```js
const video = document.querySelector("video");
const track = video.addTextTrack("metadata", "Geo Track");
track.mode = "hidden";

const points = [
  { start: 0, end: 10, data: { latitude: 51.5043, longitude: -0.0762 } },
  { start: 10, end: 20, data: { latitude: 48.8566, longitude: 2.3522 } },
  { start: 20, end: 30, data: { latitude: 40.4168, longitude: -3.7038 } },
];

for (const point of points) {
  const cue = new DataCue(
    point.start,
    point.end,
    point.data,
    "org.example.geo",
  );
  cue.addEventListener("enter", (e) => {
    const { latitude, longitude } = e.target.value;
    console.log(`Map pan to: ${latitude}, ${longitude}`);
  });
  track.addCue(cue);
}

// At 0s: "Map pan to: 51.5043, -0.0762"
// At 10s: "Map pan to: 48.8566, 2.3522"
// At 20s: "Map pan to: 40.4168, -3.7038"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue)

## See also

- [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)
- [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)
- [TextTrack](Web-API-TextTrack--1961cb5b31.md)
- [enter](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/enter_event) event
- [exit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/exit_event) event
