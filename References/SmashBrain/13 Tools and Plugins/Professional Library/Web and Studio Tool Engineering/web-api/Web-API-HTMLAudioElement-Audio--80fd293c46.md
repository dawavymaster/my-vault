---
title: 'MDN — HTMLAudioElement: Audio() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement/Audio
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 363bedd28cf6e73cb880f7479030d382fa8bb563cc550d11d37fecc6d497bbc0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 363
---

# MDN — HTMLAudioElement: Audio() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: createElement() method](Web-API-Document-createElement--9564d3a467.md) · [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) · [HTMLMediaElement: canplay event](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) · [HTMLMediaElement: canplaythrough event](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md) · [HTMLMediaElement: readyState property](Web-API-HTMLMediaElement-readyState--7d8b248341.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement/Audio) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlaudioelement/audio/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlaudioelement/audio/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.HTMLAudioElement.Audio`

## Reference text

The **`Audio()`** constructor creates
and returns a new [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) which can be either attached to
a document for the user to interact with and/or listen to, or can be used
offscreen to manage and play audio.

## Syntax

```js-nolint
new Audio()
new Audio(url)
```

### Parameters

- `url` *[optional]*
  - : An optional string containing the URL of an audio file to be
    associated with the new audio element.

### Return value

A new [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md) object, configured to be used for playing back
the audio from the file specified by `url`. The new object's
[preload](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/preload) property is set
to `auto` and its `src` property is set to the specified URL
or `null` if no URL is given. If a URL is specified, the browser begins
to _asynchronously_ load the media resource before returning the new object.

## Usage notes

You can also use other element-creation methods, such as the [document](Web-API-Document--50ea3a2869.md)
object's [createElement()](Web-API-Document-createElement--9564d3a467.md) method, to construct
a new [HTMLAudioElement](Web-API-HTMLAudioElement--ba4bf9c28f.md).

### Determining when playback can begin

There are three ways you can tell when enough of the audio file has loaded to allow
playback to begin:

- Check the value of the [readyState](Web-API-HTMLMediaElement-readyState--7d8b248341.md)
  property. If it's `HTMLMediaElement.HAVE_FUTURE_DATA`, there's enough
  data available to begin playback and play for at least a short time. If
  it's `HTMLMediaElement.HAVE_ENOUGH_DATA`, then there's enough data
  available that, given the current download rate, you should be able to play the
  audio through to the end without interruption.
- Listen for the [canplay](Web-API-HTMLMediaElement-canplay_event--f6a0d264ab.md) event. It
  is sent to the `<audio>` element when there's enough audio
  available to begin playback, although interruptions may occur.
- Listen for the [canplaythrough](Web-API-HTMLMediaElement-canplaythrough_event--534907153e.md) event.
  It is sent when it's estimated that the audio should be
  able to play to the end without interruption.

The event-based approach is best:

```js
myAudioElement.addEventListener("canplaythrough", (event) => {
  /* the audio is now playable; play it if permissions allow */
  myAudioElement.play();
});
```

### Memory usage and management

If all references to an audio element created using
the `Audio()` constructor are deleted, the element itself won't be removed
from memory by the JavaScript runtime's garbage collection mechanism if playback is
currently underway. Instead, the audio will keep playing and the object will remain in
memory until playback ends. At that time, the object becomes
subject to garbage collection.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement/Audio)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement/Audio)

## See also

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- HTML element implementing this interface: [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md).
