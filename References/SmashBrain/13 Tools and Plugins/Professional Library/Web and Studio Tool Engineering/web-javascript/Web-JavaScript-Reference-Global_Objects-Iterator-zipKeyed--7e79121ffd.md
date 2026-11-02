---
title: MDN — Iterator.zipKeyed()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/zipKeyed
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c9d8924f2186eff4d6d98a4cc0f9b8531ddecc6625d164e9d82ffcda740dcc6b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 629
---

# MDN — Iterator.zipKeyed()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Iterator.concat()](Web-JavaScript-Reference-Global_Objects-Iterator-concat--71ef5785ec.md) · [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md) · [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md) · [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/zipKeyed) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/zipkeyed/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/zipkeyed/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-method`
- browser-compat: `javascript.builtins.Iterator.zipKeyed`

## Reference text

The **`Iterator.zipKeyed()`** static method creates a new [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object that aggregates elements from multiple iterable objects by yielding objects containing elements at the same position, with keys specified by the input. It essentially "zips" the input iterables together, allowing simultaneous iteration over them.

The [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md) method is similar, but yields arrays instead of objects.

## Syntax

```js-nolint
Iterator.zipKeyed(iterables)
Iterator.zipKeyed(iterables, options)
```

### Parameters

- `iterables`
  - : An object. Each property's key is used as the key in the resulting objects. The property's value must implement either the [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) protocol or, failing that, the [iterator](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) protocol. These iterables may be infinite. Strings are rejected: to zip strings, convert them to iterators explicitly using [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md).
- `options` *[optional]*
  - : An object specifying behavior in case of inconsistent input lengths. It may have the following properties:
    - `mode` *[optional]*
      - : One of the following:
        - `"shortest"` (default): The resulting iterator stops when one input iterable is exhausted.
        - `"longest"`: The resulting iterator stops when all input iterables are exhausted. Missing values from shorter iterables are filled according to the `padding` option.
        - `"strict"`: A [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown if not all input iterables finish at the same time.
    - `padding` *[optional]*
      - : An object. Only retrieved and validated when `mode` is `"longest"`. If `undefined` or absent, missing values from shorter iterables are filled with `undefined` (which is equivalent to passing an empty object). If an object is provided, each key of the `iterables` argument is retrieved _as soon as `Iterator.zipKeyed()` is called_. `padding[key]` is used for missing values for `iterables[key]`. If the `padding` object is missing some keys, those keys are filled with `undefined`.

### Return value

A new [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) object. Each of its elements is an object with the same keys as the `iterables` argument, containing the elements from each input iterable at the corresponding position.

## Description

The `Iterator.zipKeyed()` function behaves like [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md); the only difference is that you can specify the keys used in the resulting objects, while `Iterator.zip()` always uses numeric indices (by yielding arrays).

If we represent iterables as arrays, the input may looks like this:

```js
({
  a: [a1, a2, a3, a4],
  b: [b1, b2, b3],
  c: [c1, c2, c3, c4, c5],
});
```

The resulting iterator, regardless of the options, will start by yielding the following arrays:

```js
({ a: a1, b: b1, c: c1 });
({ a: a2, b: b2, c: c2 });
({ a: a3, b: b3, c: c3 });
```

After the first three objects are yielded, the input iterable `b` is exhausted on the fourth `next()` call—it returns `{ done: true }`. What happens next depends on the `mode` option. If `mode` is `"shortest"` (the default), the resulting iterator stops here: the other two input iterators are [closed](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). If `mode` is `"strict"`, an error is thrown because the other two iterables are _not_ finished when the second one yields the result `{ done: true }`. If `mode` is `"longest"`, the resulting iterator continues yielding objects, filling missing values. For example, if `padding` is not provided, it defaults to `undefined`:

```js
({ a: a4, b: undefined, c: c4 });
({ a: undefined, b: undefined, c: c5 });
```

If `padding` is provided as an object, it may look like `{ a: p1, b: p2, c: p3 }`. Then `p2` is used to fill the missing value from the input iterable `b`, and `p1` is used to fill the missing value from the input iterable `a`:

```js
({ a: a4, b: p2, c: c4 });
({ a: p1, b: p2, c: c5 });
```

## Examples

### Transposing tabular data

There are two common ways to represent tabular data: as an object where each property is a column, or as an array of objects where each object is a row. This example shows how you can iterate the column-based representation by rows using `Iterator.zipKeyed()`.

```js
const table = {
  name: ["Caroline", "Danielle", "Evelyn"],
  age: [30, 25, 35],
  city: ["New York", "London", "Hong Kong"],
};

for (const { name, age, city } of Iterator.zipKeyed(table)) {
  console.log(`${name}, aged ${age}, lives in ${city}.`);
}

// Output:
// Caroline, aged 30, lives in New York.
// Danielle, aged 25, lives in London.
// Evelyn, aged 35, lives in Hong Kong.
```

Most use cases of `Iterator.zipKeyed()` are identical to those of [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md). Which one to use depends on whether you already have an object of iterables (use `zipKeyed()`) or an array of iterables (use `zip()`). We recommend using `zipKeyed()` when possible, because specifying explicit keys makes it harder to accidentally mix up the order of iterables.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/zipKeyed)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/zipKeyed)

## See also

- [Polyfill of `Iterator.zipKeyed` in `core-js`](https://core-js.io/docs/features/proposals/joint-iteration)
- [es-shims polyfill of `Iterator.zipKeyed`](https://www.npmjs.com/package/es-iterator-helpers)
- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [Iterator.zip()](Web-JavaScript-Reference-Global_Objects-Iterator-zip--2385f46a0c.md)
- [Iterator.from()](Web-JavaScript-Reference-Global_Objects-Iterator-from--2b37d12ec6.md)
- [Iterator.concat()](Web-JavaScript-Reference-Global_Objects-Iterator-concat--71ef5785ec.md)
