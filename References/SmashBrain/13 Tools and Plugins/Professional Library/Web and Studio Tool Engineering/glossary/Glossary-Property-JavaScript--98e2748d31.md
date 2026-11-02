---
title: MDN — Property (JavaScript)
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Property/JavaScript
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9b8a01b670b366eb4f854ff17c91e9ad0f2c09314773435993accdcd99891800
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 439
---

# MDN — Property (JavaScript)

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Method](Glossary-Method--98e0a4bee4.md) · [Advanced JavaScript objects](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md) · [JavaScript data types and data structures](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Enumerability and ownership of properties](../web-javascript/Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Inheritance and the prototype chain](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [Working with objects](../web-javascript/Web-JavaScript-Guide-Working_with_objects--5b1504f144.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Property/JavaScript) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/property/javascript/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/property/javascript/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **JavaScript property** is a member of an [object](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) that associates a key with a value. A JavaScript object is a data structure that stores a collection of properties.

A property consists of the following parts:

- A _name_ (also called a _key_), which is either a [string](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or a [symbol](../web-javascript/Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md).
- A _value_, which can be any JavaScript value. A property that has a function as its value may also be called a [method](Glossary-Method--98e0a4bee4.md).
- Some _attributes_, which specify how the property can be read and written. A property may have the `configurable`, `enumerable`, and `writable` attributes.

[Accessor properties](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md) do not have an actual "value". The value is represented indirectly through a pair of functions, one (the getter) invoked when reading the value and one (the setter) invoked when setting the value. However, accessor properties behave like regular data properties on the surface, because the getter and setter functions are invoked automatically and are typically transparent to JavaScript code.

The property's value (including the getter and setter) and its attributes are stored in a data record called the _property descriptor_. Many methods, such as [Object.getOwnPropertyDescriptor()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) and [Object.defineProperty()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md), work with property descriptors.

The term _property_ itself does not correspond to any JavaScript value — it's an abstract concept. For example, in the following code:

```js
const obj = {
  a: 1,
  b() {},
};
```

The object `obj` has two properties. The first one has `"a"` as the key and `1` as the value. The second one has `"b"` as the key and a function as the value (using the [method syntax](../web-javascript/Web-JavaScript-Reference-Functions-Method_definitions--a7f94f52ad.md)). The `"a"` – `1`, `"b"` – `function` associations are the properties of the object.

In the context of [classes](../web-javascript/Web-JavaScript-Reference-Classes--c65d330ac0.md), properties can be divided into _instance properties_, which are owned by each instance, and _static properties_, which are owned by the class and hold data common to all instances. In the context of [inheritance](../web-javascript/Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md), properties can also be divided into _own properties_, which are owned by the object itself, and _inherited properties_, which are owned by objects in the prototype chain of the object.

For more information about reading and writing properties, see [working with objects](../web-javascript/Web-JavaScript-Guide-Working_with_objects--5b1504f144.md).

## See also

- [Property (programming)](https://en.wikipedia.org/wiki/Property_(programming)) on Wikipedia
- [Introduction to object-oriented JavaScript](../learn_web_development/Learn_web_development-Extensions-Advanced_JavaScript_objects--9d504bb454.md)
- [Object properties](../web-javascript/Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [Enumerability and ownership of properties](../web-javascript/Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md)
