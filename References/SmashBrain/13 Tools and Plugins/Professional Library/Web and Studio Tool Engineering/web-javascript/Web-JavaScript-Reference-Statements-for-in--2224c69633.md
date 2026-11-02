---
title: MDN — for...in
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1d0bb253a4a77b650bad15eb20d39ae16317b03c1d28b21802a7f66a53c77090
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1240
---

# MDN — for...in

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Deprecated and obsolete features](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) · [SyntaxError: for-in loop head declarations may not have initializers](Web-JavaScript-Reference-Errors-Invalid_for-in_initializer--e714e1f6e8.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.prototype.indexOf()](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/for...in/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/for...in/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.for_in`

## Reference text

The **`for...in`** statement iterates over all [enumerable string properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md) of an object (ignoring properties keyed by [symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)), including inherited enumerable properties.

[MDN InteractiveExample — JavaScript Demo: for...in statement](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)

```js interactive-example
const object = { a: 1, b: 2, c: 3 };

for (const property in object) {
  console.log(`${property}: ${object[property]}`);
}

// Expected output:
// "a: 1"
// "b: 2"
// "c: 3"
```

## Syntax

```js-nolint
for (variable in object)
  statement
```

### Parameters

- `variable`
  - : Receives a string property name on each iteration. May be either a declaration with [`const`](Web-JavaScript-Reference-Statements-const--96a2e8d097.md), [`let`](Web-JavaScript-Reference-Statements-let--3f91581b25.md), or [`var`](Web-JavaScript-Reference-Statements-var--473f77edc4.md), or an [assignment](Web-JavaScript-Reference-Operators-Assignment--49d39c3ff1.md) target (e.g., a previously declared variable, an object property, or a [destructuring pattern](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md)). Variables declared with `var` are not local to the loop, i.e., they are in the same scope the `for...in` loop is in.
- `object`
  - : Object whose non-symbol enumerable properties are iterated over.
- `statement`
  - : A statement to be executed on every iteration. May reference `variable`. You can use a [block statement](Web-JavaScript-Reference-Statements-block--f69bd40e47.md) to execute multiple statements.

## Description

The loop will iterate over all enumerable properties of the object itself and those the object inherits from its prototype chain (properties of nearer prototypes take precedence over those of prototypes further away from the object in its prototype chain).

Like other looping statements, you can use [control flow statements](Web-JavaScript-Reference-Statements--1d62880966.md) inside `statement`:

- [break](Web-JavaScript-Reference-Statements-break--1b14450b49.md) stops `statement` execution and goes to the first statement after the loop.
- [continue](Web-JavaScript-Reference-Statements-continue--004a2f1a1d.md) stops `statement` execution and goes to the next iteration of the loop.

A `for...in` loop only iterates over enumerable, non-symbol properties. Objects created from built–in constructors like `Array` and `Object` have inherited non–enumerable properties from `Array.prototype` and `Object.prototype`, such as [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)'s [indexOf()](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md) method or [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)'s [toString()](Web-JavaScript-Reference-Global_Objects-Object-toString--1ef83c524b.md) method, which will not be visited in the `for...in` loop.

The traversal order, as of modern ECMAScript specification, is well-defined and consistent across implementations. Within each component of the prototype chain, all non-negative integer keys (those that can be array indices) will be traversed first in ascending order by value, then other string keys in ascending chronological order of property creation.

The `variable` part of `for...in` accepts anything that can come before the `=` operator. You can use [const](Web-JavaScript-Reference-Statements-const--96a2e8d097.md) to declare the variable as long as it's not reassigned within the loop body (it can change between iterations, because those are two separate variables). Otherwise, you can use [let](Web-JavaScript-Reference-Statements-let--3f91581b25.md). You can use [destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) to assign multiple local variables, or use a property accessor like `for (x.y in iterable)` to assign the value to an object property. However, [using](Web-JavaScript-Reference-Statements-using--cd04f8c211.md) and [await using](Web-JavaScript-Reference-Statements-await_using--ec53c6a4c4.md) are not allowed, because the variable is always a string or symbol while these declarations require a disposable object.

A [legacy syntax](Web-JavaScript-Reference-Deprecated_and_obsolete_features--627140bbf7.md) allows `var` declarations of the loop variable to have an initializer. This throws a [syntax error](Web-JavaScript-Reference-Errors-Invalid_for-in_initializer--e714e1f6e8.md) in strict mode and is ignored in non–strict mode.

### Deleted, added, or modified properties

`for...in` visits property keys in the following fashion:

1. It first gets all own string keys of the current object, in a fashion very similar to [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md).
2. For each key, if no string with the same value has ever been visited, the [property descriptor is retrieved](Web-JavaScript-Reference-Global_Objects-Reflect-getOwnPropertyDes--b8be3ae4ec.md) and the property is only visited if it is enumerable. However, this property string will be marked as visited even if it's not enumerable.
3. Then, the current object is replaced with its prototype, and the process is repeated.

This means:

- Any property added to the currently visited object during iteration will not be visited, because all own properties of the current object have already been saved beforehand.
- If multiple objects in the prototype chain have a property with the same name, only the first one will be considered, and it is only visited if it's enumerable. If it is non-enumerable, no other properties with the same name further up the prototype chain will be visited, even if they are enumerable.

In general, it is best not to add, modify, or remove properties from the object during iteration, other than the property currently being visited. The spec explicitly allows the implementation to not follow the algorithm above in one of the following cases:

- The object's prototype chain is modified during iteration.
- A property is deleted from the object or its prototype chain during iteration.
- A property is added to the object's prototype chain during iteration.
- A property's enumerability is changed during iteration.

In these cases, implementations may behave differently from what you may expect, or even from each other.

### Array iteration and for...in

Array indexes are just enumerable properties with integer names and are otherwise identical to general object properties. The `for...in` loop will traverse all integer keys before traversing other keys, and in strictly increasing order, making the behavior of `for...in` close to normal array iteration. However, the `for...in` loop will return all enumerable properties, including those with non–integer names and those that are inherited. Unlike `for...of`, `for...in` uses property enumeration instead of the array's iterator. In [sparse arrays](Web-JavaScript-Guide-Indexed_collections--2895461269.md), `for...of` will visit the empty slots, but `for...in` will not.

It is better to use a [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md) loop with a numeric index, [Array.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/forEach), or the [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop, because they will return the index as a number instead of a string, and also avoid non-index properties.

### Iterating over own properties only

If you only want to consider properties attached to the object itself, and not its prototypes, you can use one of the following techniques:

- [Object.keys()](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)
- [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)

`Object.keys` will return a list of enumerable own string properties, while `Object.getOwnPropertyNames` will also contain non-enumerable ones.

Many JavaScript style guides and linters recommend against the use of `for...in`, because it iterates over the entire prototype chain which is rarely what one wants, and may be a confusion with the more widely-used `for...of` loop. `for...in` is most practically used for debugging purposes, being an easy way to check the properties of an object (by outputting to the console or otherwise). In situations where objects are used as ad hoc key-value pairs, `for...in` allows you check if any of those keys hold a particular value.

## Examples

### Using for...in

The `for...in` loop below iterates over all of the object's enumerable, non-symbol properties and logs a string of the property names and their values.

```js
const obj = { a: 1, b: 2, c: 3 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
}

// Logs:
// "obj.a = 1"
// "obj.b = 2"
// "obj.c = 3"
```

### Iterating own properties

The following function illustrates the use of [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md): the inherited properties are not displayed.

```js
const triangle = { a: 1, b: 2, c: 3 };

function ColoredTriangle() {
  this.color = "red";
}

ColoredTriangle.prototype = triangle;

const obj = new ColoredTriangle();

for (const prop in obj) {
  if (Object.hasOwn(obj, prop)) {
    console.log(`obj.${prop} = ${obj[prop]}`);
  }
}

// Logs:
// "obj.color = red"
```

### Concurrent modification

> [!WARNING]
> You should not write code like this yourself. It is only included here to illustrate the behavior of `for...in` in some corner cases.

Properties added to the current object during iteration are never visited:

```js
const obj = { a: 1, b: 2 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
  obj.c = 3;
}

// Logs:
// obj.a = 1
// obj.b = 2
```

Shadowed properties are only visited once:

```js
const proto = { a: 1 };
const obj = { __proto__: proto, a: 2 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
}

// Logs:
// obj.a = 2

Object.defineProperty(obj, "a", { enumerable: false });

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
}
// Logs nothing, because the first "a" property visited is non-enumerable.
```

In addition, consider the following cases, where the behavior is unspecified, and implementations tend to diverge from the specified algorithm:

Changing the prototype during iteration:

```js
const obj = { a: 1, b: 2 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
  Object.setPrototypeOf(obj, { c: 3 });
}
```

Deleting a property during iteration:

```js
const obj = { a: 1, b: 2, c: 3 };

