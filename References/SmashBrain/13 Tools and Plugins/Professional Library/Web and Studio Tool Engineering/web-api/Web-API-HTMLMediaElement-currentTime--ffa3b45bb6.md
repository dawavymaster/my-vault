---
title: 'MDN — HTMLMediaElement: currentTime property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentTime
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 00bc8f976791a1106c65766547a50f38f11739301773d02ed5824e3ed8bb7f9f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
---

# MDN — HTMLMediaElement: currentTime property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentTime) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/currenttime/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/currenttime/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.currentTime`

## Reference text

The [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface's
**`currentTime`** property specifies the current playback time
in seconds.

Changing the value of `currentTime` seeks the media to
the new time.

## Value

A double-precision floating-point value indicating the current playback time in
seconds.

If the media is not yet playing, the value of `currentTime` indicates the
time position within the media at which playback will begin once the
[play()](Web-API-HTMLMediaElement-play--5fdbed9676.md) method is called.

Setting `currentTime` to a new value seeks the media to the given time, if
the media is available.

For media without a known duration—such as media being streamed live—it's possible that
the browser may not be able to obtain parts of the media that have expired from the
media buffer. Also, media whose timeline doesn't begin at 0 seconds cannot be seeked to
a time before its timeline's earliest time.

The length of the media in seconds can be determined using the
[duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration) property.

## Examples

```js
const video = document.createElement("video");
console.log(video.currentTime);
```

## Usage notes

### Time precision

The browser does not apply timer rounding to `currentTime`, including values supplied by script. Seeking can still adjust the resulting playback position to a position supported by the media.

The value of `currentTime` is an approximation of the current playback position. The browser updates this value as playback progresses. The [HTML specification](https://html.spec.whatwg.org/multipage/media.html#official-playback-position) requires the reported playback position to remain stable while scripts are running.

The update frequency depends on the browser and media playback pipeline. As a result, successive reads can return the same `currentTime` even when [Date.now()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Date-now--7a37fbe147.md) has advanced. The number of decimal places in the value does not indicate how often it updates or how accurately it matches the audio or video being presented.

For example, successive readings during playback might produce these values:

```js
video.currentTime;
// Might be:
// 23.404
// 23.404
// 23.452
// …
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentTime)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/currentTime)

## See also

- [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md): Interface used to define the `HTMLMediaElement.currentTime` property
- [HTMLMediaElement.fastSeek()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/fastSeek): Another way to set the time
- [HTMLMediaElement.duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration): The duration of the media in seconds
