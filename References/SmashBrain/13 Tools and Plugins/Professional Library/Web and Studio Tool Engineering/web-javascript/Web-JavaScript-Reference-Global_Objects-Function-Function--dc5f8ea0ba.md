---
title: MDN — Function() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Function
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 49efc444c97ce8f94538deb0d5b88d0c5d157c4b153a6c0d7eaddb54d113ba25
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1044
---

# MDN — Function() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Trusted Types API](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) · [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) · [Content-Security-Policy (CSP) header](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) · [Content-Security-Policy: default-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md) · [Content-Security-Policy: require-trusted-types-for directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) · [Content-Security-Policy: script-src directive](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Function) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/function/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/function/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Function.Function`

## Reference text

> [!WARNING]
> The arguments passed to this constructor are dynamically parsed and executed as JavaScript.
> APIs like this are known as [injection sinks](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always passing [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md).
>
> See [Security considerations](#security_considerations) for more information.

The **`Function()`** constructor creates [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) objects. Calling the constructor directly can create functions dynamically, but suffers from security and similar (but far less significant) performance issues as [eval()](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md). However, unlike `eval` (which may have access to the local scope), the `Function` constructor creates functions which execute in the global scope only.

[MDN InteractiveExample — JavaScript Demo: Function() constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Function)

```js interactive-example
const sum = new Function("a", "b", "return a + b");

console.log(sum(2, 6));
// Expected output: 8
```

## Syntax

```js-nolint
new Function(functionBody)
new Function(arg1, functionBody)
new Function(arg1, arg2, functionBody)
new Function(arg1, arg2, /* …, */ argN, functionBody)

Function(functionBody)
Function(arg1, functionBody)
Function(arg1, arg2, functionBody)
Function(arg1, arg2, /* …, */ argN, functionBody)
```

> [!NOTE]
> `Function()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Both create a new `Function` instance.

### Parameters

- `arg1`, …, `argN` *[optional]*
  - : [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) instances or strings specifying names to be used by the function as formal argument names. The value must correspond to a valid JavaScript parameter (any of plain [identifier](https://developer.mozilla.org/en-US/docs/Glossary/Identifier), [rest parameter](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md), or [destructured](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) parameter, optionally with a [default](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md)), or a list of such strings separated with commas.

    As the parameters are parsed in the same way as function expressions, whitespace and comments are accepted. For example: `"x", "theValue = 42", "[a, b] /* numbers */"` — or `"x, theValue = 42, [a, b] /* numbers */"`. (`"x, theValue = 42", "[a, b]"` is also correct, though very confusing to read.)

- `functionBody`
  - : A [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) or a string containing the JavaScript statements comprising the function definition.

### Exceptions

- [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)
  - : Function parameter arguments can't be parsed as a valid parameter list, or the `functionBody` can't be parsed as valid JavaScript statements.
- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Any parameter is a string when [Trusted Types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

`Function` objects created with the `Function` constructor are parsed when the function is created. This is less efficient than creating a function with a [function expression](Web-JavaScript-Reference-Operators-function--a458c48745.md) or [function declaration](Web-JavaScript-Reference-Statements-function--10e92f578e.md) and calling it within your code, because such functions are parsed with the rest of the code.

All arguments passed to the function, except the last, are treated as the names of the identifiers of the parameters in the function to be created, in the order in which they are passed. The function will be dynamically compiled as a function expression, with the source assembled in the following fashion:

```js
`function anonymous(${args.join(",")}
) {
${functionBody}
}`;
```

This is observable by calling the function's [`toString()`](Web-JavaScript-Reference-Global_Objects-Function-toString--08eb0aaeec.md) method.

However, unlike normal [function expressions](Web-JavaScript-Reference-Operators-function--a458c48745.md), the name `anonymous` is not added to the `functionBody`'s scope, since `functionBody` only has access the global scope. If `functionBody` is not in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md) (the body itself needs to have the `"use strict"` directive since it doesn't inherit the strictness from the context), you may use [`arguments.callee`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/callee) to refer to the function itself. Alternatively, you can define the recursive part as an inner function:

```js
const recursiveFn = new Function(
  "count",
  `
(function recursiveFn(count) {
  if (count < 0) {
    return;
  }
  console.log(count);
  recursiveFn(count - 1);
})(count);
`,
);
```

Note that the two dynamic parts of the assembled source — the parameters list `args.join(",")` and `functionBody` — will first be parsed separately to ensure they are each syntactically valid. This prevents injection-like attempts.

```js
new Function("/*", "*/) {");
// SyntaxError: Unexpected end of arg string
// Doesn't become "function anonymous(/*) {*/) {}"
```

### Security considerations

The method can be used to execute arbitrary input passed to any parameter. If the input is a potentially unsafe string provided by a user, this is a possible vector for [Cross-site-scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks. For example, the following example assumes the `untrustedCode` was provided by a user:

```js example-bad
const untrustedCode = "alert('Potentially evil code!');";
const adder = new Function("a", "b", untrustedCode);
```

Websites with a [Content Security Policy (CSP)](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) that specifies [`script-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-script-src--d56b966813.md) or [`default-src`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-default-src--e4204deec6.md) will prevent such code running by default. If you must allow the scripts to run via `Function()`, you can mitigate these issues by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings, and [enforcing trusted types](../web-api/Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive. This ensures that the input is passed through a transformation function.

To allow `Function()` to run, you additionally need to specify the [`trusted-types-eval` keyword](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) in your CSP `script-src` directive. The [`unsafe-eval`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md) keyword also allows `Function()`, but is much less safe than `trusted-types-eval` because it would allow execution even on browsers that do not support trusted types.

For example, the required CSP for your site might look like this:

```http
Content-Security-Policy: require-trusted-types-for 'script'; script-src '<your_allowlist>' 'trusted-types-eval'
```

The behavior of the transformation function depends on the specific use case that requires a user-provided script. If possible, you should lock the allowed scripts to exactly the code that you trust to run. If that is not possible, you might allow or block the use of certain functions within the provided string.

## Examples

Note that these examples omit the use of trusted types for brevity. For code showing the recommended approach, see [Using `TrustedScript`](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) in `eval()`.

### Specifying arguments with the Function constructor

The following code creates a `Function` object that takes two arguments.

```js
// Example can be run directly in your JavaScript console

// Create a function that takes two arguments, and returns the sum of those arguments
const adder = new Function("a", "b", "return a + b");

// Call the function
adder(2, 6);
// 8
```

The arguments `a` and `b` are formal argument names that are used in the function body, `return a + b`.

### Creating a function object from a function declaration or function expression

```js
// The function constructor can take in multiple statements separated by a semicolon. Function expressions require a return statement with the function's name

// Observe that new Function is called. This is so we can call the function we created directly afterwards
const sumOfArray = new Function(
  "const sumArray = (arr) => arr.reduce((previousValue, currentValue) => previousValue + currentValue); return sumArray",
)();

// call the function
sumOfArray([1, 2, 3, 4]);
// 10

// If you don't call new Function at the point of creation, you can use the Function.call() method to call it
const findLargestNumber = new Function(
  "function findLargestNumber (arr) { return Math.max(...arr) }; return findLargestNumber",
);

// call the function
findLargestNumber.call({}).call({}, [2, 4, 1, 8, 5]);
// 8

// Function declarations do not require a return statement
const sayHello = new Function(
  "return function (name) { return `Hello, ${name}` }",
)();

// call the function
sayHello("world");
// Hello, world
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Function)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Function)

## See also

- [Using the function constructor](Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) in `eval()`
- [`function`](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [`function` expression](Web-JavaScript-Reference-Operators-function--a458c48745.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
