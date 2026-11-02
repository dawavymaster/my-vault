---
title: MDN — Literal
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Literal
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f2b1008e228a3faf4680d38d9e71d6702ef3b47f5dc5ab215a80636970d4842e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 226
---

# MDN — Literal

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grammar and types](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Literal) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/literal/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/literal/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**Literals** represent values in JavaScript. These are fixed values—not variables—that you _literally_ provide in your script.

- [Array literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Boolean literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Floating-point literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Numeric literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Object literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [RegExp literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [String literals](../web-javascript/Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)

## Examples

### String literals

A string literal is zero or more characters enclosed in double (`"`) or single quotation marks (`'`). A string must be delimited by quotation marks of the same type (that is, either both single quotation marks, or both double quotation marks).

The following are examples of string literals:

```js
"foo";
"bar";
"1234";
"one line \n new line";
"Joyo's cat";
```

### Object literals

An object literal is a list of zero or more pairs of property names and associated values of an object, enclosed in curly braces (`{}`).

The following is an example of an object literal. The first element of the `car` object defines a property, `myCar`, and assigns to it a new string, `"Toyota"`; the second element, the `getCar` property, is immediately assigned the result of invoking the function `carTypes('Honda')`; the third element, the `special` property, uses an existing variable (`sales`).

```js
const sales = "BMW";

function carTypes(name) {
  return name === "Honda" ? name : `Sorry, we don't sell ${name}.`;
}

const car = {
  myCar: "Toyota",
  getCar: carTypes("Honda"),
  special: sales,
};

console.log(car.myCar); // Toyota
console.log(car.getCar); // Honda
console.log(car.special); // BMW
```

## See also

- [Literal](https://en.wikipedia.org/wiki/Literal_(computer_programming)) on Wikipedia
