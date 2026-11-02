---
title: 'MDN — PeriodicSyncManager: register() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/register
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ed7fa04c016557a33374a9806f7c084f8eb262ad9227a5a6feb3e9ddeb818b79
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 159
upstream_status:
- experimental
---

# MDN — PeriodicSyncManager: register() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) · [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) · [Web Periodic Background Synchronization API](Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md) · [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/register) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncmanager/register/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/periodicsyncmanager/register/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.PeriodicSyncManager.register`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/register)*[worker availability: see upstream page]*

The **`register()`** method of the
[PeriodicSyncManager](Web-API-PeriodicSyncManager--39a504b4a1.md) interface registers a periodic sync request with the
browser with the specified tag and options. It returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that
resolves when the registration completes.

The method requires the `periodic-background-sync` permission; see the API's [security considerations](Web-API-Web_Periodic_Background_Synchronization_API--cad0544066.md) for details.

## Syntax

```js-nolint
register(tag, options)
```

### Parameters

- `tag`
  - : A unique [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) identifier.
- `options` *[optional]*
  - : An [Object](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) containing the following optional data:
    - `minInterval`
      - : The minimum interval time, in milliseconds, at which
        the periodic sync should occur.

### Return value

Returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if there is no active [ServiceWorker](Web-API-ServiceWorker--f41532192a.md) present.
- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the `periodic-background-sync` permission is not granted.
- `InvalidAccessError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the active window is not the main window (not of `auxiliary` or `top-level` type).

## Examples

The following asynchronous function registers a periodic background sync at a minimum
interval of one day from a browsing context:

```js
async function registerPeriodicNewsCheck() {
  const registration = await navigator.serviceWorker.ready;
  try {
    await registration.periodicSync.register("fetch-news", {
      minInterval: 24 * 60 * 60 * 1000,
    });
  } catch {
    console.log("Periodic Sync could not be registered!");
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/register)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/PeriodicSyncManager/register)

## See also

- [Richer offline experiences with the Periodic Background Sync API](https://developer.chrome.com/docs/capabilities/periodic-background-sync)
