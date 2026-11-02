---
title: 'MDN — Window: requestIdleCallback() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0845eca9824e7ddeaf459fa312c6775476e6febaac0acc88eb0fa3bc7ba07750
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 288
---

# MDN — Window: requestIdleCallback() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md) · [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) · [Window: requestAnimationFrame() method](Web-API-Window-requestAnimationFrame--4318688d87.md) · [Window: setInterval() method](Web-API-Window-setInterval--cb337cff91.md) · [Window: setTimeout() method](Web-API-Window-setTimeout--cb825d9220.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/requestidlecallback/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/requestidlecallback/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.requestIdleCallback`

## Reference text

The **`window.requestIdleCallback()`** method queues a function
to be called during a browser's idle periods. This enables developers to perform
background and low priority work on the main thread, without impacting
latency-critical events such as animation and input response. Functions are generally
called in first-in-first-out order; however, callbacks which have a `timeout`
specified may be called out-of-order if necessary in order to run them before the
timeout elapses.

You can call `requestIdleCallback()` within an idle callback function to
schedule another callback to take place no sooner than the next pass through the event
loop.

> [!NOTE]
> A `timeout` option is strongly recommended for required work,
> as otherwise it's possible multiple seconds will elapse before the callback is fired.

## Syntax

```js-nolint
requestIdleCallback(callback)
requestIdleCallback(callback, options)
```

### Parameters

- `callback`
  - : A reference to a function that should be called in the near future, when the event
    loop is idle. The callback function is passed an [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md) object
    describing the amount of time available and whether or not the callback has been run
    because the timeout period expired.
- `options` *[optional]*
  - : Contains optional configuration parameters. Currently only one property is defined:
    - `timeout`
      - : If the number of milliseconds represented by this parameter has elapsed and the callback has not already been called, then a task to execute the callback is queued in the event loop (even if doing so risks causing a negative performance impact). `timeout` must be a positive value or it is ignored.

### Return value

An ID which can be used to cancel the callback by passing it into the
[window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/window/cancelIdleCallback) method.

## Examples

See our [complete example](Web-API-Background_Tasks_API--26ba2d1355.md)
in the article [Cooperative Scheduling of Background Tasks API](Web-API-Background_Tasks_API--26ba2d1355.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestIdleCallback)

## See also

- [Window.cancelIdleCallback()](https://developer.mozilla.org/en-US/docs/Web/API/Window/cancelIdleCallback)
- [IdleDeadline](Web-API-IdleDeadline--91c8e2c51b.md)
- [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md)
- [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md)
- [Window.requestAnimationFrame()](Web-API-Window-requestAnimationFrame--4318688d87.md)
