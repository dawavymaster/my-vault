---
title: MDN — function*
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 76ef4b301eb5dd7d53c5e72972dbc3b120abef6c09ce7f7a98060a57c75dc5f7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 836
---

# MDN — function*

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Hoisting](../glossary/Glossary-Hoisting--c501fe7e98.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [JavaScript execution model](Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/function_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/function_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.generator_function`

## Reference text

The **`function*`** declaration creates a [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding) of a new generator function to a given name. A generator function can be exited and later re-entered, with its context (variable [bindings](https://developer.mozilla.org/en-US/docs/Glossary/binding)) saved across re-entrances.

You can also define generator functions using the [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md).

[MDN InteractiveExample — JavaScript Demo: function* declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*)

```js interactive-example
function* generator(i) {
  yield i;
  yield i + 10;
}

const gen = generator(10);

console.log(gen.next().value);
// Expected output: 10

console.log(gen.next().value);
// Expected output: 20
```

## Syntax

```js-nolint
function* name(param0) {
  statements
}
function* name(param0, param1) {
  statements
}
function* name(param0, param1, /* …, */ paramN) {
  statements
}
```

> [!NOTE]
> Generator functions do not have arrow function counterparts.

> [!NOTE]
> `function` and `*` are separate tokens, so they can be separated by [whitespace or line terminators](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md).

### Parameters

- `name`
  - : The function name.
- `param` *[optional]*
  - : The name of a formal parameter for the function. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements comprising the body of the function.

## Description

A `function*` declaration creates a [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md) object. Each time a generator function is called, it returns a new [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md) object, which conforms to the [iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). The generator function's execution is _suspended_ at some place, which is initially at the very beginning of the function body. The generator function can be called multiple times to create multiple generators simultaneously; every generator maintains its own [execution context](Web-JavaScript-Reference-Execution_model--63ab8b6c73.md) of the generator function and can be stepped independently.

The generator allows bidirectional control flow: control flow can transfer between the generator function (callee) and its caller as many times as both parties wish to. Control flow can go from the caller to the callee by calling the generator's methods: [`next()`](Web-JavaScript-Reference-Global_Objects-Generator-next--f45ec0d86e.md), [`throw()`](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md), and [`return()`](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md). Control flow can go from the callee to the caller by exiting the function as normal using `return` or `throw` or execution all statements, or by using the `yield` and `yield*` expressions.

When the generator's [`next()`](Web-JavaScript-Reference-Global_Objects-Generator-next--f45ec0d86e.md) method is called, the generator function's body is executed until one of the following:

- A [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) expression. In this case, the `next()` method returns an object with a `value` property containing the yielded value and a `done` property that is always `false`. The next time `next()` is called, the `yield` expression evaluates to the value passed to `next()`.
- A [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md), delegating to another iterator. In this case, this call and any future calls to `next()` on the generator is the same as calling `next()` on the delegated iterator, until the delegated iterator is finished.
- A [return](Web-JavaScript-Reference-Statements-return--f386cc4c1c.md) statement (that is not intercepted by a [try...catch...finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch)), or the end of the control flow which implicitly means `return undefined`. In this case, the generator is finished, and the `next()` method returns an object with a `value` property containing the returned value and a `done` property that is always `true`. Any further `next()` calls have no effect and always return `{ value: undefined, done: true }`.
- An error thrown inside the function, either via a [throw](Web-JavaScript-Reference-Statements-throw--196c6c821b.md) statement or an unhandled exception. The `next()` method throws that error, and the generator is finished. Any further `next()` calls have no effect and always return `{ value: undefined, done: true }`.

When the generator's [`throw()`](Web-JavaScript-Reference-Global_Objects-Generator-throw--1663f979db.md) method is called, it acts as if a `throw` statement is inserted in the generator's body at the current suspended position. Similarly, when the generator's [`return()`](Web-JavaScript-Reference-Global_Objects-Generator-return--a7c8d091f9.md) method is called, it acts as if a `return` statement is inserted in the generator's body at the current suspended position. Both methods usually finish the generator, unless the generator function catches the completion via [try...catch...finally](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Statements/try///catch).

Generators used to be a paradigm for asynchronous programming, avoiding [Callback Hell](https://medium.com/@raihan_tazdid/callback-hell-in-javascript-all-you-need-to-know-296f7f5d3c1) by achieving [Inversion of Control](https://en.wikipedia.org/wiki/Inversion_of_control). Nowadays, this use case is solved with the simpler [async functions](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) model and the [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) object. However, generators are still useful for many other tasks, such as defining [iterators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) in a straightforward way.

`function*` declarations behave similar to [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) declarations — they are [hoisted](../glossary/Glossary-Hoisting--c501fe7e98.md) to the top of their scope and can be called anywhere in their scope, and they can be redeclared only in certain contexts.

## Examples

### Basic example

```js
function* idMaker() {
  let index = 0;
  while (true) {
    yield index++;
  }
}

const gen = idMaker();

console.log(gen.next().value); // 0
console.log(gen.next().value); // 1
console.log(gen.next().value); // 2
console.log(gen.next().value); // 3
// …
```

### Example with yield\*

```js
function* anotherGenerator(i) {
  yield i + 1;
  yield i + 2;
  yield i + 3;
}

function* generator(i) {
  yield i;
  yield* anotherGenerator(i);
  yield i + 10;
}

const gen = generator(10);

console.log(gen.next().value); // 10
console.log(gen.next().value); // 11
console.log(gen.next().value); // 12
console.log(gen.next().value); // 13
console.log(gen.next().value); // 20
```

### Passing arguments into Generators

```js
function* logGenerator() {
  console.log(0);
  console.log(1, yield);
  console.log(2, yield);
  console.log(3, yield);
}

const gen = logGenerator();

// the first call of next executes from the start of the function
// until the first yield statement
gen.next(); // 0
gen.next("pretzel"); // 1 pretzel
gen.next("california"); // 2 california
gen.next("mayonnaise"); // 3 mayonnaise
```

### Return statement in a generator

```js
function* yieldAndReturn() {
  yield "Y";
  return "R";
  yield "unreachable";
}

const gen = yieldAndReturn();
console.log(gen.next()); // { value: "Y", done: false }
console.log(gen.next()); // { value: "R", done: true }
console.log(gen.next()); // { value: undefined, done: true }
```

### Generator as an object property

```js
const someObj = {
  *generator() {
    yield "a";
    yield "b";
  },
};

const gen = someObj.generator();

console.log(gen.next()); // { value: 'a', done: false }
console.log(gen.next()); // { value: 'b', done: false }
console.log(gen.next()); // { value: undefined, done: true }
```

### Generator as an object method

```js
class Foo {
  *generator() {
    yield 1;
    yield 2;
    yield 3;
  }
}

const f = new Foo();
const gen = f.generator();

console.log(gen.next()); // { value: 1, done: false }
console.log(gen.next()); // { value: 2, done: false }
console.log(gen.next()); // { value: 3, done: false }
console.log(gen.next()); // { value: undefined, done: true }
```

### Generator as a computed property

```js
class Foo {
  *[Symbol.iterator]() {
    yield 1;
    yield 2;
  }
}

const SomeObj = {
  *[Symbol.iterator]() {
    yield "a";
    yield "b";
  },
};

console.log(Array.from(new Foo())); // [ 1, 2 ]
console.log(Array.from(SomeObj)); // [ 'a', 'b' ]
```

### Generators are not constructable

```js
function* f() {}
const obj = new f(); // throws "TypeError: f is not a constructor
```

### Generator example

```js
function* powers(n) {
  // Endless loop to generate
  for (let current = n; ; current *= n) {
    yield current;
  }
}

for (const power of powers(2)) {
  // Controlling generator
  if (power > 32) {
    break;
  }
  console.log(power);
  // 2
  // 4
  // 8
  // 16
  // 32
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/function*)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [GeneratorFunction](Web-JavaScript-Reference-Global_Objects-GeneratorFunction--96905b3b1e.md)
- [`function*` expression](Web-JavaScript-Reference-Operators-function--aad340ad72.md)
- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [async function*](Web-JavaScript-Reference-Statements-async_function--aeafc98a16.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
- [Generator](Web-JavaScript-Reference-Global_Objects-Generator--56af488477.md)
- [Promises and Generators: control flow utopia](https://youtu.be/qbKWsbJ76-s) presentation by Forbes Lindesay at JSConf (2013)
- [Task.js](https://github.com/mozilla/task.js) on GitHub
- [You Don't Know JS: Async & Performance, Ch.4: Generators](https://github.com/getify/You-Dont-Know-JS/blob/1st-ed/async%20%26%20performance/ch4.md) by Kyle Simpson
