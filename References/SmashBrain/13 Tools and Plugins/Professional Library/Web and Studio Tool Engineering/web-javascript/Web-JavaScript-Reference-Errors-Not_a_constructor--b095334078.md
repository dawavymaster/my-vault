---
title: 'MDN — TypeError: "x" is not a constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_a_constructor
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4201c9aef247b2a295b0c859e5c13590f92930d1b20fa9cb2b8b09d5c2692083
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 309
---

# MDN — TypeError: "x" is not a constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md) · [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md) · [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md) · [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md) · [Promise() constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/Not_a_constructor) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/not_a_constructor/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/not_a_constructor/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript exception "is not a constructor" occurs when there was an attempt to use
an object or a variable as a constructor, but that object or variable is not a
constructor.

## Message

```plain
TypeError: x is not a constructor (V8-based & Firefox & Safari)
```

## Error type

[TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

## What went wrong?

There was an attempt to use an object or a variable as a constructor, but that object
or variable is not a constructor. See [constructor](https://developer.mozilla.org/en-US/docs/Glossary/Constructor)
or the [`new` operator](Web-JavaScript-Reference-Operators-new--d988be5629.md)
for more information on what a constructor is.

There are many global objects, like [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md), which
are constructable using `new`. However, some global objects are not and their
properties and methods are static. The following JavaScript standard built-in objects
are not a constructor: [Math](Web-JavaScript-Reference-Global_Objects-Math--f536c744b9.md), [JSON](Web-JavaScript-Reference-Global_Objects-JSON--75bab3eb88.md), [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md),
[Reflect](Web-JavaScript-Reference-Global_Objects-Reflect--33e42c25f6.md), [Intl](Web-JavaScript-Reference-Global_Objects-Intl--280c28db7b.md), [Atomics](Web-JavaScript-Reference-Global_Objects-Atomics--7022c380af.md).

[Generator functions](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md) cannot be used as constructors either.

## Examples

### Invalid cases

```js example-bad
const Car = 1;
new Car();
// TypeError: Car is not a constructor

new Math();
// TypeError: Math is not a constructor

new Symbol();
// TypeError: Symbol is not a constructor

function* f() {}
const obj = new f();
// TypeError: f is not a constructor
```

### A car constructor

Suppose you want to create an object type for cars. You want this type of object to be
called `Car`, and you want it to have properties for make, model, and year.
To do this, you would write the following function:

```js
function Car(make, model, year) {
  this.make = make;
  this.model = model;
  this.year = year;
}
```

Now you can create an object called `myCar` as follows:

```js
const myCar = new Car("Eagle", "Talon TSi", 1993);
```

### In Promises

When returning an immediately-resolved or immediately-rejected Promise, you do not need to create a `new Promise(...)` and act on it. Instead, use the [`Promise.resolve()`](Web-JavaScript-Reference-Global_Objects-Promise-resolve--853532dca1.md) or [`Promise.reject()`](Web-JavaScript-Reference-Global_Objects-Promise-reject--af0ef9107e.md) [static methods](https://en.wikipedia.org/wiki/Method_(computer_programming)#Static_methods).

This is not legal (the [`Promise` constructor](Web-JavaScript-Reference-Global_Objects-Promise-Promise--7bd5a02543.md) is not being called correctly) and will throw a `TypeError: this is not a constructor` exception:

```js example-bad
function fn() {
  return new Promise.resolve(true);
}
```

This is legal, but unnecessarily long:

```js
function fn() {
  return new Promise((resolve, reject) => {
    resolve(true);
  });
}
```

Instead, return the static method:

```js example-good
function resolveAlways() {
  return Promise.resolve(true);
}

function rejectAlways() {
  return Promise.reject(new Error());
}
```

## See also

- [constructor](https://developer.mozilla.org/en-US/docs/Glossary/Constructor)
- [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md)
