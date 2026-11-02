---
title: MDN — null
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9077b47f0f8c7b04177c0f939832dafa7d5c624a41a7a703e6709628244aea3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 303
---

# MDN — null

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [Document: querySelector() method](../web-api/Web-API-Document-querySelector--9e4e04059a.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/null/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/null/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.operators.null`

## Reference text

The **`null`** keyword refers to the [`null`](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) [primitive value](../glossary/Glossary-Primitive--bafe050827.md), which represents the intentional absence of any object value.

[MDN InteractiveExample — JavaScript Demo: null](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null)

```js interactive-example
function getVowels(str) {
  const m = str.match(/[aeiou]/gi);
  if (m === null) {
    return 0;
  }
  return m.length;
}

console.log(getVowels("sky"));
// Expected output: 0
```

## Syntax

```js-nolint
null
```

## Description

The keyword `null` is a literal for the `null` value. Unlike [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), which is a global variable, `null` is not an identifier but a syntax keyword.

`null` has the following behaviors:

- Like `undefined`, accessing any property on `null` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) instead of returning `undefined` or searching prototype chains.
- Like `undefined`, `null` is treated as [falsy](../glossary/Glossary-Falsy--3d39aa8cb9.md) for boolean operations, and [nullish](https://developer.mozilla.org/en-US/docs/Glossary/Nullish) for [nullish coalescing](Web-JavaScript-Reference-Operators-Nullish_coalescing--471f7965c2.md) and [optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md).
- The [`typeof null`](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) result is `"object"`. This is a bug in JavaScript that cannot be fixed due to backward compatibility.
- Unlike `undefined`, [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) can represent `null` faithfully.

JavaScript is unique to have two nullish values: `null` and `undefined`. Semantically, their difference is very minor: `undefined` represents the absence of a value, while `null` represents the absence of an _object_. For example, the end of the [prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) is `null` because the prototype chain is composed of objects; [document.querySelector()](../web-api/Web-API-Document-querySelector--9e4e04059a.md) returns `null` if it doesn't match, because had it matched, the result would be an object. If you are designing an API, you should likely accept `null` and `undefined` as equivalent inputs, because many codebases have stylistic rules about when to use `null` or `undefined` by default.

## Examples

### Difference between `null` and `undefined`

When checking for `null` or `undefined`, beware of the [differences between equality (==) and identity (===) operators](Web-JavaScript-Reference-Operators--acb6be4d83.md), as the former performs type-conversion.

```js
typeof null; // "object" (not "null" for legacy reasons)
typeof undefined; // "undefined"
null === undefined; // false
null == undefined; // true
null === null; // true
null == null; // true
!null; // true
Number.isNaN(1 + null); // false
Number.isNaN(1 + undefined); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/null)

## See also

- [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md)
- [void](Web-JavaScript-Reference-Operators-void--ce5ef28def.md)
