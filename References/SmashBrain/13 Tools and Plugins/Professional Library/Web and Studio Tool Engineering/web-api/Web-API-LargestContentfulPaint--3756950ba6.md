---
title: MDN — LargestContentfulPaint
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 57d110b1cf051602b01c8a275a303cdc7f995bd4daacf0c4cb6fa12071d561fe
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 552
---

# MDN — LargestContentfulPaint

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [LargestContentfulPaint: renderTime property](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) · [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/largestcontentfulpaint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/largestcontentfulpaint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.LargestContentfulPaint`

## Reference text

The `LargestContentfulPaint` interface provides timing information about the largest image or text paint before user input on a web page.

## Instance properties

This interface directly defines the following properties:

- [LargestContentfulPaint.element](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/element) *[read-only]*
  - : The element that is the current largest contentful paint.
- [LargestContentfulPaint.renderTime](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) *[read-only]*
  - : The time the element was rendered to the screen. May be a coarsened value if the element is a cross-origin image loaded without the `Timing-Allow-Origin` header.
- [LargestContentfulPaint.loadTime](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/loadTime) *[read-only]*
  - : The time the element was loaded.
- [LargestContentfulPaint.size](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/size) *[read-only]*
  - : The intrinsic size of the element returned as the area (width \* height).
- [LargestContentfulPaint.id](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/id) *[read-only]*
  - : The id of the element. This property returns an empty string when there is no id.
- [LargestContentfulPaint.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/paintTime) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the rendering phase ended and the paint phase started.
- [LargestContentfulPaint.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/presentationTime) *[read-only]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the painted pixels were actually drawn on the screen.
- [LargestContentfulPaint.url](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/url) *[read-only]*
  - : If the element is an image, the request url of the image.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]*
  - : Returns `"largest-contentful-paint"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]*
  - : Always returns an empty string.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]*
  - : Returns the value of this entry's [renderTime](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md).
- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]*
  - : Returns `0`, as `duration` is not applicable to this interface.

## Instance methods

- [LargestContentfulPaint.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint/toJSON)
  - : Returns a JSON-serializable plain object representing the `LargestContentfulPaint` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

The key moment this API provides is the [Largest Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) (LCP) metric. It provides the render time of the largest image or text block visible within the viewport, recorded from when the page first begins to load. The following elements are considered [contentful](https://developer.mozilla.org/en-US/docs/Glossary/Contentful%20paint) when determining the LCP:

- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements.
- [`<image>`](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) elements inside an SVG.
- The poster images of [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements.
- Elements with a [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md).
- Groups of text nodes, such as [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md).

To measure render times of other elements, use the [PerformanceElementTiming](Web-API-PerformanceElementTiming--5bc5d899e2.md) API.

Additional key paint moments are provided by the [PerformancePaintTiming](Web-API-PerformancePaintTiming--6e97975a0e.md) API:

- [First Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Paint) (FP): Time when anything is rendered. Note that the marking of the first paint is optional, not all user agents report it.
- [First Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Contentful%20Paint) (FCP): Time when the first bit of DOM text or image content is rendered.

`LargestContentfulPaint` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint)

To get an accurate measurement of render time for cross-origin resources, set the [Timing-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Timing-Allow-Origin) header.

See [Cross-origin image render time](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) and [Use startTime over renderTime](Web-API-LargestContentfulPaint-renderTime--14cc02c2f1.md) for more details.

## Examples

### Observing the largest contentful paint

In the following example, a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) is registered to get the largest contentful paint while the page is loading. The `buffered` flag is used to access data from before observer creation.

The LCP API analyzes all content it finds (including content that is removed from the DOM). When new largest content is found, it creates a new entry. It stops searching for larger content when scroll or input events occur, since these events likely introduce new content on the website. Thus the LCP is the last performance entry reported by the observer.

```js
const observer = new PerformanceObserver((list) => {
  const entries = list.getEntries();
  const lastEntry = entries[entries.length - 1]; // Use the latest LCP candidate
  console.log("LCP:", lastEntry.startTime);
  console.log(lastEntry);
});
observer.observe({ type: "largest-contentful-paint", buffered: true });
```

### Observing separate paint and presentation timings

The `paintTime` and `presentationTime` properties enable you to retrieve specific timings for the paint phase starting and the painted pixels being drawn on the screen. The `paintTime` is broadly interoperable, whereas the `presentationTime` is implementation-dependent.

This example builds on the earlier observer example, showing how to check for `paintTime` and `presentationTime` support and retrieve those values if they are available. In non-supporting browsers, the code retrieves the `renderTime` or `loadTime`, depending on what is supported.

```js
const observer = new PerformanceObserver((list) => {
  const entries = list.getEntries();
  const lastEntry = entries[entries.length - 1]; // Use the latest LCP candidate
  if (lastEntry.presentationTime) {
    console.log(
      "LCP paintTime:",
      lastEntry.paintTime,
      "LCP presentationTime:",
      lastEntry.presentationTime,
    );
  } else if (lastEntry.paintTime) {
    console.log("LCP paintTime:", lastEntry.paintTime);
  } else if (lastEntry.renderTime) {
    console.log("LCP renderTime:", lastEntry.renderTime);
  } else {
    console.log("LCP loadTime:", lastEntry.loadTime);
  }
});
observer.observe({ type: "largest-contentful-paint", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LargestContentfulPaint)

## See also

- [Largest Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint)
- [First Contentful Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Contentful%20Paint)
- [First Paint](https://developer.mozilla.org/en-US/docs/Glossary/First%20Paint)
