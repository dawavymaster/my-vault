---
title: MDN — CrashReportContext
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3be4f52bd3baebbbf8003be30e6f45714662814107ae570f8bb1a9b1c85ca58b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 577
upstream_status:
- experimental
---

# MDN — CrashReportContext

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CrashReport](Web-API-CrashReport--677af37428.md) · [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md) · [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) · [Web Storage API](Web-API-Web_Storage_API--76be8558d5.md) · [Reporting-Endpoints header](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crashreportcontext/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/crashreportcontext/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CrashReportContext`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext)

The `CrashReportContext` interface of the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md) provides methods enabling arbitrary data to be recorded for the current top-level browsing context, which is then added to a [CrashReport](Web-API-CrashReport--677af37428.md) and sent to a reporting endpoint when a browser crash occurs.

The `CrashReportContext` object for a particular browsing context is accessed via the [Window.crashReport](https://developer.mozilla.org/en-US/docs/Web/API/Window/crashReport) property.

## Instance methods

- [CrashReportContext.delete()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/delete) *[experimental]*
  - : Deletes a previously-stored key-value pair.
- [CrashReportContext.initialize()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/initialize) *[experimental]*
  - : Initializes a portion of memory to be used for storing crash report data specified by [set()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/set). This must be called before any other method is invoked on the object.
- [CrashReportContext.set()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/set) *[experimental]*
  - : Stores a key-value pair in the memory initialized by [initialize()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/initialize).

## Description

Crash reports containing arbitrary information can be sent to a server endpoint using the [Reporting API](Web-API-Reporting_API--f9fe17ef41.md).
This is useful because we can store detailed diagnostic information throughout the lifetime of an application and use the reports to debug crashes more effectively.

The information is stored in a special key-value store, which is similar to [Web Storage](Web-API-Web_Storage_API--76be8558d5.md) except that its scope is restricted to the current top-level origin, and it doesn't have a getter method available. It allows document-specific state information to be recorded and deleted. The top-level document will record diagnostic information relating to it and any embedded documents, and send any related crash reports.

To use this API, a document first needs to call [window.crashReport.initialize()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/initialize), which takes as an argument a number specifying the maximum number of bytes that can be recorded in the key-value store by each individual [window.crashReport.set()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/set) call. Values are then recorded using `set()`, and deleted using [window.crashReport.delete()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/delete).

When the browser crashes, the information stored in the key-value store is added to a [CrashReport](Web-API-CrashReport--677af37428.md) and sent to the [default reporting server endpoint](../web-http/Web-HTTP-Reference-Headers-Reporting-Endpoints--a10bf6f097.md).

> [!NOTE]
> It is not possible to retrieve [CrashReport](Web-API-CrashReport--677af37428.md)s using a [ReportingObserver](Web-API-ReportingObserver--8ef4273e0e.md).

## Examples

### Recording data in a crash report

To start using crash reporting, A web application has to call [window.crashReport.initialize()](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext/initialize), specifying a maximum number of bytes that can be stored in the key-value store per `set()` call. Here we initialize the store with one kilobyte of storage space:

```js
window.crashReport.initialize(1024).then(() => {
  init();
});
```

Once the promise resolves, there are a couple of common strategies that can be adopted in subsequent code. For example, we could set a key-value pair that stores input data for a complex operation that might cause it to crash, then try running the operation with those inputs. If the browser crashes, the resulting [CrashReport](Web-API-CrashReport--677af37428.md) will contain that data. If it doesn't crash, we can delete that key-value pair as it isn't relevant at this current time.

```js
const arg1 = "a";
const arg2 = "b";
window.crashReport.set("complex-operation-input", `${arg1}_${arg2}`);
complexOperationThatMightCrash(arg1, arg2);
window.crashReport.delete("complex-operation-input");
```

Because crash storage data is accessible among all same-origin documents under a traversable navigable, you might wish to prefix keys for certain common operations that multiple documents may perform at the same time. For example, imagine a common [fetch()](https://developer.mozilla.org/en-US/docs/Web/API/fetch) operation is invoked in several different documents at different times, and certain conditions result in the operation causing a crash.

To help identify where the `fetch()` was called at the time of a crash, we can adopt a prefixing strategy:

```js
async function fetchURL(url) {
  const prefix = `[top-level=${self === window.top}]`;
  window.crashReport.set(`${prefix}-fetching`, url);
  const response = await fetch(url);
  window.crashReport.delete(`${prefix}-fetching`, url);
}
```

This also prevents key-value pairs that identify the same issue occurring at different times or places from overwriting one another. In this case, we differentiate crash report data set in the top-level document versus data set in embedded documents.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CrashReportContext)

## See also

- [Reporting API](Web-API-Reporting_API--f9fe17ef41.md)
