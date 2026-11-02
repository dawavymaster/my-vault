---
title: MDN — handler.has()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/has
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff665f471d1eee3a171aaba6f1c94b28141c00ff6b96ef52c1f2e15bd46abf3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 280
---

# MDN — handler.has()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md) · [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md) · [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/has) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/has/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/has/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.has`

## Reference text

The **`handler.has()`** method is a trap for the `[[HasProperty]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as the [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator.

[MDN InteractiveExample — JavaScript Demo: handler.has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/has)

```js interactive-example
const handler = {
  has(target, key) {
    if (key[0] === "_") {
      return false;
    }
    return key in target;
  },
};

const monster = {
  _secret: "easily scared",
  eyeCount: 4,
};

const proxy = new Proxy(monster, handler);
console.log("eyeCount" in proxy);
// Expected output: true

console.log("_secret" in proxy);
// Expected output: false

console.log("_secret" in monster);
// Expected output: true
```

## Syntax

```js-nolint
new Proxy(target, {
  has(target, property) {
  }
})
```

### Parameters

The following parameters are passed to `has()` method. `this` is bound to the handler.

- `target`
  - : The target object.
- `property`
  - : A string or [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) representing the property name.

### Return value

The `has()` method must return a [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) indicating whether or not the property exists. Other values are [coerced to booleans](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md).

## Description

### Interceptions

This trap can intercept these operations:

- The [`in`](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator: `foo in proxy`
- [`with`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with) check: `with(proxy) { (foo); }`
- [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md)

Or any other operation that invokes the `[[HasProperty]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[HasProperty]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- A property cannot be reported as non-existent, if it exists as a non-configurable own property of the target object. That is, if [Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md) returns `configurable: false` for the property on `target`, the trap must return `true`.
- A property cannot be reported as non-existent, if it exists as an own property of the target object and the target object is not extensible. That is, if [Reflect.isExtensible()](Web-JavaScript-Reference-Global_Objects-Reflect-isExtensible--b88e5d8d16.md) returns `false` on `target`, and [Reflect.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md) returns a property descriptor for the property on `target`, the trap must return `true`.

## Examples

### Trapping the in operator

The following code traps the [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md) operator.

```js
const p = new Proxy(
  {},
  {
    has(target, prop) {
      console.log(`called: ${prop}`);
      return true;
    },
  },
);

console.log("a" in p);
// "called: a"
// true
```

The following code violates an invariant.

```js example-bad
const obj = { a: 10 };
Object.preventExtensions(obj);

const p = new Proxy(obj, {
  has(target, prop) {
    return false;
  },
});

"a" in p; // TypeError is thrown
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/has)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/has)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [in](Web-JavaScript-Reference-Operators-in--4c9a42a03d.md)
- [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md)
