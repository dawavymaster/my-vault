---
title: MDN — Symbol.species
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 73f91fd82da602c2652f93bbc932c66bdd025fa61e847d05723ff9eeb4b2f7d5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 356
---

# MDN — Symbol.species

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [ArraySymbol.species](Web-JavaScript-Reference-Global_Objects-Array-Symbol-species--b2c416cd6f.md) · [Array.prototype.map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) · [ArrayBufferSymbol.species](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-Symbol-specie--8751ecbd78.md) · [PromiseSymbol.species](Web-JavaScript-Reference-Global_Objects-Promise-Symbol-species--ea62379b5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/species/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/symbol/species/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-static-data-property`
- browser-compat: `javascript.builtins.Symbol.species`

## Reference text

The **`Symbol.species`** static data property represents the [well-known symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) `Symbol.species`. Methods that create copies of an object may look up this symbol on the object for the constructor function to use when creating the copy.

> [!WARNING]
> The existence of `[Symbol.species]` allows execution of arbitrary code and may create security vulnerabilities. It also makes certain optimizations much harder. Engine implementers are [investigating whether to remove this feature](https://github.com/tc39/proposal-rm-builtin-subclassing). Avoid relying on it if possible.

[MDN InteractiveExample — JavaScript Demo: Symbol.species](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species)

```js interactive-example
class Array1 extends Array {
  static get [Symbol.species]() {
    return Array;
  }
}

const a = new Array1(1, 2, 3);
const mapped = a.map((x) => x * x);

console.log(mapped instanceof Array1);
// Expected output: false

console.log(mapped instanceof Array);
// Expected output: true
```

## Value

The well-known symbol `Symbol.species`.

[MDN js_property_attributes](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species)

## Description

The `[Symbol.species]` accessor property allows subclasses to override the default constructor for objects. This specifies a protocol about how instances should be copied. For example, when you use copying methods of arrays, such as [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md), the `map()` method uses `instance.constructor[Symbol.species]` to get the constructor for constructing the new array. For more information, see [subclassing built-ins](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md).

All built-in implementations of `[Symbol.species]` return the `this` value, which is the current instance's constructor. This allows copying methods to create instances of derived classes rather than the base class — for example, `map()` will return an array of the same type as the original array.

## Examples

### Using species

You might want to return [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) objects in your derived array class `MyArray`. For example, when using methods such as [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md) that return the default constructor, you want these methods to return a parent `Array` object, instead of the `MyArray` object. The `species` symbol lets you do this:

```js
class MyArray extends Array {
  // Overwrite species to the parent Array constructor
  static get [Symbol.species]() {
    return Array;
  }
}
const a = new MyArray(1, 2, 3);
const mapped = a.map((x) => x * x);

console.log(mapped instanceof MyArray); // false
console.log(mapped instanceof Array); // true
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Symbol/species)

## See also

- [`Array[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-species--b2c416cd6f.md)
- [`ArrayBuffer[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-ArrayBuffer-Symbol-specie--8751ecbd78.md)
- [`Map[Symbol.species]`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Map/Symbol.species)
- [`Promise[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-Promise-Symbol-species--ea62379b5c.md)
- [`RegExp[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-RegExp-Symbol-species--56d407702f.md)
- [`Set[Symbol.species]`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Set/Symbol.species)
- [`TypedArray[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-TypedArray-Symbol-species--28b0820c84.md)
