---
title: MDN — Array.prototype.copyWithin()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/copyWithin
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5822f0cdbe4640f799d62c2ea4be7d6508d848eeaef6553e5f5f933dff5ec90b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 618
---

# MDN — Array.prototype.copyWithin()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) · [TypedArray.prototype.copyWithin()](Web-JavaScript-Reference-Global_Objects-TypedArray-copyWithin--7232faa625.md) · [delete](Web-JavaScript-Reference-Operators-delete--952c51b794.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/copyWithin) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/copywithin/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/copywithin/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Array.copyWithin`

## Reference text

The **`copyWithin()`** method of [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instances shallow copies part of this array to another location in the same array and returns this array without modifying its length.

[MDN InteractiveExample — JavaScript Demo: Array.prototype.copyWithin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/copyWithin)

```js interactive-example
const array = ["a", "b", "c", "d", "e"];

// Copy to index 0 the element at index 3
console.log(array.copyWithin(0, 3, 4));
// Expected output: Array ["d", "b", "c", "d", "e"]

// Copy to index 1 all elements from index 3 to the end
console.log(array.copyWithin(1, 3));
// Expected output: Array ["d", "d", "e", "d", "e"]
```

## Syntax

```js-nolint
copyWithin(target, start)
copyWithin(target, start, end)
```

### Parameters

- `target`
  - : Zero-based index at which to copy the sequence to, [converted to an integer](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md). This corresponds to where the element at `start` will be copied to, and all elements between `start` and `end` are copied to succeeding indices.
    - Negative index counts back from the end of the array — if `-array.length <= target < 0`, `target + array.length` is used.
    - If `target < -array.length`, `0` is used.
    - If `target >= array.length`, nothing is copied.
    - If `target` is positioned after `start` after normalization, copying only happens until the end of `array.length` (in other words, `copyWithin()` never extends the array).
- `start`
  - : Zero-based index at which to start copying elements from, [converted to an integer](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md).
    - Negative index counts back from the end of the array — if `-array.length <= start < 0`, `start + array.length` is used.
    - If `start < -array.length`, `0` is used.
    - If `start >= array.length`, nothing is copied.
- `end` *[optional]*
  - : Zero-based index at which to end copying elements from, [converted to an integer](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md). `copyWithin()` copies up to but not including `end`.
    - Negative index counts back from the end of the array — if `-array.length <= end < 0`, `end + array.length` is used.
    - If `end < -array.length`, `0` is used.
    - If `end >= array.length` or `end` is omitted or `undefined`, `array.length` is used, causing all elements until the end to be copied.
    - If `end` implies a position before or at the position that `start` implies, nothing is copied.

### Return value

The modified array.

## Description

The `copyWithin()` method works like C and C++'s `memmove`, and is a high-performance method to shift the data of an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md). This especially applies to the [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray-copyWithin--7232faa625.md) method of the same name. The sequence is copied and pasted as one operation; the pasted sequence will have the copied values even when the copy and paste region overlap.

Because `undefined` becomes `0` when converted to an integer, omitting the `start` parameter has the same effect as passing `0`, which copies the entire array to the target position, equivalent to a right shift where the right boundary is clipped off and the left boundary is duplicated. This behavior may confuse readers of your code, so you should explicitly pass `0` as `start` instead.

```js
console.log([1, 2, 3, 4, 5].copyWithin(2));
// [1, 2, 1, 2, 3]; move all elements to the right by 2 positions
```

The `copyWithin()` method is a [mutating method](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md). It does not alter the length of `this`, but it will change the content of `this` and create new properties or delete existing properties, if necessary.

The `copyWithin()` method preserves empty slots. If the region to be copied from is [sparse](Web-JavaScript-Guide-Indexed_collections--2895461269.md), the empty slots' corresponding new indices are [deleted](Web-JavaScript-Reference-Operators-delete--952c51b794.md) and also become empty slots.

The `copyWithin()` method is [generic](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md). It only expects the `this` value to have a `length` property and integer-keyed properties. Although strings are also array-like, this method is not suitable to be applied on them, as strings are immutable.

## Examples

### Using copyWithin()

```js
console.log([1, 2, 3, 4, 5].copyWithin(0, 3));
// [4, 5, 3, 4, 5]

console.log([1, 2, 3, 4, 5].copyWithin(0, 3, 4));
// [4, 2, 3, 4, 5]

console.log([1, 2, 3, 4, 5].copyWithin(-2, -3, -1));
// [1, 2, 3, 3, 4]
```

### Using copyWithin() on sparse arrays

`copyWithin()` will propagate empty slots.

```js
console.log([1, , 3].copyWithin(2, 1, 2)); // [1, empty, empty]
```

### Calling copyWithin() on non-array objects

The `copyWithin()` method reads the `length` property of `this` and then manipulates the integer indices involved.

```js
const arrayLike = {
  length: 5,
  3: 1,
};
console.log(Array.prototype.copyWithin.call(arrayLike, 0, 3));
// { '0': 1, '3': 1, length: 5 }
console.log(Array.prototype.copyWithin.call(arrayLike, 3, 1));
// { '0': 1, length: 5 }
// The '3' property is deleted because the copied source is an empty slot
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/copyWithin)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/copyWithin)

## See also

- [Polyfill of `Array.prototype.copyWithin` in `core-js`](https://github.com/zloirock/core-js#ecmascript-array)
- [es-shims polyfill of `Array.prototype.copyWithin`](https://www.npmjs.com/package/array.prototype.copywithin)
- [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) guide
- [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md)
- [TypedArray.prototype.copyWithin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/TypedArray/prototype/copyWithin)
