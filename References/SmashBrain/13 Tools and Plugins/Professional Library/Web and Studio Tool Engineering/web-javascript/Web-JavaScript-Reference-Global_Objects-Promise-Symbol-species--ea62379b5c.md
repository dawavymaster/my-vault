---
title: MDN — Promise[Symbol.species]
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/Symbol.species
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfb44b240a7288a5f6b50628eb397d7e7623880dd23aeeef303fb263fdb49771
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 317
---

# MDN — Promise[Symbol.species]

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) · [Promise() constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) · [Promise.prototype.catch()](Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md) · [Promise.prototype.finally()](Web-JavaScript-Reference-Global_Objects-Promise-finally--15372ae3b8.md) · [Promise.prototype.then()](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md) · [Symbol.species](Web-JavaScript-Reference-Global_Objects-Symbol-species--37cbaab693.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/Symbol.species) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/symbol.species/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/promise/symbol.species/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-accessor-property`
- browser-compat: `javascript.builtins.Promise.@@species`

## Reference text

The **`Promise[Symbol.species]`** static accessor property returns the constructor used to construct return values from promise methods.

> [!WARNING]
> The existence of `[Symbol.species]` allows execution of arbitrary code and may create security vulnerabilities. It also makes certain optimizations much harder. Engine implementers are [investigating whether to remove this feature](https://github.com/tc39/proposal-rm-builtin-subclassing). Avoid relying on it if possible.

## Syntax

```js-nolint
Promise[Symbol.species]
```

### Return value

The value of the constructor (`this`) on which `get [Symbol.species]` was called. The return value is used to construct return values from promise chaining methods that create new promises.

## Description

The `[Symbol.species]` accessor property returns the default constructor for `Promise` objects. Subclass constructors may override it to change the constructor assignment. The default implementation is basically:

```js
// Hypothetical underlying implementation for illustration
class Promise {
  static get [Symbol.species]() {
    return this;
  }
}
```

Because of this polymorphic implementation, `[Symbol.species]` of derived subclasses would also return the constructor itself by default.

```js
class SubPromise extends Promise {}
SubPromise[Symbol.species] === SubPromise; // true
```

Promise chaining methods — [`then()`](Web-JavaScript-Reference-Global_Objects-Promise-then--98a4b0ed2d.md), [`catch()`](Web-JavaScript-Reference-Global_Objects-Promise-catch--bbb1d04e41.md), and [`finally()`](Web-JavaScript-Reference-Global_Objects-Promise-finally--15372ae3b8.md) — return new promise objects. They get the constructor to construct the new promise through `this.constructor[Symbol.species]`. If `this.constructor` is `undefined`, or if `this.constructor[Symbol.species]` is `undefined` or `null`, the default [Promise()](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) constructor is used. Otherwise, the constructor returned by `this.constructor[Symbol.species]` is used to construct the new promise object.

## Examples

### Species in ordinary objects

The `Symbol.species` property returns the default constructor function, which is the `Promise` constructor for `Promise`.

```js
Promise[Symbol.species]; // [Function: Promise]
```

### Species in derived objects

In an instance of a custom `Promise` subclass, such as `MyPromise`, the `MyPromise` species is the `MyPromise` constructor. However, you might want to override this, in order to return parent `Promise` objects in your derived class methods.

```js
class MyPromise extends Promise {
  // Override MyPromise species to the parent Promise constructor
  static get [Symbol.species]() {
    return Promise;
  }
}
```

By default, promise methods would return promises with the type of the subclass.

```js
class MyPromise extends Promise {
  someValue = 1;
}

console.log(MyPromise.resolve(1).then(() => {}).someValue); // 1
```

By overriding `[Symbol.species]`, the promise methods will return the base `Promise` type.

```js
class MyPromise extends Promise {
  someValue = 1;
  static get [Symbol.species]() {
    return Promise;
  }
}

console.log(MyPromise.resolve(1).then(() => {}).someValue); // undefined
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/Symbol.species)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/Symbol.species)

## See also

- [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md)
- [Symbol.species](Web-JavaScript-Reference-Global_Objects-Symbol-species--37cbaab693.md)
