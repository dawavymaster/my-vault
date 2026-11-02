---
title: MDN — Function.prototype[Symbol.hasInstance]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Symbol.hasInstance
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d3265ac4e4032bb6805a4a51e5d43e2e3aa915b644fbccf8dd6b092779f180e4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 344
---

# MDN — Function.prototype[Symbol.hasInstance]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Function.prototype.bind()](Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md) · [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Symbol.hasInstance) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/symbol.hasinstance/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/symbol.hasinstance/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Function.@@hasInstance`

## Reference text

The **`[Symbol.hasInstance]()`** method of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) instances specifies the default procedure for determining if a constructor function recognizes an object as one of the constructor's instances. It is called by the [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator.

## Syntax

```js-nolint
func[Symbol.hasInstance](value)
```

### Parameters

- `value`
  - : The object to test. Primitive values always return `false`.

### Return value

`true` if `func.prototype` is in the prototype chain of `value`; otherwise, `false`. Always returns `false` if `value` is not an object or `this` is not a function. If `this` is a [bound function](Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md), returns the result of an `instanceof` test on `value` and the underlying target function.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `this` is not a bound function and `this.prototype` is not an object.

## Description

The [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator calls the [`[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) method of the right-hand side whenever such a method exists. Because all functions inherit from `Function.prototype` by default, they would all have the `[Symbol.hasInstance]()` method, so most of the time, the `Function.prototype[Symbol.hasInstance]()` method specifies the behavior of `instanceof` when the right-hand side is a function. This method implements the default behavior of the `instanceof` operator (the same algorithm when `constructor` has no `[Symbol.hasInstance]()` method).

Unlike most methods, the `Function.prototype[Symbol.hasInstance]()` property is non-configurable and non-writable. This is a security feature to prevent the underlying target function of a bound function from being obtainable. See [this Stack Overflow answer](https://stackoverflow.com/questions/38215027/trying-to-understand-the-official-es6-spec-regarding-symbol-hasinstance/38215392#38215392) for an example.

## Examples

### Reverting to default instanceof behavior

You would rarely need to call this method directly. Instead, this method is called by the `instanceof` operator. You should expect the two results to usually be equivalent.

```js
class Foo {}
const foo = new Foo();
console.log(foo instanceof Foo === Foo[Symbol.hasInstance](foo)); // true
```

You may want to use this method if you want to invoke the default `instanceof` behavior, but you don't know if a constructor has an overridden `[Symbol.hasInstance]()` method.

```js
class Foo {
  static [Symbol.hasInstance](value) {
    // A custom implementation
    return false;
  }
}

const foo = new Foo();
console.log(foo instanceof Foo); // false
console.log(Function.prototype[Symbol.hasInstance].call(Foo, foo)); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Symbol.hasInstance)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/Symbol.hasInstance)

## See also

- [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md)
- [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md)
