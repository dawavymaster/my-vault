---
title: MDN — Falsy
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Falsy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 08bce552c319a917551fa88971000c8a7e7a8f3d7d5aa906206115faa9cba134
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 233
---

# MDN — Falsy

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript](Glossary-JavaScript--f7bd363848.md) · [NaN](Glossary-NaN--a1af109b9e.md) · [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) · [Boolean](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [NaN](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) · [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Falsy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/falsy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/falsy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

<!-- cSpell:ignore falsey -->

A **falsy** (sometimes written **falsey**) value is a value that is considered false when encountered in a [Boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean) context.

[JavaScript](Glossary-JavaScript--f7bd363848.md) uses [type conversion](https://developer.mozilla.org/en-US/docs/Glossary/Type_Conversion) to coerce any value to a Boolean in contexts that require it, such as [conditionals](https://developer.mozilla.org/en-US/docs/Glossary/Conditional) and [loops](https://developer.mozilla.org/en-US/docs/Glossary/Loop).

The following table provides a complete list of JavaScript falsy values:

| Value                       | Type      | Description                                                                                                                                         |
| --------------------------- | --------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| [null](https://developer.mozilla.org/en-US/docs/Glossary/null)        | Null      | The keyword [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) — the absence of any value.                                               |
| [undefined](https://developer.mozilla.org/en-US/docs/Glossary/undefined)   | Undefined | [`undefined`](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) — the primitive value.                                                 |
| `false`                     | Boolean   | The keyword [`false`](../web-javascript/Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md).                                                         |
| [NaN](Glossary-NaN--a1af109b9e.md)         | Number    | [`NaN`](../web-javascript/Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) — not a number.                                                                    |
| `0`                         | Number    | The [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) zero, also including `0.0`, `0x0`, etc.                                                                                    |
| `-0`                        | Number    | The [Number](../web-javascript/Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) negative zero, also including `-0.0`, `-0x0`, etc.                                                                         |
| `0n`                        | BigInt    | The [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) zero, also including `0x0n`, etc. Note that there is no [BigInt](../web-javascript/Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) negative zero — the negation of `0n` is `0n`. |
| `""`                        | String    | Empty [string](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) value, also including `''` and ` `` `.                                   |
| [document.all](https://developer.mozilla.org/en-US/docs/Web/API/document/all) | Object    | The only falsy object in JavaScript is the built-in [document.all](https://developer.mozilla.org/en-US/docs/Web/API/document/all).                                                                    |

The values `null` and `undefined` are also [nullish](https://developer.mozilla.org/en-US/docs/Glossary/nullish).

## Examples

Examples of _falsy_ values in JavaScript (which are coerced to false in Boolean contexts, and thus _bypass_ the `if` block):

```js
if (false) {
  // Not reachable
}

if (null) {
  // Not reachable
}

if (undefined) {
  // Not reachable
}

if (0) {
  // Not reachable
}

if (-0) {
  // Not reachable
}

if (0n) {
  // Not reachable
}

if (NaN) {
  // Not reachable
}

if ("") {
  // Not reachable
}
```

### The logical AND operator, &&

If the first object is falsy, it returns that object:

```js
console.log(false && "dog");
// ↪ false

console.log(0 && "dog");
// ↪ 0
```

## See also

- Related glossary terms:
  - [Truthy](https://developer.mozilla.org/en-US/docs/Glossary/Truthy)
  - [Coercion](https://developer.mozilla.org/en-US/docs/Glossary/Type_coercion)
  - [Boolean](https://developer.mozilla.org/en-US/docs/Glossary/Boolean)
- [Boolean coercion](../web-javascript/Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
