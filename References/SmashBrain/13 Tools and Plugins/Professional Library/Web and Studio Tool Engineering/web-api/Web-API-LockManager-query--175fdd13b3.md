---
title: 'MDN — LockManager: query() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d0af1c1d2ad6289753636b4b3c0fd1ff8730122ddf1d27d9ce210fa7875046bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — LockManager: query() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [LockManager: request() method](Web-API-LockManager-request--79c0370aca.md) · [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/lockmanager/query/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/lockmanager/query/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.LockManager.query`

## Reference text

*[secure context required]* *[worker availability: see upstream page]*

The **`query()`** method of the [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) interface returns a [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing information about held and pending locks.

## Syntax

```js-nolint
query()
```

### Parameters

None.

### Return value

A [Promise](../web-javascript/Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves with an object containing a snapshot of the [LockManager](https://developer.mozilla.org/en-US/docs/Web/API/LockManager) state.
The object has the following properties:

- `held`
  - : An array of `LockInfo` objects for held locks.
- `pending`
  - : An array of `LockInfo` objects for pending lock requests.

The `LockInfo` object can have the following properties:

- `name`
  - : The name passed to [LockManager.request()](Web-API-LockManager-request--79c0370aca.md) when the lock was requested.
- `mode`
  - : The access mode passed to [LockManager.request()](Web-API-LockManager-request--79c0370aca.md) when the lock was requested. The mode is either `"exclusive"` or `"shared"`.
- `clientId`
  - : The unique identity of the context where [LockManager.request()](Web-API-LockManager-request--79c0370aca.md) is called. This is the same value as [Client.id](https://developer.mozilla.org/en-US/docs/Web/API/Client/id).

### Exceptions

This method may return a promise rejected with a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `InvalidStateError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if the environments document is not fully active.
- `SecurityError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if a lock manager cannot be obtained for the current environment.

## Examples

```js
const state = await navigator.locks.query();
for (const lock of state.held) {
  console.log(`held lock: name ${lock.name}, mode ${lock.mode}`);
}
for (const request of state.pending) {
  console.log(`requested lock: name ${request.name}, mode ${request.mode}`);
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/LockManager/query)
