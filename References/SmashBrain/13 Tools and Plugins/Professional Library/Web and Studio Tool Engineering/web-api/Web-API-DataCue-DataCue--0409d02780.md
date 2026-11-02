---
title: 'MDN — DataCue: DataCue() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataCue/DataCue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5378daed98def7e783d15d638d9a9be9afcf1b36649c463472e7e70e3fc51666
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
upstream_status:
- experimental
---

# MDN — DataCue: DataCue() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue](Web-API-DataCue--6f0ed76b00.md) · [DataCue: type property](Web-API-DataCue-type--595f1c44d8.md) · [DataCue: value property](Web-API-DataCue-value--dbb5dd4697.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/DataCue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/datacue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/datacue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.DataCue.DataCue`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/DataCue)

The **`DataCue()`** constructor creates and returns a new [DataCue](Web-API-DataCue--6f0ed76b00.md) object that represents a timed metadata cue over a given time range. The resulting cue can be added to a metadata [TextTrack](Web-API-TextTrack--1961cb5b31.md) using [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue), allowing arbitrary data to be synchronized with audio or video playback.

## Syntax

```js-nolint
new DataCue(startTime, endTime, value)
new DataCue(startTime, endTime, value, type)
```

### Parameters

- `startTime`
  - : A number representing the start time, in seconds, for the cue's time range. This corresponds to the point on the media timeline at which the cue becomes active and its [enter](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/enter_event) event fires.
- `endTime`
  - : A number representing the end time, in seconds, for the cue's time range. When the media playback reaches this time, the cue's [exit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/exit_event) event fires. Use `Infinity` for a cue that remains active until the end of the media.
- `value`
  - : The data payload associated with the cue. This can be any type, such as a string, a JavaScript object, or an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md). The value is stored in the cue's [value](Web-API-DataCue-value--dbb5dd4697.md) property.
- `type` *[optional]*
  - : A string identifying the type or schema of the data in `value`. This is typically a reverse-domain notation string (e.g., `"org.id3"`, `"org.mp4ra"`). The value is stored in the cue's [type](Web-API-DataCue-type--595f1c44d8.md) property and defaults to an empty string if not provided.

### Return value

A new [DataCue](Web-API-DataCue--6f0ed76b00.md) object.

## Examples

### Creating a DataCue with geolocation data

This example creates a `DataCue` that carries geolocation coordinates, using a reverse-domain string as the `type` to identify the data format.

```html
<video controls src="video.mp4"></video>
```

```js
const video = document.querySelector("video");
const track = video.addTextTrack("metadata", "Geo Track");
track.mode = "hidden";

// Create a cue from 5 seconds to the end of the media
const data = { latitude: 51.5043, longitude: -0.0762 };
const cue = new DataCue(5.0, Infinity, data, "org.example.geo");

cue.addEventListener("enter", (e) => {
  const { latitude, longitude } = e.target.value;
  console.log(`Pan map to: ${latitude}, ${longitude}`);
});

track.addCue(cue);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/DataCue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/DataCue)

## See also

- [DataCue](Web-API-DataCue--6f0ed76b00.md)
- [TextTrack](Web-API-TextTrack--1961cb5b31.md)
- [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue)
- [enter](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/enter_event) event
- [exit](https://developer.mozilla.org/en-US/docs/Web/API/TextTrackCue/exit_event) event
