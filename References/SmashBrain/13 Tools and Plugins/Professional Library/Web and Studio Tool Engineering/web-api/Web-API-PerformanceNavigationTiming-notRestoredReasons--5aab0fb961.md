---
title: 'MDN — PerformanceNavigationTiming: notRestoredReasons property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/notRestoredReasons
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5ae293db1beb10660077db5f5c6cf91f9b9105f8d3c489598594a18df0545b2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 310
upstream_status:
- experimental
---

# MDN — PerformanceNavigationTiming: notRestoredReasons property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md) · [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) · [Performance: getEntriesByType() method](Web-API-Performance-getEntriesByType--efaadc9085.md) · [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) · [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md) · [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/notRestoredReasons) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/notrestoredreasons/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/performancenavigationtiming/notrestoredreasons/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.PerformanceNavigationTiming.notRestoredReasons`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/notRestoredReasons)

The **`notRestoredReasons`** read-only property of the [PerformanceNavigationTiming](Web-API-PerformanceNavigationTiming--8894a90058.md) interface returns a [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) object providing report data on [the reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md) why the current document was blocked from using the back/forward cache ([bfcache](../glossary/Glossary-bfcache--a2bd9f1ffa.md)) on navigation.

## Value

When the associated `PerformanceNavigationTiming` object represents a history navigation, `notRestoredReasons` returns a [NotRestoredReasons](Web-API-NotRestoredReasons--018fb8afcf.md) object.

When the `PerformanceNavigationTiming` object does not represent a history navigation, `notRestoredReasons` will return `null`. This is useful to determine whether bfcache is not relevant to a particular navigation (as opposed to `notRestoredReasons` not being supported, in which case it would return `undefined`).

The `notRestoredReasons` property may return `null` even when the navigation type is reported as back/forward. The circumstances under which this happens include:

- Duplicating a back/forward navigation in a new tab. In such cases, some browsers copy the navigation type from the original tab, but as these are not actually back/forward navigations, `notRestoredReasons` returns `null`.
- Restoring a back/forward navigation tab after a browser restart. Since the bfcache stores fully loaded pages including DOM and JavaScript heap, developers cannot make bfcache survive a full restart. The property therefore returns `null` because there was no bfcache entry to block restoration in the first place.

## Examples

[`PerformanceNavigationTiming`](Web-API-PerformanceNavigationTiming--8894a90058.md) data can be obtained from the performance timeline using [`Performance.getEntriesByType()`](Web-API-Performance-getEntriesByType--efaadc9085.md) or [`PerformanceObserver`](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceObserver).

For example, you could invoke the following function to return all `PerformanceNavigationTiming` objects currently present in the performance timeline and log their `notRestoredReasons`:

```js
function returnNRR() {
  const navEntries = performance.getEntriesByType("navigation");
  for (let i = 0; i < navEntries.length; i++) {
    console.log(`Navigation entry ${i}`);
    let navEntry = navEntries[i];
    console.log(navEntry.notRestoredReasons);
  }
}
```

The `PerformanceNavigationTiming.notRestoredReasons` property returns an object with the following structure, which provides reasons why the current document was blocked from using the bfcache. In this example the top-level frame has no embedded child `<iframe>`s:

```json
{
  "children": [],
  "id": null,
  "name": null,
  "reasons": [{ "reason": "unload-listener" }],
  "src": "",
  "url": "example.com"
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/notRestoredReasons)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PerformanceNavigationTiming/notRestoredReasons)

## See also

- [Monitoring bfcache blocking reasons](Web-API-Performance_API-Monitoring_bfcache_blocking_reasons--83360e1046.md)
- [PerformanceResourceTiming](Web-API-PerformanceResourceTiming--638db8f563.md)
