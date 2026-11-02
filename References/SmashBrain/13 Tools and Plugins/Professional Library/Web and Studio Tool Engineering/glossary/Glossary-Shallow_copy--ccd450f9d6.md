---
title: MDN — Shallow copy
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Shallow_copy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7633fdabb35c09122c746c2622169555d1dcf6f1e85444bb0dc2f33e3d509dd5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 502
---

# MDN — Shallow copy

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array.prototype.concat()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md) · [Array.from()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [Array.prototype.slice()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md) · [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) · [Object.assign()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md) · [Spread syntax (...)](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Shallow_copy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/shallow_copy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/shallow_copy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **shallow copy** of an object is a copy whose properties share the same [references](https://developer.mozilla.org/en-US/docs/Glossary/object%20reference) (point to the same underlying values) as those of the source object from which the copy was made. As a result, when you change either the source or the copy, you may also cause the other object to change too. That behavior contrasts with the behavior of a [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy), in which the source and copy are completely independent.

Shallow copying is usually implemented as such:

1. A new object of the same type is created. The prototype chain is nearly always preserved. For example, deep copying a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) should result in a [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) and not something else.
2. For each own property of the original object, a property with the same key is defined on the new object.
3. Each new property's value is set to the same reference as the original property's value. If the property's value is a primitive, no copying is done.
4. Any data that's not exposed as properties (such as [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)) is ported over, but without copying any object references inside the data, provided that the implementation recognizes the object type and knows how to retrieve and set the data.

Note that because JavaScript has no built-in mechanism that performs a generic shallow copy (the existing ones only assume specific object types like plain objects or arrays), library implementations often diverge on technical details, such as:

- Whether non-enumerable or symbol properties are copied
- Whether property descriptors are copied
- Whether accessor properties are copied as accessors
- What data structures support copying non-property data

The copy of an object whose properties all have primitive values fits the definition of both a [deep copy](https://developer.mozilla.org/en-US/docs/Glossary/deep%20copy) and a shallow copy. It is somewhat useless to talk about the depth of such a copy, though, because it has no nested properties and we usually talk about deep copying in the context of mutating nested properties.

For shallow copies, only the top-level properties are copied, not the values of nested objects. Therefore:

- Re-assigning top-level properties of the copy does not affect the source object.
- Re-assigning nested object properties of the copy does affect the source object.

In JavaScript, all standard built-in object-copy operations ([spread syntax](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), [`Array.prototype.concat()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md), [`Array.prototype.slice()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), [`Array.from()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md), and [`Object.assign()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md)) create shallow copies rather than deep copies.

Consider the following example, in which an `ingredientsList` array object is created, and then an `ingredientsListCopy` object is created by copying that `ingredientsList` object.

```js
const ingredientsList = ["noodles", { list: ["eggs", "flour", "water"] }];

const ingredientsListCopy = Array.from(ingredientsList);
console.log(ingredientsListCopy);
// ["noodles",{"list":["eggs","flour","water"]}]
```

Re-assigning the value of a nested property will be visible in both objects.

```js
ingredientsListCopy[1].list = ["rice flour", "water"];
console.log(ingredientsList[1].list);
// Array [ "rice flour", "water" ]
```

Re-assigning the value of a top-level property (the `0` index in this case) will only be visible in the changed object.

```js
ingredientsListCopy[0] = "rice noodles";
console.log(ingredientsList[0]); // noodles
console.log(JSON.stringify(ingredientsListCopy));
// ["rice noodles",{"list":["rice flour","water"]}]
console.log(JSON.stringify(ingredientsList));
// ["noodles",{"list":["rice flour","water"]}]
```

## See also

- Related glossary terms:
  - [Deep equality](https://developer.mozilla.org/en-US/docs/Glossary/Deep%20equality)
  - [Deep copy](https://developer.mozilla.org/en-US/docs/Glossary/Deep%20copy)
