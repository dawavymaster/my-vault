---
title: MDN — WebAssembly.Table
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b222a0cc09c5c10fd43c2e44f175ac4c6089b3a1857098f1349aedf50e4f3e05
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 439
---

# MDN — WebAssembly.Table

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md) · [Exported WebAssembly functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md) · [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md) · [WebAssembly.Table() constructor](WebAssembly-Reference-JavaScript_interface-Table-Table--3e248d4368.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/table/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/table/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-interface`
- browser-compat: `webassembly.api.Table`

## Reference text

The **`WebAssembly.Table`** object is a JavaScript wrapper object — an array-like structure representing a WebAssembly table, which stores homogeneous references. A table created by JavaScript or in WebAssembly code will be accessible and mutable from both JavaScript and WebAssembly.

> [!NOTE]
> Tables can currently only store function references, or host references, but this will likely be expanded in the future.

## Constructor

- [`WebAssembly.Table()`](WebAssembly-Reference-JavaScript_interface-Table-Table--3e248d4368.md)
  - : Creates a new `Table` object.

## Instance properties

- [`Table.prototype.length`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/length) *[read-only]*
  - : Returns the length of the table, i.e., the number of elements in the table.

## Instance methods

- [`Table.prototype.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md)
  - : Accessor function — gets the element stored at a given index.
- [`Table.prototype.grow()`](WebAssembly-Reference-JavaScript_interface-Table-grow--d010fd801e.md)
  - : Increases the size of the `Table` instance by a specified number of elements.
- [`Table.prototype.set()`](WebAssembly-Reference-JavaScript_interface-Table-set--1d8fbf9954.md)
  - : Sets an element stored at a given index to a given value.

## Examples

### Creating a new WebAssembly Table instance

The following example (see table2.html [source code](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/table2.html) and [live version](https://mdn.github.io/webassembly-examples/js-api-examples/table2.html)) creates a new WebAssembly Table instance with an initial size of 2 elements. We then print out the table length and contents of the two indexes (retrieved via [`Table.prototype.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md) to show that the length is two and both elements are [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md).

```js
const tbl = new WebAssembly.Table({ initial: 2, element: "anyfunc" });
console.log(tbl.length); // "2"
console.log(tbl.get(0)); // "null"
console.log(tbl.get(1)); // "null"
```

We then create an import object that contains the table:

```js
const importObj = {
  js: { tbl },
};
```

Finally, we load and instantiate a Wasm module (table2.wasm) using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method. The table2.wasm module contains two functions (one that returns 42 and another that returns 83) and stores both into elements 0 and 1 of the imported table (see [text representation](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/table2.wat)). So after instantiation, the table still has length 2, but the elements now contain callable [Exported WebAssembly Functions](WebAssembly-Guides-Exported_functions--d8faa5084c.md) which we can call from JS.

```js
WebAssembly.instantiateStreaming(fetch("table2.wasm"), importObject).then(
  (obj) => {
    console.log(tbl.length);
    console.log(tbl.get(0)());
    console.log(tbl.get(1)());
  },
);
```

Note how you've got to include a second function invocation operator at the end of the accessor to actually invoke the referenced function and log the value stored inside it (e.g., `get(0)()` rather than `get(0)`).

This example shows that we're creating and accessing the table from JavaScript, but the same table is visible and callable inside the Wasm instance too.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
