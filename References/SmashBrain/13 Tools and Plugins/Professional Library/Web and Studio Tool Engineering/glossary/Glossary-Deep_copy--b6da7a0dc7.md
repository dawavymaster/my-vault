---
title: MDN — Deep copy
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Deep_copy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1f2def9d8138c8c3d403b3b13801765b6ec2dff0ff2b6dfe9833bb22688a6c1c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 660
---

# MDN — Deep copy

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTML DOM API](../web-api/Web-API-HTML_DOM_API--7b98315e5a.md) · [Transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) · [Window: structuredClone() method](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) · [WorkerGlobalScope: structuredClone() method](../web-api/Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md) · [Functions](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Deep_copy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/deep_copy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/deep_copy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **deep copy** of an object is a copy whose properties do not share the same references (point to the same underlying values) as those of the source object from which the copy was made. As a result, when you change either the source or the copy, you can be assured you're not causing the other object to change too. That behavior contrasts with the behavior of a [shallow copy](https://developer.mozilla.org/en-US/docs/Glossary/shallow%20copy), in which changes to nested properties in the source or the copy may cause the other object to change too.

Deep copying is usually implemented recursively as such:

1. A new object of the same type is created. The prototype chain may or may not be copied (and usually it is not), but for example deep copying an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) should result in an [Array](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) and not something else.
2. For each own property of the original object, a property with the same key and descriptors is defined on the new object.
3. Each new property's value is set to a deep copy of the original property's value. If the property's value is a primitive, no copying is done.
4. Any data that's not exposed as properties (such as [Map](../web-javascript/Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)) is deeply copied, provided that the implementation recognizes the object type and knows how to retrieve and set the data.
5. Usually there's some support for circular references.

Note that because JavaScript has no built-in mechanism that performs a true deep copy, library implementations often diverge on technical details, such as:

- Whether non-enumerable or symbol properties are copied
- Whether accessor properties are copied as accessors
- Whether prototype properties are copied
- What data structures support copying non-property data

The copy of an object whose properties all have primitive values fits the definition of both a deep copy and a [shallow copy](https://developer.mozilla.org/en-US/docs/Glossary/shallow%20copy). It is somewhat useless to talk about the depth of such a copy, though, because it has no nested properties and we usually talk about deep copying in the context of mutating nested properties.

In JavaScript, standard built-in object-copy operations ([spread syntax](../web-javascript/Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), [`Array.prototype.concat()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md), [`Array.prototype.slice()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), [`Array.from()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md), and [`Object.assign()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md)) do not create deep copies (instead, they create shallow copies).

One way to make a deep copy of a JavaScript object, if it can be [serialized](https://developer.mozilla.org/en-US/docs/Glossary/serialization), is to use [JSON.stringify()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) to convert the object to a JSON string, and then [JSON.parse()](../web-javascript/Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) to convert the string back into a (completely new) JavaScript object:

```js
const ingredientsList = ["noodles", { list: ["eggs", "flour", "water"] }];
const ingredientsListDeepCopy = JSON.parse(JSON.stringify(ingredientsList));
```

Because a deep copy shares no references with its source object, any changes made to the deep copy do not affect the source object.

```js
// Change the value of the 'list' property in ingredientsListDeepCopy.
ingredientsListDeepCopy[1].list = ["rice flour", "water"];
// The 'list' property does not change in ingredients_list.
console.log(ingredientsList[1].list);
// Array(3) [ "eggs", "flour", "water" ]
```

However, while the object in the code above is simple enough to be [serializable](https://developer.mozilla.org/en-US/docs/Glossary/serialization), many JavaScript objects are not serializable at all — for example, [functions](../web-javascript/Web-JavaScript-Guide-Functions--4bf49778b1.md) (with closures), [Symbols](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), objects that represent HTML elements in the [HTML DOM API](../web-api/Web-API-HTML_DOM_API--7b98315e5a.md), recursive data, and many other cases. Calling `JSON.stringify()` to serialize the objects will fail in such cases. Deep-copying these objects requires other APIs or libraries.

The web API [structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) also creates deep copies and has the advantage of allowing [transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) in the source to be _transferred_ to the new copy, rather than just cloned. It also handles more data types, such as `Error`. But note that `structuredClone()` isn't a feature of the JavaScript language itself — instead it's a feature of browsers and other JavaScript hosts that implement web APIs. And calling `structuredClone()` to clone a non-serializable object will fail in the same way that calling `JSON.stringify()` to serialize it will fail.

## See also

- Related glossary terms:
  - [Deep equality](https://developer.mozilla.org/en-US/docs/Glossary/Deep%20equality)
  - [Shallow copy](https://developer.mozilla.org/en-US/docs/Glossary/Shallow%20copy)
- [Window.structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md)
- [WorkerGlobalScope.structuredClone()](../web-api/Web-API-WorkerGlobalScope-structuredClone--afa1b83751.md)
