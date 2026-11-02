---
title: 'MDN — HTMLMediaElement: loading property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49ee39130f9afab733fa0f84e48da7a92e17319c44af35f8bd1908dd90133cb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
upstream_status:
- experimental
---

# MDN — HTMLMediaElement: loading property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) · [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) · [`<audio>` HTML embed audio element](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) · [`<video>` HTML video embed element](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) · [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/loading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlmediaelement/loading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLMediaElement.loading`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loading)

The **`loading`** property of the [HTMLMediaElement](Web-API-HTMLMediaElement--876a09f419.md) interface provides a hint to the browser on how to handle the loading of the media which is currently outside the window's [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport). This helps to optimize the loading of the document's contents by postponing loading the media until it's expected to be needed, rather than immediately during the initial page load. It reflects the `<audio>` element's [`loading`](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) content attribute or the `<video>` element's [`loading`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) content attribute.

## Value

A string whose value is one of `eager` or `lazy`. For their meanings, see the HTML [`<audio loading>`](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) or [`<video loading>`](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) reference.

## Examples

### Basic usage

The `addVideoToList()` function shown below adds a video thumbnail to a list of items, using lazy-loading to avoid loading the video from the network until it's actually needed.

```js
function addVideoToList(url) {
  const list = document.querySelector("div.video-list");

  const newItem = document.createElement("div");
  newItem.className = "video-item";

  const newVideo = document.createElement("video");

  // Lazy-load if supported
  if ("loading" in HTMLVideoElement.prototype) {
    newVideo.loading = "lazy";
  } else {
    // If native lazy-loading is not supported you may want to consider
    // alternatives, though this may be fine as a progressive enhancement.
  }

  newVideo.width = 320;
  newVideo.height = 240;
  newVideo.src = url;

  newItem.appendChild(newVideo);
  list.appendChild(newItem);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loading)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLMediaElement/loading)

## See also

- The [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element
- The [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element
- [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) in the MDN Learning Area
- [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md) in the MDN web performance guide
