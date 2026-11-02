---
title: MDN — String() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f0a340784ecd0d1ab62089c7f7cc39959111d1baa9bf36d4a849f6078cad60e7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 259
---

# MDN — String() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [Numbers and strings](Web-JavaScript-Guide-Numbers_and_strings--38a2ffdf15.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/string/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/string/string/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.String.String`

## Reference text

The **`String()`** constructor creates [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) objects. When called as a function, it returns primitive values of type String.

## Syntax

```js-nolint
new String(thing)
String(thing)
```

> [!NOTE]
> `String()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), but with different effects. See [Return value](#return_value).

### Parameters

- `thing`
  - : Anything to be converted to a string.

### Return value

When `String()` is called as a function (without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md)), it returns `value` [coerced to a string primitive](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). Specially, [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) values are converted to `"Symbol(description)"`, where `description` is the [description](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/description) of the Symbol, instead of throwing.

When `String()` is called as a constructor (with `new`), it coerces `value` to a string primitive (without special symbol handling) and returns a wrapping [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) object, which is **not** a primitive.

> [!WARNING]
> You should rarely find yourself using `String` as a constructor.

## Examples

### String constructor and String function

String function and String constructor produce different results:

```js
const a = new String("Hello world"); // a === "Hello world" is false
const b = String("Hello world"); // b === "Hello world" is true
a instanceof String; // is true
b instanceof String; // is false
typeof a; // "object"
typeof b; // "string"
```

Here, the function produces a string (the [primitive](../glossary/Glossary-Primitive--bafe050827.md) type) as promised.
However, the constructor produces an instance of the type String (an object wrapper) and
that's why you rarely want to use the String constructor at all.

### Using String() to stringify a symbol

`String()` is the only case where a symbol can be converted to a string without throwing, because it's very explicit.

```js example-bad
const sym = Symbol("example");
`${sym}`; // TypeError: Cannot convert a Symbol value to a string
"" + sym; // TypeError: Cannot convert a Symbol value to a string
"".concat(sym); // TypeError: Cannot convert a Symbol value to a string
```

```js example-good
const sym = Symbol("example");
String(sym); // "Symbol(example)"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/String)

## See also

- [Numbers and strings](Web-JavaScript-Guide-Numbers_and_strings--38a2ffdf15.md) guide
