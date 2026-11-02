---
title: MDN — Array
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d1ee53e743ac8d6a502aee1b4e0333b3610e3b2693c2705b1af8ddb7e554e58
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 4661
---

# MDN — Array

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) · [Primitive](../glossary/Glossary-Primitive--bafe050827.md) · [Shallow copy](../glossary/Glossary-Shallow_copy--ccd450f9d6.md) · [Arrays](../learn_web_development/Learn_web_development-Core-Scripting-Arrays--253689d414.md) · [HTMLCollection](../web-api/Web-API-HTMLCollection--b7c66c538d.md) · [NodeList](../web-api/Web-API-NodeList--2c2c092e66.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/array/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-class`
- browser-compat: `javascript.builtins.Array`

## Reference text

The **`Array`** object, as with arrays in other programming languages, enables [storing a collection of multiple items under a single variable name](../learn_web_development/Learn_web_development-Core-Scripting-Arrays--253689d414.md), and has members for [performing common array operations](#examples).

## Description

In JavaScript, arrays aren't [primitives](../glossary/Glossary-Primitive--bafe050827.md) but are instead `Array` objects with the following core characteristics:

- **JavaScript arrays are resizable** and **can contain a mix of different [data types](Web-JavaScript-Guide-Data_structures--9be14f31a3.md)**. (When those characteristics are undesirable, use [typed arrays](Web-JavaScript-Guide-Typed_arrays--20c9e7189c.md) instead.)
- **JavaScript arrays are not associative arrays** and so, array elements cannot be accessed using arbitrary strings as indexes, but must be accessed using nonnegative integers (or their respective string form) as indexes.
- **JavaScript arrays are [zero-indexed](https://en.wikipedia.org/wiki/Zero-based_numbering)**: the first element of an array is at index `0`, the second is at index `1`, and so on — and the last element is at the value of the array's [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property minus `1`.
- **JavaScript [array-copy operations](#copy_an_array) create [shallow copies](../glossary/Glossary-Shallow_copy--ccd450f9d6.md)**. (All standard built-in copy operations with _any_ JavaScript objects create shallow copies, rather than [deep copies](../glossary/Glossary-Deep_copy--b6da7a0dc7.md)).

### Array indices

`Array` objects cannot use arbitrary strings as element indexes (as in an [associative array](https://en.wikipedia.org/wiki/Associative_array)) but must use nonnegative integers (or their respective string form). Setting or accessing via non-integers will not set or retrieve an element from the array list itself, but will set or access a variable associated with that array's [object property collection](Web-JavaScript-Guide-Data_structures--9be14f31a3.md). The array's object properties and list of array elements are separate, and the array's [traversal and mutation operations](Web-JavaScript-Guide-Indexed_collections--2895461269.md) cannot be applied to these named properties.

Array elements are object properties in the same way that `toString` is a property (to be specific, however, `toString()` is a method). Nevertheless, trying to access an element of an array as follows throws a syntax error because the property name is not valid:

```js-nolint example-bad
arr.0; // a syntax error
```

JavaScript syntax requires properties beginning with a digit to be accessed using [bracket notation](Web-JavaScript-Guide-Working_with_objects--5b1504f144.md) instead of [dot notation](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md). It's also possible to quote the array indices (e.g., `years['2']` instead of `years[2]`), although usually not necessary.

The `2` in `years[2]` is coerced into a string by the JavaScript engine through an implicit `toString` conversion. As a result, `'2'` and `'02'` would refer to two different slots on the `years` object, and the following example could be `true`:

```js
console.log(years["2"] !== years["02"]);
```

Only `years['2']` is an actual array index. `years['02']` is an arbitrary string property that will not be visited in array iteration.

### Relationship between length and numerical properties

A JavaScript array's [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property and numerical properties are connected.

Several of the built-in array methods (e.g., [join()](Web-JavaScript-Reference-Global_Objects-Array-join--f9d8fcd023.md), [slice()](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), [indexOf()](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md), etc.) take into account the value of an array's [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property when they're called.

Other methods (e.g., [push()](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md), [splice()](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md), etc.) also result in updates to an array's [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property.

```js
const fruits = [];
fruits.push("banana", "apple", "peach");
console.log(fruits.length); // 3
```

When setting a property on a JavaScript array when the property is a valid array index and that index is outside the current bounds of the array, the engine will update the array's [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property accordingly:

```js
fruits[5] = "mango";
console.log(fruits[5]); // 'mango'
console.log(Object.keys(fruits)); // ['0', '1', '2', '5']
console.log(fruits.length); // 6
```

Increasing the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) extends the array by adding empty slots without creating any new elements — not even `undefined`.

```js
fruits.length = 10;
console.log(fruits); // ['banana', 'apple', 'peach', empty x 2, 'mango', empty x 4]
console.log(Object.keys(fruits)); // ['0', '1', '2', '5']
console.log(fruits.length); // 10
console.log(fruits[8]); // undefined
```

Decreasing the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property does, however, delete elements.

```js
fruits.length = 2;
console.log(Object.keys(fruits)); // ['0', '1']
console.log(fruits.length); // 2
```

This is explained further on the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) page.

### Array methods and empty slots

Array methods have different behaviors when encountering empty slots in [sparse arrays](Web-JavaScript-Guide-Indexed_collections--2895461269.md). In general, older methods (e.g., `forEach`) treat empty slots differently from indices that contain `undefined`.

Methods that have special treatment for empty slots include the following: [concat()](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md), [copyWithin()](Web-JavaScript-Reference-Global_Objects-Array-copyWithin--fd90f3797a.md), [every()](Web-JavaScript-Reference-Global_Objects-Array-every--d150c00cc8.md), [filter()](Web-JavaScript-Reference-Global_Objects-Array-filter--f1799c653f.md), [flat()](Web-JavaScript-Reference-Global_Objects-Array-flat--2506c31b00.md), [flatMap()](Web-JavaScript-Reference-Global_Objects-Array-flatMap--0c461bfe48.md), [forEach()](Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md), [indexOf()](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md), [lastIndexOf()](Web-JavaScript-Reference-Global_Objects-Array-lastIndexOf--2e8232d38f.md), [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md), [reduce()](Web-JavaScript-Reference-Global_Objects-Array-reduce--dffd972f99.md), [reduceRight()](Web-JavaScript-Reference-Global_Objects-Array-reduceRight--618b5129ca.md), [reverse()](Web-JavaScript-Reference-Global_Objects-Array-reverse--4317d4c1e7.md), [slice()](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), [some()](Web-JavaScript-Reference-Global_Objects-Array-some--cd5079cc53.md), [sort()](Web-JavaScript-Reference-Global_Objects-Array-sort--ae5aef8b9c.md), and [splice()](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md). Iteration methods such as `forEach` don't visit empty slots at all. Other methods, such as `concat`, `copyWithin`, etc., preserve empty slots when doing the copying, so in the end the array is still sparse.

```js
const colors = ["red", "yellow", "blue"];
colors[5] = "purple";
colors.forEach((item, index) => {
  console.log(`${index}: ${item}`);
});
// Output:
// 0: red
// 1: yellow
// 2: blue
// 5: purple

colors.reverse(); // ['purple', empty × 2, 'blue', 'yellow', 'red']
```

Newer methods (e.g., `keys`) do not treat empty slots specially and treat them as if they contain `undefined`. Methods that conflate empty slots with `undefined` elements include the following: [entries()](Web-JavaScript-Reference-Global_Objects-Array-entries--716db40e84.md), [fill()](Web-JavaScript-Reference-Global_Objects-Array-fill--25e49db66b.md), [find()](Web-JavaScript-Reference-Global_Objects-Array-find--bfb3fb04eb.md), [findIndex()](Web-JavaScript-Reference-Global_Objects-Array-findIndex--d4d14bbd37.md), [findLast()](Web-JavaScript-Reference-Global_Objects-Array-findLast--34495f0cc5.md), [findLastIndex()](Web-JavaScript-Reference-Global_Objects-Array-findLastIndex--af9e5ed1c2.md), [includes()](Web-JavaScript-Reference-Global_Objects-Array-includes--7ef95d791a.md), [join()](Web-JavaScript-Reference-Global_Objects-Array-join--f9d8fcd023.md), [keys()](Web-JavaScript-Reference-Global_Objects-Array-keys--7aa0db1e2a.md), [toLocaleString()](Web-JavaScript-Reference-Global_Objects-Array-toLocaleString--8b83b20ea5.md), [toReversed()](Web-JavaScript-Reference-Global_Objects-Array-toReversed--387c1893ca.md), [toSorted()](Web-JavaScript-Reference-Global_Objects-Array-toSorted--623b51588c.md), [toSpliced()](Web-JavaScript-Reference-Global_Objects-Array-toSpliced--00db9a2acc.md), [values()](Web-JavaScript-Reference-Global_Objects-Array-values--2537a9855f.md), and [with()](Web-JavaScript-Reference-Global_Objects-Array-with--0980c7a63a.md).

```js
const colors = ["red", "yellow", "blue"];
colors[5] = "purple";
const iterator = colors.keys();
for (const key of iterator) {
  console.log(`${key}: ${colors[key]}`);
}
// Output
// 0: red
// 1: yellow
// 2: blue
// 3: undefined
// 4: undefined
// 5: purple

const newColors = colors.toReversed(); // ['purple', undefined, undefined, 'blue', 'yellow', 'red']
```

### Copying methods and mutating methods

Some methods do not mutate the existing array that the method was called on, but instead return a new array. They do so by first constructing a new array and then populating it with elements. The copy always happens [_shallowly_](../glossary/Glossary-Shallow_copy--ccd450f9d6.md) — the method never copies anything beyond the initially created array. Elements of the original array(s) are copied into the new array as follows:

- Objects: the object reference is copied into the new array. Both the original and new array refer to the same object. That is, if a referenced object is modified, the changes are visible to both the new and original arrays.
- Primitive types such as strings, numbers and booleans (not [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md), [Number](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md), and [Boolean](Web-JavaScript-Reference-Global_Objects-Boolean--250afa1143.md) objects): their values are copied into the new array.

Other methods mutate the array that the method was called on, in which case their return value differs depending on the method: sometimes a reference to the same array, sometimes the length of the new array.

The following methods create new arrays by accessing [`this.constructor[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-species--b2c416cd6f.md) to determine the constructor to use: [concat()](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md), [filter()](Web-JavaScript-Reference-Global_Objects-Array-filter--f1799c653f.md), [flat()](Web-JavaScript-Reference-Global_Objects-Array-flat--2506c31b00.md), [flatMap()](Web-JavaScript-Reference-Global_Objects-Array-flatMap--0c461bfe48.md), [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md), [slice()](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), and [splice()](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) (to construct the array of removed elements that's returned).

The following methods always create new arrays with the `Array` base constructor: [toReversed()](Web-JavaScript-Reference-Global_Objects-Array-toReversed--387c1893ca.md), [toSorted()](Web-JavaScript-Reference-Global_Objects-Array-toSorted--623b51588c.md), [toSpliced()](Web-JavaScript-Reference-Global_Objects-Array-toSpliced--00db9a2acc.md), and [with()](Web-JavaScript-Reference-Global_Objects-Array-with--0980c7a63a.md).

The following table lists the methods that mutate the original array, and the corresponding non-mutating alternative:

| Mutating method                                | Non-mutating alternative                                 |
| ---------------------------------------------- | -------------------------------------------------------- |
| [copyWithin()](Web-JavaScript-Reference-Global_Objects-Array-copyWithin--fd90f3797a.md) | No one-method alternative                                |
| [fill()](Web-JavaScript-Reference-Global_Objects-Array-fill--25e49db66b.md)             | No one-method alternative                                |
| [pop()](Web-JavaScript-Reference-Global_Objects-Array-pop--8a2ef6cf80.md)               | [slice(0, -1)](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md)                |
| [push(v1, v2)](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md)       | [concat(\[v1, v2\])](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md)           |
| [reverse()](Web-JavaScript-Reference-Global_Objects-Array-reverse--4317d4c1e7.md)       | [toReversed()](Web-JavaScript-Reference-Global_Objects-Array-toReversed--387c1893ca.md)           |
| [shift()](Web-JavaScript-Reference-Global_Objects-Array-shift--0001ee20e7.md)           | [slice(1)](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md)                    |
| [sort()](Web-JavaScript-Reference-Global_Objects-Array-sort--ae5aef8b9c.md)             | [toSorted()](Web-JavaScript-Reference-Global_Objects-Array-toSorted--623b51588c.md)               |
| [splice()](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md)         | [toSpliced()](Web-JavaScript-Reference-Global_Objects-Array-toSpliced--00db9a2acc.md)             |
| [unshift(v1, v2)](Web-JavaScript-Reference-Global_Objects-Array-unshift--319fa76ce6.md) | [toSpliced(0, 0, v1, v2)](Web-JavaScript-Reference-Global_Objects-Array-toSpliced--00db9a2acc.md) |

An easy way to change a mutating method into a non-mutating alternative is to use the [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md) or [slice()](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md) to create a copy first:

```js-nolint
arr.copyWithin(0, 1, 2); // mutates arr
const arr2 = arr.slice().copyWithin(0, 1, 2); // does not mutate arr
const arr3 = [...arr].copyWithin(0, 1, 2); // does not mutate arr
```

### Iterative methods

Many array methods take a callback function as an argument. The callback function is called sequentially and at most once for each element in the array, and the return value of the callback function is used to determine the return value of the method. They all share the same signature:

```js-nolint
method(callbackFn, thisArg)
```

Where `callbackFn` takes three arguments:

- `element`
  - : The current element being processed in the array.
- `index`
  - : The index of the current element being processed in the array.
- `array`
  - : The array that the method was called upon.

What `callbackFn` is expected to return depends on the array method that was called.

The `thisArg` argument (defaults to `undefined`) will be used as the `this` value when calling `callbackFn`. The `this` value ultimately observable by `callbackFn` is determined according to [the usual rules](Web-JavaScript-Reference-Operators-this--623ce96d45.md): if `callbackFn` is [non-strict](Web-JavaScript-Reference-Strict_mode--99e968080d.md), primitive `this` values are wrapped into objects, and `undefined`/`null` is substituted with [`globalThis`](Web-JavaScript-Reference-Global_Objects-globalThis--54ab41be58.md). The `thisArg` argument is irrelevant for any `callbackFn` defined with an [arrow function](Web-JavaScript-Reference-Functions-Arrow_functions--49d5ae3fe8.md), as arrow functions don't have their own `this` [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding).

The `array` argument passed to `callbackFn` is most useful if you want to read another index during iteration, because you may not always have an existing variable that refers to the current array. You should generally not mutate the array during iteration (see [mutating initial array in iterative methods](#mutating_initial_array_in_iterative_methods)), but you can also use this argument to do so. The `array` argument is _not_ the array that is being built, in the case of methods like `map()`, `filter()`, and `flatMap()` — there is no way to access the array being built from the callback function.

All iterative methods are [copying](#copying_methods_and_mutating_methods) and [generic](#generic_array_methods), although they behave differently with [empty slots](#array_methods_and_empty_slots).

The following methods are iterative: [every()](Web-JavaScript-Reference-Global_Objects-Array-every--d150c00cc8.md), [filter()](Web-JavaScript-Reference-Global_Objects-Array-filter--f1799c653f.md), [find()](Web-JavaScript-Reference-Global_Objects-Array-find--bfb3fb04eb.md), [findIndex()](Web-JavaScript-Reference-Global_Objects-Array-findIndex--d4d14bbd37.md), [findLast()](Web-JavaScript-Reference-Global_Objects-Array-findLast--34495f0cc5.md), [findLastIndex()](Web-JavaScript-Reference-Global_Objects-Array-findLastIndex--af9e5ed1c2.md), [flatMap()](Web-JavaScript-Reference-Global_Objects-Array-flatMap--0c461bfe48.md), [forEach()](Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md), [map()](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md), and [some()](Web-JavaScript-Reference-Global_Objects-Array-some--cd5079cc53.md).

In particular, [every()](Web-JavaScript-Reference-Global_Objects-Array-every--d150c00cc8.md), [find()](Web-JavaScript-Reference-Global_Objects-Array-find--bfb3fb04eb.md), [findIndex()](Web-JavaScript-Reference-Global_Objects-Array-findIndex--d4d14bbd37.md), [findLast()](Web-JavaScript-Reference-Global_Objects-Array-findLast--34495f0cc5.md), [findLastIndex()](Web-JavaScript-Reference-Global_Objects-Array-findLastIndex--af9e5ed1c2.md), and [some()](Web-JavaScript-Reference-Global_Objects-Array-some--cd5079cc53.md) do not always invoke `callbackFn` on every element — they stop iteration as soon as the return value is determined.

The [reduce()](Web-JavaScript-Reference-Global_Objects-Array-reduce--dffd972f99.md) and [reduceRight()](Web-JavaScript-Reference-Global_Objects-Array-reduceRight--618b5129ca.md) methods also take a callback function and run it at most once for each element in the array, but they have slightly different signatures from typical iterative methods (for example, they don't accept `thisArg`).

The [sort()](Web-JavaScript-Reference-Global_Objects-Array-sort--ae5aef8b9c.md) method also takes a callback function, but it is not an iterative method. It mutates the array in-place, doesn't accept `thisArg`, and may invoke the callback multiple times on an index.

Iterative methods iterate the array like the following (with a lot of technical details omitted):

```js
function method(callbackFn, thisArg) {
  const length = this.length;
  for (let i = 0; i < length; i++) {
    if (i in this) {
      const result = callbackFn.call(thisArg, this[i], i, this);
      // Do something with result; maybe return early
    }
  }
}
```

Note the following:

1. Not all methods do the `i in this` test. The `find`, `findIndex`, `findLast`, and `findLastIndex` methods do not, but other methods do.
2. The `length` is memorized before the loop starts. This affects how insertions and deletions during iteration are handled (see [mutating initial array in iterative methods](#mutating_initial_array_in_iterative_methods)).
3. The method doesn't memorize the array contents, so if any index is modified during iteration, the new value might be observed.
4. The code above iterates the array in ascending order of index. Some methods iterate in descending order of index (`for (let i = length - 1; i >= 0; i--)`): `reduceRight()`, `findLast()`, and `findLastIndex()`.
5. `reduce` and `reduceRight` have slightly different signatures and do not always start at the first/last element.

### Generic array methods

Array methods are always generic — they don't access any internal data of the array object. They only access the array elements through the `length` property and the indexed elements. This means that they can be called on array-like objects as well.

```js
const arrayLike = {
  0: "a",
  1: "b",
  length: 2,
};
console.log(Array.prototype.join.call(arrayLike, "+")); // 'a+b'
```

#### Normalization of the length property

The `length` property is [converted to an integer](Web-JavaScript-Reference-Global_Objects-Number--8fce2cc365.md) and then clamped to the range between 0 and 2<sup>53</sup> - 1. `NaN` becomes `0`, so even when `length` is not present or is `undefined`, it behaves as if it has value `0`.

The language avoids setting `length` to an [unsafe integer](Web-JavaScript-Reference-Global_Objects-Number-MAX_SAFE_INTEGER--265351fe6b.md). All built-in methods will throw a [TypeError](Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) if `length` will be set to a number greater than 2<sup>53</sup> - 1. However, because the [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md) property of arrays throws an error if it's set to greater than 2<sup>32</sup> - 1, the safe integer threshold is usually not reached unless the method is called on a non-array object.

```js
Array.prototype.flat.call({}); // []
```

Some array methods set the `length` property of the array object. They always set the value after normalization, so `length` always ends as an integer.

```js
const a = { length: 0.7 };
Array.prototype.push.call(a);
console.log(a.length); // 0
```

#### Array-like objects

The term [_array-like object_](Web-JavaScript-Guide-Indexed_collections--2895461269.md) refers to any object that doesn't throw during the `length` conversion process described above. In practice, such object is expected to actually have a `length` property and to have indexed elements in the range `0` to `length - 1`. (If it doesn't have all indices, it will be functionally equivalent to a [sparse array](#array_methods_and_empty_slots).) Any integer index less than zero or greater than `length - 1` is ignored when an array method operates on an array-like object.

Many DOM objects are array-like — for example, [`NodeList`](../web-api/Web-API-NodeList--2c2c092e66.md) and [`HTMLCollection`](../web-api/Web-API-HTMLCollection--b7c66c538d.md). The [`arguments`](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) object is also array-like. You can call array methods on them even if they don't have these methods themselves.

```js
function f() {
  console.log(Array.prototype.join.call(arguments, "+"));
}

f("a", "b"); // 'a+b'
```

## Constructor

- [Array()](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md)
  - : Creates a new `Array` object.

## Static properties

- [`Array[Symbol.species]`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-species--b2c416cd6f.md)
  - : Returns the `Array` constructor.

## Static methods

- [Array.from()](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md)
  - : Creates a new `Array` instance from an iterable or array-like object.
- [Array.fromAsync()](Web-JavaScript-Reference-Global_Objects-Array-fromAsync--c9f8d86775.md)
  - : Creates a new `Array` instance from an async iterable, iterable, or array-like object.
- [Array.isArray()](Web-JavaScript-Reference-Global_Objects-Array-isArray--50c221d0ad.md)
  - : Returns `true` if the argument is an array, or `false` otherwise.
- [Array.of()](Web-JavaScript-Reference-Global_Objects-Array-of--06e7c1ddb7.md)
  - : Creates a new `Array` instance with a variable number of arguments, regardless of number or type of the arguments.

## Instance properties

These properties are defined on `Array.prototype` and shared by all `Array` instances.

- [Array.prototype.constructor](Web-JavaScript-Reference-Global_Objects-Object-constructor--1d621e169f.md)
  - : The constructor function that created the instance object. For `Array` instances, the initial value is the [Array](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md) constructor.
- [`Array.prototype[Symbol.unscopables]`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-unscopables--e06dbb62c5.md)
  - : Contains property names that were not included in the ECMAScript standard prior to the ES2015 version and that are ignored for [`with`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/with) statement-binding purposes.

These properties are own properties of each `Array` instance.

- [length](Web-JavaScript-Reference-Global_Objects-Array-length--815f183519.md)
  - : Reflects the number of elements in an array.

## Instance methods

- [Array.prototype.at()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/at)
  - : Returns the array item at the given index. Accepts negative integers, which count back from the last item.
- [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat)
  - : Returns a new array that is the calling array joined with other array(s) and/or value(s).
- [Array.prototype.copyWithin()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/copyWithin)
  - : Copies a sequence of array elements within an array.
- [Array.prototype.entries()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/entries)
  - : Returns a new [_array iterator_](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) object that contains the key/value pairs for each index in an array.
- [Array.prototype.every()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/every)
  - : Returns `false` if it finds an element in the array that does not satisfy the provided testing function. Otherwise, it returns `true`.
- [Array.prototype.fill()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/fill)
  - : Fills all the elements of an array from a start index to an end index with a static value.
- [Array.prototype.filter()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/filter)
  - : Returns a new array containing all elements of the calling array for which the provided filtering function returns `true`.
- [Array.prototype.find()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/find)
  - : Returns the value of the first element in the array that satisfies the provided testing function, or `undefined` if no appropriate element is found.
- [Array.prototype.findIndex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/findIndex)
  - : Returns the index of the first element in the array that satisfies the provided testing function, or `-1` if no appropriate element was found.
- [Array.prototype.findLast()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/findLast)
  - : Returns the value of the last element in the array that satisfies the provided testing function, or `undefined` if no appropriate element is found.
- [Array.prototype.findLastIndex()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/findLastIndex)
  - : Returns the index of the last element in the array that satisfies the provided testing function, or `-1` if no appropriate element was found.
- [Array.prototype.flat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/flat)
  - : Returns a new array with all sub-array elements concatenated into it recursively up to the specified depth.
- [Array.prototype.flatMap()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/flatMap)
  - : Returns a new array formed by applying a given callback function to each element of the calling array, and then flattening the result by one level.
- [Array.prototype.forEach()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/forEach)
  - : Calls a function for each element in the calling array.
- [Array.prototype.includes()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/includes)
  - : Determines whether the calling array contains a value, returning `true` or `false` as appropriate.
- [Array.prototype.indexOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/indexOf)
  - : Returns the first (least) index at which a given element can be found in the calling array.
- [Array.prototype.join()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/join)
  - : Returns a new string that is the concatenation of all elements in this array, separated by commas or a specified separator string.
- [Array.prototype.keys()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/keys)
  - : Returns a new [_array iterator_](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) that contains the keys for each index in the calling array.
- [Array.prototype.lastIndexOf()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/lastIndexOf)
  - : Returns the last (greatest) index at which a given element can be found in the calling array, or `-1` if none is found.
- [Array.prototype.map()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/map)
  - : Returns a new array containing the results of invoking a function on every element in the calling array.
- [Array.prototype.pop()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/pop)
  - : Removes the last element from an array and returns that element.
- [Array.prototype.push()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/push)
  - : Adds one or more elements to the end of an array, and returns the new `length` of the array.
- [Array.prototype.reduce()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/reduce)
  - : Executes a user-supplied "reducer" callback function on each element of the array (from left to right), to reduce it to a single value.
- [Array.prototype.reduceRight()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/reduceRight)
  - : Executes a user-supplied "reducer" callback function on each element of the array (from right to left), to reduce it to a single value.
- [Array.prototype.reverse()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/reverse)
  - : Reverses the order of the elements of an array _in place_. (First becomes the last, last becomes first.)
- [Array.prototype.shift()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/shift)
  - : Removes the first element from an array and returns that element.
- [Array.prototype.slice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/slice)
  - : Extracts a section of the calling array and returns a new array.
- [Array.prototype.some()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/some)
  - : Returns `true` if it finds an element in the array that satisfies the provided testing function. Otherwise, it returns `false`.
- [Array.prototype.sort()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/sort)
  - : Sorts the elements of an array in place and returns the array.
- [Array.prototype.splice()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/splice)
  - : Adds and/or removes elements from an array.
- [Array.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toLocaleString)
  - : Returns a localized string representing the calling array and its elements. Overrides the [Object.prototype.toLocaleString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toLocaleString) method.
- [Array.prototype.toReversed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toReversed)
  - : Returns a new array with the elements in reversed order, without modifying the original array.
- [Array.prototype.toSorted()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toSorted)
  - : Returns a new array with the elements sorted in ascending order, without modifying the original array.
- [Array.prototype.toSpliced()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toSpliced)
  - : Returns a new array with some elements removed and/or replaced at a given index, without modifying the original array.
- [Array.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/toString)
  - : Returns a string representing the calling array and its elements. Overrides the [Object.prototype.toString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Object/prototype/toString) method.
- [Array.prototype.unshift()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/unshift)
  - : Adds one or more elements to the front of an array, and returns the new `length` of the array.
- [Array.prototype.values()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/values)
  - : Returns a new [_array iterator_](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) object that contains the values for each index in the array.
- [Array.prototype.with()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/with)
  - : Returns a new array with the element at the given index replaced with the given value, without modifying the original array.
- [`Array.prototype[Symbol.iterator]()`](Web-JavaScript-Reference-Global_Objects-Array-Symbol-iterator--49397bd8e0.md)
  - : An alias for the [`values()`](Web-JavaScript-Reference-Global_Objects-Array-values--2537a9855f.md) method by default.

## Examples

This section provides some examples of common array operations in JavaScript.

> [!NOTE]
> If you're not yet familiar with array basics, consider first reading [JavaScript First Steps: Arrays](../learn_web_development/Learn_web_development-Core-Scripting-Arrays--253689d414.md), which [explains what arrays are](../learn_web_development/Learn_web_development-Core-Scripting-Arrays--253689d414.md), and includes other examples of common array operations.

### Create an array

This example shows three ways to create new array: first using [array literal notation](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md), then using the [`Array()`](Web-JavaScript-Reference-Global_Objects-Array-Array--dd2655bada.md) constructor, and finally using [`String.prototype.split()`](Web-JavaScript-Reference-Global_Objects-String-split--9927df33ae.md) to build the array from a string.

```js
// 'fruits' array created using array literal notation.
const fruits = ["Apple", "Banana"];
console.log(fruits.length);
// 2

// 'fruits2' array created using the Array() constructor.
const fruits2 = new Array("Apple", "Banana");
console.log(fruits2.length);
// 2

// 'fruits3' array created using String.prototype.split().
const fruits3 = "Apple, Banana".split(", ");
console.log(fruits3.length);
// 2
```

### Create a string from an array

This example uses the [`join()`](Web-JavaScript-Reference-Global_Objects-Array-join--f9d8fcd023.md) method to create a string from the `fruits` array.

```js
const fruits = ["Apple", "Banana"];
const fruitsString = fruits.join(", ");
console.log(fruitsString);
// "Apple, Banana"
```

### Access an array item by its index

This example shows how to access items in the `fruits` array by specifying the index number of their position in the array.

```js
const fruits = ["Apple", "Banana"];

// The index of an array's first element is always 0.
fruits[0]; // Apple

// The index of an array's second element is always 1.
fruits[1]; // Banana

// The index of an array's last element is always one
// less than the length of the array.
fruits[fruits.length - 1]; // Banana

// Using an index number larger than the array's length
// returns 'undefined'.
fruits[99]; // undefined
```

### Find the index of an item in an array

This example uses the [`indexOf()`](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md) method to find the position (index) of the string `"Banana"` in the `fruits` array.

```js
const fruits = ["Apple", "Banana"];
console.log(fruits.indexOf("Banana"));
// 1
```

### Check if an array contains a certain item

This example shows two ways to check if the `fruits` array contains `"Banana"` and `"Cherry"`: first with the [`includes()`](Web-JavaScript-Reference-Global_Objects-Array-includes--7ef95d791a.md) method, and then with the [`indexOf()`](Web-JavaScript-Reference-Global_Objects-Array-indexOf--f104ad879b.md) method to test for an index value that's not `-1`.

```js
const fruits = ["Apple", "Banana"];

fruits.includes("Banana"); // true
fruits.includes("Cherry"); // false

// If indexOf() doesn't return -1, the array contains the given item.
fruits.indexOf("Banana") !== -1; // true
fruits.indexOf("Cherry") !== -1; // false
```

### Append an item to an array

This example uses the [`push()`](Web-JavaScript-Reference-Global_Objects-Array-push--181dea4de6.md) method to append a new string to the `fruits` array.

```js
const fruits = ["Apple", "Banana"];
const newLength = fruits.push("Orange");
console.log(fruits);
// ["Apple", "Banana", "Orange"]
console.log(newLength);
// 3
```

### Remove the last item from an array

This example uses the [`pop()`](Web-JavaScript-Reference-Global_Objects-Array-pop--8a2ef6cf80.md) method to remove the last item from the `fruits` array.

```js
const fruits = ["Apple", "Banana", "Orange"];
const removedItem = fruits.pop();
console.log(fruits);
// ["Apple", "Banana"]
console.log(removedItem);
// Orange
```

> [!NOTE]
> `pop()` can only be used to remove the last item from an array. To remove multiple items from the end of an array, see the next example.

### Remove multiple items from the end of an array

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to remove the last 3 items from the `fruits` array.

```js
const fruits = ["Apple", "Banana", "Strawberry", "Mango", "Cherry"];
const start = -3;
const removedItems = fruits.splice(start);
console.log(fruits);
// ["Apple", "Banana"]
console.log(removedItems);
// ["Strawberry", "Mango", "Cherry"]
```

### Truncate an array down to just its first N items

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to truncate the `fruits` array down to just its first 2 items.

```js
const fruits = ["Apple", "Banana", "Strawberry", "Mango", "Cherry"];
const start = 2;
const removedItems = fruits.splice(start);
console.log(fruits);
// ["Apple", "Banana"]
console.log(removedItems);
// ["Strawberry", "Mango", "Cherry"]
```

### Remove the first item from an array

This example uses the [`shift()`](Web-JavaScript-Reference-Global_Objects-Array-shift--0001ee20e7.md) method to remove the first item from the `fruits` array.

```js
const fruits = ["Apple", "Banana"];
const removedItem = fruits.shift();
console.log(fruits);
// ["Banana"]
console.log(removedItem);
// Apple
```

> [!NOTE]
> `shift()` can only be used to remove the first item from an array. To remove multiple items from the beginning of an array, see the next example.

### Remove multiple items from the beginning of an array

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to remove the first 3 items from the `fruits` array.

```js
const fruits = ["Apple", "Strawberry", "Cherry", "Banana", "Mango"];
const start = 0;
const deleteCount = 3;
const removedItems = fruits.splice(start, deleteCount);
console.log(fruits);
// ["Banana", "Mango"]
console.log(removedItems);
// ["Apple", "Strawberry", "Cherry"]
```

### Add a new first item to an array

This example uses the [`unshift()`](Web-JavaScript-Reference-Global_Objects-Array-unshift--319fa76ce6.md) method to add, at index `0`, a new item to the `fruits` array — making it the new first item in the array.

```js
const fruits = ["Banana", "Mango"];
const newLength = fruits.unshift("Strawberry");
console.log(fruits);
// ["Strawberry", "Banana", "Mango"]
console.log(newLength);
// 3
```

### Remove a single item by index

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to remove the string `"Banana"` from the `fruits` array — by specifying the index position of `"Banana"`.

```js
const fruits = ["Strawberry", "Banana", "Mango"];
const start = fruits.indexOf("Banana");
const deleteCount = 1;
const removedItems = fruits.splice(start, deleteCount);
console.log(fruits);
// ["Strawberry", "Mango"]
console.log(removedItems);
// ["Banana"]
```

### Remove multiple items by index

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to remove the strings `"Banana"` and `"Strawberry"` from the `fruits` array — by specifying the index position of `"Banana"`, along with a count of the number of total items to remove.

```js
const fruits = ["Apple", "Banana", "Strawberry", "Mango"];
const start = 1;
const deleteCount = 2;
const removedItems = fruits.splice(start, deleteCount);
console.log(fruits);
// ["Apple", "Mango"]
console.log(removedItems);
// ["Banana", "Strawberry"]
```

### Replace multiple items in an array

This example uses the [`splice()`](Web-JavaScript-Reference-Global_Objects-Array-splice--651ca6e281.md) method to replace the last 2 items in the `fruits` array with new items.

```js
const fruits = ["Apple", "Banana", "Strawberry"];
const start = -2;
const deleteCount = 2;
const removedItems = fruits.splice(start, deleteCount, "Mango", "Cherry");
console.log(fruits);
// ["Apple", "Mango", "Cherry"]
console.log(removedItems);
// ["Banana", "Strawberry"]
```

### Iterate over an array

This example uses a [`for...of`](Web-JavaScript-Reference-Statements-for-of--17dbe389c5.md) loop to iterate over the `fruits` array, logging each item to the console.

```js
const fruits = ["Apple", "Mango", "Cherry"];
for (const fruit of fruits) {
  console.log(fruit);
}
// Apple
// Mango
// Cherry
```

But `for...of` is just one of many ways to iterate over any array; for more ways, see [Loops and iteration](Web-JavaScript-Guide-Loops_and_iteration--c3cb7fdbb7.md), and see the documentation for the [`every()`](Web-JavaScript-Reference-Global_Objects-Array-every--d150c00cc8.md), [`filter()`](Web-JavaScript-Reference-Global_Objects-Array-filter--f1799c653f.md), [`flatMap()`](Web-JavaScript-Reference-Global_Objects-Array-flatMap--0c461bfe48.md), [`map()`](Web-JavaScript-Reference-Global_Objects-Array-map--d9f1206266.md), [`reduce()`](Web-JavaScript-Reference-Global_Objects-Array-reduce--dffd972f99.md), and [`reduceRight()`](Web-JavaScript-Reference-Global_Objects-Array-reduceRight--618b5129ca.md) methods — and see the next example, which uses the [`forEach()`](Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) method.

### Call a function on each element in an array

This example uses the [`forEach()`](Web-JavaScript-Reference-Global_Objects-Array-forEach--3ca3c56218.md) method to call a function on each element in the `fruits` array; the function causes each item to be logged to the console, along with the item's index number.

```js
const fruits = ["Apple", "Mango", "Cherry"];
fruits.forEach((item, index, array) => {
  console.log(item, index);
});
// Apple 0
// Mango 1
// Cherry 2
```

### Merge multiple arrays together

This example uses the [`concat()`](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md) method to merge the `fruits` array with a `moreFruits` array, to produce a new `combinedFruits` array. Notice that `fruits` and `moreFruits` remain unchanged.

```js
const fruits = ["Apple", "Banana", "Strawberry"];
const moreFruits = ["Mango", "Cherry"];
const combinedFruits = fruits.concat(moreFruits);
console.log(combinedFruits);
// ["Apple", "Banana", "Strawberry", "Mango", "Cherry"]

// The 'fruits' array remains unchanged.
console.log(fruits);
// ["Apple", "Banana", "Strawberry"]

// The 'moreFruits' array also remains unchanged.
console.log(moreFruits);
// ["Mango", "Cherry"]
```

### Copy an array

This example shows three ways to create a new array from the existing `fruits` array: first by using [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), then by using the [`from()`](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md) method, and then by using the [`slice()`](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md) method.

```js
const fruits = ["Strawberry", "Mango"];

// Create a copy using spread syntax.
const fruitsCopy = [...fruits];
// ["Strawberry", "Mango"]

// Create a copy using the from() method.
const fruitsCopy2 = Array.from(fruits);
// ["Strawberry", "Mango"]

// Create a copy using the slice() method.
const fruitsCopy3 = fruits.slice();
// ["Strawberry", "Mango"]
```

All built-in array-copy operations ([spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), [`Array.from()`](Web-JavaScript-Reference-Global_Objects-Array-from--47c6acd011.md), [`Array.prototype.slice()`](Web-JavaScript-Reference-Global_Objects-Array-slice--33e2d3f07a.md), and [`Array.prototype.concat()`](Web-JavaScript-Reference-Global_Objects-Array-concat--7933a4282e.md)) create [shallow copies](../glossary/Glossary-Shallow_copy--ccd450f9d6.md). If you instead want a [deep copy](../glossary/Glossary-Deep_copy--b6da7a0dc7.md) of an array, you can use [JSON.stringify()](Web-JavaScript-Reference-Global_Objects-JSON-stringify--ccf30de23e.md) to convert the array to a JSON string, and then [JSON.parse()](Web-JavaScript-Reference-Global_Objects-JSON-parse--c41aac6af9.md) to convert the string back into a new array that's completely independent from the original array.

```js
const fruitsDeepCopy = JSON.parse(JSON.stringify(fruits));
```

You can also create deep copies using the [structuredClone()](../web-api/Web-API-Window-structuredClone--2aa816b89e.md) method, which has the advantage of allowing [transferable objects](../web-api/Web-API-Web_Workers_API-Transferable_objects--ae39e41b9a.md) in the source to be _transferred_ to the new copy, rather than just cloned.

Finally, it's important to understand that assigning an existing array to a new variable doesn't create a copy of either the array or its elements. Instead the new variable is just a reference, or alias, to the original array; that is, the original array's name and the new variable name are just two names for the exact same object (and so will always evaluate as [strictly equivalent](Web-JavaScript-Guide-Equality_comparisons_and_sameness--3d6c539dbe.md)). Therefore, if you make any changes at all either to the value of the original array or to the value of the new variable, the other will change, too:

```js
const fruits = ["Strawberry", "Mango"];
const fruitsAlias = fruits;
// 'fruits' and 'fruitsAlias' are the same object, strictly equivalent.
fruits === fruitsAlias; // true
// Any changes to the 'fruits' array change 'fruitsAlias' too.
fruits.unshift("Apple", "Banana");
console.log(fruits);
// ['Apple', 'Banana', 'Strawberry', 'Mango']
console.log(fruitsAlias);
// ['Apple', 'Banana', 'Strawberry', 'Mango']
```

### Creating a two-dimensional array

The following creates a chessboard as a two-dimensional array of strings. The first move is made by copying the `'p'` in `board[6][4]` to `board[4][4]`. The old position at `[6][4]` is made blank.

```js
const board = [
  ["R", "N", "B", "Q", "K", "B", "N", "R"],
  ["P", "P", "P", "P", "P", "P", "P", "P"],
  [" ", " ", " ", " ", " ", " ", " ", " "],
  [" ", " ", " ", " ", " ", " ", " ", " "],
  [" ", " ", " ", " ", " ", " ", " ", " "],
  [" ", " ", " ", " ", " ", " ", " ", " "],
  ["p", "p", "p", "p", "p", "p", "p", "p"],
  ["r", "n", "b", "q", "k", "b", "n", "r"],
];

console.log(`${board.join("\n")}\n\n`);

// Move King's Pawn forward 2
board[4][4] = board[6][4];
board[6][4] = " ";
console.log(board.join("\n"));
```

Here is the output:

```plain
R,N,B,Q,K,B,N,R
P,P,P,P,P,P,P,P
 , , , , , , ,
 , , , , , , ,
 , , , , , , ,
 , , , , , , ,
p,p,p,p,p,p,p,p
r,n,b,q,k,b,n,r

R,N,B,Q,K,B,N,R
P,P,P,P,P,P,P,P
 , , , , , , ,
 , , , , , , ,
 , , , ,p, , ,
 , , , , , , ,
p,p,p,p, ,p,p,p
r,n,b,q,k,b,n,r
```

### Using an array to tabulate a set of values

```js
const values = [];
for (let x = 0; x < 10; x++) {
  values.push([2 ** x, 2 * x ** 2]);
}
console.table(values);
```

Results in

```plain
// The first column is the index
0  1    0
1  2    2
2  4    8
3  8    18
4  16   32
5  32   50
6  64   72
7  128  98
8  256  128
9  512  162
```

### Creating an array using the result of a match

The result of a match between a [RegExp](Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) and a string can create a JavaScript array that has properties and elements which provide information about the match. Such an array is returned by [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec) and [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match).

For example:

```js
// Match one d followed by one or more b's followed by one d
// Remember matched b's and the following d
// Ignore case

const myRe = /d(b+)(d)/i;
const execResult = myRe.exec("cdbBdbsbz");

console.log(execResult.input); // 'cdbBdbsbz'
console.log(execResult.index); // 1
console.log(execResult); // [ "dbBd", "bB", "d" ]
```

For more information about the result of a match, see the [RegExp.prototype.exec()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/prototype/exec) and [String.prototype.match()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/match) pages.

### Mutating initial array in iterative methods

[Iterative methods](#iterative_methods) do not mutate the array on which it is called, but the function provided as `callbackFn` can. The key principle to remember is that only indexes between 0 and `arrayLength - 1` are visited, where `arrayLength` is the length of the array at the time the array method was first called, but the element passed to the callback is the value at the time the index is visited. Therefore:

- `callbackFn` will not visit any elements added beyond the array's initial length when the call to the iterative method began.
- Changes to already-visited indexes do not cause `callbackFn` to be invoked on them again.
- If an existing, yet-unvisited element of the array is changed by `callbackFn`, its value passed to the `callbackFn` will be the value at the time that element gets visited. Removed elements are not visited.

> [!WARNING]
> Concurrent modifications of the kind described above frequently lead to hard-to-understand code and are generally to be avoided (except in special cases).

The following examples use the `forEach` method as an example, but other methods that visit indexes in ascending order work in the same way. We will first define a helper function:

```js
function testSideEffect(effect) {
  const arr = ["e1", "e2", "e3", "e4"];
  arr.forEach((elem, index, arr) => {
    console.log(`array: [${arr.join(", ")}], index: ${index}, elem: ${elem}`);
    effect(arr, index);
  });
  console.log(`Final array: [${arr.join(", ")}]`);
}
```

Modification to indexes not visited yet will be visible once the index is reached:

```js
testSideEffect((arr, index) => {
  if (index + 1 < arr.length) arr[index + 1] += "*";
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2*, e3, e4], index: 1, elem: e2*
// array: [e1, e2*, e3*, e4], index: 2, elem: e3*
// array: [e1, e2*, e3*, e4*], index: 3, elem: e4*
// Final array: [e1, e2*, e3*, e4*]
```

Modification to already visited indexes does not change iteration behavior, although the array will be different afterwards:

```js
testSideEffect((arr, index) => {
  if (index > 0) arr[index - 1] += "*";
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2, e3, e4], index: 1, elem: e2
// array: [e1*, e2, e3, e4], index: 2, elem: e3
// array: [e1*, e2*, e3, e4], index: 3, elem: e4
// Final array: [e1*, e2*, e3*, e4]
```

Inserting _n_ elements at unvisited indexes that are less than the initial array length will make them be visited. The last _n_ elements in the original array that now have index greater than the initial array length will not be visited:

```js
testSideEffect((arr, index) => {
  if (index === 1) arr.splice(2, 0, "new");
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2, e3, e4], index: 1, elem: e2
// array: [e1, e2, new, e3, e4], index: 2, elem: new
// array: [e1, e2, new, e3, e4], index: 3, elem: e3
// Final array: [e1, e2, new, e3, e4]
// e4 is not visited because it now has index 4
```

Inserting _n_ elements with index greater than the initial array length will not make them be visited:

```js
testSideEffect((arr) => arr.push("new"));
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2, e3, e4, new], index: 1, elem: e2
// array: [e1, e2, e3, e4, new, new], index: 2, elem: e3
// array: [e1, e2, e3, e4, new, new, new], index: 3, elem: e4
// Final array: [e1, e2, e3, e4, new, new, new, new]
```

Inserting _n_ elements at already visited indexes will not make them be visited, but it shifts remaining elements back by _n_, so the current index and the _n - 1_ elements before it are visited again:

```js
testSideEffect((arr, index) => arr.splice(index, 0, "new"));
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [new, e1, e2, e3, e4], index: 1, elem: e1
// array: [new, new, e1, e2, e3, e4], index: 2, elem: e1
// array: [new, new, new, e1, e2, e3, e4], index: 3, elem: e1
// Final array: [new, new, new, new, e1, e2, e3, e4]
// e1 keeps getting visited because it keeps getting shifted back
```

Deleting _n_ elements at unvisited indexes will make them not be visited anymore. Because the array has shrunk, the last _n_ iterations will visit out-of-bounds indexes. If the method ignores non-existent indexes (see [array methods and empty slots](#array_methods_and_empty_slots)), the last _n_ iterations will be skipped; otherwise, they will receive `undefined`:

```js
testSideEffect((arr, index) => {
  if (index === 1) arr.splice(2, 1);
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2, e3, e4], index: 1, elem: e2
// array: [e1, e2, e4], index: 2, elem: e4
// Final array: [e1, e2, e4]
// Does not visit index 3 because it's out-of-bounds

// Compare this with find(), which treats nonexistent indexes as undefined:
const arr2 = ["e1", "e2", "e3", "e4"];
arr2.find((elem, index, arr) => {
  console.log(`array: [${arr.join(", ")}], index: ${index}, elem: ${elem}`);
  if (index === 1) arr.splice(2, 1);
  return false;
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e1, e2, e3, e4], index: 1, elem: e2
// array: [e1, e2, e4], index: 2, elem: e4
// array: [e1, e2, e4], index: 3, elem: undefined
```

Deleting _n_ elements at already visited indexes does not change the fact that they were visited before they get deleted. Because the array has shrunk, the next _n_ elements after the current index are skipped. If the method ignores non-existent indexes, the last _n_ iterations will be skipped; otherwise, they will receive `undefined`:

```js
testSideEffect((arr, index) => arr.splice(index, 1));
// array: [e1, e2, e3, e4], index: 0, elem: e1
// Does not visit e2 because e2 now has index 0, which has already been visited
// array: [e2, e3, e4], index: 1, elem: e3
// Does not visit e4 because e4 now has index 1, which has already been visited
// Final array: [e2, e4]
// Index 2 is out-of-bounds, so it's not visited

// Compare this with find(), which treats nonexistent indexes as undefined:
const arr2 = ["e1", "e2", "e3", "e4"];
arr2.find((elem, index, arr) => {
  console.log(`array: [${arr.join(", ")}], index: ${index}, elem: ${elem}`);
  arr.splice(index, 1);
  return false;
});
// array: [e1, e2, e3, e4], index: 0, elem: e1
// array: [e2, e3, e4], index: 1, elem: e3
// array: [e2, e4], index: 2, elem: undefined
// array: [e2, e4], index: 3, elem: undefined
```

For methods that iterate in descending order of index, insertion causes elements to be skipped, and deletion causes elements to be visited multiple times. Adjust the code above yourself to see the effects.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array)

## See also

- [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) guide
- [TypedArray](Web-JavaScript-Reference-Global_Objects-TypedArray--9a96f6df75.md)
- [ArrayBuffer](Web-JavaScript-Reference-Global_Objects-ArrayBuffer--ec22024866.md)
