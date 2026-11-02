---
title: MDN — handler.isExtensible()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/isExtensible
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e44adab55b4793be778e9aba9eeebfecf9e9829ef15287f6b11ef665c5b6c70
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — handler.isExtensible()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) · [Reflect.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Reflect-preventExtensions--4cced3fcee.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/isExtensible) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/isextensible/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/isextensible/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.isExtensible`

## Reference text

The **`handler.isExtensible()`** method is a trap for the `[[IsExtensible]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible).

[MDN InteractiveExample — JavaScript Demo: handler.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/isExtensible)

```js interactive-example
const monster = {
  canEvolve: true,
};

const handler = {
  isExtensible(target) {
    return Reflect.isExtensible(target);
  },
  preventExtensions(target) {
    target.canEvolve = false;
    return Reflect.preventExtensions(target);
  },
};

const proxy = new Proxy(monster, handler);

console.log(Object.isExtensible(proxy));
// Expected output: true

console.log(monster.canEvolve);
// Expected output: true

Object.preventExtensions(proxy);

console.log(Object.isExtensible(proxy));
// Expected output: false

console.log(monster.canEvolve);
// Expected output: false
```

## Syntax

```js-nolint
new Proxy(target, {
  isExtensible(target) {
  }
})
```

### Parameters

The following parameter is passed to the `isExtensible()` method. `this` is bound to the handler.

- `target`
  - : The target object.

### Return value

The `isExtensible()` method must return a [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether or not the target object is extensible. Other values are [coerced to booleans](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md).

## Description

### Interceptions

This trap can intercept these operations:

- [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible)
- [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md)

Or any other operation that invokes the `[[IsExtensible]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[IsExtensible]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- The result must be the same as [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) on the target object.

## Examples

### Trapping of isExtensible

The following code traps [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible).

```js
const p = new Proxy(
  {},
  {
    isExtensible(target) {
      console.log("called");
      return true;
    },
  },
);

console.log(Object.isExtensible(p));
// "called"
// true
```

The following code violates the invariant.

```js example-bad
const p = new Proxy(
  {},
  {
    isExtensible(target) {
      return false;
    },
  },
);

Object.isExtensible(p); // TypeError is thrown
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/isExtensible)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/isExtensible)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible)
- [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md)
- [Reflect.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Reflect-preventExtensions--4cced3fcee.md)
