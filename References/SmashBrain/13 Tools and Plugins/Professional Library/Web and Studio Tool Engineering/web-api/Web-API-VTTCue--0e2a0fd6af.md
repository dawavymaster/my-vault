---
title: MDN — VTTCue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VTTCue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 97f542b581297a20b6e032af6bb394be4e00da410c0e91cf795d20bbf69e7ec2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 298
---

# MDN — VTTCue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [TextTrack](Web-API-TextTrack--1961cb5b31.md) · [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md) · [VTTCue: VTTCue() constructor](Web-API-VTTCue-VTTCue--1ba74b1db3.md) · [VTTCue: positionAlign property](Web-API-VTTCue-positionAlign--e8c9c9221f.md) · [WebVTT API](Web-API-WebVTT_API--99a8487691.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.VTTCue`

## Reference text

The `VTTCue` interface of the [WebVTT API](Web-API-WebVTT_API--99a8487691.md) represents a cue that can be added to the text track associated with a particular video (or other media).

A cue defines the text to display in a particular timeslice of a video or audio track, along with display properties such as its size, alignment, and position.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue)

## Constructor

- [VTTCue()](Web-API-VTTCue-VTTCue--1ba74b1db3.md)
  - : Returns a newly created `VTTCue` object that covers the given time range and has the given text.

## Instance properties

_This interface also inherits properties from [TextTrackCue](Web-API-TextTrackCue--14233a83ff.md)._

- [VTTCue.region](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/region)
  - : A [VTTRegion](https://developer.mozilla.org/en-US/docs/Web/API/VTTRegion) object describing the video's sub-region that the cue will be drawn onto, or `null` if none is assigned.
- [VTTCue.vertical](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/vertical)
  - : An enum representing the cue writing direction.
- [VTTCue.snapToLines](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/snapToLines)
  - : `true` if the [VTTCue.line](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/line) attribute indicates an integer number of lines or `false` if it represents a percentage of the video size.
    This is `true` by default.
- [VTTCue.line](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/line)
  - : Represents the line positioning of the cue. This can be the string `auto` or a number whose interpretation depends on the value of [VTTCue.snapToLines](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/snapToLines).
- [VTTCue.lineAlign](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/lineAlign)
  - : An enum representing the alignment of the VTT cue.
- [VTTCue.position](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/position)
  - : Represents the indentation of the cue within the line.
    This can be the string `auto`, a number representing the percentage of the [VTTCue.region](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/region), or the video size if [VTTCue.region](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/region) is `null`.
- [VTTCue.positionAlign](Web-API-VTTCue-positionAlign--e8c9c9221f.md)
  - : An enum representing the alignment of the cue.
    This is used to determine what the [VTTCue.position](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/position) is anchored to.
    The default is `auto`.
- [VTTCue.size](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/size)
  - : Represents the size of the cue, as a percentage of the video size.
- [VTTCue.align](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/align)
  - : An enum representing the alignment of all the lines of text within the cue box.
- [VTTCue.text](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/text)
  - : A string representing the contents of the cue.

## Instance methods

- [getCueAsHTML()](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/getCueAsHTML)
  - : Returns the cue text as a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md).

## Example

### HTML

The following example adds a new [TextTrack](Web-API-TextTrack--1961cb5b31.md) to the video, then adds cues using the [TextTrack.addCue()](https://developer.mozilla.org/en-US/docs/Web/API/TextTrack/addCue) method, with a `VTTCue` object as the value.

```html
<video controls src="/shared-assets/videos/friday.mp4"></video>
```

### CSS

```css
video {
  width: 420px;
  height: 300px;
}
```

### JavaScript

```js
let video = document.querySelector("video");
let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";
track.addCue(new VTTCue(0, 0.9, "Hildy!"));
track.addCue(new VTTCue(1, 1.4, "How are you?"));
track.addCue(new VTTCue(1.5, 2.9, "Tell me, is the lord of the universe in?"));
track.addCue(new VTTCue(3, 4.2, "Yes, he's in - in a bad humor"));
track.addCue(new VTTCue(4.3, 6, "Somebody must've stolen the crown jewels"));
console.log(track.cues);
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue)
