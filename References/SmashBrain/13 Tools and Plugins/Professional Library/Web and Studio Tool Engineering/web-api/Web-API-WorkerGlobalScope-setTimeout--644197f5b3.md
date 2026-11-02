---
title: 'MDN — WorkerGlobalScope: setTimeout() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setTimeout
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e76d46368af8e654028affacab7c33568d9a9f86bfbfb3e4757561104007dd97
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 516
---

# MDN — WorkerGlobalScope: setTimeout() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DedicatedWorkerGlobalScope: requestAnimationFrame() method](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) · [Window: setTimeout() method](Web-API-Window-setTimeout--cb825d9220.md) · [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) · [WorkerGlobalScope: queueMicrotask() method](Web-API-WorkerGlobalScope-queueMicrotask--5c481d237a.md) · [WorkerGlobalScope: setInterval() method](Web-API-WorkerGlobalScope-setInterval--7c97564419.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setTimeout) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/settimeout/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/workerglobalscope/settimeout/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.setTimeout`

## Reference text

*[worker availability: see upstream page]*

> [!WARNING]
> When the `code` parameter is used, this method dynamically executes its value as JavaScript.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](Web-API-Window-setTimeout--cb825d9220.md) in `Window.setTimeout()` for more information.

The **`setTimeout()`** method of the [WorkerGlobalScope](Web-API-WorkerGlobalScope--22f2def4ea.md) interface sets a timer which executes a function or specified piece of code once the timer expires.

## Syntax

```js-nolint
setTimeout(code)
setTimeout(code, delay)

setTimeout(func)
setTimeout(func, delay)
setTimeout(func, delay, param1)
setTimeout(func, delay, param1, param2)
setTimeout(func, delay, param1, param2, /* …, */ paramN)
```

### Parameters

- `func`
  - : A [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) to be executed after the timer expires.
- `code`
  - : A [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) or a string of arbitrary code that is compiled and executed every `delay` milliseconds.
    This can be used instead of passing a function, but is _strongly discouraged_ for the same reasons that make using [eval()](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) a security risk.
- `delay` *[optional]*
  - : The time that the timer should wait before the specified function or code is executed, in milliseconds.
    Defaults to 0 if not specified.

    Note:
    - The delay has a maximum value of 2147483647 ms — specifying larger values may result in overflow or a 0 value being used.
      See [maximum delay value](Web-API-Window-setTimeout--cb825d9220.md) for more information.
    - The actual delay may be longer than set.
      For example, setting `delay` to 0 will execute in the next event cycle rather than "immediately".
      See [Reasons for longer delays than specified](Web-API-Window-setTimeout--cb825d9220.md) for more information.
    - If the value isn't a number, implicit [type coercion](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion) is silently done on the value to convert it to a number.
      This can lead to unexpected and surprising results — see [Non-number delay values are silently coerced into numbers](Web-API-Window-setTimeout--cb825d9220.md) for an example.

- `param1`, …, `paramN` *[optional]*
  - : Additional arguments which are passed through to the function specified by `func`.

### Return value

A positive integer (typically within the range of 1 to 2,147,483,647) that uniquely identifies the timer created by the call.
This identifier, often referred to as a "timeout ID", can be passed to [clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/Window/clearTimeout) to cancel the timer.

Within the same global environment (e.g., a specific window or worker) the timeout ID is guaranteed not to be reused for any new timer as long as the original timer remains active.
However, separate global environments maintain their own independent pools of timer IDs.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : The `code` can't be parsed as a script.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `code` parameter is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.
    It is also thrown if the first parameter is not one of the supported types: a function, string or `TrustedScript`.

## Description

See [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) for detailed descriptions.

## Examples

See [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setTimeout)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/setTimeout)

## See also

- [Polyfill of `setTimeout` which allows passing arguments to the callback in `core-js`](https://github.com/zloirock/core-js#settimeout-and-setinterval)
- [Window.setTimeout()](Web-API-Window-setTimeout--cb825d9220.md)
- [WorkerGlobalScope.clearTimeout()](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/clearTimeout)
- [WorkerGlobalScope.setInterval()](Web-API-WorkerGlobalScope-setInterval--7c97564419.md)
- [DedicatedWorkerGlobalScope.requestAnimationFrame()](Web-API-DedicatedWorkerGlobalScope-requestAnimationFrame--2b1ce907cb.md)
- [WorkerGlobalScope.queueMicrotask()](Web-API-WorkerGlobalScope-queueMicrotask--5c481d237a.md)
