---
title: 'MDN — HTMLIFrameElement: loading property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/loading
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad04ab6cb274af0068cc6f3833252fcd6a29488e3628d4a2b2f6adb1c1b502b3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 371
---

# MDN — HTMLIFrameElement: loading property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md) · [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md) · [Window: load event](Web-API-Window-load_event--2e859ee927.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/loading) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/loading/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmliframeelement/loading/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLIFrameElement.loading`

## Reference text

The **`loading`** property of the [HTMLIFrameElement](Web-API-HTMLIFrameElement--cd95a900af.md) interface is a string that provides a hint to the browser indicating whether the [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) should be loaded immediately on page load, or only when it is needed.

This can be used to optimize the loading of the document's contents.
Iframes that are visible when the page loads can be downloaded immediately (eagerly), while iframes that are likely to be offscreen on initial page load can be downloaded lazily — just before they will appear in the window's [visual viewport](https://developer.mozilla.org/en-US/docs/Glossary/visual%20viewport).

## Value

A string providing a hint to the user agent as to how to best schedule the loading of the iframe.
The possible values are:

- `eager`
  - : Load the iframe as soon as the element is processed.
    This is the default.
- `lazy`
  - : Load the iframe when the browser believes that it is likely to be need in the near future.

## Usage notes

### JavaScript must be enabled

Loading is only deferred when JavaScript is enabled, irrespective of the value of this property.

This is an anti-tracking measure, because if a user agent supported lazy loading when scripting is disabled, it would still be possible for a site to track a user's approximate scroll position throughout a session, by strategically placing iframes in a page's markup such that a server can track how many are requested and when.

### Timing of the load event

The [load](Web-API-Window-load_event--2e859ee927.md) event is fired when the document has been fully processed.

Lazily loaded iframes do not affect the timing of the `load` event even if the iframe is in the visual viewport and is therefore fetched on page load.
All eagerly loaded iframes in the document must be fetched before the `load` event can fire.

## Examples

### Basic usage

The example below shows how you might define a lazy-loaded iframe and then append it to a `<div>` in the document.
The frame would then only be loaded when the frame about to become visible.

```js
// Define iframe with lazy loading
const iframe = document.createElement("iframe");
iframe.src = "https://example.com";
iframe.width = 320;
iframe.height = 240;
iframe.loading = "lazy";

// Add to div element with class named frameDiv
const frameDiv = document.querySelector("div.frameDiv");
frameDiv.appendChild(iframe);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/loading)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/loading)

## See also

- The [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element
- [Learn: Web performance](../learn_web_development/Learn_web_development-Extensions-Performance--3ab51ed9e5.md)
- [Lazy loading](../web-performance/Web-Performance-Guides-Lazy_loading--8a97483dd4.md) in the MDN web performance guide
- [It's time to lazy-load offscreen iframes!](https://web.dev/articles/iframe-lazy-loading) on web.dev
