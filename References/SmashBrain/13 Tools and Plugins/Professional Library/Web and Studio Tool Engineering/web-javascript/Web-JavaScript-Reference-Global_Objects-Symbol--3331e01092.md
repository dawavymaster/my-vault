---
title: MDN — Symbol
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f5cfcab91db3dba72212eab66aad91a78c02a6c7188ac7ff783d9ce8eba9a5dd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1606
---

# MDN — Symbol

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) · [Function.prototype.call()](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) · [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Symbol`

## Reference text

**`Symbol`** is a built-in object whose constructor returns a `symbol` [primitive](../glossary/Glossary-Primitive--bafe050827.md) — also called a **Symbol value** or just a **Symbol** — that's guaranteed to be unique. Symbols are often used to add unique property keys to an object that won't collide with keys any other code might add to the object, and which are hidden from any mechanisms other code will typically use to access the object. That enables a form of weak [encapsulation](https://developer.mozilla.org/en-US/docs/Glossary/encapsulation), or a weak form of [information hiding](https://en.wikipedia.org/wiki/Information_hiding).

Every `Symbol()` call is guaranteed to return a unique Symbol. Every `Symbol.for("key")` call will always return the same Symbol for a given value of `"key"`. When `Symbol.for("key")` is called, if a Symbol with the given key can be found in the global Symbol registry, that Symbol is returned. Otherwise, a new Symbol is created, added to the global Symbol registry under the given key, and returned.

## Description

To create a new primitive Symbol, you write `Symbol()` with an optional string as its description:

```js
const sym1 = Symbol();
const sym2 = Symbol("foo");
const sym3 = Symbol("foo");
```

The above code creates three new Symbols. Note that `Symbol("foo")` does not coerce the string `"foo"` into a Symbol. It creates a new Symbol each time:

```js
Symbol("foo") === Symbol("foo"); // false
```

The following syntax with the [new](Web-JavaScript-Reference-Operators-new--d988be5629.md) operator will throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md):

```js example-bad
const sym = new Symbol(); // TypeError
```

This prevents authors from creating an explicit `Symbol` wrapper object instead of a new Symbol value and might be surprising as creating explicit wrapper objects around primitive data types is generally possible (for example, `new Boolean`, `new String` and `new Number`).

If you really want to create a `Symbol` wrapper object, you can use the `Object()` function:

```js
const sym = Symbol("foo");
typeof sym; // "symbol"
const symObj = Object(sym);
typeof symObj; // "object"
```

Because symbols are the only primitive data type that has reference identity (that is, you cannot create the same symbol twice), they behave like objects in some way. For example, they are garbage collectable and can therefore be stored in [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md), [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md), [WeakRef](Web-JavaScript-Reference-Global_Objects-WeakRef--c27d41270a.md), and [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) objects.

### Shared Symbols in the global Symbol registry

The above syntax using the `Symbol()` function will create a Symbol whose value remains unique throughout the lifetime of the program. To create Symbols available across files and even across realms (each of which has its own global scope), use the methods [Symbol.for()](Web-JavaScript-Reference-Global_Objects-Symbol-for--91b030141c.md) and [Symbol.keyFor()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/keyFor) to set and retrieve Symbols from the global Symbol registry.

Note that the "global Symbol registry" is only a fictitious concept and may not correspond to any internal data structure in the JavaScript engine — and even if such a registry exists, its content is not available to the JavaScript code, except through the `for()` and `keyFor()` methods.

The method `Symbol.for(tokenString)` takes a string key and returns a symbol value from the registry, while `Symbol.keyFor(symbolValue)` takes a symbol value and returns the string key corresponding to it. Each is the other's inverse, so the following is `true`:

```js
Symbol.keyFor(Symbol.for("tokenString")) === "tokenString"; // true
```

Because registered symbols can be arbitrarily created anywhere, they behave almost exactly like the strings they wrap. Therefore, they are not guaranteed to be unique and are not garbage collectable. Therefore, registered symbols are disallowed in [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md), [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md), [WeakRef](Web-JavaScript-Reference-Global_Objects-WeakRef--c27d41270a.md), and [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) objects.

### Well-known Symbols

All static properties of the `Symbol` constructor are Symbols themselves, whose values are constant across realms. They are known as _well-known Symbols_, and their purpose is to serve as "protocols" for certain built-in JavaScript operations, allowing users to customize the language's behavior. For example, if a constructor function has a method with [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) as its name, this method will encode its behavior with the [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator.

Prior to well-known Symbols, JavaScript used normal properties to implement certain built-in operations. For example, the [`JSON.stringify`](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) function will attempt to call each object's `toJSON()` method, and the [`String`](Web-JavaScript-Reference-Global_Objects-String-String--54b791b6b5.md) function will call the object's `toString()` and `valueOf()` methods. However, as more operations are added to the language, designating each operation a "magic property" can break backward compatibility and make the language's behavior harder to reason with. Well-known Symbols allow the customizations to be "invisible" from normal code, which typically only read string properties.

> [!NOTE]
> The spec used to use the notation `@@<symbol-name>` to denote well-known symbols. For example, [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) was written as `@@hasInstance`, and the `Array.prototype[Symbol.iterator]()` method would be called `Array.prototype[@@iterator]()`. This notation is no longer used in the spec, but you may still see it in older documentation or discussions.

Well-known symbols do not have the concept of garbage collectability, because they come in a fixed set and are unique throughout the lifetime of the program, similar to intrinsic objects such as `Array.prototype`, so they are also allowed in [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md), [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md), [WeakRef](Web-JavaScript-Reference-Global_Objects-WeakRef--c27d41270a.md), and [FinalizationRegistry](Web-JavaScript-Reference-Global_Objects-FinalizationRegistry--badb93dc1c.md) objects.

### Finding Symbol properties on objects

The method [Object.getOwnPropertySymbols()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols) returns an array of Symbols and lets you find Symbol properties on a given object. Note that every object is initialized with no own Symbol properties, so that this array will be empty unless you've set Symbol properties on the object.

## Constructor

- [Symbol()](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md)
  - : Returns primitive values of type Symbol. Throws an error when called with `new`.

## Static properties

The static properties are all well-known Symbols. In these Symbols' descriptions, we will use language like "`Symbol.hasInstance` is a method determining…", but bear in mind that this is referring to the semantic of an object's method having this Symbol as the method name (because well-known Symbols act as "protocols"), not describing the value of the Symbol itself.

- [Symbol.asyncDispose](Web-JavaScript-Reference-Global_Objects-Symbol-asyncDispose--7ecc013858.md)
  - : A method that disposes resources of the object asynchronously when the object goes out of scope. Used by the [`await using`](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) declaration.
- [Symbol.asyncIterator](Web-JavaScript-Reference-Global_Objects-Symbol-asyncIterator--ac2baf245e.md)
  - : A method that returns the default AsyncIterator for an object. Used by [`for await...of`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md).
- [Symbol.dispose](Web-JavaScript-Reference-Global_Objects-Symbol-dispose--64650b04b0.md)
  - : A method that disposes resources of the object when the object goes out of scope. Used by the [`using`](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) declaration.
- [Symbol.hasInstance](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md)
  - : A method determining if a constructor object recognizes an object as its instance. Used by [instanceof](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md).
- [Symbol.isConcatSpreadable](Web-JavaScript-Reference-Global_Objects-Symbol-isConcatSpreadable--74cb1500d6.md)
  - : A Boolean value indicating if an object should be flattened to its array elements. Used by [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat).
- [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)
  - : A method returning the default iterator for an object. Used by [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md).
- [Symbol.match](Web-JavaScript-Reference-Global_Objects-Symbol-match--b841ecc7d9.md)
  - : A method that matches against a string, also used to determine if an object may be used as a regular expression. Used by [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match).
- [Symbol.matchAll](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/matchAll)
  - : A method that returns an iterator, that yields matches of the regular expression against a string. Used by [String.prototype.matchAll()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/matchAll).
- [Symbol.replace](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/replace)
  - : A method that replaces matched substrings of a string. Used by [String.prototype.replace()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/replace).
- [Symbol.search](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/search)
  - : A method that returns the index within a string that matches the regular expression. Used by [String.prototype.search()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/search).
- [Symbol.species](Web-JavaScript-Reference-Global_Objects-Symbol-species--37cbaab693.md)
  - : A constructor function that is used to create derived objects.
- [Symbol.split](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/split)
  - : A method that splits a string at the indices that match a regular expression. Used by [String.prototype.split()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/split).
- [Symbol.toPrimitive](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md)
  - : A method converting an object to a primitive value.
- [Symbol.toStringTag](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md)
  - : A string value used for the default description of an object. Used by [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).
- [Symbol.unscopables](Web-JavaScript-Reference-Global_Objects-Symbol-unscopables--2aa24191ea.md)
  - : An object value of whose own and inherited property names are excluded from the [`with`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with) environment bindings of the associated object.

## Static methods

- [Symbol.for()](Web-JavaScript-Reference-Global_Objects-Symbol-for--91b030141c.md)
  - : Searches for existing registered Symbols in the global Symbol registry with the given `key` and returns it if found. Otherwise a new Symbol gets created and registered with `key`.
- [Symbol.keyFor()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/keyFor)
  - : Retrieves a shared Symbol key from the global Symbol registry for the given Symbol.

## Instance properties

These properties are defined on `Symbol.prototype` and shared by all `Symbol` instances.

- [Symbol.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Symbol` instances, the initial value is the [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol-Symbol--8747605646.md) constructor.
- [Symbol.prototype.description](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/prototype/description)
  - : A read-only string containing the description of the Symbol.
- `Symbol.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"Symbol"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString). However, because `Symbol` also has its own [`toString()`](Web-JavaScript-Reference-Global_Objects-Symbol-toString--bc1b0adab5.md) method, this property is not used unless you call [`Object.prototype.toString.call()`](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) with a symbol as `thisArg`.

## Instance methods

- [Symbol.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/prototype/toString)
  - : Returns a string containing the description of the Symbol. Overrides the [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.
- [Symbol.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/prototype/valueOf)
  - : Returns the Symbol. Overrides the [Object.prototype.valueOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf) method.
- [`Symbol.prototype[Symbol.toPrimitive]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/Symbol.toPrimitive)
  - : Returns the Symbol.

