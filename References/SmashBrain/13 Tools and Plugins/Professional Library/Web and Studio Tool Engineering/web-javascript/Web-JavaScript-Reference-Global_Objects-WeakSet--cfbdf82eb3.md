---
title: MDN — WeakSet
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 29f38de0295a77a50ccd3c2a955280b89d6a2a960f670eb9f85d2956161b8850
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 469
---

# MDN — WeakSet

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [Equality comparisons and sameness](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) · [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) · [Object.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md) · [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) · [Symbol](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/weakset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/weakset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.WeakSet`

## Reference text

A **`WeakSet`** is a collection of garbage-collectable values, including objects and [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md). A value in the `WeakSet` may only occur once. It is unique in the `WeakSet`'s collection.

## Description

Values of WeakSets must be garbage-collectable. Most [primitive data types](../glossary/Glossary-Primitive--bafe050827.md) can be arbitrarily created and don't have a lifetime, so they cannot be stored. Objects and [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) can be stored because they are garbage-collectable.

The main differences to the [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object are:

- `WeakSet`s are collections of **objects and symbols only**. They cannot contain arbitrary values of any type, as [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)s can.
- The `WeakSet` is _weak_, meaning references to objects in a `WeakSet` are held _weakly_. If no other references to a value stored in the `WeakSet` exist, those values can be garbage collected.

  > [!NOTE]
  > This also means that there is no list of current values stored in the collection. `WeakSets` are not enumerable.

### Key equality

Like regular `Set`, value equality is based on the [SameValueZero](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) algorithm, which is the same as the `===` operator because `WeakSet` can only hold object and symbol values. This means that for object values, equality is based on object identity. They are compared by [reference](https://developer.mozilla.org/en-US/docs/Glossary/Object_reference), not by value.

## Constructor

- [WeakSet()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet/WeakSet)
  - : Creates a new `WeakSet` object.

## Instance properties

These properties are defined on `WeakSet.prototype` and shared by all `WeakSet` instances.

- [WeakSet.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `WeakSet` instances, the initial value is the [WeakSet](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet/WeakSet) constructor.
- `WeakSet.prototype[Symbol.toStringTag]`
  - : The initial value of the [`[Symbol.toStringTag]`](Web-JavaScript-Reference-Global_Objects-Symbol-toStringTag--37edc488fc.md) property is the string `"WeakSet"`. This property is used in [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString).

## Instance methods

- [WeakSet.prototype.add()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet/prototype/add)
  - : Inserts the specified value into this set, if it is not already present.
- [WeakSet.prototype.delete()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet/prototype/delete)
  - : Removes the specified value from this set, if it is in the set.
- [WeakSet.prototype.has()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet/prototype/has)
  - : Returns a boolean indicating whether the specified value exists in this `WeakSet` or not.

## Examples

### Using the WeakSet object

```js
const ws = new WeakSet();
const foo = {};
const bar = {};

ws.add(foo);
ws.add(bar);

ws.has(foo); // true
ws.has(bar); // true

ws.delete(foo); // removes foo from the set
ws.has(foo); // false, foo has been removed
ws.has(bar); // true, bar is retained
```

Note that `foo !== bar`. While they are similar objects, _they are not **the same object**_. And so they are both added to the set.

### Detecting circular references

Functions that call themselves recursively need a way of guarding against circular data structures by tracking which objects have already been processed.

`WeakSet`s are ideal for this purpose:

```js
// Execute a callback on everything stored inside an object
function execRecursively(fn, subject, _refs = new WeakSet()) {
  // Avoid infinite recursion
  if (_refs.has(subject)) {
    return;
  }

  fn(subject);
  if (typeof subject === "object" && subject) {
    _refs.add(subject);
    for (const key in subject) {
      execRecursively(fn, subject[key], _refs);
    }
    _refs.delete(subject);
  }
}

const foo = {
  foo: "Foo",
  bar: {
    bar: "Bar",
  },
};

foo.bar.baz = foo; // Circular reference!
execRecursively((obj) => console.log(obj), foo);
```

Here, a `WeakSet` is created on the first run, and passed along with every subsequent function call (using the internal `_refs` parameter).

The number of objects or their traversal order is immaterial, so a `WeakSet` is more suitable (and performant) than a [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) for tracking object references, especially if a very large number of objects is involved.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/WeakSet)

## See also

- [Polyfill of `WeakSet` in `core-js`](https://github.com/zloirock/core-js#weakset)
- [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)
- [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md)
- [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md)
