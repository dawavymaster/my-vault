---
title: 'MDN — DataCue: type property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DataCue/type
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2a2838918c593a8815e289d354824f6396446a351a1c3760750a17fb215e165
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
upstream_status:
- experimental
---

# MDN — DataCue: type property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DataCue](Web-API-DataCue--6f0ed76b00.md) · [DataCue: DataCue() constructor](Web-API-DataCue-DataCue--0409d02780.md) · [DataCue: value property](Web-API-DataCue-value--dbb5dd4697.md) · [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/type) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/type/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/datacue/type/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.DataCue.type`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/type)

The **`type`** read-only property of the [DataCue](Web-API-DataCue--6f0ed76b00.md) interface returns a string identifying the type or schema of the data stored in the cue's [value](Web-API-DataCue-value--dbb5dd4697.md) property. This is typically a reverse-domain notation string (e.g., `"org.id3"`, `"com.apple.itunes"`) that allows applications to interpret the cue's data payload correctly.

When a user agent automatically generates `DataCue` objects for in-band timed metadata (for example, from an HTTP Live Streaming source), it sets this property to indicate the metadata format. When application code creates a `DataCue` using the [DataCue()](Web-API-DataCue-DataCue--0409d02780.md) constructor, the `type` is set from the optional fourth argument and defaults to an empty string if omitted.

## Value

A string. Common values set by user agents for in-band metadata include:

- `"org.id3"` — ID3 metadata.
- `"org.mp4ra"` — MPEG-4 metadata.
- `"com.apple.quicktime.udta"` — QuickTime User Data.
- `"com.apple.quicktime.mdta"` — QuickTime Metadata.
- `"com.apple.itunes"` — iTunes metadata.

Application-defined cues may use any string, but reverse-domain notation is recommended to avoid collisions.

## Examples

### Reading the type of a DataCue

```html
<video controls src="video.mp4"></video>
```

```js
const video = document.querySelector("video");
const track = video.addTextTrack("metadata", "Events");
track.mode = "hidden";

const cue = new DataCue(
  0,
  10,
  { latitude: 51.5043, longitude: -0.0762 },
  "org.example.geo",
);
track.addCue(cue);

console.log(cue.type);
// "org.example.geo"
```

### Dispatching on type for in-band metadata

When a user agent generates `DataCue` objects from in-band timed metadata, the `type` property can be used to determine how to handle each cue.

```js
track.addEventListener("cuechange", () => {
  for (const cue of track.activeCues) {
    switch (cue.type) {
      case "org.id3":
        handleID3Metadata(cue.value);
        break;
      case "org.mp4ra":
        handleMP4Metadata(cue.value);
        break;
      default:
        console.log(`Unknown cue type: ${cue.type}`);
    }
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/type)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DataCue/type)

## See also

- [DataCue](Web-API-DataCue--6f0ed76b00.md)
- [DataCue.value](Web-API-DataCue-value--dbb5dd4697.md)
- [DataCue()](Web-API-DataCue-DataCue--0409d02780.md) constructor
- [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)
