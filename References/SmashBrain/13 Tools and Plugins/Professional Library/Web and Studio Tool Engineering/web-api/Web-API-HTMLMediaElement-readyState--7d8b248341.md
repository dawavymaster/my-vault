---
title: 'MDN — HTMLMediaElement: readyState property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/readyState
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 189965b61174e94397b83b518ab8730d1df1cc203398c286c6b254d8c738584d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 194
---

# MDN — HTMLMediaElement: readyState property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/readyState) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/readystate/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/readystate/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.readyState`

## Reference text

The **`HTMLMediaElement.readyState`** property indicates the
readiness state of the media.

## Value

A number which is one of the five possible state constants defined on the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface:

- `HTMLMediaElement.HAVE_NOTHING` (0)
  - : No information is available about the media resource.
- `HTMLMediaElement.HAVE_METADATA` (1)
  - : Enough of the media resource has been retrieved that the metadata attributes are initialized. Seeking will no longer raise an exception.
- `HTMLMediaElement.HAVE_CURRENT_DATA` (2)
  - : Data is available for the current playback position, but not enough to actually play more than one frame.
- `HTMLMediaElement.HAVE_FUTURE_DATA` (3)
  - : Data for the current playback position as well as for at least a little bit of time into the future is available (in other words, at least two frames of video, for example).
- `HTMLMediaElement.HAVE_ENOUGH_DATA` (4)
  - : Enough data is available—and the download rate is high enough—that the media can be played through to the end without interruption.

## Examples

This example will listen for audio data to be loaded for the element `example`. It will
then check if at least the current playback position has been loaded. If it has, the
audio will play.

```html
<audio id="example" preload="auto">
  <source src="sound.ogg" type="audio/ogg" />
</audio>
```

```js
const obj = document.getElementById("example");

obj.addEventListener("loadeddata", () => {
  if (obj.readyState >= HTMLMediaElement.HAVE_CURRENT_DATA) {
    obj.play();
  }
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/readyState)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/readyState)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.readyState` property
