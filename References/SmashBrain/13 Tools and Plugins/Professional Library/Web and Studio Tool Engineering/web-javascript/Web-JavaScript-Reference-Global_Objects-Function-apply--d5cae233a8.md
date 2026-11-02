---
title: MDN — Function.prototype.apply()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 03c5ae87850497f730cf0fbc66d9550dce6a961d82778bd5e6a3ca77fc249179
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 840
---

# MDN — Function.prototype.apply()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [NodeList](../web-api/Web-API-NodeList--2c2c092e66.md) · [Indexed collections](Web-JavaScript-Guide-Indexed_collections--2895461269.md) · [extends](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [The arguments object](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md) · [Rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/apply/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/function/apply/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-instance-method`
- browser-compat: `javascript.builtins.Function.apply`

## Reference text

The **`apply()`** method of [Function](Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) instances calls this function with a given `this` value, and `arguments` provided as an array (or an [array-like object](Web-JavaScript-Guide-Indexed_collections--2895461269.md)).

[MDN InteractiveExample — JavaScript Demo: Function.prototype.apply()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply)

```js interactive-example
const numbers = [5, 6, 2, 3, 7];

const max = Math.max.apply(null, numbers);

console.log(max);
// Expected output: 7

const min = Math.min.apply(null, numbers);

console.log(min);
// Expected output: 2
```

## Syntax

```js-nolint
apply(thisArg)
apply(thisArg, argsArray)
```

### Parameters

- `thisArg`
  - : The value of `this` provided for the call to `func`. If the function is not in [strict mode](Web-JavaScript-Reference-Strict_mode--99e968080d.md), [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) and [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) will be replaced with the global object, and primitive values will be converted to objects.
- `argsArray` *[optional]*
  - : An array-like object, specifying the arguments with which `func` should be called, or [`null`](Web-JavaScript-Reference-Operators-null--50da0e10c7.md) or [`undefined`](Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) if no arguments should be provided to the function.

### Return value

The result of calling the function with the specified `this` value and arguments.

## Description

> [!NOTE]
> This function is almost identical to [call()](Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md), except that the function arguments are passed to `call()` individually as a list, while for `apply()` they are combined in one object, typically an array — for example, `func.call(this, "eat", "bananas")` vs. `func.apply(this, ["eat", "bananas"])`.

Normally, when calling a function, the value of [`this`](Web-JavaScript-Reference-Operators-this--623ce96d45.md) inside the function is the object that the function was accessed on. With `apply()`, you can assign an arbitrary value as `this` when calling an existing function, without first attaching the function to the object as a property. This allows you to use methods of one object as generic utility functions.

You can also use any kind of object which is array-like as the second parameter. In practice, this means that it needs to have a `length` property, and integer ("index") properties in the range `(0..length - 1)`. For example, you could use a [NodeList](../web-api/Web-API-NodeList--2c2c092e66.md), or a custom object like `{ 'length': 2, '0': 'eat', '1': 'bananas' }`. You can also use [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md), for example:

```js
function wrapper() {
  return anotherFn.apply(null, arguments);
}
```

With the [rest parameters](Web-JavaScript-Reference-Functions-rest_parameters--154b165074.md) and parameter [spread syntax](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md), this can be rewritten as:

```js
function wrapper(...args) {
  return anotherFn(...args);
}
```

In general, `fn.apply(null, args)` is equivalent to `fn(...args)` with the parameter spread syntax, except `args` is expected to be an array-like object in the former case with `apply()`, and an [iterable](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md) object in the latter case with spread syntax.

> [!WARNING]
> Do not use `apply()` to chain constructors (for example, to implement inheritance). This invokes the constructor function as a plain function, which means [`new.target`](Web-JavaScript-Reference-Operators-new-target--1e1d9b15d5.md) is `undefined`, and classes throw an error because they can't be called without [`new`](Web-JavaScript-Reference-Operators-new--d988be5629.md). Use [Reflect.construct()](Web-JavaScript-Reference-Global_Objects-Reflect-construct--81a3d51394.md) or [`extends`](Web-JavaScript-Reference-Classes-extends--926d1af8c5.md) instead.

## Examples

### Using apply() to append an array to another

You can use [Array.prototype.push()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/push) to append an element to an array. Because `push()` accepts a variable number of arguments, you can also push multiple elements at once. But if you pass an array to `push()`, it will actually add that array as a single element, instead of adding the elements individually, ending up with an array inside an array. On the other hand, [Array.prototype.concat()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Array/prototype/concat) does have the desired behavior in this case, but it does not append to the _existing_ array — it creates and returns a new array.

In this case, you can use `apply` to implicitly "spread" an array as a series of arguments.

```js
const array = ["a", "b"];
const elements = [0, 1, 2];
array.push.apply(array, elements);
console.info(array); // ["a", "b", 0, 1, 2]
```

The same effect can be achieved with the spread syntax.

```js
const array = ["a", "b"];
const elements = [0, 1, 2];
array.push(...elements);
console.info(array); // ["a", "b", 0, 1, 2]
```

### Using apply() and built-in functions

Clever usage of `apply()` allows you to use built-in functions for some tasks that would probably otherwise require manually looping over a collection (or using the spread syntax).

For example, we can use [Math.max()](Web-JavaScript-Reference-Global_Objects-Math-max--6b89bdeed3.md) and [Math.min()](Web-JavaScript-Reference-Global_Objects-Math-min--196a9f37a7.md) to find out the maximum and minimum value in an array.

```js
// min/max number in an array
const numbers = [5, 6, 2, 3, 7];

// using Math.min/Math.max apply
let max = Math.max.apply(null, numbers);
// This about equal to Math.max(numbers[0], …)
// or Math.max(5, 6, …)

let min = Math.min.apply(null, numbers);

// vs. loop based algorithm
max = -Infinity;
min = Infinity;

for (const n of numbers) {
  if (n > max) {
    max = n;
  }
  if (n < min) {
    min = n;
  }
}
```

But beware: by using `apply()` (or the spread syntax) with an arbitrarily long arguments list, you run the risk of exceeding the JavaScript engine's argument length limit.

The consequences of calling a function with too many arguments (that is, more than tens of thousands of arguments) is unspecified and varies across engines. (The JavaScriptCore engine has a hard-coded [argument limit of 65536](https://webkit.org/b/80797).) Most engines throw an exception; but there's no normative specification preventing other behaviors, such as arbitrarily limiting the number of arguments actually passed to the applied function. To illustrate this latter case: if such an engine had a limit of four arguments (actual limits are of course significantly higher), it would be as if the arguments `5, 6, 2, 3` had been passed to `apply` in the examples above, rather than the full array.

If your value array might grow into the tens of thousands, use a hybrid strategy: apply your function to chunks of the array at a time:

```js
function minOfArray(arr) {
  let min = Infinity;
  const QUANTUM = 32768;

  for (let i = 0; i < arr.length; i += QUANTUM) {
    const subMin = Math.min.apply(
      null,
      arr.slice(i, Math.min(i + QUANTUM, arr.length)),
    );
    min = Math.min(subMin, min);
  }

  return min;
}

const min = minOfArray([5, 6, 2, 3, 7]);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/apply)

## See also

- [arguments](Web-JavaScript-Reference-Functions-arguments--1186fc355a.md)
- [Function.prototype.bind()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/bind)
- [Function.prototype.call()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Function/prototype/call)
- [Reflect.apply()](Web-JavaScript-Reference-Global_Objects-Reflect-apply--33145f3a9f.md)
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [Spread syntax (`...`)](Web-JavaScript-Reference-Operators-Spread_syntax--70a72d0cb2.md)
