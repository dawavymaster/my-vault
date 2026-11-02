---
title: MDN — async function*
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function*
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ea9ef8b96be78649a32c3fdea1f2e608758cc6d83cb06d41aa4fe0b03a9bf4df
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 479
---

# MDN — async function*

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Hoisting](../glossary/Glossary-Hoisting--c501fe7e98.md) · [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) · [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) · [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md) · [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) · [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function*) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/async_function_star_/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/statements/async_function_star_/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-statement`
- browser-compat: `javascript.statements.async_generator_function`

## Reference text

The **`async function*`** declaration creates a [binding](https://developer.mozilla.org/en-US/docs/Glossary/binding) of a new async generator function to a given name.

You can also define async generator functions using the [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md).

[MDN InteractiveExample — JavaScript Demo: async function* declaration](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function*)

```js interactive-example
async function* foo() {
  yield await Promise.resolve("a");
  yield await Promise.resolve("b");
  yield await Promise.resolve("c");
}

let str = "";

async function generate() {
  for await (const val of foo()) {
    str += val;
  }
  console.log(str);
}

generate();
// Expected output: "abc"
```

## Syntax

```js-nolint
async function* name(param0) {
  statements
}
async function* name(param0, param1) {
  statements
}
async function* name(param0, param1, /* …, */ paramN) {
  statements
}
```

> [!NOTE]
> Async generator functions do not have arrow function counterparts.

> [!NOTE]
> `function` and `*` are separate tokens, so they can be separated by [whitespace or line terminators](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md). However, there cannot be a line terminator between `async` and `function`, otherwise a semicolon is [automatically inserted](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), causing `async` to become an identifier and the rest to become a `function*` declaration.

### Parameters

- `name`
  - : The function name.
- `param` *[optional]*
  - : The name of a formal parameter for the function. For the parameters' syntax, see the [Functions reference](Web-JavaScript-Guide-Functions--4bf49778b1.md).
- `statements` *[optional]*
  - : The statements comprising the body of the function.

## Description

An `async function*` declaration creates an [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md) object. Each time when an async generator function is called, it returns a new [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md) object, which conforms to the [async iterator protocol](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md). Every call to `next()` returns a [Promise](Web-JavaScript-Reference-Global_Objects-Promise--2ba1291742.md) that resolves to the iterator result object.

An async generator function combines the features of [async functions](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md) and [generator functions](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md). You can use both the [`await`](Web-JavaScript-Reference-Operators-await--a592a78f72.md) and [`yield`](Web-JavaScript-Reference-Operators-yield--a7531ad823.md) keywords within the function body. This empowers you to handle asynchronous tasks ergonomically with `await`, while leveraging the lazy nature of generator functions.

When a promise is yielded from an async generator, the iterator result promise's eventual state will match that of the yielded promise. For example:

```js
async function* foo() {
  yield Promise.reject(new Error("failed"));
}

foo()
  .next()
  .catch((e) => console.error(e));
```

`Error: failed` will be logged, because if the yielded promise rejects, the iterator result will reject as well. The `value` property of an async generator's resolved result will not be another promise.

`async function*` declarations behave similar to [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md) declarations — they are [hoisted](../glossary/Glossary-Hoisting--c501fe7e98.md) to the top of their scope and can be called anywhere in their scope, and they can be redeclared only in certain contexts.

## Examples

### Declaring an async generator function

Async generator functions always produce promises of results — even when each `yield` step is synchronous.

```js
async function* myGenerator(step) {
  await new Promise((resolve) => setTimeout(resolve, 10));
  yield 0;
  yield step;
  yield step * 2;
}

const gen = myGenerator(2);
gen
  .next()
  .then((res) => {
    console.log(res); // { value: 0, done: false }
    return gen.next();
  })
  .then((res) => {
    console.log(res); // { value: 2, done: false }
    return gen.next();
  })
  .then((res) => {
    console.log(res); // { value: 4, done: false }
    return gen.next();
  })
  .then((res) => {
    console.log(res); // { value: undefined, done: true }
    return gen.next();
  });
```

### Using an async generator function to read a series of files

In this example, we read a series of files and only access its content when requested, using Node's [`fs/promises`](https://nodejs.org/dist/latest-v18.x/docs/api/fs.html) module.

```js
async function* readFiles(directory) {
  const files = await fs.readdir(directory);
  for (const file of files) {
    const stats = await fs.stat(file);
    if (stats.isFile()) {
      yield {
        name: file,
        content: await fs.readFile(file, "utf8"),
      };
    }
  }
}

const files = readFiles(".");
console.log((await files.next()).value);
// Possible output: { name: 'file1.txt', content: '...' }
console.log((await files.next()).value);
// Possible output: { name: 'file2.txt', content: '...' }
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function*)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/async_function*)

## See also

- [Functions](Web-JavaScript-Guide-Functions--4bf49778b1.md) guide
- [Iterators and generators](Web-JavaScript-Guide-Iterators_and_generators--56cc39fac0.md) guide
- [Functions](Web-JavaScript-Reference-Functions--89aa07a2e1.md)
- [AsyncGeneratorFunction](Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction--e908316d5f.md)
- [`async function*` expression](Web-JavaScript-Reference-Operators-async_function--5839c1d96b.md)
- [function](Web-JavaScript-Reference-Statements-function--10e92f578e.md)
- [function*](Web-JavaScript-Reference-Statements-function--b3fcef6eea.md)
- [async function](Web-JavaScript-Reference-Statements-async_function--c0a47bd834.md)
- [Iteration protocols](Web-JavaScript-Reference-Iteration_protocols--02fa3206c8.md)
- [yield](Web-JavaScript-Reference-Operators-yield--a7531ad823.md)
- [yield*](Web-JavaScript-Reference-Operators-yield--a42d9e9e4c.md)
- [AsyncGenerator](Web-JavaScript-Reference-Global_Objects-AsyncGenerator--66d3b10d86.md)
