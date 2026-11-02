---
title: MDN — WorkerLocation
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 30801abe6357b49810276382a4028a1d913929503ac5e6745c2d911fb9949238
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — WorkerLocation

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [URL](Web-API-URL--0c7990c7b3.md) · [URL: origin property](Web-API-URL-origin--416bc30485.md) · [URL: pathname property](Web-API-URL-pathname--dde869973e.md) · [URL: search property](Web-API-URL-search--df33e1060c.md) · [Using Web Workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md) · [Worker](Web-API-Worker--631c914a06.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerlocation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerlocation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.WorkerLocation`

## Reference text

*[worker availability: see upstream page]*

The **`WorkerLocation`** interface defines the absolute location of the script executed by the [Worker](Web-API-Worker--631c914a06.md). Such an object is initialized for each worker and is available via the [WorkerGlobalScope.location](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/location) property obtained by calling `self.location`.

This interface is only visible from inside a JavaScript script executed in the context of a Web worker.

## Instance properties

- [WorkerLocation.href](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/href) *[read-only]*
  - : Returns a string containing the serialized [URL](Web-API-URL--0c7990c7b3.md) for the worker's location.
- [WorkerLocation.protocol](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/protocol) *[read-only]*
  - : Returns the [protocol](https://developer.mozilla.org/en-US/docs/Web/API/URL/protocol) part of the worker's location.
- [WorkerLocation.host](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/host) *[read-only]*
  - : Returns the [host](https://developer.mozilla.org/en-US/docs/Web/API/URL/host) part of the worker's location.
- [WorkerLocation.hostname](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/hostname) *[read-only]*
  - : Returns the [hostname](https://developer.mozilla.org/en-US/docs/Web/API/URL/hostname) part of the worker's location.
- [WorkerLocation.origin](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/origin) *[read-only]*
  - : Returns the worker's [origin](Web-API-URL-origin--416bc30485.md).
- [WorkerLocation.port](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/port) *[read-only]*
  - : Returns the [port](https://developer.mozilla.org/en-US/docs/Web/API/URL/port) part of the worker's location.
- [WorkerLocation.pathname](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/pathname) *[read-only]*
  - : Returns the [pathname](Web-API-URL-pathname--dde869973e.md) part of the worker's location.
- [WorkerLocation.search](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/search) *[read-only]*
  - : Returns the [search](Web-API-URL-search--df33e1060c.md) part of the worker's location.
- [WorkerLocation.hash](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/hash) *[read-only]*
  - : Returns the [hash](https://developer.mozilla.org/en-US/docs/Web/API/URL/hash) part of the worker's location.

## Instance methods

- [WorkerLocation.toString()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/toString)
  - : Returns a string containing the serialized [URL](Web-API-URL--0c7990c7b3.md) for the worker's location. It is a synonym for [WorkerLocation.href](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation/href).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerLocation)

## See also

- Other Worker-related interfaces: [Worker](Web-API-Worker--631c914a06.md), [WorkerNavigator](Web-API-WorkerNavigator--25bfc519f1.md), and [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md)
- [Using web workers](Web-API-Web_Workers_API-Using_web_workers--47f962bdea.md)
