---
title: 'MDN — PerformanceSoftNavigation: getLargestInteractionContentfulPaint() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/getLargestInteractionContentfulPaint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c37f9b26ea3b37ddf7fc426f7d0867b707f92d30d4f9d6cc76dc2e8fdb509269
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 204
upstream_status:
- experimental
---

# MDN — PerformanceSoftNavigation: getLargestInteractionContentfulPaint() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) · [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/getLargestInteractionContentfulPaint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancesoftnavigation/getlargestinteractioncontentfulpaint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancesoftnavigation/getlargestinteractioncontentfulpaint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PerformanceSoftNavigation.getLargestInteractionContentfulPaint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/getLargestInteractionContentfulPaint)

The **`getLargestInteractionContentfulPaint()`** method of the [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) interface returns the current largest [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) relevant to this soft navigation.

Some [Single Page Applications (SPAs)](https://developer.mozilla.org/en-US/docs/Glossary/SPA) may paint first and update the URL afterwards. Despite this, developers will want to include these paints when measuring [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20contentful%20paint) for [soft navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20navigation). Because interaction with any paints could also lead to a URL update and thus a soft navigation at any point in the future, this could be difficult to measure without potentially saving a temporary reference to every interaction's LCP, should it be needed.

The `getLargestInteractionContentfulPaint()` method avoids developers having to do that by providing a means to get the latest, largest `InteractionContentfulPaint` for the soft navigation.

It is defined as a method rather than a static property because it returns the latest, largest entry, and therefore may return different results over time if increasing `InteractionContentfulPaint` entries are recorded after the soft navigation.

## Syntax

```js-nolint
getLargestInteractionContentfulPaint()
```

### Parameters

None.

### Return value

A [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md) object representing the largest `InteractionContentfulPaint` for this soft navigation.

## Examples

### Using the `getLargestInteractionContentfulPaint` method

In this example, calling `entry.getLargestInteractionContentfulPaint()` returns a JSON representation of the `LargestContentfulPaint` object.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    console.log(
      "Soft Nav:",
      entry.startTime,
      entry.getLargestInteractionContentfulPaint(),
    );
  }
});
observer.observe({ type: "soft-navigation", buffered: true });
```

To get a JSON string, you can use [`JSON.stringify(entry)`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) directly; it will call `toJSON()` automatically.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/getLargestInteractionContentfulPaint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceSoftNavigation/getLargestInteractionContentfulPaint)

## See also

- [InteractionContentfulPaint](Web-API-InteractionContentfulPaint--3fbf1373f1.md)
