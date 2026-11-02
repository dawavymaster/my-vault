---
title: MDN — Proxy() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ec0b41e5a49745c25be7b50f1da06cb3e5f2e89dfc582d83acc608d49b8c9af4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 316
---

# MDN — Proxy() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Meta programming](Web-JavaScript-Guide-Meta_programming--e05c35feb7.md) · [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) · [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) · [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) · [Object.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md) · [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Proxy.Proxy`

## Reference text

The **`Proxy()`** constructor creates [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) objects.

## Syntax

```js-nolint
new Proxy(target, handler)
```

> [!NOTE]
> `Proxy()` can only be constructed with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to call it without `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).

### Parameters

- `target`
  - : A target object to wrap with `Proxy`. It can be any sort of object,
    including a native array, a function, or even another proxy.
- `handler`
  - : An object whose properties are functions that define the behavior of the proxy when
    an operation is performed on it.

## Description

Use the `Proxy()` constructor to create a new `Proxy` object.
This constructor takes two mandatory arguments:

- `target` is the object for which you want to create the proxy
- `handler` is the object that defines the custom behavior of the proxy.

An empty handler will create a proxy that behaves, in almost all respects, exactly like
the target. By defining any of a set group of functions on the `handler`
object, you can customize specific aspects of the proxy's behavior. For example, by
defining `get()` you can provide a customized version of the target's
[property accessor](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md).

### Handler functions

This section lists all the handler functions you can define. Handler functions are
sometimes called _traps_, because they trap calls to the underlying target
object.

- [handler.apply()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-apply--b5b9f184f8.md)
  - : A trap for a function call.
- [handler.construct()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-construct--9a16ba5f7d.md)
  - : A trap for the [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator.
- [handler.defineProperty()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-definePropert--c967505f01.md)
  - : A trap for [Object.defineProperty](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md).
- [handler.deleteProperty()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-deletePropert--b3ef955fee.md)
  - : A trap for the [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator.
- [handler.get()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-get--73ff0f3182.md)
  - : A trap for getting property values.
- [handler.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getOwnPropert--b78783c2eb.md)
  - : A trap for [Object.getOwnPropertyDescriptor](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md).
- [handler.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-getPrototypeO--3e0d1f5ff0.md)
  - : A trap for [Object.getPrototypeOf](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf).
- [handler.has()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-has--252da38d2c.md)
  - : A trap for the [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator.
- [handler.isExtensible()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-isExtensible--843406fb38.md)
  - : A trap for [Object.isExtensible](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible).
- [handler.ownKeys()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-ownKeys--2a1e7d783d.md)
  - : A trap for [Object.getOwnPropertyNames](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) and
    [Object.getOwnPropertySymbols](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols).
- [handler.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-preventExtens--22616b4df1.md)
  - : A trap for [Object.preventExtensions](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md).
- [handler.set()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-set--56d7ce9712.md)
  - : A trap for setting property values.
- [handler.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy-setPrototypeO--7be0450444.md)
  - : A trap for [Object.setPrototypeOf](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md).

## Examples

### Selectively proxy property accessors

In this example the target has two properties, `notProxied` and
`proxied`. We define a handler that returns a different value for
`proxied`, and lets any other accesses through to the target.

```js
const target = {
  notProxied: "original value",
  proxied: "original value",
};

const handler = {
  get(target, prop, receiver) {
    if (prop === "proxied") {
      return "replaced value";
    }
    return Reflect.get(...arguments);
  },
};

const proxy = new Proxy(target, handler);

console.log(proxy.notProxied); // "original value"
console.log(proxy.proxied); // "replaced value"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy)

## See also

- [Meta programming](Web-JavaScript-Guide-Meta_programming--e05c35feb7.md) guide
- [Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md)
