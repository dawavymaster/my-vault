---
title: MDN — Array() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Array
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7fe70ec8a56a28db0cf121a3af1efa853dbb5887be8adff3a75ca37cfb55dbd2
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — Array() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [new](Web-JavaScript-Reference-Operators-new--d988be5629.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Array) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/array/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/array/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Array.Array`

## Reference text

The **`Array()`** constructor creates [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) objects.

## Syntax

```js-nolint
new Array()
new Array(element1)
new Array(element1, element2)
new Array(element1, element2, /* …, */ elementN)
new Array(arrayLength)

Array()
Array(element1)
Array(element1, element2)
Array(element1, element2, /* …, */ elementN)
Array(arrayLength)
```

> [!NOTE]
> `Array()` can be called with or without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Both create a new `Array` instance.

### Parameters

- `element1`, …, `elementN`
  - : A JavaScript array is initialized with the given elements, except in the case where
    a single argument is passed to the `Array` constructor and that argument is
    a number (see the `arrayLength` parameter below). Note that this special case only
    applies to JavaScript arrays created with the `Array` constructor, not
    array literals created with the square bracket syntax.
- `arrayLength`
  - : If the only argument passed to the `Array` constructor is an integer
    between 0 and 2<sup>32</sup> - 1 (inclusive), this returns a new JavaScript array with
    its `length` property set to that number.

    > [!NOTE]
    > This implies an array of `arrayLength` empty slots, not slots with actual `undefined` values — see [sparse arrays](Web-JavaScript-Guide-Indexed_collections--2895461269.md).

### Exceptions

- [RangeError](Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md)
  - : Thrown if there's only one argument (`arrayLength`) that is a number, but its value is not an integer or not between 0 and 2<sup>32</sup> - 1 (inclusive).

## Examples

### Array literal notation

Arrays can be created using the [literal](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
notation:

```js
const fruits = ["Apple", "Banana"];

console.log(fruits.length); // 2
console.log(fruits[0]); // "Apple"
```

### Array constructor with a single parameter

Arrays can be created using a constructor with a single number parameter. An array is created with
its `length` property set to that number, and the array elements are empty
slots.

```js
const arrayEmpty = new Array(2);

console.log(arrayEmpty.length); // 2
console.log(arrayEmpty[0]); // undefined; actually, it is an empty slot
console.log(0 in arrayEmpty); // false
console.log(1 in arrayEmpty); // false
```

```js
const arrayOfOne = new Array("2"); // Not the number 2 but the string "2"

console.log(arrayOfOne.length); // 1
console.log(arrayOfOne[0]); // "2"
```

### Array constructor with multiple parameters

If more than one argument is passed to the constructor, a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) with
the given elements is created.

```js
const fruits = new Array("Apple", "Banana");

console.log(fruits.length); // 2
console.log(fruits[0]); // "Apple"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Array)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/Array)

## See also

- [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) guide
- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
