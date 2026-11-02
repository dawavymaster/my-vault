---
title: MDN — Exported WebAssembly functions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Exported_functions
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 672a4cb5def9e7f48af8f18f7b9594d76fb2b48d3ce3c65c0ef6176b9b5d673d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 603
---

# MDN — Exported WebAssembly functions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Function](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) · [Function.prototype.bind()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md) · [Function.prototype.call()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md) · [Function: length](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-length--0299b6694a.md) · [Function: name](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-name--e9606dc03a.md) · [WebAssembly.Table](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Guides/Exported_functions) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/exported_functions/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/guides/exported_functions/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

Exported WebAssembly functions are how WebAssembly functions are represented in JavaScript. This article describes what they are in a little more detail.

## Exported… What?

Exported WebAssembly functions are basically just JavaScript wrappers that represent WebAssembly functions in JavaScript. When you call them, you get some activity in the background to convert the arguments into types that Wasm can work with (for example converting JavaScript numbers to Int32), the arguments are passed to the function inside your Wasm module, the function is invoked, and the result is converted and passed back to JavaScript.

You can retrieve exported WebAssembly functions in two ways:

- By calling [`Table.prototype.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md) on an existing table.
- By accessing a function exported from a Wasm module instance via [`Instance.exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports).

Either way, you get the same kind of wrapper for the underlying function. From a JavaScript point of view, it's as if every Wasm function _is_ a JavaScript function too — but they are encapsulated by the exported Wasm function object instance and there are only limited ways to access them.

## An example

Let's look at an example to clear things up (you can find this on GitHub as [table-set.html](https://github.com/mdn/webassembly-examples/blob/main/other-examples/table-set.html); see it [running live also](https://mdn.github.io/webassembly-examples/other-examples/table-set.html), and check out the Wasm [text representation](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/table.wat)):

```js
const otherTable = new WebAssembly.Table({ element: "anyfunc", initial: 2 });

WebAssembly.instantiateStreaming(fetch("table.wasm")).then((obj) => {
  const tbl = obj.instance.exports.tbl;
  console.log(tbl.get(0)()); // 13
  console.log(tbl.get(1)()); // 42
  otherTable.set(0, tbl.get(0));
  otherTable.set(1, tbl.get(1));
  console.log(otherTable.get(0)());
  console.log(otherTable.get(1)());
});
```

Here we create a table (`otherTable`) from JavaScript using the [`WebAssembly.Table`](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md) constructor, then we load `table.wasm` into our page using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method.

We then get the function exported from the module, retrieve the functions it references via [`tbl.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md) and log the result of invoking each one to the console. Next, we use `set()` to make the `otherTable` table contain references to the same functions as the `tbl` table.

To prove this, we then retrieve these references back from `otherTable` and print their results to console too, which gives the same results.

## They are real functions

In the previous example, the return value of each [`Table.prototype.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md) call is an exported WebAssembly function — exactly what we have been talking about.

It is worth noting that these are real JavaScript functions, in addition to being wrappers for WebAssembly functions. If you load the above example in a browser and run the following lines in your console:

```js
const testFunc = otherTable.get(0);
typeof testFunc;
```

you'll get the result `function` returned. You can then go on to do pretty much anything to this function that you can do to other [functions](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function--ad18331c74.md) in JavaScript — [`call()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-call--7575de68e1.md), [`bind()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-bind--1308aa3bc0.md), etc. `testFunc.toString()` returns an interesting result:

```plain
function 0() {
    [native code]
}
```

This gives you more of an idea of its wrapper-type nature.

Some other particulars to be aware of with exported WebAssembly functions:

- Their [length](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-length--0299b6694a.md) property is the number of declared arguments in the Wasm function signature.
- Their [name](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-name--e9606dc03a.md) property is the `toString()` result of the function's index in the Wasm module.
- If you try to call an exported Wasm function that takes or returns an i64 type value, it currently throws an error because JavaScript currently has no precise way to represent an i64. The solution is to use BigInt values, which represent integers of arbitrary size, so they can represent 64-bit integers properly.
