---
title: MDN — XMLHttpRequestEventTarget
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 71d0e5c464035026293abb75a3299a4849593ee7d63754d648b045c820fd5c60
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 162
---

# MDN — XMLHttpRequestEventTarget

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequesteventtarget/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/xmlhttprequesteventtarget/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.XMLHttpRequestEventTarget`

## Reference text

*[worker availability: see upstream page]*

`XMLHttpRequestEventTarget` is the interface that describes the event handlers shared on [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) and [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload).

You don't use `XMLHttpRequestEventTarget` directly; instead you interact with the sub classes.

## Events

The following events are made available to [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md) and [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload):

- [abort](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/abort_event)
  - : Fired when a request has been aborted, for example because the program called [XMLHttpRequest.abort()](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequest/abort).
    Also available via the `onabort` event handler property.
- [error](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/error_event)
  - : Fired when the request encountered an error.
    Also available via the `onerror` event handler property.
- [load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event)
  - : Fired when a request transaction completes successfully.
    Also available via the `onload` event handler property.
- [loadend](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/loadend_event)
  - : Fired when a request has completed, whether successfully (after [load](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/load_event)) or unsuccessfully (after [abort](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/abort_event) or [error](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/error_event)).
    Also available via the `onloadend` event handler property.
- [loadstart](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/loadstart_event)
  - : Fired when a request has started to load data.
    Also available via the `onloadstart` event handler property.
- [progress](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/progress_event)
  - : Fired periodically when a request receives more data.
    Also available via the `onprogress` event handler property.
- [timeout](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget/timeout_event)
  - : Fired when progress is terminated due to preset time expiring.
    Also available via the `ontimeout` event handler property.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestEventTarget)

## See also

- [XMLHttpRequest](Web-API-XMLHttpRequest--5aa22a9d3f.md)
- [XMLHttpRequestUpload](https://developer.mozilla.org/en-US/docs/Web/API/XMLHttpRequestUpload)
