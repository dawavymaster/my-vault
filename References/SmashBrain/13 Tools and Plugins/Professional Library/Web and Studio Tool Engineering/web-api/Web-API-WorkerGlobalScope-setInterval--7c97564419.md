---
title: 'MDN — WorkerGlobalScope: setInterval() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setInterval
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6546727e77f237e163cad0cff79553bb016d5ab9736f71944178d0b97f89161f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 409
---

# MDN — WorkerGlobalScope: setInterval() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: requestAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Window: setInterval() method](Web-API-Window-setInterval--cb337cff91.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [WorkerGlobalScope: setTimeout() method](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md) · [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setInterval) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/setinterval/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/setinterval/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.setInterval`

## Reference text

*[worker availability: see upstream page]*

> [!WARNING]
> When the `code` parameter is used, this method dynamically executes its value as JavaScript.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](Web-API-Window-setInterval--cb337cff91.md) in `Window.setInterval()` for more information.

The **`setInterval()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface repeatedly calls a function or executes a code snippet, with a fixed time delay between each call.

It is commonly used to set a delay for functions that are executed again and again, such as animations.
You can cancel the interval using [clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearInterval).
See [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md) for more information.

Note that if you wish to have your function called _once_ after the specified delay, use [setTimeout()](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md).

## Syntax

```js-nolint
setInterval(code)
setInterval(code, delay)

setInterval(func)
setInterval(func, delay)
setInterval(func, delay, param1)
setInterval(func, delay, param1, param2)
setInterval(func, delay, param1, param3, /* …, */ paramN)
```

### Parameters

- `func`
  - : A [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) to be executed every `delay` milliseconds.
    The first execution happens after `delay` milliseconds.
- `code`
  - : A [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) or a string of arbitrary code that is compiled and executed every `delay` milliseconds.
    This can be used instead of passing a function, but is _strongly discouraged_ for the same reasons that make using [eval()](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) a security risk.
- `delay` *[optional]*
  - : The delay time between executions of the specified function or code, in milliseconds.
    Defaults to 0 if not specified.
    See [Delay restrictions](Web-API-Window-setInterval--cb337cff91.md) in `Window.setInterval` for details on the permitted range of `delay` values.
- `param1`, …, `paramN` *[optional]*
  - : Additional arguments which are passed through to the function specified by _func_ once the timer expires.

### Return value

A positive integer (typically within the range of 1 to 2,147,483,647) that uniquely identifies the interval timer created by the call.

This identifier, often referred to as an "interval ID", can be passed to [clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearInterval) to stop the repeated execution of the specified function.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : The `code` can't be parsed as a script.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `code` parameter is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.
    It is also thrown if the first parameter is not one of the supported types: a function, string or `TrustedScript`.

## Examples

See [setInterval()](Web-API-Window-setInterval--cb337cff91.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setInterval)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setInterval)

## See also

- [Polyfill of `setInterval` which allows passing arguments to the callback in `core-js`](https://github.com/zloirock/core-js#settimeout-and-setinterval)
- [Window.setInterval()](Web-API-Window-setInterval--cb337cff91.md)
- [WorkerGlobalScope.clearInterval()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearInterval)
- [WorkerGlobalScope.setTimeout()](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md)
- [DedicatedWorkerGlobalScope.requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md)
