---
title: 'MDN — console: timeEnd() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/console/timeEnd_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bae0534029c1b4fb6232f55724442d343247208aadbd6da23a4c29ab58c93be8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 235
---

# MDN — console: timeEnd() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) · [console](Web-API-console--614132cbee.md) · [console: timeLog() static method](Web-API-console-timeLog_static--3b10586ba0.md) · [console: time() static method](Web-API-console-time_static--de95e43e10.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/console/timeEnd_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/timeend_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/timeend_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.console.timeEnd_static`

## Reference text

*[worker availability: see upstream page]*

The **`console.timeEnd()`** static method stops a timer that was previously started by calling [console.time()](Web-API-console-time_static--de95e43e10.md).

See [Timers](Web-API-console--614132cbee.md) in the documentation for details and examples.

## Syntax

```js-nolint
console.timeEnd()
console.timeEnd(label)
```

### Parameters

- `label` *[optional]*
  - : A string representing the name of the timer to stop. Once stopped, the elapsed time is automatically displayed in the console along with an indicator that the time has ended. If omitted, the label "default" is used.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Developer tools may also include the interval between `console.time()` and `console.timeEnd()` in a performance recording. This profiling behavior is separate from the console output and is not specified by the Console API. For standard timing entries accessible to JavaScript, use [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) and [performance.measure()](Web-API-Performance-measure--e52eee52b7.md).

## Examples

```js
console.time("answer time");
alert("Click to continue");
console.timeLog("answer time");
alert("Do a bunch of other stuff…");
console.timeEnd("answer time");
```

The output from the example above shows the time taken by the user to dismiss the first alert box, followed by the cumulative time it took for the user to dismiss both alerts:

[Source image: Timer output in Firefox console](https://developer.mozilla.org/en-US/docs/Web/API/console/timeEnd_static/timer_output.png)

Notice that the timer's name is displayed when the timer value is logged using `console.timeLog()` and again when it's stopped. In addition, the call to `console.timeEnd()` has the additional information, "timer ended" to make it obvious that the timer is no
longer tracking time.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/timeEnd_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/timeEnd_static)

## See also

- See [console.timeLog()](Web-API-console-timeLog_static--3b10586ba0.md) for additional examples
- [console.time()](Web-API-console-time_static--de95e43e10.md)
- [console.timeStamp()](https://developer.mozilla.org/en-US/docs/Web/API/console/timeStamp_static)
- [performance.mark()](Web-API-Performance-mark--6bdae5f863.md)
- [performance.measure()](Web-API-Performance-measure--e52eee52b7.md)
- [Microsoft Edge's documentation for `console.timeEnd()`](https://learn.microsoft.com/en-us/microsoft-edge/devtools/console/api#timeend)
- [Node.js documentation for `console.timeEnd()`](https://nodejs.org/docs/latest/api/console.html#consoletimeendlabel)
- [Google Chrome's documentation for `console.timeEnd()`](https://developer.chrome.com/docs/devtools/console/api/#timeend)
