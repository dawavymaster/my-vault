---
title: 'MDN — InteractionContentfulPaint: largestContentfulPaint property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/largestContentfulPaint
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a161549e1f3b2f167b0f53abb801e07c3038fbb7a59d3eea59e76e87acdb6f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
upstream_status:
- experimental
---

# MDN — InteractionContentfulPaint: largestContentfulPaint property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) · [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) · [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/largestContentfulPaint) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interactioncontentfulpaint/largestcontentfulpaint/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/interactioncontentfulpaint/largestcontentfulpaint/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.InteractionContentfulPaint.largestContentfulPaint`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/largestContentfulPaint)

The **`largestContentfulPaint`** read-only property of the [PerformanceSoftNavigation](Web-API-PerformanceSoftNavigation--5894b4f55d.md) interface returns the current largest [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) relevant to this soft navigation.

This can remain the same between two `InteractionContentfulPaint` entries for the same interaction if a new contentful paint is smaller than the current largest contentful paint for that interaction. When using this API to measure [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) for soft navigations you may only be interested in the largest paint.

Note that, in current implementations, `InteractionContentfulPaint` is scoped to increasing paint sizes, so it can be used to measure [Largest Contentful Paint (LCP)](https://developer.mozilla.org/en-US/docs/Glossary/Largest%20Contentful%20Paint) for [Soft Navigations](https://developer.mozilla.org/en-US/docs/Glossary/Soft%20Navigation); the `largestContentfulPaint` value should change each time. However, the API has been designed to allow for all paints relevant to an interaction to be emitted, so this is liable to change.

## Value

A [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) object representing the largest contentful paint (LCP) for this interaction contentful paint.

## Examples

### Logging the largest contentful paint of `InteractionContentfulPaint`

In this example, calling `entry.largestContentfulPaint` returns a [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md) object.

```js
const observer = new PerformanceObserver((list) => {
  for (const entry of list.getEntries()) {
    console.log(
      "Interaction Contentful Paint:",
      entry.startTime,
      entry.largestContentfulPaint,
    );
  }
});
observer.observe({ type: "interaction-contentful-paint", buffered: true });
```

To get a JSON string, you can use [`JSON.stringify(entry)`](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) directly; it will call `toJSON()` automatically.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/largestContentfulPaint)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/InteractionContentfulPaint/largestContentfulPaint)

## See also

- [LargestContentfulPaint](Web-API-LargestContentfulPaint--3756950ba6.md)
