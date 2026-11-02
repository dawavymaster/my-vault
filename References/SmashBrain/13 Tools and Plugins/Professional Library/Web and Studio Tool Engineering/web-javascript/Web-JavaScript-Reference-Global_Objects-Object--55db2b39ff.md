---
title: MDN — Object
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0016e9d4dd091578472bdbc6b7581952147e14a1da63770aa50fe392b71cb09f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2199
---

# MDN — Object

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Global object](../glossary/Glossary-Global_object--1482473b73.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/object/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Object`

## Reference text

The **`Object`** type represents one of [JavaScript's data types](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). It is used to store various keyed collections and more complex entities. Objects can be created using the [Object()](Web-JavaScript-Reference-Global_Objects-Object-Object--2e8d8b8b5c.md) constructor or the [object initializer / literal syntax](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md).

## Description

Nearly all [objects](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) in JavaScript are instances of `Object`; a typical object inherits properties (including methods) from `Object.prototype`, although these properties may be shadowed (a.k.a. overridden). The only objects that don't inherit from `Object.prototype` are those with [`null` prototype](#null-prototype_objects), or descended from other `null` prototype objects.

Changes to the `Object.prototype` object are seen by **all** objects through prototype chaining, unless the properties and methods subject to those changes are overridden further along the prototype chain. This provides a very powerful although [potentially dangerous mechanism](../web-security/Web-Security-Attacks-Prototype_pollution--f454daa973.md) to override or extend object behavior. To make it more secure, `Object.prototype` is the only object in the core JavaScript language that has [immutable prototype](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) — the prototype of `Object.prototype` is always `null` and not changeable.

### Object prototype properties

You should avoid calling any of the `Object.prototype` methods directly from the instance, especially those that are not intended to be polymorphic (i.e., only its initial behavior makes sense and no descending object could override it in a meaningful way). All objects descending from `Object.prototype` may define a custom own property that has the same name, but with entirely different semantics from what you expect. Furthermore, these properties are not inherited by [`null`-prototype objects](#null-prototype_objects). All modern JavaScript utilities for working with objects are [static](#static_methods). More specifically:

- [`valueOf()`](Web-JavaScript-Reference-Global_Objects-Object-valueOf--c89180c090.md), [`toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md), and [`toLocaleString()`](Web-JavaScript-Reference-Global_Objects-Object-toLocaleString--1c0a51e11b.md) exist to be polymorphic and you should expect the object to define its own implementation with sensible behaviors, so you can call them as instance methods. However, `valueOf()` and `toString()` are usually implicitly called through [type conversion](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) and you don't need to call them yourself in your code.
- [`__defineGetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineGetter__), [`__defineSetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineSetter__), [`__lookupGetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupGetter__), and [`__lookupSetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupSetter__) are deprecated and should not be used. Use the static alternatives [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) and [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) instead.
- The [`__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) property is deprecated and should not be used. The [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf) and [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md) alternatives are static methods.
- The [`propertyIsEnumerable()`](Web-JavaScript-Reference-Global_Objects-Object-propertyIsEnumerab--475793abca.md) and [`hasOwnProperty()`](Web-JavaScript-Reference-Global_Objects-Object-hasOwnProperty--9e74bb0afe.md) methods can be replaced with the [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md) and [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md) static methods, respectively.
- The [`isPrototypeOf()`](Web-JavaScript-Reference-Global_Objects-Object-isPrototypeOf--39ed72727b.md) method can usually be replaced with [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md), if you are checking the `prototype` property of a constructor.

In case where a semantically equivalent static method doesn't exist, or if you really want to use the `Object.prototype` method, you should directly [`call()`](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) the `Object.prototype` method on your target object instead, to prevent the object from having an overriding property that produces unexpected results.

```js
const obj = {
  foo: 1,
  // You should not define such a method on your own object,
  // but you may not be able to prevent it from happening if
  // you are receiving the object from external input
  propertyIsEnumerable() {
    return false;
  },
};

obj.propertyIsEnumerable("foo"); // false; unexpected result
Object.prototype.propertyIsEnumerable.call(obj, "foo"); // true; expected result
```

### Deleting a property from an object

There isn't any method in an Object itself to delete its own properties (such as [Map.prototype.delete()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/delete)). To do so, one must use the [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator.

### null-prototype objects

Almost all objects in JavaScript ultimately inherit from `Object.prototype` (see [inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md)). However, you may create `null`-prototype objects using [`Object.create(null)`](Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md) or the [object initializer syntax](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md) with `__proto__: null` (note: the `__proto__` key in object literals is different from the deprecated [`Object.prototype.__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) property). You can also change the prototype of an existing object to `null` by calling [`Object.setPrototypeOf(obj, null)`](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md).

