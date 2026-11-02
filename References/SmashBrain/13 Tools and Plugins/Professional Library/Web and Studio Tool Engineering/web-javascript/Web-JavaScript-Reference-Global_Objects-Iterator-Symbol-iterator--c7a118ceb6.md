---
title: MDN — Iterator.prototype[Symbol.iterator]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Symbol.iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84bdead668abad7c72cbe6e2936d38657b4b9792b4ccecfeb04cd9641db8f9c1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Iterator.prototype[Symbol.iterator]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [Spread syntax (...)](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) · [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Symbol.iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/symbol.iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/iterator/symbol.iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Iterator.@@iterator`

## Reference text

The **`[Symbol.iterator]()`** method of [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) instances implements the [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) and allows built-in iterators to be consumed by most syntaxes expecting iterables, such as the [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) and [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loops. It returns the value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the iterator object itself.

## Syntax

```js-nolint
iterator[Symbol.iterator]()
```

### Parameters

None.

### Return value

The value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the iterator object itself.

## Examples

### Iteration using for...of loop

Note that you seldom need to call this method directly. The existence of the `[Symbol.iterator]()` method makes built-in iterators [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), and iterating syntaxes like the `for...of` loop automatically call this method to obtain the iterator to loop over.

```js
const arrIterator = [1, 2, 3].values();
for (const value of arrIterator) {
  console.log(value);
}
// Logs: 1, 2, 3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Symbol.iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Iterator/Symbol.iterator)

## See also

- [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md)
- [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
