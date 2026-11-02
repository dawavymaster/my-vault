---
title: 'MDN — TypeError: ''x'' is not iterable'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/is_not_iterable
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7731124298d8424c0a3b5b7304a5fb4f0c3b87f1b0e8c1dbcb25bae867b10460
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 446
---

# MDN — TypeError: 'x' is not iterable

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [Loops and iteration](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.fromAsync()](Web-JavaScript-Reference-Global_Objects-Array-fromAsync--c9f8d86775.md) · [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/is_not_iterable) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/is_not_iterable/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/is_not_iterable/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "is not iterable" occurs when the value which is [spread](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) into an array or function call, given as the
right-hand side of [`for...of`](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md),
as an argument of a function such as [Promise.all](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) or [Set()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/Set),
or as the right-hand side of an array [destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md),
is not an [iterable object](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). This error is also encountered when [Array.fromAsync()](Web-JavaScript-Reference-Global_Objects-Array-fromAsync--c9f8d86775.md) or [for await...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for-await///of) is used with a [non-async iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

## Message

```plain
TypeError: Spread syntax requires ...iterable[Symbol.iterator] to be a function (V8-based & Safari)
TypeError: %Array%.from requires that the property of the first argument, items[Symbol.iterator], when exists, be a function (V8-based & Safari)
TypeError: Array.fromAsync requires that the property of the first argument, items[Symbol.asyncIterator], when exists, be a function (V8-based & Safari)
TypeError: object is not iterable (cannot read property Symbol(Symbol.iterator)) (V8-based)
TypeError: x is not async iterable (V8-based)
TypeError: x is not iterable (V8-based & Firefox)
TypeError: undefined is not a function (near '...y of x...') (Safari)
TypeError: Array.from: no function (Safari)
TypeError: Type error (Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

The value which is [spread](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) into an array or function call, given as the right-hand side of [`for...of`](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md),
or as an argument of a function such as [Promise.all](Web-JavaScript-Reference-Global_Objects-Promise-all--c9d16d362c.md) or [Set()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/Set),
or as the source of an array [destructuring](Web-JavaScript-Reference-Operators-Destructuring--17422c88e7.md) pattern,
is not an [iterable object](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).
An iterable can be a built-in iterable type such as
[Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md), a generator result, or
an object implementing the [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).

```js
const nonIterable1 = {};
const nonIterable2 = { [Symbol.iterator]: 1 };

[...nonIterable1];
Math.max(...nonIterable1);
for (const x of nonIterable1);
new Set(nonIterable1);
Array.from(nonIterable2);
new Int8Array(nonIterable2);
const [] = nonIterable1;
```

## Examples

### Array destructuring a non-iterable

```js example-bad
const myObj = { arrayOrObjProp1: {}, arrayOrObjProp2: [42] };

const {
  arrayOrObjProp1: [value1],
  arrayOrObjProp2: [value2],
} = myObj; // TypeError: object is not iterable

console.log(value1, value2);
```

The non-iterable might turn to be `undefined` in some runtime environments.

### Iterating over Object properties

In JavaScript, [Object](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md)s are not iterable unless they implement
the [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md).
Therefore, you cannot use [`for...of`](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md)
to iterate over the properties of an object.

```js example-bad
const obj = { France: "Paris", England: "London" };
for (const p of obj) {
  // …
} // TypeError: obj is not iterable
```

Instead you have to use [Object.keys](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md) or [Object.entries](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md), to
iterate over the properties or entries of an object.

```js example-good
const obj = { France: "Paris", England: "London" };
// Iterate over the property names:
for (const country of Object.keys(obj)) {
  const capital = obj[country];
  console.log(country, capital);
}

for (const [country, capital] of Object.entries(obj)) {
  console.log(country, capital);
}
```

Another option for this use case might be to use a [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md):

```js example-good
const map = new Map();
map.set("France", "Paris");
map.set("England", "London");
// Iterate over the property names:
for (const country of map.keys()) {
  const capital = map.get(country);
  console.log(country, capital);
}

for (const capital of map.values()) {
  console.log(capital);
}

for (const [country, capital] of map.entries()) {
  console.log(country, capital);
}
```

### Iterating over a generator

[Generator functions](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md)
are functions you call to produce an iterable object.

```js example-bad
function* generate(a, b) {
  yield a;
  yield b;
}

for (const x of generate) {
  console.log(x);
} // TypeError: generate is not iterable
```

When they are not called, the [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) object corresponding to the
generator is callable, but not iterable. Calling a generator produces an iterable
object which will iterate over the values yielded during the execution of the
generator.

```js example-good
function* generate(a, b) {
  yield a;
  yield b;
}

for (const x of generate(1, 2)) {
  console.log(x);
}
```

### Iterating over a custom iterable

Custom iterables can be created by implementing the
[Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) method. You must be certain that your iterator method
returns an object which is an iterator, which is to say it must have a next method.

```js example-bad
const myEmptyIterable = {
  [Symbol.iterator]() {
    return []; // [] is iterable, but it is not an iterator — it has no next method.
  },
};

Array.from(myEmptyIterable); // TypeError: myEmptyIterable is not iterable
```

Here is a correct implementation:

```js example-good
const myEmptyIterable = {
  [Symbol.iterator]() {
    return [][Symbol.iterator]();
  },
};

Array.from(myEmptyIterable); // []
```

## See also

- [Iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [Object.keys](Web-JavaScript-Reference-Global_Objects-Object-keys--73178a62b7.md)
- [Object.entries](Web-JavaScript-Reference-Global_Objects-Object-entries--971fed7cd9.md)
- [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
- [Generator functions](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md)
- [for...of](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md)
