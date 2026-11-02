---
title: MDN — The arguments object
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3613b013daddd86fc6ffd98abb3f4507a4250e6e2875ef71cbe986ae62f34ed
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 808
---

# MDN — The arguments object

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<ol>` HTML ordered list element](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) · [`<ul>` HTML unordered list element](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [SyntaxError: "use strict" not allowed in function with non-simple parameters](Web-JavaScript-Reference-Errors-Strict_non_simple_params--786e11743b.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Arrow function expressions](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/arguments/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/arguments/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.functions.arguments`

## Reference text

**`arguments`** is an array-like object accessible inside [functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) that contains the values of the arguments passed to that function.

[MDN InteractiveExample — JavaScript Demo: The arguments object](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments)

```js interactive-example
function func1(a, b, c) {
  console.log(arguments[0]);
  // Expected output: 1

  console.log(arguments[1]);
  // Expected output: 2

  console.log(arguments[2]);
  // Expected output: 3
}

func1(1, 2, 3);
```

## Description

> [!NOTE]
> In modern code, [rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) should be preferred.

The `arguments` object is a local variable available within all non-[arrow](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md) functions. You can refer to a function's arguments inside that function by using its `arguments` object. It has entries for each argument the function was called with, with the first entry's index at `0`.

For example, if a function is passed 3 arguments, you can access them as follows:

```js
arguments[0]; // first argument
arguments[1]; // second argument
arguments[2]; // third argument
```

The `arguments` object is useful for functions called with more arguments than they are formally declared to accept, called [_variadic functions_](https://en.wikipedia.org/wiki/Variadic_function), such as [Math.min()](Web-JavaScript-Reference-Global_Objects-Math-min--196a9f37a7.md). This example function accepts any number of string arguments and returns the longest one:

```js
function longestString() {
  let longest = "";
  if (arguments.length === 0) {
    throw new TypeError("At least one string is required");
  }
  for (const arg of arguments) {
    if (arg.length > longest.length) {
      longest = arg;
    }
  }
  return longest;
}
```

You can use [arguments.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Functions/arguments/length) to count how many arguments the function was called with. If you instead want to count how many parameters a function is declared to accept, inspect that function's [length](Web-JavaScript-Reference-Global_Objects-Function-length--0299b6694a.md) property.

### Assigning to indices

Each argument index can also be set or reassigned:

```js
arguments[1] = "new value";
```

Non-strict functions that only have simple parameters (that is, no rest, default, or destructured parameters) will sync the new value of parameters with the `arguments` object, and vice versa:

```js
function func(a) {
  arguments[0] = 99; // updating arguments[0] also updates a
  console.log(a);
}
func(10); // 99

function func2(a) {
  a = 99; // updating a also updates arguments[0]
  console.log(arguments[0]);
}
func2(10); // 99
```

Non-strict functions that _are_ passed [rest](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md), [default](Web-JavaScript-Reference-Functions-Default_parameters--610738ef18.md), or [destructured](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) parameters will not sync new values assigned to parameters in the function body with the `arguments` object. Instead, the `arguments` object in non-strict functions with complex parameters will always reflect the values passed to the function when the function was called.

```js
function funcWithDefault(a = 55) {
  arguments[0] = 99; // updating arguments[0] does not also update a
  console.log(a);
}
funcWithDefault(10); // 10

function funcWithDefault2(a = 55) {
  a = 99; // updating a does not also update arguments[0]
  console.log(arguments[0]);
}
funcWithDefault2(10); // 10

// An untracked default parameter
function funcWithDefault3(a = 55) {
  console.log(arguments[0]);
  console.log(arguments.length);
}
funcWithDefault3(); // undefined; 0
```

This is the same behavior exhibited by all [strict-mode functions](Web-JavaScript-Reference-Strict_mode--99e968080d.md), regardless of the type of parameters they are passed. That is, assigning new values to parameters in the body of the function never affects the `arguments` object, nor will assigning new values to the `arguments` indices affect the value of parameters, even when the function only has simple parameters.

> [!NOTE]
> You cannot write a `"use strict";` directive in the body of a function definition that accepts rest, default, or destructured parameters. Doing so will throw [a syntax error](Web-JavaScript-Reference-Errors-Strict_non_simple_params--786e11743b.md).

### arguments is an array-like object

`arguments` is an array-like object, which means that `arguments` has a [length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Functions/arguments/length) property and properties indexed from zero, but it doesn't have [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)'s built-in methods like [forEach()](Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) or [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md). However, it can be converted to a real `Array`, using one of [`slice()`](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md), or [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md).

```js
const args = Array.prototype.slice.call(arguments);
// or
const args = Array.from(arguments);
// or
const args = [...arguments];
```

For common use cases, using it as an array-like object is sufficient, since it both [is iterable](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md) and has `length` and number indices. For example, [`Function.prototype.apply()`](Web-JavaScript-Reference-Global_Objects-Function-apply--d5cae233a8.md) accepts array-like objects.

```js
function midpoint() {
  return (
    (Math.min.apply(null, arguments) + Math.max.apply(null, arguments)) / 2
  );
}

console.log(midpoint(3, 1, 4, 1, 5)); // 3
```

## Properties

- [arguments.callee](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Functions/arguments/callee) *[deprecated]*
  - : Reference to the currently executing function that the arguments belong to. Forbidden in strict mode.
- [arguments.length](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Functions/arguments/length)
  - : The number of arguments that were passed to the function.
- [`arguments[Symbol.iterator]()`](Web-JavaScript-Reference-Functions-arguments-Symbol-iterator--28bd05b338.md)
  - : Returns a new [array iterator](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md) object that contains the values for each index in `arguments`.

## Examples

### Defining a function that concatenates several strings

This example defines a function that concatenates several strings. The function's only formal argument is a string containing the characters that separate the items to concatenate.

```js
function myConcat(separator) {
  const args = Array.prototype.slice.call(arguments, 1);
  return args.join(separator);
}
```

You can pass as many arguments as you like to this function. It returns a string list using each argument in the list:

```js
myConcat(", ", "red", "orange", "blue");
// "red, orange, blue"

myConcat("; ", "elephant", "giraffe", "lion", "cheetah");
// "elephant; giraffe; lion; cheetah"

myConcat(". ", "sage", "basil", "oregano", "pepper", "parsley");
// "sage. basil. oregano. pepper. parsley"
```

### Defining a function that creates HTML lists

This example defines a function that creates a string containing HTML for a list. The only formal argument for the function is a string that is `"u"` if the list is to be [unordered (bulleted)](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md), or `"o"` if the list is to be [ordered (numbered)](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md). The function is defined as follows:

```js
function list(type) {
  let html = `<${type}l><li>`;
  const args = Array.prototype.slice.call(arguments, 1);
  html += args.join("</li><li>");
  html += `</li></${type}l>`; // end list
  return html;
}
```

You can pass any number of arguments to this function, and it adds each argument as a list item to a list of the type indicated. For example:

```js
list("u", "One", "Two", "Three");
// "<ul><li>One</li><li>Two</li><li>Three</li></ul>"
```

### Using typeof with arguments

The [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) operator returns `'object'` when used with `arguments`

```js
console.log(typeof arguments); // 'object'
```

The type of individual arguments can be determined by indexing `arguments`:

```js
console.log(typeof arguments[0]); // returns the type of the first argument
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)
