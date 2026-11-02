---
title: MDN — ContentIndexEvent
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58738aa45f35b5dd3997389f081f8acca6bae29e5419498cf745b93cdd5e0272
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
upstream_status:
- experimental
---

# MDN — ContentIndexEvent

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content Index API](Web-API-Content_Index_API--1d1f0d81f4.md) · [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [ServiceWorkerGlobalScope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) · [Service Worker API](Web-API-Service_Worker_API--dd1581f80f.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindexevent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/contentindexevent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.ContentIndexEvent`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent)*[worker availability: see upstream page]*

The **`ContentIndexEvent`** interface of the [content index](Web-API-Content_Index_API--1d1f0d81f4.md) defines the object used to represent the [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event.

This event is sent to the [global scope](Web-API-ServiceWorkerGlobalScope--0c19e75bbd.md) of a [ServiceWorker](Web-API-ServiceWorker--f41532192a.md). It contains the id of the indexed content to be removed.

The [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event is only fired when the deletion happens due to interaction with the browser's built-in user interface. It is not fired when the [ContentIndex.delete](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndex/delete) method is called.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent)

## Constructor

- [ContentIndexEvent()](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent/ContentIndexEvent) *[experimental]*
  - : Creates and returns a new `ContentIndexEvent` object whose type and other options are configured as specified.

## Instance properties

_In addition to the properties listed below, this interface inherits the properties of its parent interface, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

- [id](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent/id) *[read-only]* *[experimental]*
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) which identifies the deleted content index via it's `id`.

## Instance methods

_While `ContentIndexEvent` offers no methods of its own, it inherits any specified by its parent interface, [ExtendableEvent](Web-API-ExtendableEvent--b4c2dd5e83.md)._

## Examples

This example shows the [service worker](Web-API-ServiceWorker--f41532192a.md) script listening for the [contentdelete](https://developer.mozilla.org/en-US/docs/Web/API/ServiceWorkerGlobalScope/contentdelete_event) event and logs the removed content index id.

```js
self.addEventListener("contentdelete", (event) => {
  console.log(event.id);

  // logs content index id, which can then be used to determine what content to delete from your cache
});
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ContentIndexEvent)

## See also

- [An introductory article on the Content Index API](https://developer.chrome.com/docs/capabilities/web-apis/content-indexing-api)
- [Service Worker API, along with information about Cache and CacheStorage](Web-API-Service_Worker_API--dd1581f80f.md)