## Examples

### Using the typeof operator with Symbols

The [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) operator can help you to identify Symbols.

```js
typeof Symbol() === "symbol";
typeof Symbol("foo") === "symbol";
typeof Symbol.iterator === "symbol";
```

### Symbol type conversions

Some things to note when working with type conversion of Symbols.

- When trying to convert a Symbol to a number, a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) will be thrown
  (e.g., `+sym` or `sym | 0`).
- When using loose equality, `Object(sym) == sym` returns `true`.
- `Symbol("foo") + "bar"` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) (can't convert Symbol to string). This prevents you from silently creating a new string property name from a Symbol, for example.
- The ["safer" `String(sym)` conversion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) works like a call to [Symbol.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/prototype/toString) with Symbols, but note that `new String(sym)` will throw.

### Symbols and for...in iteration

Symbols are not enumerable in [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) iterations. In addition, [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md) will not return Symbol object properties, however, you can use [Object.getOwnPropertySymbols()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getOwnPropertySymbols) to get these.

```js
const obj = {};

obj[Symbol("a")] = "a";
obj[Symbol.for("b")] = "b";
obj["c"] = "c";
obj.d = "d";

for (const i in obj) {
  console.log(i);
}
// "c" "d"
```

### Symbols and JSON.stringify()

Symbol-keyed properties will be completely ignored when using `JSON.stringify()`:

```js
JSON.stringify({ [Symbol("foo")]: "foo" });
// '{}'
```

For more details, see [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md).

### Symbol wrapper objects as property keys

When a Symbol wrapper object is used as a property key, this object will be coerced to its wrapped Symbol:

```js
const sym = Symbol("foo");
const obj = { [sym]: 1 };
obj[sym]; // 1
obj[Object(sym)]; // still 1
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol)

## See also

- [Polyfill of `Symbol` in `core-js`](https://github.com/zloirock/core-js#ecmascript-symbol)
- [typeof](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)
- [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)
- [ES6 In Depth: Symbols](https://hacks.mozilla.org/2015/06/es6-in-depth-symbols/) on hacks.mozilla.org (2015)
