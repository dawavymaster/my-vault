---
title: MDN — AsyncGeneratorFunction() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/AsyncGeneratorFunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6bfa37be2a56c21a067c3e6a82bc810a2dcdae688b37112ad6c63f85a302df28
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 256
---

# MDN — AsyncGeneratorFunction() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) · [Function() constructor](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) · [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/AsyncGeneratorFunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/asyncgeneratorfunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asyncgeneratorfunction/asyncgeneratorfunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.AsyncGeneratorFunction.AsyncGeneratorFunction`

## Reference text

> [!WARNING]
> The arguments passed to this constructor are dynamically parsed and executed as JavaScript.
> APIs like this are known as [injection sinks](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always passing [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md).
>
> See [Security considerations](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) in the `Function()` constructor reference for more information.

The **`AsyncGeneratorFunction()`** constructor creates [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) objects.

Note that `AsyncGeneratorFunction` is not a global object. It could be obtained by evaluating the following code.

```js
const AsyncGeneratorFunction = async function* () {}.constructor;
```

The `AsyncGeneratorFunction()` constructor is not intended to be used directly, and all caveats mentioned in the [Function()](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) description apply to `AsyncGeneratorFunction()`.

## Syntax

```js-nolint
new AsyncGeneratorFunction(functionBody)
new AsyncGeneratorFunction(arg1, functionBody)
new AsyncGeneratorFunction(arg1, arg2, functionBody)
new AsyncGeneratorFunction(arg1, arg2, /* …, */ argN, functionBody)

AsyncGeneratorFunction(functionBody)
AsyncGeneratorFunction(arg1, functionBody)
AsyncGeneratorFunction(arg1, arg2, functionBody)
AsyncGeneratorFunction(arg1, arg2, /* …, */ argN, functionBody)
```

> [!NOTE]
> `AsyncGeneratorFunction()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Both create a new `AsyncGeneratorFunction` instance.

### Parameters

See [Function()](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md).

## Examples

Note that these examples omit the use of trusted types for brevity. For code showing the recommended approach, see [Using `TrustedScript`](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) in `eval()`.

### Using the constructor

The following example uses the `AsyncGeneratorFunction` constructor to create an async generator function.

```js
const AsyncGeneratorFunction = async function* () {}.constructor;
const createAsyncGenerator = new AsyncGeneratorFunction("a", "yield a * 2");
const asyncGen = createAsyncGenerator(10);
asyncGen.next().then((res) => console.log(res.value)); // 20
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/AsyncGeneratorFunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncGeneratorFunction/AsyncGeneratorFunction)

## See also

- [`async function*`](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- [`Function()` constructor](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md)
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
