---
title: MDN — Iterator.prototype.toArray()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/toArray
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7b3d8659bb6b367c878d56071d599f4a5bed61c96c7e8c88100880e5e91affef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — Iterator.prototype.toArray()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/toArray) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/toarray/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/toarray/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Iterator.toArray`

## Reference text

The **`toArray()`** method of [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) instances creates a new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instance populated with the elements yielded from the iterator.

## Syntax

```js-nolint
toArray()
```

### Parameters

None.

### Return value

A new [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) instance containing the elements from the iterator in the order they were produced.

## Examples

### Using toArray()

`iterator.toArray()` is equivalent to `Array.from(iterator)` and `[...iterator]`, except that it's easier to chain when multiple iterator helper methods are involved. The following example creates an iterator that yields terms in the Fibonacci sequence, takes the first 10 terms, filters out the odd numbers, and converts the result to an array:

```js
function* fibonacci() {
  let current = 1;
  let next = 1;
  while (true) {
    yield current;
    [current, next] = [next, current + next];
  }
}

const array = fibonacci()
  .take(10)
  .filter((x) => x % 2 === 0)
  .toArray();

console.log(array); // [2, 8, 34]
```

Note that it's a good idea to call `toArray()` as a last step of your processing. For example, `fibonacci().take(10).toArray().filter(...)` is less efficient, because iterator helpers are lazy and avoids creating a temporary array.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/toArray)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/toArray)

## See also

- [Polyfill of `Iterator.prototype.toArray` in `core-js`](https://github.com/zloirock/core-js#iterator-helpers)
- [es-shims polyfill of `Iterator.prototype.toArray`](https://www.npmjs.com/package/es-iterator-helpers)
- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)
