---
title: MDN — Proxy.revocable()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/revocable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2d6c65709b497aa9eaf8f5e4b175fcf5a6848f5cd306d2eb1a9b1da80097d6a6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 443
---

# MDN — Proxy.revocable()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Closures](Web-JavaScript-Guide-Closures--8690251b62.md) · [Memory management](Web-JavaScript-Guide-Memory_management--5a65ce8083.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) · [Proxy() constructor](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/revocable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/revocable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/proxy/revocable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Proxy.revocable`

## Reference text

The **`Proxy.revocable()`** static method creates a revocable [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md) object.

## Syntax

```js-nolint
Proxy.revocable(target, handler)
```

### Parameters

- `target`
  - : A target object to wrap with `Proxy`. It can be any sort of object, including a native array, a function, or even another proxy.
- `handler`
  - : An object whose properties are functions defining the behavior of `proxy` when an operation is performed on it.

### Return value

A plain object with the following two properties:

- `proxy`
  - : A Proxy object exactly the same as one created with a [`new Proxy(target, handler)`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) call.
- `revoke`
  - : A function with no parameters to revoke (switch off) the `proxy`.

## Description

The `Proxy.revocable()` factory function is the same as the [`Proxy()`](Web-JavaScript-Reference-Global_Objects-Proxy-Proxy--76652b69ce.md) constructor, except that in addition to creating a proxy object, it also creates a `revoke` function that can be called to disable the proxy. The proxy object and the `revoke` function are wrapped in a plain object.

The `revoke` function does not take any parameters, nor does it rely on the `this` value. The created `proxy` object is attached to the `revoke` function as a [private field](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) that the `revoke` function accesses on itself when called (the existence of the private field is not observable from the outside, but it has implications on how garbage collection happens). The `proxy` object is _not_ captured within the [closure](Web-JavaScript-Guide-Closures--8690251b62.md) of the `revoke` function (which will make garbage collection of `proxy` impossible if `revoke` is still alive).

After the `revoke()` function gets called, the proxy becomes unusable: any trap to a handler throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). Once a proxy is revoked, it remains revoked, and calling `revoke()` again has no effect — in fact, the call to `revoke()` detaches the `proxy` object from the `revoke` function, so the `revoke` function will not be able to access the proxy again at all. If the proxy is not referenced elsewhere, it will then be eligible for garbage collection. The `revoke` function also detaches `target` and `handler` from the `proxy`, so if `target` is not referenced elsewhere, it will also be eligible for garbage collection, even when its proxy is still alive, since there's no longer a way to meaningfully interact with the target object.

Letting users interact with an object through a revocable proxy allows you to [control the lifetime](Web-JavaScript-Guide-Memory_management--5a65ce8083.md) of the object exposed to the user — you can make the object garbage-collectable even when the user is still holding a reference to its proxy.

## Examples

### Using Proxy.revocable()

```js
const revocable = Proxy.revocable(
  {},
  {
    get(target, name) {
      return `[[${name}]]`;
    },
  },
);
const proxy = revocable.proxy;
console.log(proxy.foo); // "[[foo]]"

revocable.revoke();

console.log(proxy.foo); // TypeError is thrown
proxy.foo = 1; // TypeError again
delete proxy.foo; // still TypeError
typeof proxy; // "object", typeof doesn't trigger any trap
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/revocable)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Proxy/revocable)

## See also

- [Proxy](Web-JavaScript-Reference-Global_Objects-Proxy--f21d533422.md)
