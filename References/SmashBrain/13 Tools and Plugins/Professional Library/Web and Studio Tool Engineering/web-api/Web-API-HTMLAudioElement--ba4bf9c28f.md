---
title: MDN — HTMLAudioElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71b4c86419d5f06f19aa7f687381b6ca093bcb55cc864ab408ba49ebd24d66c5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 234
---

# MDN — HTMLAudioElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [EventTarget: addEventListener() method](Web-API-EventTarget-addEventListener--62919e8c7d.md) · [HTMLAudioElement: Audio() constructor](Web-API-HTMLAudioElement-Audio--80fd293c46.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: currentTime property](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlaudioelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlaudioelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLAudioElement`

## Reference text

The **`HTMLAudioElement`** interface provides access to the properties of [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) elements, as well as methods to manipulate them.

This element is based on, and inherits properties and methods from, the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement)

## Constructor

- [Audio()](Web-API-HTMLAudioElement-Audio--80fd293c46.md)
  - : Creates and returns a new `HTMLAudioElement` object, optionally starting the process of loading an audio file into it if the file URL is given.

## Instance properties

_No specific properties; inherits properties from its parent, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

## Instance methods

_Inherits methods from its parent, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and from [HTMLElement](Web-API-HTMLElement--e83df8ee38.md). It offers no methods of its own._

## Examples

### Basic usage

You can create a `HTMLAudioElement` entirely with JavaScript using the [Audio()](Web-API-HTMLAudioElement-Audio--80fd293c46.md) constructor:

```js
const audioElement = new Audio("car_horn.wav");
```

then you can invoke the `play()` method on the element

```js
audioElement.play();
```

> [!NOTE]
> A common gotcha is trying to play an audio element immediately on page load. Modern browser's default autoplay policy will block that from happening. Refer to [Firefox](https://hacks.mozilla.org/2019/02/firefox-66-to-block-automatically-playing-audible-video-and-audio/) and [chrome](https://developer.chrome.com/blog/autoplay/) for best practices and workarounds.

Some of the more commonly used properties of the audio element include [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/src), [currentTime](Web-API-HTMLMediaElement-currentTime--ffa3b45bb6.md), [duration](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/duration), [paused](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/paused), [muted](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/muted), and [volume](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/volume). This snippet copies the audio file's duration to a variable:

```js
const audioElement = new Audio("car_horn.wav");
audioElement.addEventListener("loadeddata", () => {
  let duration = audioElement.duration;
  // The duration variable now holds the duration (in seconds) of the audio clip
});
```

## Events

_Inherits methods from its parent, [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md), and from its ancestor [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._ Listen to events using [`addEventListener()`](Web-API-EventTarget-addEventListener--62919e8c7d.md) or by assigning an event listener to the `oneventname` property of this interface.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLAudioElement)

## See also

- [Web media technologies](../web-media/Web-Media--0e501cba06.md)
- [Audio and Video Delivery](../web-media/Web-Media-Guides-Audio_and_video_delivery--071474aeeb.md)
- HTML element implementing this interface: [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md).
