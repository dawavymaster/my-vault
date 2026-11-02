---
title: MDN — TypeError
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d76bbd2f6161cc68a0782964d8b81a9d12cfffb7bb2cfc68de82f6f5835fd243
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — TypeError

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: structuredClone() method](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) · [Worker](../web-api/Web-API-Worker--631c914a06.md) · [Worker: postMessage() method](../web-api/Web-API-Worker-postMessage--ae9f29577b.md) · [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typeerror/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/typeerror/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.TypeError`

## Reference text

The **`TypeError`** object represents an error when an operation could not be performed, typically (but not exclusively) when a value is not of the expected type.

A `TypeError` may be thrown when:

- an operand or argument passed to a function is incompatible with the type expected by that operator or function; or
- when attempting to modify a value that cannot be changed; or
- when attempting to use a value in an inappropriate way.

`TypeError` is a [serializable object](https://developer.mozilla.org/en-US/docs/Glossary/serializable%20object), so it can be cloned with [structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) or copied between [Workers](../web-api/Web-API-Worker--631c914a06.md) using [postMessage()](../web-api/Web-API-Worker-postMessage--ae9f29577b.md).

`TypeError` is a subclass of [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md).

## Constructor

- [TypeError()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError/TypeError)
  - : Creates a new `TypeError` object.

## Instance properties

_Also inherits instance properties from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

These properties are defined on `TypeError.prototype` and shared by all `TypeError` instances.

- [TypeError.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `TypeError` instances, the initial value is the [TypeError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError/TypeError) constructor.
- [TypeError.prototype.name](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name)
  - : Represents the name for the type of error. For `TypeError.prototype.name`, the initial value is `"TypeError"`.

## Instance methods

_Inherits instance methods from its parent [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)_.

## Examples

### Catching a TypeError

```js
try {
  null.f();
} catch (e) {
  console.log(e instanceof TypeError); // true
  console.log(e.message); // "null has no properties"
  console.log(e.name); // "TypeError"
  console.log(e.stack); // Stack of the error
}
```

### Creating a TypeError

```js
try {
  throw new TypeError("Hello");
} catch (e) {
  console.log(e instanceof TypeError); // true
  console.log(e.message); // "Hello"
  console.log(e.name); // "TypeError"
  console.log(e.stack); // Stack of the error
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypeError)

## See also

- [Error](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