// Deleting a property before it is visited
for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
  delete obj.c;
}

const obj2 = { a: 1, b: 2, c: 3 };

// Deleting a property after it is visited
for (const prop in obj2) {
  console.log(`obj2.${prop} = ${obj2[prop]}`);
  delete obj2.a;
}
```

Enumerable properties added to the prototype during iteration:

```js
const proto = {};
const obj = { __proto__: proto, a: 1, b: 2 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
  proto.c = 3;
}
```

Changing the enumerability of a property during iteration:

```js
const obj = { a: 1, b: 2, c: 3 };

for (const prop in obj) {
  console.log(`obj.${prop} = ${obj[prop]}`);
  Object.defineProperty(obj, "c", { enumerable: false });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...in)

## See also

- [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of)
- [for](Web-JavaScript-Reference-Statements-for--16c4536db3.md)
- [Enumerability and ownership of properties](Web-JavaScript-Guide-Enumerability_and_ownership_of_properties--e3dd4e6fef.md)
- [Object.getOwnPropertyNames()](Web-JavaScript-Reference-Global_Objects-Object-getOwnPropertyName--c6d4d0f2be.md)
- [Object.hasOwn()](Web-JavaScript-Reference-Global_Objects-Object-hasOwn--9fa1d5e320.md)
- [Array.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/forEach)