```js
const obj = Object.create(null);
const obj2 = { __proto__: null };
```

An object with a `null` prototype can behave in unexpected ways, because it doesn't inherit any object methods from `Object.prototype`. This is especially true when debugging, since common object-property converting/detecting utility functions may generate errors, or lose information (especially if using silent error-traps that ignore errors).

For example, the lack of [`Object.prototype.toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) often makes debugging intractable:

```js
const normalObj = {}; // create a normal object
const nullProtoObj = Object.create(null); // create an object with "null" prototype

console.log(`normalObj is: ${normalObj}`); // shows "normalObj is: [object Object]"
console.log(`nullProtoObj is: ${nullProtoObj}`); // throws error: Cannot convert object to primitive value

alert(normalObj); // shows [object Object]
alert(nullProtoObj); // throws error: Cannot convert object to primitive value
```

Other methods will fail as well.

```js
normalObj.valueOf(); // shows {}
nullProtoObj.valueOf(); // throws error: nullProtoObj.valueOf is not a function

normalObj.hasOwnProperty("p"); // shows "true"
nullProtoObj.hasOwnProperty("p"); // throws error: nullProtoObj.hasOwnProperty is not a function

normalObj.constructor; // shows "Object() { [native code] }"
nullProtoObj.constructor; // shows "undefined"
```

We can add the `toString` method back to the null-prototype object by assigning it one:

```js
nullProtoObj.toString = Object.prototype.toString; // since new object lacks toString, add the original generic one back

console.log(nullProtoObj.toString()); // shows "[object Object]"
console.log(`nullProtoObj is: ${nullProtoObj}`); // shows "nullProtoObj is: [object Object]"
```

Unlike normal objects, in which `toString()` is on the object's prototype, the `toString()` method here is an own property of `nullProtoObj`. This is because `nullProtoObj` has no (`null`) prototype.

You can also revert a null-prototype object back to an ordinary object using [`Object.setPrototypeOf(nullProtoObj, Object.prototype)`](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md).

In practice, objects with `null` prototype are usually used as a cheap substitute for [maps](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md). The presence of `Object.prototype` properties will cause some bugs:

```js
const ages = { alice: 18, bob: 27 };

function hasPerson(name) {
  return name in ages;
}

function getAge(name) {
  return ages[name];
}

hasPerson("hasOwnProperty"); // true
getAge("toString"); // [Function: toString]
```

Using a null-prototype object removes this hazard without introducing too much complexity to the `hasPerson` and `getAge` functions:

```js
const ages = Object.create(null, {
  alice: { value: 18, enumerable: true },
  bob: { value: 27, enumerable: true },
});

hasPerson("hasOwnProperty"); // false
getAge("toString"); // undefined
```

In such case, the addition of any method should be done cautiously, as they can be confused with the other key-value pairs stored as data.

Making your object not inherit from `Object.prototype` also prevents [prototype pollution attacks](../web-security/Web-Security-Attacks-Prototype_pollution--f454daa973.md). If a malicious script adds a property to `Object.prototype`, it will be accessible on every object in your program, except objects that have null prototype.

```js
const user = {};

// A malicious script:
Object.prototype.authenticated = true;

// Unexpectedly allowing unauthenticated user to pass through
if (user.authenticated) {
  // access confidential data
}
```

JavaScript also has built-in APIs that produce `null`-prototype objects, especially those that use objects as ad hoc key-value collections. For example:

- The return value of [Object.groupBy()](Web-JavaScript-Reference-Global_Objects-Object-groupBy--97303c3791.md)
- The `groups` and `indices.groups` properties of the result of [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec)
- [`Array.prototype[Symbol.unscopables]`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-unscopables--e06dbb62c5.md) (all `[Symbol.unscopables]` objects should have `null`-prototype)
- [`import.meta`](Web-JavaScript-Reference-Operators-import-meta--e59b573cba.md)
- Module namespace objects, obtained through [`import * as ns from "module";`](Web-JavaScript-Reference-Statements-import--c86a159b3c.md) or [`import()`](Web-JavaScript-Reference-Operators-import--300ba3cd57.md)

The term "`null`-prototype object" often also includes any object without `Object.prototype` in its prototype chain. Such objects can be created with [`extends null`](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) when using classes.

### Object coercion

Many built-in operations that expect objects first coerce their arguments to objects. [The operation](https://tc39.es/ecma262/multipage/abstract-operations.html#sec-toobject) can be summarized as follows:

- Objects are returned as-is.
- [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) and [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md).
- [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) primitives are wrapped into their corresponding object wrappers.

There are two ways to achieve nearly the same effect in JavaScript.

- [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf): `Object.prototype.valueOf.call(x)` does exactly the object coercion steps explained above to convert `x`.
- The [Object()](Web-JavaScript-Reference-Global_Objects-Object-Object--2e8d8b8b5c.md) function: `Object(x)` uses the same algorithm to convert `x`, except that `undefined` and `null` don't throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md), but return a plain object.

Places that use object coercion include:

- The `object` parameter of [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loops.
- The `this` value of [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) methods.
- Parameters of `Object` methods such as [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md).
- Auto-boxing when a property is accessed on a primitive value, since primitives do not have properties.
- The [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) value when calling a non-strict function. Primitives are boxed while `null` and `undefined` are replaced with the [global object](../glossary/Glossary-Global_object--1482473b73.md).

Unlike [conversion to primitives](Web-JavaScript-Guide-Data_structures--9be14f31a3.md), the object coercion process itself is not observable in any way, since it doesn't invoke custom code like `toString` or `valueOf` methods.

## Constructor

- [Object()](Web-JavaScript-Reference-Global_Objects-Object-Object--2e8d8b8b5c.md)
  - : Turns the input into an object.

## Static methods

- [Object.assign()](Web-JavaScript-Reference-Global_Objects-Object-assign--10222435b3.md)
  - : Copies the values of all enumerable own properties from one or more source objects to a target object.
- [Object.create()](Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md)
  - : Creates a new object with the specified prototype object and properties.
- [Object.defineProperties()](Web-JavaScript-Reference-Global_Objects-Object-defineProperties--b3ae630d34.md)
  - : Adds the named properties described by the given descriptors to an object.
- [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md)
  - : Adds the named property described by a given descriptor to an object.
- [Object.entries()](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md)
  - : Returns an array containing all of the `[key, value]` pairs of a given object's **own** enumerable string properties.
- [Object.freeze()](Web-JavaScript-Reference-Global_Objects-Object-freeze--5b056f5db9.md)
  - : Freezes an object. Other code cannot delete or change its properties.
- [Object.fromEntries()](Web-JavaScript-Reference-Global_Objects-Object-fromEntries--e0f84efa8a.md)
  - : Returns a new object from an iterable of `[key, value]` pairs. (This is the reverse of [Object.entries](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md)).
- [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md)
  - : Returns a property descriptor for a named property on an object.
- [Object.getOwnPropertyDescriptors()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--0cb95bf89e.md)
  - : Returns an object containing all own property descriptors for an object.
- [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)
  - : Returns an array containing the names of all of the given object's **own** enumerable and non-enumerable properties.
- [Object.getOwnPropertySymbols()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols)
  - : Returns an array of all symbol properties found directly upon a given object.
- [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf)
  - : Returns the prototype (internal `[[Prototype]]` property) of the specified object.
- [Object.groupBy()](Web-JavaScript-Reference-Global_Objects-Object-groupBy--97303c3791.md)
  - : Groups the elements of a given iterable according to the string values returned by a provided callback function. The returned object has separate properties for each group, containing arrays with the elements in the group.
- [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)
  - : Returns `true` if the specified object has the indicated property as its _own_ property, or `false` if the property is inherited or does not exist.
- [Object.is()](Web-JavaScript-Reference-Global_Objects-Object-is--660fcdd650.md)
  - : Compares if two values are the same value. Equates all `NaN` values (which differs from both `IsLooselyEqual` used by [`==`](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) and `IsStrictlyEqual` used by [`===`](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md)).
- [Object.isExtensible()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isExtensible)
  - : Determines if extending of an object is allowed.
- [Object.isFrozen()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isFrozen)
  - : Determines if an object was frozen.
- [Object.isSealed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/isSealed)
  - : Determines if an object is sealed.
- [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)
  - : Returns an array containing the names of all of the given object's **own** enumerable string properties.
- [Object.preventExtensions()](Web-JavaScript-Reference-Global_Objects-Object-preventExtensions--c10b374b91.md)
  - : Prevents any extensions of an object.
- [Object.seal()](Web-JavaScript-Reference-Global_Objects-Object-seal--636e355095.md)
  - : Prevents other code from deleting properties of an object.
- [Object.setPrototypeOf()](Web-JavaScript-Reference-Global_Objects-Object-setPrototypeOf--c1ab648ae6.md)
  - : Sets the object's prototype (its internal `[[Prototype]]` property).
- [Object.values()](Web-JavaScript-Reference-Global_Objects-Object-values--14d5c0b886.md)
  - : Returns an array containing the values that correspond to all of a given object's **own** enumerable string properties.

## Instance properties

These properties are defined on `Object.prototype` and shared by all `Object` instances.

- [`Object.prototype.__proto__`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/proto) *[deprecated]*
  - : Points to the object which was used as prototype when the object was instantiated.
- [Object.prototype.constructor](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/constructor)
  - : The constructor function that created the instance object. For plain `Object` instances, the initial value is the [Object](Web-JavaScript-Reference-Global_Objects-Object-Object--2e8d8b8b5c.md) constructor. Instances of other constructors each inherit the `constructor` property from their respective `Constructor.prototype` object.

## Instance methods

- [`Object.prototype.__defineGetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineGetter__) *[deprecated]*
  - : Associates a function with a property that, when accessed, executes that function and returns its return value.
