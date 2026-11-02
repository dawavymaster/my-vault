---
title: MDN — handler.construct()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/construct
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fecda02c62cb648ad7e8a3e35d01a47fcc04880430deb6aff06739782c70ebd8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 236
---

# MDN — handler.construct()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/construct) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/construct/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/proxy/construct/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Proxy.handler.construct`

## Reference text

The **`handler.construct()`** method is a trap for the `[[Construct]]` [object internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md), which is used by operations such as the [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. In order for the new operation to be valid on the resulting Proxy object, the target used to initialize the proxy must itself be a valid constructor.

[MDN InteractiveExample — JavaScript Demo: handler.construct()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/construct)

```js interactive-example
function Monster(disposition) {
  this.disposition = disposition;
}

const handler = {
  construct(target, args) {
    console.log(`Creating a ${target.name}`);
    // Expected output: "Creating a Monster"

    return new target(...args);
  },
};

const ProxiedMonster = new Proxy(Monster, handler);

console.log(new ProxiedMonster("fierce").disposition);
// Expected output: "fierce"
```

## Syntax

```js-nolint
new Proxy(target, {
  construct(target, argumentsList, newTarget) {
  }
})
```

### Parameters

The following parameters are passed to the `construct()` method. `this` is bound to the handler.

- `target`
  - : The target constructor object.
- `argumentsList`
  - : An [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) containing the arguments passed to the constructor.
- `newTarget`
  - : The constructor that was originally called.

### Return value

The `construct()` method must return an object, representing the newly created object.

## Description

### Interceptions

This trap can intercept these operations:

- The [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator: `new myFunction(...args)`
- [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md)

Or any other operation that invokes the `[[Construct]]` [internal method](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md).

### Invariants

The proxy's `[[Construct]]` internal method throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if the handler definition violates one of the following invariants:

- The `target` must be a constructor itself.
- The result must be an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md).

## Examples

### Trapping the new operator

The following code traps the [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator.

```js
const p = new Proxy(function () {}, {
  construct(target, argumentsList, newTarget) {
    console.log(`called: ${argumentsList}`);
    return { value: argumentsList[0] * 10 };
  },
});

console.log(new p(1).value); // "called: 1"
// 10
```

The following code violates the invariant.

```js example-bad
const p = new Proxy(function () {}, {
  construct(target, argumentsList, newTarget) {
    return 1;
  },
});

new p(); // TypeError is thrown
```

The following code improperly initializes the proxy. The `target` in Proxy initialization must itself be a valid constructor for the [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator.

```js example-bad
const p = new Proxy(
  {},
  {
    construct(target, argumentsList, newTarget) {
      return {};
    },
  },
);

new p(); // TypeError is thrown, "p" is not a constructor
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/construct)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/Proxy/construct)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
- [`Proxy()` constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md)
- [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)
- [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md)
