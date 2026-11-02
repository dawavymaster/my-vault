---
title: 'MDN — AbortSignal: any() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/any_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5f0786f07b8b7125a8ca06b17ffc6be8fa4b2133336700d263b3bfb17d42057b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 281
---

# MDN — AbortSignal: any() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AbortSignal: timeout() static method](Web-API-AbortSignal-timeout_static--dec8c5f63b.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Iteration protocols](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/any_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/any_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/abortsignal/any_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.AbortSignal.any_static`

## Reference text

*[worker availability: see upstream page]*

The **`AbortSignal.any()`** static method takes an iterable of abort signals and returns an [AbortSignal](Web-API-AbortSignal--c81bb27051.md). The returned abort signal is aborted when any of the input iterable abort signals are aborted. The [abort reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) will be set to the reason of the first signal that is aborted. If any of the given abort signals are already aborted then so will be the returned [AbortSignal](Web-API-AbortSignal--c81bb27051.md).

## Syntax

```js-nolint
AbortSignal.any(iterable)
```

### Parameters

- `iterable`
  - : An [iterable](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (such as an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)) of abort signals.

### Return value

An [AbortSignal](Web-API-AbortSignal--c81bb27051.md) that is:

- **Already aborted**, if any of the abort signals given is already aborted. The returned [AbortSignal](Web-API-AbortSignal--c81bb27051.md)'s reason will be already set to the [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) of the first abort signal that was already aborted.
- **Asynchronously aborted**, when any abort signal in `iterable` aborts. The [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) will be set to the reason of the first abort signal that is aborted.

## Description

`AbortSignal.any()` does not provide a method to unsubscribe the returned signal from its input signals. Aborting the returned signal does not abort the other input signals or cancel their timeouts.

Internally, the combined signal and its source signals are linked through weak references. The combined signals aren't inherently blocked from garbage collection while the input signals remain active. However, a non-aborted combined signal is kept alive while it still has source signals and either registered `abort` event listeners or internal abort steps registered by an API.

If your code adds `abort` listeners to the combined signal, [remove them when the operation finishes](Web-API-AbortSignal--c81bb27051.md), just as you would for any other `AbortSignal`.

## Examples

### Using `AbortSignal.any()`

This example demonstrates combining both a signal from an [AbortController](https://developer.mozilla.org/en-US/docs/Web/API/AbortController), and a timeout signal from [AbortSignal.timeout](Web-API-AbortSignal-timeout_static--dec8c5f63b.md).

```js
const cancelDownloadButton = document.getElementById("cancelDownloadButton");

const userCancelController = new AbortController();

cancelDownloadButton.addEventListener("click", () => {
  userCancelController.abort();
});

// Timeout after 5 minutes
const timeoutSignal = AbortSignal.timeout(1_000 * 60 * 5);

// This signal will abort when either the user clicks the cancel button or 5 minutes is up
// whichever is sooner
const combinedSignal = AbortSignal.any([
  userCancelController.signal,
  timeoutSignal,
]);

try {
  const res = await fetch(someUrlToDownload, {
    // Stop the fetch when any of the signals aborts
    signal: combinedSignal,
  });
  const body = await res.blob();
  // Do something with downloaded content:
  // …
} catch (e) {
  if (e.name === "AbortError") {
    // Canceled by the user
  } else if (e.name === "TimeoutError") {
    // Show user that download timed out
  } else {
    // Other error, e.g. network error
  }
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/any_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/any_static)
