---
title: MDN — String.prototype.concat()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 15eaf39eba6bd7d4d4f8be7d490e186d47b067e59fd58b5f66ef3d6e64631bc2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — String.prototype.concat()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) · [Spread syntax (...)](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/concat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/concat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.String.concat`

## Reference text

The **`concat()`** method of [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) values concatenates
the string arguments to this string and returns a new string.

[MDN InteractiveExample — JavaScript Demo: String.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat)

```js interactive-example
const str1 = "Hello";
const str2 = "World";

console.log(str1.concat(" ", str2));
// Expected output: "Hello World"

console.log(str2.concat(", ", str1));
// Expected output: "World, Hello"
```

## Syntax

```js-nolint
concat(str1)
concat(str1, str2)
concat(str1, str2, /* …, */ strN)
```

### Parameters

- `str1`, …, `strN`
  - : One or more strings to concatenate to `str`. Though technically permitted, calling `String.prototype.concat()` with no arguments is a useless operation, because it does not result in observable copying (like [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat)), since strings are immutable. It should only happen if you are [spreading](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) an array of strings as arguments, and that array happens to be empty.

### Return value

A new string containing the combined text of the strings provided.

## Description

The `concat()` function concatenates the string arguments to the calling string and returns a new string.

If the arguments are not of the type string, they are converted to string values before
concatenating.

The `concat()` method is very similar to the [addition/string concatenation operators](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) (`+`, `+=`), except that `concat()` [coerces its arguments directly to strings](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), while addition coerces its operands to primitives first. For more information, see the reference page for the [`+` operator](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md).

## Examples

### Using concat()

The following example combines strings into a new string.

```js
const hello = "Hello, ";
console.log(hello.concat("Kevin", ". Have a nice day."));
// Hello, Kevin. Have a nice day.

const greetList = ["Hello", " ", "Venkat", "!"];
"".concat(...greetList); // "Hello Venkat!"

"".concat({}); // "[object Object]"
"".concat([]); // ""
"".concat(null); // "null"
"".concat(true); // "true"
"".concat(4, 5); // "45"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/concat)

## See also

- [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat)
- [Addition (`+`)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md)
