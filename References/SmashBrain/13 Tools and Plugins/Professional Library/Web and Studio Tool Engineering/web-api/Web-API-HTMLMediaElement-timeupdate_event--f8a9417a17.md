---
title: 'MDN — HTMLMediaElement: timeupdate event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/timeupdate_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b300edd515b724095ccc4589d387dc48e36e34081c241433d638907356c087ce
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 223
---

# MDN — HTMLMediaElement: timeupdate event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement: canplay event](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) · [HTMLMediaElement: canplaythrough event](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md) · [HTMLMediaElement: emptied event](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/timeupdate_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/timeupdate_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/timeupdate_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.HTMLMediaElement.timeupdate_event`

## Reference text

The `timeupdate` event is fired when the time indicated by the `currentTime` attribute has been updated.

The event frequency is dependent on the system load, but will be thrown between about 4Hz and 66Hz (assuming the event handlers don't take longer than 250ms to run). User agents are encouraged to vary the frequency of the event based on the system load and the average cost of processing the event each time, so that the UI updates are not any more frequent than the user agent can comfortably handle while decoding the video.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("timeupdate", (event) => { })

ontimeupdate = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

These examples add an event listener for the HTMLMediaElement's `timeupdate` event, then post a message when that event handler has reacted to the event firing. Remember, the event frequency is dependent on the system load.

Using `addEventListener()`:

```js
const video = document.querySelector("video");

video.addEventListener("timeupdate", (event) => {
  console.log("The currentTime attribute has been updated. Again.");
});
```

Using the `ontimeupdate` event handler property:

```js
const video = document.querySelector("video");

video.ontimeupdate = (event) => {
  console.log("The currentTime attribute has been updated. Again.");
};
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/timeupdate_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/timeupdate_event)

## Related Events

- The HTMLMediaElement [playing](Web-API-HTMLMediaElement-playing_event--35065d55ac.md) event
- The HTMLMediaElement [waiting](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/waiting_event) event
- The HTMLMediaElement [seeking](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeking_event) event
- The HTMLMediaElement [seeked](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/seeked_event) event
- The HTMLMediaElement [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md) event
- The HTMLMediaElement [loadedmetadata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadedmetadata_event) event
- The HTMLMediaElement [loadeddata](Web-API-HTMLMediaElement-loadeddata_event--a66056d103.md) event
- The HTMLMediaElement [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) event
- The HTMLMediaElement [canplaythrough](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md) event
- The HTMLMediaElement [durationchange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/durationchange_event) event
- The HTMLMediaElement [play](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/play_event) event
- The HTMLMediaElement [pause](Web-API-HTMLMediaElement-pause_event--860dcc798f.md) event
- The HTMLMediaElement [ratechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/ratechange_event) event
- The HTMLMediaElement [volumechange](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volumechange_event) event
- The HTMLMediaElement [suspend](Web-API-HTMLMediaElement-suspend_event--cb78db597b.md) event
- The HTMLMediaElement [emptied](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md) event
- The HTMLMediaElement [stalled](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/stalled_event) event

## See also

- [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md)
- [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
