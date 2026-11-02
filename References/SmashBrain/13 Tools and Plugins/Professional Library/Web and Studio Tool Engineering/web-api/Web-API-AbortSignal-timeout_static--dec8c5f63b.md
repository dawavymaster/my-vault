---
title: 'MDN — AbortSignal: timeout() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cabecf0ef36965a17c1261475a3ffcbe0bd132088b8f2701c4cfcd52ebe905dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 285
---

# MDN — AbortSignal: timeout() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AbortSignal: any() static method](Web-API-AbortSignal-any_static--f32b0510c6.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Window: setTimeout() method](Web-API-Window-setTimeout--cb825d9220.md) · [Number.MAX_SAFE_INTEGER](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/timeout_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/timeout_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.AbortSignal.timeout_static`

## Reference text

*[worker availability: see upstream page]*

The **`AbortSignal.timeout()`** static method returns an [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that will automatically abort after a specified time.

The signal aborts with a `TimeoutError` [DOMException](Web-API-DOMException--e2b088cb9e.md) on timeout.

The timeout is based on active rather than elapsed time, and will effectively be paused if the code is running in a suspended worker, or while the document is in a back-forward cache ("[bfcache](https://web.dev/articles/bfcache)").

To combine multiple signals, you can use [AbortSignal.any()](Web-API-AbortSignal-any_static--f32b0510c6.md), for example, to directly abort a download using either a timeout signal or by calling [AbortController.abort()](https://developer.mozilla.org/en-US/docs/Web/API/AbortController/abort).

## Syntax

```js-nolint
AbortSignal.timeout(time)
```

### Parameters

- `time`
  - : The "active" time in milliseconds before the returned [AbortSignal](Web-API-AbortSignal--c81bb27051.md) will abort.
    The value must be within range of 0 and [Number.MAX_SAFE_INTEGER](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md).

### Return value

An [AbortSignal](Web-API-AbortSignal--c81bb27051.md).

The signal will abort with its [AbortSignal.reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) property set to a `TimeoutError` [DOMException](Web-API-DOMException--e2b088cb9e.md) on timeout.

## Description

`AbortSignal.timeout()` does not provide a way to cancel its timeout. Finishing the operation early, or aborting another signal combined with it through [AbortSignal.any()](Web-API-AbortSignal-any_static--f32b0510c6.md), does not cancel the timeout.

While the timeout is pending, the signal is kept alive if it has `abort` event listeners. [Remove listeners](Web-API-AbortSignal--c81bb27051.md) added by your code when they are no longer needed, rather than waiting for the timeout to expire. Creating long timeouts with listeners can prevent garbage collection even after application code drops its references to the signal.

The `AbortSignal` becoming unreachable is not guaranteed to cancel the timeout. If resources are constrained and you want to definitively cancel timeouts early, use an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController) with [setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) instead, and call [clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearTimeout) when the operation finishes.

## Examples

Below is an example showing a fetch operation that will timeout if unsuccessful after 5 seconds.
Note that this may also fail if the method is not supported, if a browser "stop" button is pressed, or for another reason.

```js
const url = "https://path_to_large_file.mp4";

try {
  const res = await fetch(url, { signal: AbortSignal.timeout(5000) });
  const result = await res.blob();
  // …
} catch (err) {
  if (err.name === "TimeoutError") {
    // This exception is from the abort signal
    console.error("Timeout: It took more than 5 seconds to get the result!");
  } else if (err.name === "AbortError") {
    // This exception is from the fetch itself
    console.error(
      "Fetch aborted by user action (browser stop button, closing tab, etc.",
    );
  } else if (err.name === "TypeError") {
    console.error("AbortSignal.timeout() method is not supported");
  } else {
    // A network error, or some other problem.
    console.error(`Error: type: ${err.name}, message: ${err.message}`);
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/timeout_static)
