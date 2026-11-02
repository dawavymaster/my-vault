---
title: MDN — Keyed collections
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9a064d2c6bc21265c8de2f033d1b50a85deb743ab4237ecf4e6e139e16978ecc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1013
---

# MDN — Keyed collections

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [JavaScript data types and data structures](Web-JavaScript-Guide-Data_structures--9be14f31a3.md) · [Equality comparisons and sameness](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md) · [Private elements](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md) · [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) · [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) · [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/keyed_collections/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/guide/keyed_collections/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN PreviousNext — Web/JavaScript/Guide/Indexed_collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections)

This chapter introduces collections of data which are indexed by a key; `Map` and `Set` objects contain elements which are iterable in the order of insertion.

## Maps

### Map object

A [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) object is a key/value map that can iterate its elements in insertion order.

The following code shows some basic operations with a `Map`. See also the [Map](Web-JavaScript-Reference-Global_Objects-Map--9af98561f0.md) reference page for more examples and the complete API. You can use a [for...of](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/for///of) loop to return an array of `[key, value]` for each iteration.

```js
const sayings = new Map();
sayings.set("dog", "woof");
sayings.set("cat", "meow");
sayings.set("elephant", "toot");
sayings.size; // 3
sayings.get("dog"); // woof
sayings.get("fox"); // undefined
sayings.has("bird"); // false
sayings.delete("dog");
sayings.has("dog"); // false

for (const [key, value] of sayings) {
  console.log(`${key} goes ${value}`);
}
// "cat goes meow"
// "elephant goes toot"

sayings.clear();
sayings.size; // 0
```

### Object and Map compared

Traditionally, [objects](Web-JavaScript-Reference-Global_Objects-Object--55db2b39ff.md) have been used to map strings to values. Objects allow you to set keys to values, retrieve those values, delete keys, and detect whether something is stored at a key. `Map` objects, however, have a few more advantages that make them better maps.

- The keys of an `Object` are [strings](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) or [symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), whereas they can be of any value for a `Map`.
- You can get the `size` of a `Map` easily, while you have to manually keep track of size for an `Object`.
- The iteration of maps is in insertion order of the elements.
- An `Object` has a prototype, so there are default keys in the map. (This can be bypassed using `map = Object.create(null)`.)

These three tips can help you to decide whether to use a `Map` or an `Object`:

- Use maps over objects when keys are unknown until run time, especially if the keys come from external input.
- Maps support keys and values of any type and do not require keys to be serializable to strings or symbols.
- Use objects when the shape is known ahead of time and all keys are expressible as strings.

### WeakMap object

A [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md) is a collection of key/value pairs whose keys must be objects or [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md), with values of any arbitrary [JavaScript type](Web-JavaScript-Guide-Data_structures--9be14f31a3.md), and which does not create strong references to its keys. That is, an object's presence as a key in a `WeakMap` does not prevent the object from being garbage collected. Once an object used as a key has been collected, its corresponding values in any `WeakMap` become candidates for garbage collection as well — as long as they aren't strongly referred to elsewhere. The only primitive type that can be used as a `WeakMap` key is symbol — more specifically, [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md) — because non-registered symbols are guaranteed to be unique and cannot be re-created.

The `WeakMap` API is essentially the same as the `Map` API. However, a `WeakMap` doesn't allow observing the liveness of its keys, which is why it doesn't allow enumeration. So there is no method to obtain a list of the keys in a `WeakMap`. If there were, the list would depend on the state of garbage collection, introducing non-determinism.

For more information and example code, see also "Why WeakMap?" on the [WeakMap](Web-JavaScript-Reference-Global_Objects-WeakMap--61c24d6947.md) reference page.

One use case of `WeakMap` objects is to store private data for an object, or to hide implementation details. In the following example, the private data and methods belong inside the object and are stored in the `privates` object, which is a `WeakMap`. Everything exposed on the instance and prototype is public; everything else is inaccessible from the outside world because `privates` is not exported from the module.

```js
const privates = new WeakMap();

export default function Public() {
  const me = {
    // Private data goes here
  };
  privates.set(this, me);
}

Public.prototype.method = function () {
  const me = privates.get(this);
  // Do stuff with private data in `me`
  // …
};
```

> [!NOTE]
> This use case can now be implemented with [classes and private fields](Web-JavaScript-Reference-Classes-Private_elements--ba3943720a.md).

## Sets

### Set object

[Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) objects are collections of unique values. You can iterate its elements in insertion order. A value in a `Set` may only occur once; it is unique in the `Set`'s collection.

The following code shows some basic operations with a `Set`. See also the [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) reference page for more examples and the complete API.

```js
const mySet = new Set();
mySet.add(1);
mySet.add("some text");
mySet.add("foo");

mySet.has(1); // true
mySet.delete("foo");
mySet.size; // 2

for (const item of mySet) {
  console.log(item);
}
// 1
// "some text"
```

### Converting between Array and Set

You can create an [Array](Web-JavaScript-Reference-Global_Objects-Array--7d63b9ddc6.md) from a Set using [Array.from](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) or the [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md). Also, the `Set` constructor accepts an `Array` to convert in the other direction.

> [!NOTE]
> `Set` objects store _unique values_—so any duplicate elements from an Array are deleted when converting!

```js
Array.from(mySet);
[...mySet2];

mySet2 = new Set([1, 2, 3, 4]);
```

### Array and Set compared

Traditionally, a set of elements has been stored in arrays in JavaScript in a lot of situations. The `Set` object, however, has some advantages:

- Deleting Array elements by value (`arr.splice(arr.indexOf(val), 1)`) is very slow.
- `Set` objects let you delete elements by their value. With an array, you would have to `splice` based on an element's index.
- The value [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) cannot be found with `indexOf` in an array.
- `Set` objects store unique values. You don't have to manually keep track of duplicates.

### WeakSet object

[WeakSet](Web-JavaScript-Reference-Global_Objects-WeakSet--cfbdf82eb3.md) objects are collections of garbage-collectable values, including objects and [non-registered symbols](Web-JavaScript-Reference-Global_Objects-Symbol--3331e01092.md). A value in the `WeakSet` may only occur once. It is unique in the `WeakSet`'s collection.

The main differences to the [Set](Web-JavaScript-Reference-Global_Objects-Set--22b5707b73.md) object are:

- In contrast to `Sets`, `WeakSets` are **collections of _objects or symbols only_**, and not of arbitrary values of any type.
- The `WeakSet` is _weak_: References to objects in the collection are held weakly. If there is no other reference to an object stored in the `WeakSet`, they can be garbage collected. That also means that there is no list of current objects stored in the collection.
- `WeakSets` are not enumerable.

The use cases of `WeakSet` objects are limited. They will not leak memory, so it can be safe to use DOM elements as a key and mark them for tracking purposes, for example.

## Key and value equality of Map and Set

Both the key equality of `Map` objects and the value equality of `Set` objects are based on the [SameValueZero algorithm](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md):

- Equality works like the identity comparison operator `===`.
- `-0` and `+0` are considered equal.
- [NaN](Web-JavaScript-Reference-Global_Objects-NaN--9a3e878600.md) is considered equal to itself (contrary to `===`).

[MDN PreviousNext — Web/JavaScript/Guide/Indexed_collections](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Keyed_collections)