- [`Object.prototype.__defineSetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__defineSetter__) *[deprecated]*
  - : Associates a function with a property that, when set, executes that function which modifies the property.
- [`Object.prototype.__lookupGetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupGetter__) *[deprecated]*
  - : Returns the function bound as a getter to the specified property.
- [`Object.prototype.__lookupSetter__()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/__lookupSetter__) *[deprecated]*
  - : Returns the function bound as a setter to the specified property.
- [Object.prototype.hasOwnProperty()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/hasOwnProperty)
  - : Returns a boolean indicating whether an object contains the specified property as a direct property of that object and not inherited through the prototype chain.
- [Object.prototype.isPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/isPrototypeOf)
  - : Returns a boolean indicating whether the object this method is called upon is in the prototype chain of the specified object.
- [Object.prototype.propertyIsEnumerable()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/propertyIsEnumerable)
  - : Returns a boolean indicating whether the specified property is the object's [enumerable own](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) property.
- [Object.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toLocaleString)
  - : Calls [toString()](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md).
- [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString)
  - : Returns a string representation of the object.
- [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf)
  - : Returns the primitive value of the specified object.

## Examples

### Constructing empty objects

The following example creates empty objects using the `new` keyword with different arguments:

```js
const o1 = new Object();
const o2 = new Object(undefined);
const o3 = new Object(null);
```

### Using Object() constructor to turn primitives into an Object of their respective type

You can use the [Object()](Web-JavaScript-Reference-Global_Objects-Object-Object--2e8d8b8b5c.md) constructor to create an object wrapper of a primitive value.

The following examples create variables `o1` and `o2` which are objects storing [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) and [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) values:

```js
// Equivalent to const o1 = new Boolean(true)
const o1 = new Object(true);

// No equivalent because BigInt() can't be called as a constructor,
// and calling it as a regular function won't create an object
const o2 = new Object(1n);
```

### Object prototypes

When altering the behavior of existing `Object.prototype` methods, consider injecting code by wrapping your extension before or after the existing logic. For example, this (untested) code will pre-conditionally execute custom logic before the built-in logic or someone else's extension is executed.

When modifying prototypes with hooks, pass `this` and the arguments (the call state) to the current behavior by calling `apply()` on the function. This pattern can be used for any prototype, such as `Node.prototype`, `Function.prototype`, etc.

```js
const current = Object.prototype.valueOf;

// Since my property "-prop-value" is cross-cutting and isn't always
// on the same prototype chain, I want to modify Object.prototype:
Object.prototype.valueOf = function (...args) {
  if (Object.hasOwn(this, "-prop-value")) {
    return this["-prop-value"];
  }
  // It doesn't look like one of my objects, so let's fall back on
  // the default behavior by reproducing the current behavior as best we can.
  // The apply behaves like "super" in some other languages.
  // Even though valueOf() doesn't take arguments, some other hook may.
  return current.apply(this, args);
};
```

> [!WARNING]
> Modifying the `prototype` property of any built-in constructor is considered a bad practice and risks forward compatibility.

You can read more about prototypes in [Inheritance and the prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object)

## See also

- [Object initializer](Web-JavaScript-Reference-Operators-Object_initializer--64604bd359.md)
- [Prototype pollution attack](../web-security/Web-Security-Attacks-Prototype_pollution--f454daa973.md)
