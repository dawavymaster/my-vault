---
title: MDN — handler.setPrototypeOf()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/setPrototypeOf
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 91de1044b00b948df85bff7d1a0a1353139a57539d8d7086538c912503c022a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 330
---

# MDN — handler.setPrototypeOf()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) · [Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/setPrototypeOf) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/setprototypeof/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/setprototypeof/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.setPrototypeOf`

## Reference text

The **`handler.setPrototypeOf()`** method is a trap for the `[[SetPrototypeOf]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md).

[MDN InteractiveExample — JavaScript Demo: handler.setPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/setPrototypeOf)

```js interactive-example
const handler = {
  setPrototypeOf(monster, monsterProto) {
    monster.geneticallyModified = true;
    return false;
  },
};

const monsterProto = {};
const monster = {
  geneticallyModified: false,
};

const proxy = new Proxy(monster, handler);
// Object.setPrototypeOf(proxy, monsterProto); // Throws a TypeError

console.log(Reflect.setPrototypeOf(proxy, monsterProto));
// Expected output: false

console.log(monster.geneticallyModified);
// Expected output: true
```

## Syntax

```js-nolint
new Proxy(target, {
  setPrototypeOf(target, prototype) {
  }
})
```

### Parameters

The following parameters are passed to the `setPrototypeOf()` method. `this` is bound to the handler.

- `target`
  - : The target object.
- `prototype`
  - : The object's new prototype or `null`.

### Return value

The `setPrototypeOf()` method must return a [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether or not the prototype was successfully changed. Other values are [coerced to booleans](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md).

Many operations, including [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md), throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the `[[SetPrototypeOf]]` internal method returns `false`.

## Description

### Interceptions

This trap can intercept these operations:

- [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md)
- [Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md)

Or any other operation that invokes the `[[SetPrototypeOf]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[SetPrototypeOf]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- If the target object is not extensible, the prototype cannot be changed. That is, if [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) returns `false` on `target`, and `prototype` is not the same as the result of `Reflect.getPrototypeOf(target)`, then the trap must return a falsy value.

## Examples

If you want to disallow setting a new prototype for your object, your handler's
`setPrototypeOf()` method can either return `false`, or it can
throw an exception.

### Approach 1: Returning false

This approach means that any mutating operation that throws an exception on failure to
mutate, must create the exception itself.

For example, [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) will create and throw a
[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) itself. If the mutation is performed by an operation that
_doesn't_ ordinarily throw in case of failure, such as
[Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md), no exception will be thrown.

```js
const handlerReturnsFalse = {
  setPrototypeOf(target, newProto) {
    return false;
  },
};

const newProto = {},
  target = {};

const p1 = new Proxy(target, handlerReturnsFalse);
Object.setPrototypeOf(p1, newProto); // throws a TypeError
Reflect.setPrototypeOf(p1, newProto); // returns false
```

### Approach 2: Throwing an Exception

The latter approach will cause _any_ operation that attempts to mutate, to
throw. This approach is best if you want even non-throwing operations to throw on
failure, or you want to throw a custom exception value.

```js
const handlerThrows = {
  setPrototypeOf(target, newProto) {
    throw new Error("custom error");
  },
};

const newProto = {},
  target = {};

const p2 = new Proxy(target, handlerThrows);
Object.setPrototypeOf(p2, newProto); // throws new Error("custom error")
Reflect.setPrototypeOf(p2, newProto); // throws new Error("custom error")
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/setPrototypeOf)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/setPrototypeOf)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md)
- [Reflect.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Reflect-setPrototypeOf--cd16579884.md)
