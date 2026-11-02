---
title: 'MDN — DataCue: value property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataCue/value
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 438d2faf7b790766e38296e9e2b4c6ce66fc0aa3045ed547122d7cf538df1d42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 211
upstream_status:
- experimental
---

# MDN — DataCue: value property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue](Web-API-DataCue--6f0ed76b00.md) · [DataCue: DataCue() constructor](Web-API-DataCue-DataCue--0409d02780.md) · [DataCue: type property](Web-API-DataCue-type--595f1c44d8.md) · [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) · [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/value) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/value/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/value/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataCue.value`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/value)

The **`value`** property of the [DataCue](Web-API-DataCue--6f0ed76b00.md) interface represents the data payload of the cue. Unlike [VTTCue](Web-API-VTTCue--0e2a0fd6af.md), which carries text content, `DataCue` can hold any data type — such as a JavaScript object, a string, or an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) — making it suitable for timed metadata use cases where structured data needs to be synchronized with media playback.

The property is read-write for application-created cues, allowing the data to be updated after construction. For cues generated automatically by the user agent from in-band timed metadata (e.g., ID3 tags in an HTTP Live Streaming source), the value is set by the user agent and reflects the metadata payload.

The [type](Web-API-DataCue-type--595f1c44d8.md) property can be used alongside `value` to identify the format or schema of the data.

## Value

Any type. The value is typically a string, a plain object, or an [ArrayBuffer](../web-javascript/Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md), depending on the source of the cue and the kind of timed metadata it represents.

## Examples

### Reading the value of a DataCue

```html
<video controls src="video.mp4"></video>
```

```js
const video = document.querySelector("video");
const track = video.addTextTrack("metadata", "Geo Track");
track.mode = "hidden";

const cue = new DataCue(
  0,
  10,
  { latitude: 51.5043, longitude: -0.0762 },
  "org.example.geo",
);
track.addCue(cue);

console.log(cue.value);
// { latitude: 51.5043, longitude: -0.0762 }
```

### Reacting to cue data during playback

This example adds several `DataCue` objects to a metadata track, then reads each cue's `value` as it becomes active during playback.

```html
<video controls src="video.mp4"></video>
```

```js
const video = document.querySelector("video");
const track = video.addTextTrack("metadata", "Events");
track.mode = "hidden";

const cue1 = new DataCue(5, 10, { action: "showBanner", text: "Welcome!" });
const cue2 = new DataCue(15, 20, { action: "highlight", playerId: 7 });

cue1.addEventListener("enter", (e) => {
  console.log(e.target.value.action);
  // "showBanner"
});

cue2.addEventListener("enter", (e) => {
  console.log(e.target.value.action);
  // "highlight"
});

track.addCue(cue1);
track.addCue(cue2);
```

### Updating the value of a DataCue

The `value` property is writable, so it can be changed after the cue is created.

```js
const cue = new DataCue(0, 5, "initial data");
cue.value = { updated: true, score: 42 };
console.log(cue.value);
// { updated: true, score: 42 }
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/value)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/value)

## See also

- [DataCue](Web-API-DataCue--6f0ed76b00.md)
- [DataCue.type](Web-API-DataCue-type--595f1c44d8.md)
- [DataCue()](Web-API-DataCue-DataCue--0409d02780.md) constructor
- [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)
