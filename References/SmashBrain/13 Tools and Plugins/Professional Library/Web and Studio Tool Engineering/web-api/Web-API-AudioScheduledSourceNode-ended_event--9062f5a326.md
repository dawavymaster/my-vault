---
title: 'MDN — AudioScheduledSourceNode: ended event'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/ended_event
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fed4bd76def63ee6d9df3686e08c6772f953ae265f0ba138c3a64f473bc595cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — AudioScheduledSourceNode: ended event

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) · [Event](Web-API-Event--dafe6b375e.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement: ended event](Web-API-HTMLMediaElement-ended_event--ad97f45207.md) · [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/ended_event) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/ended_event/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/audioscheduledsourcenode/ended_event/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-event`
- browser-compat: `api.AudioScheduledSourceNode.ended_event`

## Reference text

The `ended` event of the [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) interface is fired when the source node has stopped playing.

This event occurs when an [AudioScheduledSourceNode](Web-API-AudioScheduledSourceNode--e6af76251f.md) has stopped playing, either because it's reached a predetermined stop time, the full duration of the audio has been performed, or because the entire buffer has been played.

This event is not cancelable and does not bubble.

## Syntax

Use the event name in methods like [addEventListener()](Web-API-EventTarget-addEventListener--62919e8c7d.md), or set an event handler property.

```js-nolint
addEventListener("ended", (event) => { })

onended = (event) => { }
```

## Event type

A generic [Event](Web-API-Event--dafe6b375e.md).

## Examples

In this simple example, an event listener for the `ended` event is set up to enable a "Start" button in the user interface when the node stops playing:

```js
node.addEventListener("ended", () => {
  document.getElementById("startButton").disabled = false;
});
```

You can also set up the event handler using the `onended` property:

```js
node.onended = () => {
  document.getElementById("startButton").disabled = false;
};
```

For an example of the ended event in use, see our [audio-buffer example on GitHub](https://mdn.github.io/webaudio-examples/audio-buffer/).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/ended_event)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AudioScheduledSourceNode/ended_event)

## Related events

- [audioprocess](https://developer.mozilla.org/en-US/docs/Web/API/ScriptProcessorNode/audioprocess_event)
- [complete](https://developer.mozilla.org/en-US/docs/Web/API/OfflineAudioContext/complete_event)

## See also

- [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md)
- [HTMLVideoElement](Web-API-HTMLVideoElement--58d89a788e.md)
- [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)
- [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md)
- The HTMLMediaElement [ended](Web-API-HTMLMediaElement-ended_event--ad97f45207.md) event
- The MediaStreamTrack [ended](Web-API-MediaStreamTrack-ended_event--62c4ef1927.md) event
