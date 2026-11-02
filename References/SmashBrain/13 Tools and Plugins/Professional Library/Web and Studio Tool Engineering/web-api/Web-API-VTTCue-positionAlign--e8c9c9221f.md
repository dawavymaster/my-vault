---
title: 'MDN — VTTCue: positionAlign property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/positionAlign
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0118350eeb095480753d94bfeaac8c808eae2286f67355d1d6491c8180e4a5be
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 160
---

# MDN — VTTCue: positionAlign property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [VTTCue](Web-API-VTTCue--0e2a0fd6af.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/positionAlign) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/positionalign/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/vttcue/positionalign/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.VTTCue.positionAlign`

## Reference text

The **`positionAlign`** property of the [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) interface is used to determine what [VTTCue.position](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/position) is anchored to.

## Value

A string containing one of the following values:

- `"line-left"`
  - : Line-left alignment.
- `"center"`
  - : Center alignment.
- `"line-right"`
  - : Line-right alignment.
- `"auto"`
  - : Automatic alignment, which depends on the text alignment of the cue, interpreted as follows:
    - **line-left:** if the text alignment is left, the cue is using a LTR language and the text alignment is start, or the cue is using a RTL language and the text alignment is end.
    - **line-right:** if the text alignment is right, the cue is using a RTL language and the text alignment is start, or the cue is using a LTR language and the text alignment is end.
    - **center:** if there is no text alignment position set.

## Examples

In the following example a new [VTTCue](Web-API-VTTCue--0e2a0fd6af.md) is created, then the value of `positionAlign` is set to `"line-right"`. The value is then printed to the console.

```js
let video = document.querySelector("video");
let track = video.addTextTrack("captions", "Captions", "en");
track.mode = "showing";

let cue = new VTTCue(0, 0.9, "Hildy!");
cue.positionAlign = "line-right";
console.log(cue.positionAlign);

track.addCue(cue);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/positionAlign)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/VTTCue/positionAlign)
