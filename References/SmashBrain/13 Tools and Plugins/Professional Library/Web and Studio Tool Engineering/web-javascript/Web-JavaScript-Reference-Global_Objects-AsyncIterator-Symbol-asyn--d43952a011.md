---
title: MDN — AsyncIterator.prototype[Symbol.asyncIterator]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator/Symbol.asyncIterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bcc2d2e25584f5511ab480359c355f71db305fed6895a436f699440e935e44f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 174
---

# MDN — AsyncIterator.prototype[Symbol.asyncIterator]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AsyncIterator](Web-JavaScript-Reference-Global_Objects-AsyncIterator--20eadd96ad.md) · [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) · [this](Web-JavaScript-Reference-Operators-this--623ce96d45.md) · [for await...of](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator/Symbol.asyncIterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asynciterator/symbol.asynciterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/asynciterator/symbol.asynciterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.AsyncIterator.@@asyncIterator`

## Reference text

The **`[Symbol.asyncIterator]()`** method of [AsyncIterator](Web-JavaScript-Reference-Global_Objects-AsyncIterator--20eadd96ad.md) instances implements the [async iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) and allows built-in async iterators to be consumed by most syntaxes expecting async iterables, such as [`for await...of`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md) loops. It returns the value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the async iterator object itself.

## Syntax

```js-nolint
asyncIterator[Symbol.asyncIterator]()
```

### Parameters

None.

### Return value

The value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md), which is the async iterator object itself.

## Examples

### Iteration using for await...of loop

Note that you seldom need to call this method directly. The existence of the `[Symbol.asyncIterator]()` method makes all built-in async iterators [async iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), and iterating syntaxes like the `for await...of` loop automatically calls this method to obtain the async iterator to loop over.

```js
const asyncIterator = (async function* () {
  yield 1;
  yield 2;
  yield 3;
})();
(async () => {
  for await (const value of asyncIterator) {
    console.log(value);
  }
})();
// Logs: 1, 2, 3
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator/Symbol.asyncIterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/AsyncIterator/Symbol.asyncIterator)

## See also

- [`for await...of`](Web-JavaScript-Reference-Statements-for-await-of--5254bf718f.md)
