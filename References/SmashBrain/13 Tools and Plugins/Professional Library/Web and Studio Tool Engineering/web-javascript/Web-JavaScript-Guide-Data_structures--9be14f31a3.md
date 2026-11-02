---
title: MDN — JavaScript data types and data structures
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46c4a43cd338fbcc227d36701f0f0230dc28e80987b6add82e6aafde13e0a7a7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 3755
---

# MDN — JavaScript data types and data structures

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Immutable](../glossary/Glossary-Immutable--8366925736.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [Response: text() method](../web-api/Web-API-Response-text--5e564b0ec2.md) · [Web Storage API](../web-api/Web-API-Web_Storage_API--76be8558d5.md) · [Window: fetch() method](../web-api/Web-API-Window-fetch--920006feb5.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Data_structures) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/data_structures/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/data_structures/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Programming languages all have built-in data structures, but these often differ from one language to another. This article attempts to list the built-in data structures available in JavaScript and what properties they have. These can be used to build other data structures.

The [language overview](Web-JavaScript-Guide-Language_overview--93d7ec5042.md) offers a similar summary of the common data types, but with more comparisons to other languages.

## Dynamic and weak typing

JavaScript is a [dynamic](https://en.wikipedia.org/wiki/Dynamic_programming_language) language with [dynamic types](https://en.wikipedia.org/wiki/Type_system#DYNAMIC). Variables in JavaScript are not directly associated with any particular value type, and any variable can be assigned (and re-assigned) values of all types:

```js
let foo = 42; // foo is now a number
foo = "bar"; // foo is now a string
foo = true; // foo is now a boolean
```

JavaScript is also a [weakly typed](https://en.wikipedia.org/wiki/Strong_and_weak_typing) language, which means it allows implicit type conversion when an operation involves mismatched types, instead of throwing type errors.

```js
const foo = 42; // foo is a number
const result = foo + "1"; // JavaScript coerces foo to a string, so it can be concatenated with the other operand
console.log(result); // 421
```

Implicit coercions are very convenient, but can create subtle bugs when conversions happen where they are not expected, or where they are expected to happen in the other direction (for example, string to number instead of number to string). For [symbols](#symbol_type) and [BigInts](#bigint_type), JavaScript has intentionally disallowed certain implicit type conversions.

## Primitive values

All types except [Object](#objects) define [immutable](../glossary/Glossary-Immutable--8366925736.md) values represented directly at the lowest level of the language. We refer to values of these types as _primitive values_.

All primitive types, except [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md), can be tested by the [`typeof`](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md) operator. `typeof null` returns `"object"`, so one has to use `=== null` to test for `null`.

All primitive types, except [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) and [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md), have their corresponding object wrapper types, which provide useful methods for working with the primitive values. For example, the [`Number`](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) object provides methods like [`toExponential()`](Web-JavaScript-Reference-Global_Objects-Number-toExponential--12947bdcce.md). When a property is accessed on a primitive value, JavaScript automatically wraps the value into the corresponding wrapper object and accesses the property on the object instead. However, accessing a property on `null` or `undefined` throws a `TypeError` exception, which necessitates the introduction of the [optional chaining](Web-JavaScript-Reference-Operators-Optional_chaining--a9fde0c70f.md) operator.

| Type                         | `typeof` return value | Object wrapper        |
| ---------------------------- | --------------------- | --------------------- |
| [Null](#null_type)           | `"object"`            | N/A                   |
| [Undefined](#undefined_type) | `"undefined"`         | N/A                   |
| [Boolean](#boolean_type)     | `"boolean"`           | [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) |
| [Number](#number_type)       | `"number"`            | [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md)  |
| [BigInt](#bigint_type)       | `"bigint"`            | [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md)  |
| [String](#string_type)       | `"string"`            | [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)  |
| [Symbol](#symbol_type)       | `"symbol"`            | [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)  |

The object wrapper classes' reference pages contain more information about the methods and properties available for each type, as well as detailed descriptions for the semantics of the primitive types themselves.

### Null type

The Null type is inhabited by exactly one value: [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

### Undefined type

The Undefined type is inhabited by exactly one value: [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md).

Conceptually, `undefined` indicates the absence of a _value_, while `null` indicates the absence of an _object_ (which could also make up an excuse for [`typeof null === "object"`](Web-JavaScript-Reference-Operators-typeof--dabd3fbb52.md)). The language usually defaults to `undefined` when something is devoid of a value:

- A [`return`](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement with no value (`return;`) implicitly returns `undefined`.
- Accessing a nonexistent [object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) property (`obj.iDontExist`) returns `undefined`.
- A variable declaration without initialization (`let x;`) implicitly initializes the variable to `undefined`.
- Many methods, such as [Array.prototype.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/find) and [Map.prototype.get()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/prototype/get), return `undefined` when no element is found.

`null` is used much less often in the core language. The most important place is the end of the [prototype chain](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) — subsequently, methods that interact with prototypes, such as [Object.getPrototypeOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/getPrototypeOf), [Object.create()](Web-JavaScript-Reference-Global_Objects-Object-create--a1ec9877f8.md), etc., accept or return `null` instead of `undefined`.

`null` is a [keyword](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), but `undefined` is a normal [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) that happens to be a global property. In practice, the difference is minor, since `undefined` should not be redefined or shadowed.

### Boolean type

The [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) type represents a logical entity and is inhabited by two values: `true` and `false`.

Boolean values are usually used for conditional operations, including [ternary operators](Web-JavaScript-Reference-Operators-Conditional_operator--18bfd5f743.md), [`if...else`](Web-JavaScript-Reference-Statements-if-else--25ca7feb35.md), [`while`](Web-JavaScript-Reference-Statements-while--5c94a23f0b.md), etc.

### Number type

The [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) type is a [double-precision 64-bit binary format IEEE 754 value](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md). It is capable of storing positive floating-point numbers between 2<sup>-1074</sup> ([Number.MIN_VALUE](Web-JavaScript-Reference-Global_Objects-Number-MIN_VALUE--667da02271.md)) and 2<sup>1023</sup> × (2 - 2<sup>-52</sup>) ([Number.MAX_VALUE](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_VALUE)) as well as negative floating-point numbers of the same magnitude, but it can only safely store integers in the range -(2<sup>53</sup> − 1) ([Number.MIN_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MIN_SAFE_INTEGER--8fe0303312.md)) to 2<sup>53</sup> − 1 ([Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)). Outside this range, JavaScript can no longer safely represent integers; they will instead be represented by a double-precision floating point approximation. You can check if a number is within the range of safe integers using [Number.isSafeInteger()](Web-JavaScript-Reference-Global_Objects-Number-isSafeInteger--8fbb09dbfa.md).

Values outside the representable range are automatically converted:

- Positive values greater than [Number.MAX_VALUE](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_VALUE) are converted to `Infinity`.
- Positive values smaller than [Number.MIN_VALUE](Web-JavaScript-Reference-Global_Objects-Number-MIN_VALUE--667da02271.md) are converted to `0`.
- Negative values smaller than -[Number.MAX_VALUE](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Number/MAX_VALUE) are converted to `-Infinity`.
- Negative values greater than -[Number.MIN_VALUE](Web-JavaScript-Reference-Global_Objects-Number-MIN_VALUE--667da02271.md) are converted to `-0`.

`Infinity` and `-Infinity` behave similarly to mathematical infinity, but with some slight differences; see [Number.POSITIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-POSITIVE_INFINITY--70c8d1ff6a.md) and [Number.NEGATIVE_INFINITY](Web-JavaScript-Reference-Global_Objects-Number-NEGATIVE_INFINITY--dd8328c0ef.md) for details.

The Number type has only one value with multiple representations: `0` is represented as both `-0` and `+0` (where `0` is an alias for `+0`). In practice, there is almost no difference between the different representations; for example, `+0 === -0` is `true`. However, you are able to notice this when you divide by zero:

```js
console.log(42 / +0); // Infinity
console.log(42 / -0); // -Infinity
```

[NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) ("**N**ot **a** **N**umber") is a special kind of number value that's typically encountered when the result of an arithmetic operation cannot be expressed as a number. It is also the only value in JavaScript that is not equal to itself.

Although a number is conceptually a "mathematical value" and is always implicitly floating-point-encoded, JavaScript provides [bitwise operators](Web-JavaScript-Guide-Expressions_and_operators--3483ecfcf1.md). When applying bitwise operators, the number is first converted to a 32-bit integer.

> [!NOTE]
> Although bitwise operators _can_ be used to represent several Boolean values within a single number using [bit masking](https://en.wikipedia.org/wiki/Mask_%28computing%29), this is usually considered a bad practice. JavaScript offers other means to represent a set of Booleans (like an array of Booleans, or an object with Boolean values assigned to named properties). Bit masking also tends to make the code more difficult to read, understand, and maintain.

It may be necessary to use such techniques in very constrained environments, like when trying to cope with the limitations of local storage, or in extreme cases (such as when each bit over the network counts). This technique should only be considered when it is the last measure that can be taken to optimize size.

### BigInt type

The [BigInt](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md) type is a numeric primitive in JavaScript that can represent integers with arbitrary magnitude. With BigInts, you can safely store and operate on large integers even beyond the safe integer limit ([Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md)) for Numbers.

A BigInt is created by appending `n` to the end of an integer or by calling the [`BigInt()`](Web-JavaScript-Reference-Global_Objects-BigInt-BigInt--0e9cb20d35.md) function.

This example demonstrates where incrementing the [Number.MAX_SAFE_INTEGER](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md) returns the expected result:

```js
// BigInt
const x = BigInt(Number.MAX_SAFE_INTEGER); // 9007199254740991n
x + 1n === x + 2n; // false because 9007199254740992n and 9007199254740993n are unequal

// Number
Number.MAX_SAFE_INTEGER + 1 === Number.MAX_SAFE_INTEGER + 2; // true because both are 9007199254740992
```

You can use most operators to work with BigInts, including `+`, `*`, `-`, `**`, and `%` — the only forbidden one is [`>>>`](Web-JavaScript-Reference-Operators-Unsigned_right_shift--7be33acab6.md). A BigInt is not [strictly equal](Web-JavaScript-Reference-Operators-Strict_equality--6637625709.md) to a Number with the same mathematical value, but it is [loosely](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) so.

BigInt values are neither always more precise nor always less precise than numbers, since BigInts cannot represent fractional numbers, but can represent big integers more accurately. Neither type entails the other, and they are not mutually substitutable. A [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown if BigInt values are mixed with regular numbers in arithmetic expressions, or if they are [implicitly converted](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) to each other.

### String type

The [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) type represents textual data and is encoded as a sequence of 16-bit unsigned integer values representing [UTF-16 code units](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md). Each element in the string occupies a position in the string. The first element is at index `0`, the next at index `1`, and so on. The [length](Web-JavaScript-Reference-Global_Objects-String-length--2a66ee5244.md) of a string is the number of UTF-16 code units in it, which may not correspond to the actual number of Unicode characters; see the [`String`](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) reference page for more details.

JavaScript strings are immutable. This means that once a string is created, it is not possible to modify it. String methods create new strings based on the content of the current string — for example:

- A substring of the original using [`substring()`](Web-JavaScript-Reference-Global_Objects-String-substring--5ab71b9f5c.md).
- A concatenation of two strings using the concatenation operator (`+`) or [`concat()`](Web-JavaScript-Reference-Global_Objects-String-concat--b937f86be7.md).

#### Beware of "stringly-typing" your code!

It can be tempting to use strings to represent complex data. Doing this comes with short-term benefits:

- It is easy to build complex strings with concatenation.
- Strings are easy to debug (what you see printed is always what is in the string).
- Strings are the common denominator of a lot of APIs ([input fields](../web-api/Web-API-HTMLInputElement--598ee3757d.md), [local storage](../web-api/Web-API-Web_Storage_API--76be8558d5.md) values, [`fetch()`](../web-api/Web-API-Window-fetch--920006feb5.md) responses when using [Response.text()](../web-api/Web-API-Response-text--5e564b0ec2.md), etc.) and it can be tempting to only work with strings.

With conventions, it is possible to represent any data structure in a string. This does not make it a good idea. For instance, with a separator, one could emulate a list (while a JavaScript array would be more suitable). Unfortunately, when the separator is used in one of the "list" elements, then, the list is broken. An escape character can be chosen, etc. All of this requires conventions and creates an unnecessary maintenance burden.

Use strings for textual data. When representing complex data, _parse_ strings, and use the appropriate abstraction.

### Symbol type

A [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) is a **unique** and **immutable** primitive value and may be used as the key of an Object property (see below). In some programming languages, Symbols are called "atoms". The purpose of symbols is to create unique property keys that are guaranteed not to clash with keys from other code.

## Objects

In computer science, an object is a value in memory which is possibly referenced by an [identifier](https://developer.mozilla.org/en-US/docs/Glossary/Identifier). In JavaScript, objects are the only [mutable](https://developer.mozilla.org/en-US/docs/Glossary/Mutable) values. [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) are, in fact, also objects with the additional capability of being _callable_.

### Properties

In JavaScript, objects can be seen as a collection of properties. With the [object literal syntax](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md), a limited set of properties are initialized; then properties can be added and removed. Object properties are equivalent to key-value pairs. Property keys are either [strings](#string_type) or [symbols](#symbol_type). When other types (such as numbers) are used to index objects, the values are implicitly converted to strings. Property values can be values of any type, including other objects, which enables building complex data structures.

There are two types of object properties: The [_data_ property](#data_property) and the [_accessor_ property](#accessor_property). Each property has corresponding _attributes_. Each attribute is accessed internally by the JavaScript engine, but you can set them through [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md), or read them through [Object.getOwnPropertyDescriptor()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyDesc--001406f747.md). You can read more about the various nuances on the [Object.defineProperty()](Web-JavaScript-Reference-Global_Objects-Object-defineProperty--8a3ca27e4b.md) page.

#### Data property

Data properties associate a key with a value. It can be described by the following attributes:

- `value`
  - : The value retrieved by a get access of the property. Can be any JavaScript value.
- `writable`
  - : A boolean value indicating if the property can be changed with an assignment.
- `enumerable`
  - : A boolean value indicating if the property can be enumerated by a [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop. See also [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) for how enumerability interacts with other functions and syntaxes.
- `configurable`
  - : A boolean value indicating if the property can be deleted, can be changed to an accessor property, and can have its attributes changed.

#### Accessor property

Associates a key with one of two accessor functions (`get` and `set`) to retrieve or store a value.

> [!NOTE]
> It's important to recognize it's accessor _property_ — not accessor _method_. We can give a JavaScript object class-like accessors by using a function as a value — but that doesn't make the object a class.

An accessor property has the following attributes:

- `get`
  - : A function called with an empty argument list to retrieve the property value whenever a get access to the value is performed. See also [getters](Web-JavaScript-Reference-Functions-get--4c68d5cec0.md). May be `undefined`.
- `set`
  - : A function called with an argument that contains the assigned value. Executed whenever a specified property is attempted to be changed. See also [setters](Web-JavaScript-Reference-Functions-set--6ec7912b06.md). May be `undefined`.
- `enumerable`
  - : A boolean value indicating if the property can be enumerated by a [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md) loop. See also [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) for how enumerability interacts with other functions and syntaxes.
- `configurable`
  - : A boolean value indicating if the property can be deleted, can be changed to a data property, and can have its attributes changed.

The [prototype](Web-JavaScript-Guide-Inheritance_and_the_prototype_chain--1e3f02fe66.md) of an object points to another object or to `null` — it's conceptually a hidden property of the object, commonly represented as `[[Prototype]]`. Properties of the object's `[[Prototype]]` can also be accessed on the object itself.

Objects are ad-hoc key-value pairs, so they are often used as maps. However, there can be ergonomics, security, and performance issues. Use a [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) for storing arbitrary data instead. The [`Map` reference](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) contains a more detailed discussion of the pros & cons between plain objects and maps for storing key-value associations.

### Dates

JavaScript provides two sets of APIs for representing dates: the legacy [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) object and the modern [Temporal](Web-JavaScript-Reference-Global_Objects-Temporal--e81a5185fd.md) object. `Date` has many undesirable design choices and should be avoided in new code if possible.

### Indexed collections: Arrays and typed Arrays

[Arrays](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) are regular objects for which there is a particular relationship between integer-keyed properties and the `length` property.

Additionally, arrays inherit from `Array.prototype`, which provides a handful of convenient methods to manipulate arrays. For example, [`indexOf()`](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md) searches a value in the array and [`push()`](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md) appends an element to the array. This makes Arrays a perfect candidate to represent ordered lists.

[Typed Arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) present an array-like view of an underlying binary data buffer, and offer many methods that have similar semantics to the array counterparts. "Typed array" is an umbrella term for a range of data structures, including `Int8Array`, `Float32Array`, etc. Check the [typed array](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) page for more information. Typed arrays are often used in conjunction with [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md) and [DataView](Web-JavaScript-Reference-Global_Objects-DataView--bbd870b5aa.md).

### Keyed collections: Maps, Sets, WeakMaps, WeakSets

These data structures take object references as keys. [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) and [WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md) represent a collection of unique values, while [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) and [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md) represent a collection of key-value associations.

You could implement `Map`s and `Set`s yourself. However, since objects cannot be compared (in the sense of `<` "less than", for instance), neither does the engine expose its hash function for objects, look-up performance would necessarily be linear. Native implementations of them (including `WeakMap`s) can have look-up performance that is approximately logarithmic to constant time.

Usually, to bind data to a DOM node, one could set properties directly on the object, or use `data-*` attributes. This has the downside that the data is available to any script running in the same context. `Map`s and `WeakMap`s make it easy to _privately_ bind data to an object.

`WeakMap` and `WeakSet` only allow garbage-collectable values as keys, which are either objects or [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), and the keys may be collected even when they remain in the collection. They are specifically used for [memory usage optimization](Web-JavaScript-Guide-Memory_management--5a65ce8083.md).

### Structured data: JSON

JSON (**J**ava**S**cript **O**bject **N**otation) is a lightweight data-interchange format, derived from JavaScript, but used by many programming languages. JSON builds universal data structures that can be transferred between different environments and even across languages. See [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md) for more details.

### More objects in the standard library

JavaScript has a standard library of built-in objects. Read the [reference](Web-JavaScript-Reference-Global_Objects--d8cea0e755.md) to find out more about the built-in objects.

## Type coercion

As mentioned above, JavaScript is a [weakly typed](#dynamic_and_weak_typing) language. This means that you can often use a value of one type where another type is expected, and the language will convert it to the right type for you. To do so, JavaScript defines a handful of coercion rules.

### Primitive coercion

The [primitive coercion](https://tc39.es/ecma262/multipage/abstract-operations.html#sec-toprimitive) process is used where a primitive value is expected, but there's no strong preference for what the actual type should be. This is usually when a [string](#string_type), a [number](#number_type), or a [BigInt](#bigint_type) are equally acceptable. For example:

- The [`Date()`](Web-JavaScript-Reference-Global_Objects-Date-Date--cedebb2cf8.md) constructor, when it receives one argument that's not a `Date` instance — strings represent date strings, while numbers represent timestamps.
- The [`+`](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) operator — if one operand is a string, string concatenation is performed; otherwise, numeric addition is performed.
- The [`==`](Web-JavaScript-Reference-Operators-Equality--7484a6e17e.md) operator — if one operand is a primitive while the other is an object, the object is converted to a primitive value with no preferred type.

This operation does not do any conversion if the value is already a primitive. Objects are converted to primitives by calling its [`[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Symbol-toPrimitive--008e4bead8.md) (with `"default"` as hint), `valueOf()`, and `toString()` methods, in that order. Note that primitive conversion calls `valueOf()` before `toString()`, which is similar to the behavior of [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) but different from [string coercion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).

The `[Symbol.toPrimitive]()` method, if present, must return a primitive — returning an object results in a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). For `valueOf()` and `toString()`, if one returns an object, the return value is ignored and the other's return value is used instead; if neither is present, or neither returns a primitive, a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown. For example, in the following code:

```js
console.log({} + []); // "[object Object]"
```

Neither `{}` nor `[]` have a `[Symbol.toPrimitive]()` method. Both `{}` and `[]` inherit `valueOf()` from [Object.prototype.valueOf](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/valueOf), which returns the object itself. Since the return value is an object, it is ignored. Therefore, `toString()` is called instead. [`{}.toString()`](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) returns `"[object Object]"`, while [`[].toString()`](Web-JavaScript-Reference-Global_Objects-Array-toString--c161d1df2b.md) returns `""`, so the result is their concatenation: `"[object Object]"`.

The `[Symbol.toPrimitive]()` method always takes precedence when doing conversion to any primitive type. Primitive conversion generally behaves like number conversion, because `valueOf()` is called in priority; however, objects with custom `[Symbol.toPrimitive]()` methods can choose to return any primitive. [Date](Web-JavaScript-Reference-Global_Objects-Date--efe0dc9010.md) and [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) objects are the only built-in objects that override the `[Symbol.toPrimitive]()` method. [`Date.prototype[Symbol.toPrimitive]()`](Web-JavaScript-Reference-Global_Objects-Date-Symbol-toPrimitive--8e7efe92e4.md) treats the `"default"` hint as if it's `"string"`, while [`Symbol.prototype[Symbol.toPrimitive]()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/Symbol.toPrimitive) ignores the hint and always returns a symbol.

### Numeric coercion

There are two numeric types: [Number](#number_type) and [BigInt](#bigint_type). Sometimes the language specifically expects a number or a BigInt (such as [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/slice), where the index must be a number); other times, it may tolerate either and perform different operations depending on the operand's type. For strict coercion processes that do not allow implicit conversion from the other type, see [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) and [BigInt coercion](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md).

Numeric coercion is nearly the same as [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), except that BigInts are returned as-is instead of causing a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). Numeric coercion is used by all arithmetic operators, since they are overloaded for both numbers and BigInts. The only exception is [unary plus](Web-JavaScript-Reference-Operators-Unary_plus--395d8a09ee.md), which always does number coercion.

### Other coercions

All data types, except Null, Undefined, and Symbol, have their respective coercion process. See [string coercion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [boolean coercion](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md), and [object coercion](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) for more details.

As you may have noticed, there are three distinct paths through which objects may be converted to primitives:

- [Primitive coercion](#primitive_coercion): `[Symbol.toPrimitive]("default")` → `valueOf()` → `toString()`
- [Numeric coercion](#numeric_coercion), [number coercion](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), [BigInt coercion](Web-JavaScript-Reference-Global_Objects-BigInt--a34180f713.md): `[Symbol.toPrimitive]("number")` → `valueOf()` → `toString()`
- [String coercion](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md): `[Symbol.toPrimitive]("string")` → `toString()` → `valueOf()`

In all cases, `[Symbol.toPrimitive]()`, if present, must be callable and return a primitive, while `valueOf` or `toString` will be ignored if they are not callable or return an object. At the end of the process, if successful, the result is guaranteed to be a primitive. The resulting primitive is then subject to further coercions depending on the context.

## See also

- [JavaScript Data Structures and Algorithms](https://github.com/trekhleb/javascript-algorithms) by Oleksii Trekhleb
- [Computer Science in JavaScript](https://github.com/humanwhocodes/computer-science-in-javascript) by Nicholas C. Zakas
