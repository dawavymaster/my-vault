---
title: 'MDN — console: time() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/console/time_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a785883e9480f366ed777a16231f728b11de02010132f0440bb1cc02338defcf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — console: time() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Performance: mark() method](Web-API-Performance-mark--6bdae5f863.md) · [Performance: measure() method](Web-API-Performance-measure--e52eee52b7.md) · [console](Web-API-console--614132cbee.md) · [console: timeEnd() static method](Web-API-console-timeEnd_static--80a7839e20.md) · [console: timeLog() static method](Web-API-console-timeLog_static--3b10586ba0.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/console/time_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/time_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/console/time_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.console.time_static`

## Reference text

*[worker availability: see upstream page]*

The **`console.time()`** static method starts a timer you can use to track how long an operation takes. You give each timer a unique name, and may have up to 10,000 timers running on a given page. When you call [console.timeEnd()](Web-API-console-timeEnd_static--80a7839e20.md) with the same name, the browser will output the time, in milliseconds, that elapsed since the timer was started.

See [Timers](Web-API-console--614132cbee.md) in the [console](Web-API-console--614132cbee.md) documentation for details and examples.

## Syntax

```js-nolint
console.time()
console.time(label)
```

### Parameters

- `label` *[optional]*
  - : A string representing the name to give the new timer. This will identify the timer; use the same name when calling [console.timeEnd()](Web-API-console-timeEnd_static--80a7839e20.md) to stop the timer and get the time output to the console. If omitted, the label `"default"` is used.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

## Description

Developer tools may also include the interval between `console.time()` and `console.timeEnd()` in a performance recording. This profiling behavior is separate from the console output and is not specified by the Console API. For standard timing entries accessible to JavaScript, use [performance.mark()](Web-API-Performance-mark--6bdae5f863.md) and [performance.measure()](Web-API-Performance-measure--e52eee52b7.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/time_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/console/time_static)

## See also

- See [console.timeLog()](Web-API-console-timeLog_static--3b10586ba0.md) and [console.timeEnd()](Web-API-console-timeEnd_static--80a7839e20.md) for examples
- [console.timeStamp()](https://developer.mozilla.org/en-US/docs/Web/API/console/timeStamp_static)
- [performance.mark()](Web-API-Performance-mark--6bdae5f863.md)
- [performance.measure()](Web-API-Performance-measure--e52eee52b7.md)
- [Microsoft Edge's documentation for `console.time()`](https://learn.microsoft.com/en-us/microsoft-edge/devtools/console/api#time)
- [Node.js documentation for `console.time()`](https://nodejs.org/docs/latest/api/console.html#consoletimelabel)
- [Google Chrome's documentation for `console.time()`](https://developer.chrome.com/docs/devtools/console/api/#time)
