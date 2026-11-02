---
title: MDN — Object.prototype.toString()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2821ee7571af75c115557ce8995e3b490911697734c0e36f669f3af473f983cb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 840
---

# MDN — Object.prototype.toString()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.prototype.toString()](Web-JavaScript-Reference-Global_Objects-Array-toString--c161d1df2b.md) · [BigInt.prototype.toString()](Web-JavaScript-Reference-Global_Objects-BigInt-toString--c269a7e421.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/tostring/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/tostring/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Object.toString`

## Reference text

The **`toString()`** method of [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) instances returns a string representing this object. This method is meant to be overridden by derived objects for custom [type coercion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) logic.

[MDN InteractiveExample — JavaScript Demo: Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString)

```js interactive-example
const map = new Map();

console.log(map.toString());
// Expected output: "[object Map]"
```

## Syntax

```js-nolint
toString()
```

### Parameters

By default `toString()` takes no parameters. However, objects that inherit from `Object` may override it with their own implementations that do take parameters. For example, the [`Number.prototype.toString()`](Web-JavaScript-Reference-Global_Objects-Number-toString--7fa27dce66.md) and [`BigInt.prototype.toString()`](Web-JavaScript-Reference-Global_Objects-BigInt-toString--c269a7e421.md) methods take an optional `radix` parameter.

### Return value

A string representing the object.

## Description

JavaScript calls the `toString` method to [convert an object to a primitive value](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). You rarely need to invoke the `toString` method yourself; JavaScript automatically invokes it when encountering an object where a primitive value is expected.

This method is called in priority by [string conversion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), but [numeric conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and [primitive conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) call `valueOf()` in priority. However, because the base [`valueOf()`](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md) method returns an object, the `toString()` method is usually called in the end, unless the object overrides `valueOf()`. For example, `+[1]` returns `1`, because its [`toString()`](Web-JavaScript-Reference-Global_Objects-Array-toString--c161d1df2b.md) method returns `"1"`, which is then converted to a number.

All objects that inherit from `Object.prototype` (that is, all except [`null`-prototype objects](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)) inherit the `toString()` method. When you create a custom object, you can override `toString()` to call a custom method, so that your custom object can be converted to a string value. Alternatively, you can add a [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md) method, which allows even more control over the conversion process, and will always be preferred over `valueOf` or `toString` for any type conversion.

To use the base `Object.prototype.toString()` with an object that has it overridden (or to invoke it on `null` or `undefined`), you need to call [Function.prototype.call()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/call) or [Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/apply) on it, passing the object you want to inspect as the first parameter (called `thisArg`).

```js
const arr = [1, 2, 3];

arr.toString(); // "1,2,3"
Object.prototype.toString.call(arr); // "[object Array]"
```

`Object.prototype.toString()` returns `"[object Type]"`, where `Type` is the object type. If the object has a [`Symbol.toStringTag`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property whose value is a string, that value will be used as the `Type`. Many built-in objects, including [`Map`](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) and [`Symbol`](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), have a `Symbol.toStringTag`. Some objects predating ES6 do not have `Symbol.toStringTag`, but have a special tag nonetheless. They include (the tag is the same as the type name given below):

- [`Array`](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [`Function`](Web-JavaScript-Reference-Functions--89aa07a2e1.md) (anything whose [`typeof`](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) returns `"function"`)
- [`Error`](Web-JavaScript-Reference-Global_Objects-Error--dff41b59dd.md)
- [`Boolean`](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md)
- [`Number`](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)
- [`String`](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)
- [`Date`](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md)
- [`RegExp`](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md)

The [`arguments`](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) object returns `"[object Arguments]"`. Everything else, including user-defined classes, unless with a custom `Symbol.toStringTag`, will return `"[object Object]"`.

`Object.prototype.toString()` invoked on [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) and [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) returns `[object Null]` and `[object Undefined]`, respectively.

## Examples

### Overriding toString for custom objects

You can create a function to be called in place of the default `toString()` method. The `toString()` function you create should return a string value. If it returns an object and the method is called implicitly during [type conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md), then its result is ignored and the value of a related method, [valueOf()](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md), is used instead, or a `TypeError` is thrown if none of these methods return a primitive.

The following code defines a `Dog` class.

```js
class Dog {
  constructor(name, breed, color, sex) {
    this.name = name;
    this.breed = breed;
    this.color = color;
    this.sex = sex;
  }
}
```

If you call the `toString()` method, either explicitly or implicitly, on an instance of `Dog`, it returns the default value inherited from [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md):

```js
const theDog = new Dog("Gabby", "Lab", "chocolate", "female");

theDog.toString(); // "[object Object]"
`${theDog}`; // "[object Object]"
```

The following code overrides the default `toString()` method. This method generates a string containing the `name`, `breed`, `color`, and `sex` of the object.

```js
class Dog {
  constructor(name, breed, color, sex) {
    this.name = name;
    this.breed = breed;
    this.color = color;
    this.sex = sex;
  }
  toString() {
    return `Dog ${this.name} is a ${this.sex} ${this.color} ${this.breed}`;
  }
}
```

With the preceding code in place, any time an instance of `Dog` is used in a string context, JavaScript automatically calls the `toString()` method.

```js
const theDog = new Dog("Gabby", "Lab", "chocolate", "female");

`${theDog}`; // "Dog Gabby is a female chocolate Lab"
```

### Using toString() to detect object class

`toString()` can be used with every object and (by default) allows you to get its class.

```js
const toString = Object.prototype.toString;

toString.call(new Date()); // [object Date]
toString.call(new String()); // [object String]
// Math has its Symbol.toStringTag
toString.call(Math); // [object Math]

toString.call(undefined); // [object Undefined]
toString.call(null); // [object Null]
```

Using `toString()` in this way is unreliable; objects can change the behavior of `Object.prototype.toString()` by defining a [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property, leading to unexpected results. For example:

```js
const myDate = new Date();
Object.prototype.toString.call(myDate); // [object Date]

myDate[Symbol.toStringTag] = "myDate";
Object.prototype.toString.call(myDate); // [object myDate]

Date.prototype[Symbol.toStringTag] = "prototype polluted";
Object.prototype.toString.call(new Date()); // [object prototype polluted]
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/toString)

## See also

- [Polyfill of `Object.prototype.toString` with `Symbol.toStringTag` support in `core-js`](https://github.com/zloirock/core-js#ecmascript-object)
- [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf)
- [Number.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/prototype/toString)
- [Symbol.toPrimitive](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md)
- [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md)
