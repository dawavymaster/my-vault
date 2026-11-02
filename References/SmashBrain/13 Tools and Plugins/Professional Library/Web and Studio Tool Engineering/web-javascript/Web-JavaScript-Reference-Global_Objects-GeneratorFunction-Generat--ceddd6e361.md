---
title: MDN — GeneratorFunction() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction/GeneratorFunction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bff5d0349e6ac641ac95109b50e69f21170951d79ff67ad4d0a236d016600295
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 243
---

# MDN — GeneratorFunction() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Function() constructor](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) · [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md) · [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction/GeneratorFunction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/generatorfunction/generatorfunction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/generatorfunction/generatorfunction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.GeneratorFunction.GeneratorFunction`

## Reference text

> [!WARNING]
> The arguments passed to this constructor are dynamically parsed and executed as JavaScript.
> APIs like this are known as [injection sinks](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always passing [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md).
>
> See [Security considerations](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) in the `Function()` constructor reference for more information.

The **`GeneratorFunction()`** constructor creates [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md) objects.

Note that `GeneratorFunction` is _not_ a global object. It can be obtained with the following code:

```js
const GeneratorFunction = function* () {}.constructor;
```

The `GeneratorFunction()` constructor is not intended to be used directly, and all caveats mentioned in the [Function()](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md) description apply to `GeneratorFunction()`.

## Syntax

```js-nolint
new GeneratorFunction(functionBody)
new GeneratorFunction(arg1, functionBody)
new GeneratorFunction(arg1, arg2, functionBody)
new GeneratorFunction(arg1, arg2, /* …, */ argN, functionBody)

GeneratorFunction(functionBody)
GeneratorFunction(arg1, functionBody)
GeneratorFunction(arg1, arg2, functionBody)
GeneratorFunction(arg1, arg2, /* …, */ argN, functionBody)
```

> [!NOTE]
> `GeneratorFunction()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Both create a new `GeneratorFunction` instance.

### Parameters

See [Function()](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md).

## Examples

Note that these examples omit the use of trusted types for brevity. For code showing the recommended approach, see [Using `TrustedScript`](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) in `eval()`.

### Creating and using a GeneratorFunction() constructor

```js
const GeneratorFunction = function* () {}.constructor;
const g = new GeneratorFunction("a", "yield a * 2");
const iterator = g(10);
console.log(iterator.next().value); // 20
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction/GeneratorFunction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/GeneratorFunction/GeneratorFunction)

## See also

- [`function*`](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [`Function()` constructor](Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md)
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
