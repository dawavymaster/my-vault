---
title: 'MDN — TaskSignal: any() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/any_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a4752eb8327ed4d68c4b82dd98fe555771483e636119be3bb966ee2380c4caf4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 309
---

# MDN — TaskSignal: any() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AbortSignal](Web-API-AbortSignal--c81bb27051.md) · [AbortSignal: any() static method](Web-API-AbortSignal-any_static--f32b0510c6.md) · [AbortSignal: timeout() static method](Web-API-AbortSignal-timeout_static--dec8c5f63b.md) · [Prioritized Task Scheduling API](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) · [TaskController](Web-API-TaskController--80a8fbaab8.md) · [TaskSignal](Web-API-TaskSignal--1a633fc95e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/any_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/any_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/tasksignal/any_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.TaskSignal.any_static`

## Reference text

*[worker availability: see upstream page]*

The **`TaskSignal.any()`** static method takes an iterable of [AbortSignal](Web-API-AbortSignal--c81bb27051.md) objects and returns a [TaskSignal](Web-API-TaskSignal--1a633fc95e.md). The returned task signal is aborted when any of the abort signals is aborted.

When the task signal is aborted, its [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) property will be set to the reason of the first signal that is aborted.

## Syntax

```js-nolint
TaskSignal.any(signals)
TaskSignal.any(signals, init)
```

### Parameters

- `signals`
  - : An [iterable](../web-javascript/Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) (such as an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)) of abort signals.
- `init` *[optional]*
  - : Contains optional configuration parameters. Currently only one property is defined:
    - `priority` *[optional]*
      - : One of the following:
        - A [priority](Web-API-Prioritized_Task_Scheduling_API--3ceca7ecfd.md) string which is one of `user-blocking`, `user-visible` and `background`.
        - A [TaskSignal](Web-API-TaskSignal--1a633fc95e.md).

### Return value

A `TaskSignal` instance. It will be aborted when the first signal passed into `signals` is aborted. When this happens:

- Its [reason](https://developer.mozilla.org/en-US/docs/Web/API/AbortSignal/reason) property will be set to the reason of the signal that caused this signal to abort.

- Its [priority](Web-API-TaskSignal-priority--f40ce8a0ae.md) property will be determined by the `priority` parameter:
  - If the `priority` parameter was a string, it will be the value of the string.
  - If the `priority` parameter was a `TaskSignal`, it will be the value of that signal's [priority](Web-API-TaskSignal-priority--f40ce8a0ae.md).

## Description

The abort-signal cleanup considerations described for [AbortSignal.any()](Web-API-AbortSignal-any_static--f32b0510c6.md) also apply to `TaskSignal.any()`. There is no method to unsubscribe the returned signal from its input signals, and aborting it does not abort the other input signals or cancel their timeouts.

If `init.priority` is a signal with a changeable priority, the returned signal is also kept alive while it has a priority source and either `prioritychange` listeners or internal priority change steps registered by an API. Remove listeners added by your code when they are no longer needed. Aborting the signal does not remove its `prioritychange` listeners or stop it from following priority changes.

## Examples

### Using `TaskSignal.any()`

This example demonstrates combining both a signal from a [TaskController](Web-API-TaskController--80a8fbaab8.md), and a timeout signal from [TaskSignal.timeout()](Web-API-AbortSignal-timeout_static--dec8c5f63b.md).

```js
const cancelDownloadButton = document.getElementById("cancelDownloadButton");

const userCancelController = new TaskController({
  priority: "user-visible",
});

cancelDownloadButton.addEventListener("click", () => {
  userCancelController.abort();
});

// Timeout after 5 minutes
const timeoutSignal = TaskSignal.timeout(1_000 * 60 * 5);

// This signal will abort when either the user clicks the cancel button or 5 minutes is up whichever is sooner
const combinedSignal = TaskSignal.any([
  userCancelController.signal,
  timeoutSignal,
]);

try {
  const res = await fetch(someUrlToDownload, {
    // Stop the fetch when any of the
    signal: combinedSignal,
  });
  const body = await res.blob();
  // Do something with downloaded content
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

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/any_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TaskSignal/any_static)

## See also

- [AbortSignal.any()](Web-API-AbortSignal-any_static--f32b0510c6.md)
