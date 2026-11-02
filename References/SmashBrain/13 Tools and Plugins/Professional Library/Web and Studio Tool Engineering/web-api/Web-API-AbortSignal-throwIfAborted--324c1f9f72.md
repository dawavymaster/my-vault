---
title: 'MDN — AbortSignal: throwIfAborted() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/throwIfAborted
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5b693625bd60c07ad82d3cd89114f05295e59270968039a351ffddfa660940b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 191
---

# MDN — AbortSignal: throwIfAborted() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/throwIfAborted) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/throwifaborted/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/throwifaborted/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.AbortSignal.throwIfAborted`

## Reference text

*[worker availability: see upstream page]*

The **`throwIfAborted()`** method throws the signal's abort [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) if the signal has been aborted; otherwise it does nothing.

An API that needs to support aborting can accept an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) object and use `throwIfAborted()` to test and throw when the [`abort`](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/abort_event) event is signaled.

This method can also be used to abort operations at particular points in code, rather than passing to functions that take a signal.

## Syntax

```js-nolint
throwIfAborted()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Examples

The examples below come from the specification.

### Aborting a polling operation

This example demonstrates how you can use `throwIfAborted()` to abort a polling operation.

Consider an asynchronous `waitForCondition()` function that is called with another asynchronous function `func`, a target value `targetValue`, and an `AbortSignal`.
The method compares the result of `func` with `targetValue` in a loop, returning when they match.

```js
async function waitForCondition(func, targetValue, { signal } = {}) {
  while (true) {
    signal?.throwIfAborted();

    const result = await func();
    if (result === targetValue) {
      return;
    }
  }
}
```

On each iteration of the loop, we use `throwIfAborted()` to throw the signal's `reason` if the operation has been aborted (and otherwise do nothing).
If the signal is aborted, this will cause the `waitForCondition()` promise to be rejected.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/throwIfAborted)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/throwIfAborted)

## See also

- [Fetch API](Web-API-Fetch_API--d5bc7c93f8.md)
