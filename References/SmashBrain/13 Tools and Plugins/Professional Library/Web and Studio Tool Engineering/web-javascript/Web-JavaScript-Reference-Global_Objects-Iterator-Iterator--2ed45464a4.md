---
title: MDN — Iterator() constructor
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: dfaabea0070fc59e90d338f24273be91567b8ada96f0fa1b1410fa86985e0f91
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 458
---

# MDN — Iterator() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) · [Map.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-constructor`
- browser-compat: `javascript.builtins.Iterator.Iterator`

## Reference text

The **`Iterator()`** constructor is intended to be used as the [superclass](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) of other classes that create iterators. It throws an error when constructed by itself.

## Syntax

```js-nolint
new Iterator()
```

> [!NOTE]
> `Iterator()` can only be constructed with [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Attempting to call it without `new` throws a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md). In addition, `Iterator()` cannot actually be constructed itself — it's usually implicitly constructed through [`super()`](Web-JavaScript-Reference-Operators-super--6affcd72ae.md) calls inside the constructor of a subclass.

### Parameters

None.

### Return value

A new [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object.

### Exceptions

- [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : When [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md) is the `Iterator` function itself, i.e., when the `Iterator` constructor itself is constructed.

## Description

`Iterator` represents an _abstract class_ — a class that provides common utilities for its subclasses, but is not intended to be instantiated itself. It is the superclass of all other iterator classes, and is used to create subclasses that implement specific iteration algorithms — namely, all subclasses of `Iterator` must implement a `next()` method as required by the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). Because `Iterator` doesn't actually provide the `next()` method, it doesn't make sense to construct an `Iterator` directly.

You can also use [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) to create an `Iterator` instance from an existing iterable or iterator object.

## Examples

### Subclassing Iterator

The following example defines a custom data structure, `Range`, which allows iteration. To make an object iterable, we can provide a [`[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) method in the form of a generator function:

```js
class Range {
  #start;
  #end;
  #step;

  constructor(start, end, step = 1) {
    this.#start = start;
    this.#end = end;
    this.#step = step;
  }

  *[Symbol.iterator]() {
    for (let value = this.#start; value <= this.#end; value += this.#step) {
      yield value;
    }
  }
}

const range = new Range(1, 5);
for (const num of range) {
  console.log(num);
}
```

This works, but it isn't as nice as how built-in iterators work. There are two problems:

- The returned iterator inherits from [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md), which means modifications to `Generator.prototype` are going to affect the returned iterator, which is a leak of abstraction.
- The returned iterator does not inherit from a custom prototype, which makes it harder if we intend to add extra methods to the iterator.

We can mimic the implementation of built-in iterators, such as [map iterators](Web-JavaScript-Reference-Global_Objects-Map-Symbol-iterator--8a866d24f6.md), by subclassing `Iterator`. This enables us to define extra properties, such as [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md), while making the iterator helper methods available on the returned iterator.

```js
class Range {
  #start;
  #end;
  #step;

  constructor(start, end, step = 1) {
    this.#start = start;
    this.#end = end;
    this.#step = step;
  }

  static #RangeIterator = class extends Iterator {
    #cur;
    #s;
    #e;
    constructor(range) {
      super();
      this.#cur = range.#start;
      this.#s = range.#step;
      this.#e = range.#end;
    }
    static {
      Object.defineProperty(this.prototype, Symbol.toStringTag, {
        value: "Range Iterator",
        configurable: true,
        enumerable: false,
        writable: false,
      });

      // Avoid #RangeIterator from being accessible outside
      delete this.prototype.constructor;
    }
    next() {
      if (this.#cur > this.#e) {
        return { value: undefined, done: true };
      }
      const res = { value: this.#cur, done: false };
      this.#cur += this.#s;
      return res;
    }
  };

  [Symbol.iterator]() {
    return new Range.#RangeIterator(this);
  }
}

const range = new Range(1, 5);
for (const num of range) {
  console.log(num);
}
```

The subclassing pattern is useful if you want to create many custom iterators. If you have an existing iterable or iterator object which doesn't inherit from `Iterator`, and you just want to call iterator helper methods on it, you can use [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) to create a one-time `Iterator` instance.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Iterator)

## See also

- [Polyfill of `Iterator` in `core-js`](https://github.com/zloirock/core-js#iterator-helpers)
- [es-shims polyfill of `Iterator` and associated helpers](https://www.npmjs.com/package/es-iterator-helpers)
- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md)
