---
title: MDN — arguments[Symbol.iterator]()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/Symbol.iterator
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6fc01e3fcfc8b123c2340cf0ec165baeb36e735727ecd65f34bcb3c80641f44c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 251
---

# MDN — arguments[Symbol.iterator]()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Array.prototypeSymbol.iterator()](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md) · [Iterator](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) · [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/Symbol.iterator) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/arguments/symbol.iterator/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/functions/arguments/symbol.iterator/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.functions.arguments.@@iterator`

## Reference text

The **`[Symbol.iterator]()`** method of [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) objects implements the [iterable protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) and allows `arguments` objects to be consumed by most syntaxes expecting iterables, such as the [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) and [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loops. It returns an [array iterator object](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that yields the value of each index in the `arguments` object.

The initial value of this property is the same function object as the initial value of the [Array.prototype.values](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values) property (and also the same as [`Array.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md)).

## Syntax

```js-nolint
arguments[Symbol.iterator]()
```

### Parameters

None.

### Return value

The same return value as [Array.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values): a new [iterable iterator object](Web-JavaScript-Reference-Global_Objects-Iterator--5eb2a75099.md) that yields the value of each index in the `arguments` object.

## Examples

### Iteration using for...of loop

Note that you seldom need to call this method directly. The existence of the `[Symbol.iterator]()` method makes `arguments` objects [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md), and iterating syntaxes like the `for...of` loop automatically call this method to obtain the iterator to loop over.

```js
function f() {
  for (const letter of arguments) {
    console.log(letter);
  }
}
f("w", "y", "k", "o", "p");
```

### Manually hand-rolling the iterator

You may still manually call the `next()` method of the returned iterator object to achieve maximum control over the iteration process.

```js
function f() {
  const argsIter = arguments[Symbol.iterator]();
  console.log(argsIter.next().value); // w
  console.log(argsIter.next().value); // y
  console.log(argsIter.next().value); // k
  console.log(argsIter.next().value); // o
  console.log(argsIter.next().value); // p
}
f("w", "y", "k", "o", "p");
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/Symbol.iterator)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Functions/arguments/Symbol.iterator)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)
- [Array.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values)
- [Symbol.iterator](Web-JavaScript-Reference-Global_Objects-Symbol-iterator--8379820710.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
