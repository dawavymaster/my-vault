---
title: MDN — Reflect.getOwnPropertyDescriptor()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect/getOwnPropertyDescriptor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f6674f2337e18efb8d71d4ae2be3f934b47afef4793146b3bf5770b39c7f9502
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 202
---

# MDN — Reflect.getOwnPropertyDescriptor()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [handler.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getOwnPropert--b78783c2eb.md) · [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect/getOwnPropertyDescriptor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/reflect/getownpropertydescriptor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/reflect/getownpropertydescriptor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Reflect.getOwnPropertyDescriptor`

## Reference text

The **`Reflect.getOwnPropertyDescriptor()`** static method is like [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md). It returns a property descriptor of the given property if it exists on the object, [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) otherwise.

[MDN InteractiveExample — JavaScript Demo: Reflect.getOwnPropertyDescriptor()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect/getOwnPropertyDescriptor)

```js interactive-example
const object = {
  property1: 42,
};

console.log(Reflect.getOwnPropertyDescriptor(object, "property1").value);
// Expected output: 42

console.log(Reflect.getOwnPropertyDescriptor(object, "property2"));
// Expected output: undefined

console.log(Reflect.getOwnPropertyDescriptor(object, "property1").writable);
// Expected output: true
```

## Syntax

```js-nolint
Reflect.getOwnPropertyDescriptor(target, propertyKey)
```

### Parameters

- `target`
  - : The target object in which to look for the property.
- `propertyKey`
  - : The name of the property to get an own property descriptor for.

### Return value

A property descriptor object if the property exists as an own property of `target`; otherwise, [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `target` is not an object.

## Description

`Reflect.getOwnPropertyDescriptor()` provides the reflective semantic of retrieving the property descriptor of an object. The only difference with [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) is how non-object targets are handled. `Reflect.getOwnPropertyDescriptor()` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the target is not an object, while `Object.getOwnPropertyDescriptor()` coerces it to an object.

`Reflect.getOwnPropertyDescriptor()` invokes the `[[GetOwnProperty]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) of `target`.

## Examples

### Using Reflect.getOwnPropertyDescriptor()

```js
Reflect.getOwnPropertyDescriptor({ x: "hello" }, "x");
// {value: "hello", writable: true, enumerable: true, configurable: true}

Reflect.getOwnPropertyDescriptor({ x: "hello" }, "y");
// undefined

Reflect.getOwnPropertyDescriptor([], "length");
// {value: 0, writable: true, enumerable: false, configurable: false}
```

### Difference with Object.getOwnPropertyDescriptor()

If the `target` argument to this method is not an object (a primitive), then it will cause a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). With [Object.getOwnPropertyDescriptor](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md), a non-object first argument will be coerced to an object at first.

```js
Reflect.getOwnPropertyDescriptor("foo", 0);
// TypeError: "foo" is not non-null object

Object.getOwnPropertyDescriptor("foo", 0);
// { value: "f", writable: false, enumerable: true, configurable: false }
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect/getOwnPropertyDescriptor)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Reflect/getOwnPropertyDescriptor)

## See also

- [Polyfill of `Reflect.getOwnPropertyDescriptor` in `core-js`](https://github.com/zloirock/core-js#ecmascript-reflect)
- [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md)
- [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md)
- [`handler.getOwnPropertyDescriptor()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getOwnPropert--b78783c2eb.md)
