---
title: MDN — handler.ownKeys()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/ownKeys
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd37754dd670642e8844e09437be1f475996116489c14b3c60541f44a0ff56a9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — handler.ownKeys()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) · [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/ownKeys) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/ownkeys/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/ownkeys/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.ownKeys`

## Reference text

The **`handler.ownKeys()`** method is a trap for the `[[OwnPropertyKeys]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md), [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md), etc.

[MDN InteractiveExample — JavaScript Demo: handler.ownKeys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/ownKeys)

```js interactive-example
const monster = {
  _age: 111,
  [Symbol("secret")]: "I am scared!",
  eyeCount: 4,
};

const handler = {
  ownKeys(target) {
    return Reflect.ownKeys(target);
  },
};

const proxy = new Proxy(monster, handler);

for (const key of Object.keys(proxy)) {
  console.log(key);
  // Expected output: "_age"
  // Expected output: "eyeCount"
}
```

## Syntax

```js-nolint
new Proxy(target, {
  ownKeys(target) {
  }
})
```

### Parameters

The following parameter is passed to the `ownKeys()` method. `this` is bound to the handler.

- `target`
  - : The target object.

### Return value

The `ownKeys()` method must return an [array-like object](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) where each element is either a [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or a [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) containing no duplicate items.

## Description

### Interceptions

This trap can intercept these operations:

- [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)
- [Object.getOwnPropertySymbols()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols)
- [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)
- [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)

Or any other operation that invokes the `[[OwnPropertyKeys]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[OwnPropertyKeys]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- The result is an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md).
- The list of keys contains no duplicate values.
- The type of each key is either a [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or a [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md).
- The result list must contain the keys of all non-configurable own properties of the target object. That is, for all keys returned by [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md) on the target object, if the key reports `configurable: false` by [Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md), then the key must be included in the result List.
- If the target object is not extensible, then the result list must contain all the keys of the own properties of the target object and no other values. That is, if [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) returns `false` on `target`, then the result list must contain the same values as the result of [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md) on `target`.

## Examples

### Trapping of getOwnPropertyNames

The following code traps [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md).

```js
const p = new Proxy(
  {},
  {
    ownKeys(target) {
      console.log("called");
      return ["a", "b", "c"];
    },
  },
);

console.log(Object.getOwnPropertyNames(p));
// "called"
// [ 'a', 'b', 'c' ]
```

The following code violates an invariant.

```js example-bad
const obj = {};
Object.defineProperty(obj, "a", {
  configurable: false,
  enumerable: true,
  value: 10,
});

const p = new Proxy(obj, {
  ownKeys(target) {
    return [123, 12.5, true, false, undefined, null, {}, []];
  },
});

console.log(Object.getOwnPropertyNames(p));

// TypeError: proxy [[OwnPropertyKeys]] must return an array
// with only string and symbol elements
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/ownKeys)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/ownKeys)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)
- [Reflect.ownKeys()](Web-JavaScript-Reference-Global_Objects-Reflect-ownKeys--bb665632a9.md)
