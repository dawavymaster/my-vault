---
title: 'MDN — HTMLMediaElement: load() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0c097ff8af52acc08fefa3cfab7199f47000c5423bfaa707ebef896dbada95ad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 368
---

# MDN — HTMLMediaElement: load() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [HTMLMediaElement: emptied event](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md) · [HTMLMediaElement: play() method](Web-API-HTMLMediaElement-play--5fdbed9676.md) · [HTMLMediaElement: timeupdate event](Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/load/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/load/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.HTMLMediaElement.load`

## Reference text

The [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) method
**`load()`** resets the media element to its initial state and
begins the process of selecting a media source and loading the media in preparation
for playback to begin at the beginning.

The amount of media data that is
prefetched is determined by the value of the element's [`preload`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute.

This method is generally only useful when you've made dynamic changes to the set of
sources available for the media element, either by changing the element's
[`src`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute or by adding or removing
[source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md) elements nested within the media element itself.
`load()` will reset the element and rescan the available sources, thereby
causing the changes to take effect.

## Syntax

```js-nolint
load()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Usage notes

Calling `load()` aborts all ongoing operations involving this media element,
then begins the process of selecting and loading an appropriate media resource given the
options specified in the [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element
and its [`src`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) attribute or child [source](../web-html/Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
element(s). This is described in more detail in the
[HTML video and audio](../learn_web_development/Learn_web_development-Core-Structuring_content-HTML_video_and_aud--599ad74f82.md) page.

The process of aborting any ongoing activities will cause any outstanding
[Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)s returned by [play()](Web-API-HTMLMediaElement-play--5fdbed9676.md) being
fulfilled or rejected as appropriate based on their status before the loading of new
media can begin. Pending play promises are aborted with an `"AbortError"`
[DOMException](Web-API-DOMException--e2b088cb9e.md).

Appropriate events will be sent to the media element itself as the load process
proceeds:

- If the element is already in the process of loading media, that load process is
  aborted and the **[abort](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/abort_event)** event is sent.
- If the element has already been initialized with media, the
  **[emptied](Web-API-HTMLMediaElement-emptied_event--cf3901fa21.md)** event is sent.
- If resetting the playback position to the beginning of the media actually changes
  the playback position (that is, it was not already at the beginning), a
  **[timeupdate](Web-API-HTMLMediaElement-timeupdate_event--f8a9417a17.md)** event is sent.
- Once media has been selected and loading is ready to begin, the
  **[loadstart](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loadstart_event)** event is delivered.
- From this point onward, events are sent just like any media load.

## Examples

This example finds a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element in the document and resets it by
calling `load()`.

```js
const mediaElem = document.querySelector("video");
mediaElem.load();
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/load)
