---
title: MDN — Symbol.hasInstance
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e4cb9f519466f71540c505a4a2d20c36e42e922516128b76a76f124856ff62b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 293
---

# MDN — Symbol.hasInstance

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) · [Function.prototypeSymbol.hasInstance()](Web-JavaScript-Reference-Global_Objects-Function-Symbol-hasInstan--4a71d354cd.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/hasinstance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/hasinstance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Symbol.hasInstance`

## Reference text

The **`Symbol.hasInstance`** static data property represents the [well-known symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) `Symbol.hasInstance`. The [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator looks up this symbol on its right-hand operand for the method used to determine if the constructor object recognizes an object as its instance.

[MDN InteractiveExample — JavaScript Demo: Symbol.hasInstance](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance)

```js interactive-example
class Array1 {
  static [Symbol.hasInstance](instance) {
    return Array.isArray(instance);
  }
}

console.log([] instanceof Array1);
// Expected output: true
```

## Value

The well-known symbol `Symbol.hasInstance`.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance)

## Description

The `instanceof` operator uses the following algorithm to calculate the return value of `object instanceof constructor`:

1. If `constructor` has a `[Symbol.hasInstance]()` method, then call it with `object` as the first argument and return the result, [coerced to a boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md). Throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if `constructor` is not an object, or if `constructor[Symbol.hasInstance]` is not one of `null`, `undefined`, or a function.
2. Otherwise, if `constructor` doesn't have a `[Symbol.hasInstance]()` method (`constructor[Symbol.hasInstance]` is `null` or `undefined`), then determine the result using the same algorithm as [`Function.prototype[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Function-Symbol-hasInstan--4a71d354cd.md). Throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if `constructor` is not a function.

Because all functions inherit from `Function.prototype` by default, most of the time, the [`Function.prototype[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Function-Symbol-hasInstan--4a71d354cd.md) method specifies the behavior of `instanceof` when the right-hand side is a function.

## Examples

### Custom instanceof behavior

You could implement your custom `instanceof` behavior like this, for example:

```js
class MyArray {
  static [Symbol.hasInstance](instance) {
    return Array.isArray(instance);
  }
}
console.log([] instanceof MyArray); // true
```

```js
function MyArray() {}
Object.defineProperty(MyArray, Symbol.hasInstance, {
  value(instance) {
    return Array.isArray(instance);
  },
});
console.log([] instanceof MyArray); // true
```

### Checking the instance of an object

Just in the same manner at which you can check if an object is an instance of a class using the `instanceof` keyword, we can also use `Symbol.hasInstance` for such checks.

```js
class Animal {
  constructor() {}
}

const cat = new Animal();

console.log(Animal[Symbol.hasInstance](cat)); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/hasInstance)

## See also

- [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
- [`Function.prototype[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Function-Symbol-hasInstan--4a71d354cd.md)
