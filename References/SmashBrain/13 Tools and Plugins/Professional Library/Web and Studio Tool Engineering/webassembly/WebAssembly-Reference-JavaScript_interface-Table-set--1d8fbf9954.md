---
title: MDN — WebAssembly.Table.prototype.set()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/set
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f9cfbe8729d30e0b9fd9f8715f038b23accc55f30e4fc6c2c53b9ef659f2edc8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
---

# MDN — WebAssembly.Table.prototype.set()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) · [undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md) · [null](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md) · [WebAssembly](WebAssembly--3cc64514d3.md) · [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/set) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/table/set/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/javascript_interface/table/set/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instance-method`
- browser-compat: `webassembly.api.Table.set`

## Reference text

The **`set()`** prototype method of the [`WebAssembly.Table`](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md) object mutates a reference stored at a given index to a different value.

## Syntax

```js-nolint
set(index, value)
```

### Parameters

- `index`
  - : The index of the function reference you want to mutate.
- `value`
  - : The value you want to mutate the reference to. This must be a value of the table's element type. Depending on the type, it may be an [exported WebAssembly function](WebAssembly-Guides-Exported_functions--d8faa5084c.md), a JavaScript wrapper for an underlying Wasm function, or a host reference.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- If `index` is greater than or equal to [`Table.prototype.length`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/length), a [RangeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-RangeError--e552f82174.md) is thrown.
- If `value` is not of the element type of the table, a [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md) is thrown.

## Examples

### Using Table.set

The following example (see table2.html [source code](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/table2.html) and [live version](https://mdn.github.io/webassembly-examples/js-api-examples/table2.html)) creates a new WebAssembly Table instance with an initial size of two references. We then print out the table length and contents of the two indexes (retrieved via [`Table.prototype.get()`](WebAssembly-Reference-JavaScript_interface-Table-get--d1c757c423.md)) to show that the length is two, and the indexes currently contain no function references (they currently return [`null`](../web-javascript/Web-JavaScript-Reference-Operators-null--50da0e10c7.md)).

```js
const tbl = new WebAssembly.Table({ initial: 2, element: "anyfunc" });
console.log(tbl.length);
console.log(tbl.get(0));
console.log(tbl.get(1));
```

We then create an import object that contains a reference to the table:

```js
const importObj = {
  js: { tbl },
};
```

Finally, we load and instantiate a Wasm module (table2.wasm) using [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md), print the table length, and invoke the two referenced functions that are now stored in the table. The `table2.wasm` module adds two function references to the table, both of which print out a simple value (see [text representation](https://github.com/mdn/webassembly-examples/blob/main/js-api-examples/table2.wat):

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

This example shows that we're creating and accessing the table from JavaScript, but the same table is visible and callable inside the Wasm instance, too.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/set)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/set)

## See also

- [WebAssembly](WebAssembly--3cc64514d3.md) overview
- [WebAssembly concepts](WebAssembly-Guides-Concepts--56f7eeb90b.md)
- [Using the WebAssembly JavaScript API](WebAssembly-Guides-Using_the_JavaScript_API--9a7781b1a5.md)
