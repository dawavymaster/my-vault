---
title: MDN — handler.getPrototypeOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/getPrototypeOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4beba6dcbcb9c9681ebd52d8a2bcfd296375644a20116d5a656ca5b9a53a85bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — handler.getPrototypeOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [Reflect.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-getPrototypeOf--0617667422.md) · [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/getPrototypeOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/getprototypeof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/getprototypeof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.getPrototypeOf`

## Reference text

The **`handler.getPrototypeOf()`** method is a trap for the `[[GetPrototypeOf]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf).

[MDN InteractiveExample — JavaScript Demo: handler.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/getPrototypeOf)

```js interactive-example
const monster = {
  eyeCount: 4,
};

const monsterPrototype = {
  eyeCount: 2,
};

const handler = {
  getPrototypeOf(target) {
    return monsterPrototype;
  },
};

const proxy = new Proxy(monster, handler);

console.log(Object.getPrototypeOf(proxy) === monsterPrototype);
// Expected output: true

console.log(Object.getPrototypeOf(proxy).eyeCount);
// Expected output: 2
```

## Syntax

```js-nolint
new Proxy(target, {
  getPrototypeOf(target) {
  }
})
```

### Parameters

The following parameter is passed to the `getPrototypeOf()` method. `this` is bound to the handler.

- `target`
  - : The target object.

### Return value

The `getPrototypeOf()` method must return an object or `null`, representing the prototype of the target object.

## Description

### Interceptions

This trap can intercept these operations:

- [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf)
- [Reflect.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-getPrototypeOf--0617667422.md)
- [`__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto)
- [Object.prototype.isPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/isPrototypeOf)
- [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)

Or any other operation that invokes the `[[GetPrototypeOf]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[GetPrototypeOf]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- The result must be either an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) or `null`.
- If the target object is not extensible (that is, [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) returns `false` on `target`), the result must be the same as the result of `Reflect.getPrototypeOf(target)`.

## Examples

### Basic usage

```js
const obj = {};
const proto = {};
const handler = {
  getPrototypeOf(target) {
    console.log(target === obj); // true
    console.log(this === handler); // true
    return proto;
  },
};

const p = new Proxy(obj, handler);
console.log(Object.getPrototypeOf(p) === proto); // true
```

### Five ways to trigger the getPrototypeOf trap

```js
const obj = {};
const p = new Proxy(obj, {
  getPrototypeOf(target) {
    return Array.prototype;
  },
});
console.log(
  Object.getPrototypeOf(p) === Array.prototype, // true
  Reflect.getPrototypeOf(p) === Array.prototype, // true
  p.__proto__ === Array.prototype, // true
  Array.prototype.isPrototypeOf(p), // true
  p instanceof Array, // true
);
```

### Two kinds of exceptions

```js example-bad
const obj = {};
const p = new Proxy(obj, {
  getPrototypeOf(target) {
    return "foo";
  },
});
Object.getPrototypeOf(p); // TypeError: "foo" is not an object or null

const obj2 = Object.preventExtensions({});
const p2 = new Proxy(obj2, {
  getPrototypeOf(target) {
    return {};
  },
});
Object.getPrototypeOf(p2); // TypeError: expected same prototype value
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/getPrototypeOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/getPrototypeOf)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf)
- [Reflect.getPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-getPrototypeOf--0617667422.md)
