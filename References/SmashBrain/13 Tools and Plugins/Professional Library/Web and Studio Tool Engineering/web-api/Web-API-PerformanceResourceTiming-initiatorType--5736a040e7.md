---
title: 'MDN — PerformanceResourceTiming: initiatorType property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/initiatorType
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 494c4ad19b88d4ed0bad0fc83389a78041c5758bc0c35d8bf6e7c1f1ea4dda39
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 390
---

# MDN — PerformanceResourceTiming: initiatorType property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Navigator: sendBeacon() method](Web-API-Navigator-sendBeacon--f0f9338245.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceObserver: PerformanceObserver() constructor](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) · [Window: fetch() method](Web-API-Window-fetch--920006feb5.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) · [`<a>` HTML anchor element](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/initiatorType) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/initiatortype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performanceresourcetiming/initiatortype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceResourceTiming.initiatorType`

## Reference text

*[worker availability: see upstream page]*

The **`initiatorType`** read-only property is a string representing web platform feature that initiated the resource load.

> [!NOTE]
> This property does not represent the type of content fetched. A `.css` file can be fetched using a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element leading to an `initiatorType` of `link`. When loading images using `background: url()` in a CSS file, the `initiatorType` will be `css` and not `img`.

## Value

The `initiatorType` property can have the following values, or `other` if none of the conditions match.

- `audio`
  - : If the request was initiated by an [audio](../web-html/Web-HTML-Reference-Elements-audio--6720109902.md) element's `src` attribute.
- `beacon`
  - : If the request was initiated by a [navigator.sendBeacon()](Web-API-Navigator-sendBeacon--f0f9338245.md) method.
- `body`
  - : If the request was initiated by a [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element's `background` attribute.
- `css`
  - : If the request was initiated by a CSS `url()` function.
- `early-hint`
  - : If the request was initiated by an [103](../web-http/Web-HTTP-Reference-Status-103--0b4235e2fc.md) `Early Hint` response.
- `embed`
  - : If the request was initiated by an [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md) element's `src` attribute.
- `fetch`
  - : If the request was initiated by a [fetch()](Web-API-Window-fetch--920006feb5.md) method.
- `frame`
  - : If the request was initiated by loading a [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame) element.
- `iframe`
  - : If the request was initiated by an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) element's `src` attribute.
- `icon` [Upstream template: non-standard_inline]
  - : If the request was initiated by a favicon. Non-standard and only reported by Safari.
- `image`
  - : If the request was initiated by an [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) element.
- `img`
  - : If the request was initiated by an [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) element's `src` or `srcset` attribute.
- `input`
  - : If the request was initiated by an [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element of type `image`.
- `link`
  - : If the request was initiated by a [link](../web-html/Web-HTML-Reference-Elements-link--3d96bb0983.md) element.
- `navigation`
  - : If the request was initiated by a navigation request.
- `object`
  - : If the request was initiated by an [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md) element.
- `ping`
  - : If the request was initiated by an [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element's `ping`.
- `script`
  - : If the request was initiated by a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
- `track`
  - : If the request was initiated by a [track](../web-html/Web-HTML-Reference-Elements-track--87c55428c6.md) element's `src`.
- `video`
  - : If the request was initiated by a [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) element's `poster` or `src`.
- `xmlhttprequest`
  - : If the request was initiated by an [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md).

## Examples

### Filtering resources

The `initiatorType` property can be used to get specific resource timing entries only. For example, only those that were initiated by [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.

Example using a [PerformanceObserver](Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md), which notifies of new `resource` performance entries as they are recorded in the browser's performance timeline. Use the `buffered` option to access entries from before the observer creation.

```js
const observer = new PerformanceObserver((list) => {
  const scripts = list
    .getEntries()
    .filter((entry) => entry.initiatorType === "script");
  console.log(scripts);
});

observer.observe({ type: "resource", buffered: true });
```

Example using [Performance.getEntriesByType()](Web-API-Performance-getEntriesByType--efaadc9085.md), which only shows `resource` performance entries present in the browser's performance timeline at the time you call this method:

```js
const scripts = performance
  .getEntriesByType("resource")
  .filter((entry) => entry.initiatorType === "script");
console.log(scripts);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/initiatorType)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceResourceTiming/initiatorType)
