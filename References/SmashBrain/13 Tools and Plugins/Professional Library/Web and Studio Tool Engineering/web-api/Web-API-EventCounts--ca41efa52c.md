---
title: MDN — EventCounts
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/EventCounts
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6ebad2b4a73b7144f944c2ef3a4182cc183491a92b0e46722fb256a5ea2f844f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 166
---

# MDN — EventCounts

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md) · [Performance APIs](Web-API-Performance_API--59b9cc3174.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/EventCounts) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventcounts/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/eventcounts/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.EventCounts`

## Reference text

The **`EventCounts`** interface of the [Performance API](Web-API-Performance_API--59b9cc3174.md) provides the number of events that have been dispatched for each event type.

An `EventCounts` instance is a read-only [`Map`-like object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), in which each key is the name string for an event type, and the corresponding value is an integer indicating the number of events that have been dispatched for that event type.

## Constructor

This interface has no constructor. You typically get an instance of this object using the [performance.eventCounts](https://developer.mozilla.org/en-US/docs/Web/API/performance/eventCounts) property.

## Instance properties

- `size`
  - : See [Map.prototype.size](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/size) for details.

## Instance methods

- `entries()`
  - : See [Map.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/entries) for details.
- `forEach()`
  - : See [Map.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/forEach) for details.
- `get()`
  - : See [Map.prototype.get()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/get) for details.
- `has()`
  - : See [Map.prototype.has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/has) for details.
- `keys()`
  - : See [Map.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/keys) for details.
- `values()`
  - : See [Map.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/values) for details.

## Examples

### Working with EventCount maps

Below are a few examples to get information from an `EventCounts` map. Note that the map is read-only and the `clear()`, `delete()`, and `set()` methods aren't available.

```js
for (entry of performance.eventCounts.entries()) {
  const type = entry[0];
  const count = entry[1];
}

const clickCount = performance.eventCounts.get("click");

const isExposed = performance.eventCounts.has("mousemove");
const exposedEventsCount = performance.eventCounts.size;
const exposedEventsList = [...performance.eventCounts.keys()];
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventCounts)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/EventCounts)

## See also

- [performance.eventCounts](https://developer.mozilla.org/en-US/docs/Web/API/performance/eventCounts)
- [PerformanceEventTiming](Web-API-PerformanceEventTiming--aaca32221b.md)
- [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
