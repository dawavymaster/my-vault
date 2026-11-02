---
title: 'MDN — Function: prototype'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 995e6ebd3a9634f0ee6cb49d2ee5a1da5547b9cc4deda456ccc88a951a31b2a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 600
---

# MDN — Function: prototype

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) · [Public class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) · [Static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md) · [BigInt() constructor](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/prototype/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/prototype/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-data-property`
- spec-urls: `https://tc39.es/ecma262/multipage/fundamental-objects.html#sec-function-instances-prototype`

## Reference text

The **`prototype`** data property of a [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) instance is used when the function is used as a constructor with the [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator. It will become the new object's prototype.

> [!NOTE]
> Not all [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) objects have the `prototype` property — see [description](#description).

## Value

An object.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype)

> [!NOTE]
> [Classes](Web-JavaScript-Reference-Classes--c65d330ac0.md) are a type of function, so most of the description here applies to the `prototype` property of classes too. The only salient difference is that the `prototype` property of a class is not writable.

## Description

When a function is called with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md), the constructor's `prototype` property will become the resulting object's prototype.

```js
function Ctor() {}
const inst = new Ctor();
console.log(Object.getPrototypeOf(inst) === Ctor.prototype); // true
```

You can read [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) for more information about the interactions between a constructor function's `prototype` property and the resulting object's prototype.

A function having a `prototype` property is not sufficient for it to be eligible as a constructor. [Generator functions](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md) have a `prototype` property, but cannot be called with `new`:

```js
async function* asyncGeneratorFunction() {}
function* generatorFunction() {}
```

Instead, generator functions' `prototype` property is used when they are called _without_ `new`. The `prototype` property will become the returned [`Generator`](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) object's prototype.

In addition, some functions may have a `prototype` but throw unconditionally when called with `new`. For example, the [`Symbol()`](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md) and [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) functions throw when called with `new`, because `Symbol.prototype` and `BigInt.prototype` are only intended to provide methods for the primitive values, but the wrapper objects should not be directly constructed.

The following functions do not have `prototype`, and are therefore ineligible as constructors, even if a `prototype` property is later manually assigned:

```js
const method = { foo() {} }.foo;
const arrowFunction = () => {};
async function asyncFunction() {}
```

The following are valid constructors that have `prototype`:

```js
class Class {}
function fn() {}
```

A [bound function](Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md) does not have a `prototype` property, but may be constructable. When it's constructed, the target function is constructed instead, and if the target function is constructable, it would return a normal instance.

```js
const boundFunction = function () {}.bind(null);
```

A function's `prototype` property, by default, is a plain object with one property: [`constructor`](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md), which is a reference to the function itself. The `constructor` property is writable, non-enumerable, and configurable.

If the `prototype` of a function is reassigned with something other than an [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md), when the function is called with `new`, the returned object's prototype would be `Object.prototype` instead. (In other words, `new` ignores the `prototype` property and constructs a plain object.)

```js
function Ctor() {}
Ctor.prototype = 3;
console.log(Object.getPrototypeOf(new Ctor()) === Object.prototype); // true
```

## Examples

### Changing the prototype of all instances by mutating the prototype property

```js
function Ctor() {}
const p1 = new Ctor();
const p2 = new Ctor();
Ctor.prototype.prop = 1;
console.log(p1.prop); // 1
console.log(p2.prop); // 1
```

### Adding a non-method property to a class's prototype property

[Class fields](Web-JavaScript-Reference-Classes-Public_class_fields--98c146e0c2.md) add properties to each instance. Class methods declare _function_ properties on the prototype. However, there's no way to add a non-function property to the prototype. In case you want to share static data between all instances (for example, [`Error.prototype.name`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Error/name) is the same between all error instances), you can manually assign it on the `prototype` of a class.

```js
class Dog {
  constructor(name) {
    this.name = name;
  }
}

Dog.prototype.species = "dog";

console.log(new Dog("Jack").species); // "dog"
```

This can be made more ergonomic using [static initialization blocks](Web-JavaScript-Reference-Classes-Static_initialization_blocks--2f939cd57a.md), which are called when the class is initialized.

```js
class Dog {
  static {
    Dog.prototype.species = "dog";
  }
  constructor(name) {
    this.name = name;
  }
}

console.log(new Dog("Jack").species); // "dog"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype)

## See also

- [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md)
- [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)
