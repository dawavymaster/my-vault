---
title: MDN — in
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1fe176c7d924fd05138942b2f819e30540fc2e98df4c71bf8a234fa808952fee
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 805
---

# MDN — in

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Using classes](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) · [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/in/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/operators/in/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-operator`
- browser-compat: `javascript.operators.in`

## Reference text

The **`in`** operator returns `true` if the specified property is in the specified object or its prototype chain.

The `in` operator cannot be used to search for values in other collections. To test if a certain value exists in an array, use [Array.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/includes). For sets, use [Set.prototype.has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/prototype/has).

[MDN InteractiveExample — JavaScript Demo: in operator](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)

```js interactive-example
const car = { make: "Honda", model: "Accord", year: 1998 };

console.log("make" in car);
// Expected output: true

delete car.make;
if ("make" in car === false) {
  car.make = "Suzuki";
}

console.log(car.make);
// Expected output: "Suzuki"
```

## Syntax

```js-nolint
prop in object
#prop in object
```

### Parameters

- `prop`
  - : A string or symbol representing a property name (non-symbols will be [coerced to strings](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md)). Can also be a [private element identifier](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md).
- `object`
  - : Object to check if it (or its prototype chain) contains the property with specified name (`prop`).

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if `object` is not an object (i.e., a primitive).

## Description

The `in` operator tests if a string or symbol property is present in an object or its prototype chain. If you want to check for only _non-inherited_ properties, use [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md) instead.

A property may be present in an object but have value `undefined`. Therefore, `"x" in obj` is not the same as `obj.x !== undefined`. To make `in` return `false` after a property is added, use the [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator instead of setting that property's value to `undefined`.

You can also use the `in` operator to check whether a particular [private class field or method](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) has been defined in an object. The operator returns `true` if the property is defined, and `false` otherwise. This is known as a _branded check_, because it returns `true` if and only if the object was created with that class constructor, after which you can safely access other private elements as well.

This is a special syntax — the left-hand side of the `in` operator is a property identifier instead of an expression, but unquoted (because otherwise it's a string property, not a private element).

Because accessing private elements on objects unrelated to the current class throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) instead of returning `undefined`, this syntax allows you to shorten:

```js
class C {
  #x;
  static isC(obj) {
    try {
      obj.#x;
      return true;
    } catch {
      return false;
    }
  }
}
```

To:

```js
class C {
  #x;
  static isC(obj) {
    return #x in obj;
  }
}
```

It also generally avoids the need for dealing with error handling just to access a private element that may be nonexistent.

However, the `in` operator still requires the private element to be declared beforehand in the enclosing class — otherwise, it would throw a [SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError) ("Private field '#x' must be declared in an enclosing class"), the same one as when you try to access an undeclared private element.

```js-nolint example-bad
class C {
  foo() {
    #x in this;
  }
}

new C().foo(); // SyntaxError: Private field '#x' must be declared in an enclosing class
```

## Examples

### Basic usage

The following examples show some uses of the `in` operator.

```js
// Arrays
const trees = ["redwood", "bay", "cedar", "oak", "maple"];
0 in trees; // returns true
3 in trees; // returns true
6 in trees; // returns false
"bay" in trees; // returns false (you must specify the index number, not the value at that index)
"length" in trees; // returns true (length is an Array property)
Symbol.iterator in trees; // returns true

// Predefined objects
"PI" in Math; // returns true

// Custom objects
const myCar = { make: "Honda", model: "Accord", year: 1998 };
"make" in myCar; // returns true
"model" in myCar; // returns true
```

You must specify an object on the right side of the `in` operator. For example, you can specify a string created with the `String` constructor, but you cannot specify a string literal.

```js
const color1 = new String("green");
"length" in color1; // returns true

const color2 = "coral";
// generates an error (color2 is not a String object)
"length" in color2;
```

### Using the in operator with deleted or undefined properties

If you delete a property with the [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md) operator, the `in` operator returns `false` for that property.

```js
const myCar = { make: "Honda", model: "Accord", year: 1998 };
delete myCar.make;
"make" in myCar; // returns false

const trees = ["redwood", "bay", "cedar", "oak", "maple"];
delete trees[3];
3 in trees; // returns false
```

If you set a property to [undefined](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) but do not delete it, the `in` operator returns true for that property.

```js
const myCar = { make: "Honda", model: "Accord", year: 1998 };
myCar.make = undefined;
"make" in myCar; // returns true
```

```js
const trees = ["redwood", "bay", "cedar", "oak", "maple"];
trees[3] = undefined;
3 in trees; // returns true
```

The `in` operator will return `false` for [empty array slots](Web-JavaScript-Guide-Indexed_collections--2895461269.md), even if accessing it directly returns `undefined`.

```js
const empties = new Array(3);
empties[2]; // returns undefined
2 in empties; // returns false
```

To avoid this, make sure a new array is always filled with non-empty values or not write to indexes past the end of array.

```js
const empties = new Array(3).fill(undefined);
2 in empties; // returns true
```

### Inherited properties

The `in` operator returns `true` for properties in the prototype chain. This may be undesirable if you are using objects to store arbitrary key-value pairs.

```js example-bad
const ages = { alice: 18, bob: 27 };

function hasPerson(name) {
  return name in ages;
}

hasPerson("hasOwnProperty"); // true
```

You can use [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md) to check if the object has the key.

```js
const ages = { alice: 18, bob: 27 };

function hasPerson(name) {
  return Object.hasOwn(ages, name);
}

hasPerson("hasOwnProperty"); // false
```

Alternatively, you should consider using a [null prototype object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) or a [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) for storing `ages`, to avoid other bugs.

```js example-good
const ages = new Map([
  ["alice", 18],
  ["bob", 27],
]);

function hasPerson(name) {
  return ages.has(name);
}

hasPerson("hasOwnProperty"); // false
```

### Using the in operator to implement branded checks

The code fragment below demonstrates a static function that tells if an object was created with the `Person` constructor and therefore can perform other methods safely.

```js
class Person {
  #age;
  constructor(age) {
    this.#age = age;
  }
  static isPerson(o) {
    return #age in o;
  }
  ageDifference(other) {
    return this.#age - other.#age;
  }
}

const p1 = new Person(20);
const p2 = new Person(30);
console.log(p1.ageDifference(p2)); // -10
console.log(Person.isPerson(p1)); // true

if (Person.isPerson(p1) && Person.isPerson(p2)) {
  console.log(p1.ageDifference(p2)); // -10
}
```

It helps to prevent the following case:

```js
const p2 = {};

p1.ageDifference(p2); // TypeError: Cannot read private member #age from an object whose class did not declare it
```

Without the `in` operator, you would have to use a `try...catch` block to check if the object has the private element.

You can also implement this as a [`[Symbol.hasInstance]()`](Web-JavaScript-Reference-Global_Objects-Symbol-hasInstance--f7ef73504b.md) method of the class, so that you can use the [`instanceof`](Web-JavaScript-Reference-Operators-instanceof--b22645188d.md) operator to perform the same check (which, by default, only checks for the existence of `Person.prototype` in the object's prototype chain).

```js
class Person {
  #age;
  constructor(age) {
    this.#age = age;
  }
  static [Symbol.hasInstance](o) {
    // Testing `this` to prevent false-positives when
    // calling `instanceof SubclassOfPerson`
    return this === Person && #age in o;
  }
  ageDifference(other) {
    return this.#age - other.#age;
  }
}

const p1 = new Person(20);
const p2 = new Person(30);

if (p1 instanceof Person && p2 instanceof Person) {
  console.log(p1.ageDifference(p2)); // -10
}
```

For more examples, see [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) and the [class guide](Web-JavaScript-Guide-Using_classes--f6c57bf0aa.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/in)

## See also

- [`for...in`](Web-JavaScript-Reference-Statements-for-in--2224c69633.md)
- [`delete`](Web-JavaScript-Reference-Operators-delete--952c51b794.md)
- [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)
- [Reflect.has()](Web-JavaScript-Reference-Global_Objects-Reflect-has--bd77de817c.md)
- [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md)
