---
title: MDN — PerformanceElementTiming
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 12769663295314839c7336a44d2794261c078cdf55ec13842b4f7b5c1abcf8ea
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 565
upstream_status:
- experimental
---

# MDN — PerformanceElementTiming

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) · [Element](Web-API-Element--269bf6482f.md) · [PerformanceElementTiming: renderTime property](Web-API-PerformanceElementTiming-renderTime--0fc4ec28f8.md) · [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) · [PerformanceEntry: duration property](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) · [PerformanceEntry: entryType property](Web-API-PerformanceEntry-entryType--775e676772.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceelementtiming/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceelementtiming/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.PerformanceElementTiming`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming)

The **`PerformanceElementTiming`** interface contains render timing information for image and text node elements the developer annotated with an [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming) attribute for observation.

`PerformanceElementTiming` inherits from [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md).

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming)

## Instance properties

This interface directly defines the following properties:

- [PerformanceElementTiming.element](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/element) *[read-only]* *[experimental]*
  - : An [Element](Web-API-Element--269bf6482f.md) representing the element we are returning information about.
- [PerformanceElementTiming.id](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/id) *[read-only]* *[experimental]*
  - : A string which is the [`id`](../web-html/Web-HTML-Reference-Global_attributes-id--d3003a89cd.md) of the element.
- [PerformanceElementTiming.identifier](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/identifier) *[read-only]* *[experimental]*
  - : A string which is the value of the [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/for) attribute on the element.
- [PerformanceElementTiming.intersectionRect](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/intersectionRect) *[read-only]* *[experimental]*
  - : A [DOMRectReadOnly](https://developer.mozilla.org/en-US/docs/Web/API/DOMRectReadOnly) which is the rectangle of the element within the viewport.
- [PerformanceElementTiming.loadTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/loadTime) *[read-only]* *[experimental]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) with the loadTime of the element.
- [PerformanceElementTiming.naturalHeight](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/naturalHeight) *[read-only]* *[experimental]*
  - : An unsigned 32-bit integer (unsigned long) which is the intrinsic height of the image if this is applied to an image, 0 for text.
- [PerformanceElementTiming.naturalWidth](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/naturalWidth) *[read-only]* *[experimental]*
  - : An unsigned 32-bit integer (unsigned long) which is the intrinsic width of the image if this is applied to an image, 0 for text.
- [PerformanceElementTiming.paintTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/paintTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the rendering phase ended and the paint phase started.
- [PerformanceElementTiming.presentationTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/presentationTime) *[read-only]* *[experimental]*
  - : Returns the [timestamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) when the element was actually drawn on the screen.
- [PerformanceElementTiming.renderTime](Web-API-PerformanceElementTiming-renderTime--0fc4ec28f8.md) *[read-only]* *[experimental]*
  - : A [DOMHighResTimeStamp](Web-API-DOMHighResTimeStamp--f5e466eace.md) with the renderTime of the element.
- [PerformanceElementTiming.url](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/url) *[read-only]* *[experimental]*
  - : A string which is the initial URL of the resources request for images, 0 for text.

It also extends the following [PerformanceEntry](Web-API-PerformanceEntry--eb97e43d79.md) properties, qualifying and constraining them as described:

- [PerformanceEntry.duration](Web-API-PerformanceEntry-duration--b60d2c4d1e.md) *[read-only]* *[experimental]*
  - : Always returns `0` as `duration` does not apply to this interface.
- [PerformanceEntry.entryType](Web-API-PerformanceEntry-entryType--775e676772.md) *[read-only]* *[experimental]*
  - : Always returns `"element"`.
- [PerformanceEntry.name](Web-API-PerformanceEntry-name--186f495e5e.md) *[read-only]* *[experimental]*
  - : Returns `"image-paint"` for images and `"text-paint"` for text.
- [PerformanceEntry.startTime](Web-API-PerformanceEntry-startTime--6d350bb58f.md) *[read-only]* *[experimental]*
  - : Returns the value of this entry's [renderTime](Web-API-PerformanceElementTiming-renderTime--0fc4ec28f8.md) if it is not `0`, otherwise the value of this entry's [loadTime](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/loadTime).

## Instance methods

- [PerformanceElementTiming.toJSON()](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming/toJSON) *[experimental]*
  - : Returns a JSON-serializable plain object representing the `PerformanceElementTiming` object. Automatically called by [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

## Description

The aim of the Element Timing API is to give web developers or analytics tools the ability to measure rendering timestamps of critical elements on a page.

The API supports timing information on the following elements:

- [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements,
- [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) elements inside an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md),
- [poster](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) images of [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) elements,
- elements which have a contentful [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) property with a URL value for a resource that is actually available, and
- groups of text nodes, such as a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md).

The author flags an element for observation by adding the [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming) attribute on the element.

## Examples

### Observing render time of specific elements

In this example two elements are being observed by adding the [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming) attribute. A [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) is registered to get all performance entries of type `"element"` and the `buffered` flag is used to access data from before observer creation.

```html
<img src="image.jpg" elementtiming="big-image" />
<p elementtiming="text" id="text-id">text here</p>
```

```js
const observer = new PerformanceObserver((list) => {
  list.getEntries().forEach((entry) => {
    console.log(entry);
  });
});
observer.observe({ type: "element", buffered: true });
```

Two entries will be output to the console. The first containing details of the image, the second with details of the text node.

### Observing separate paint and presentation timings

The `paintTime` and `presentationTime` properties enable you to retrieve specific timings for the paint phase starting and the element being drawn on the screen. The `paintTime` is broadly interoperable, whereas the `presentationTime` is implementation-dependent.

This example uses a `PerformanceObserver` to observe all performance entries of type `"element"` (remember that, to be observed, elements need to have `elementtiming` attributes set on them). We check for `paintTime` and `presentationTime` support and retrieve those values if they are available. In non-supporting browsers, the code retrieves the `renderTime` or `loadTime`, depending on what is supported.

```js
const observer = new PerformanceObserver((list) => {
  const entries = list.getEntries();
  entries.forEach((entry) => {
    if (entry.presentationTime) {
      console.log(
        "Element paintTime:",
        entry.paintTime,
        "Element presentationTime:",
        entry.presentationTime,
      );
    } else if (entry.paintTime) {
      console.log("Element paintTime:", entry.paintTime);
    } else if (entry.renderTime) {
      console.log("Element renderTime:", entry.renderTime);
    } else {
      console.log("Element loadTime", entry.loadTime);
    }
  });
});
observer.observe({ type: "element", buffered: true });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceElementTiming)

## See also

- [`elementtiming`](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming) HTML attribute
