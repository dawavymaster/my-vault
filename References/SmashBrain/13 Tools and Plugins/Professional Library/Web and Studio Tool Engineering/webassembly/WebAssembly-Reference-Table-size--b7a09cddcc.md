---
title: 'MDN — size: Wasm table instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 01d38ed6cb5d0290f18a09c75f68c7f8909a7c8cef52ff30e00b0041b21cfb1a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 541
---

# MDN — size: Wasm table instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly.Instance](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md) · [grow: Wasm table instruction](WebAssembly-Reference-Table-grow--0534531caf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/size/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/size/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.table_size`

## Reference text

The **`table.size`** [table instruction](WebAssembly-Reference-Table--f777f59676.md) returns the current size of the table.

[MDN InteractiveExample — Wat Demo: table.size](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size)

```wat interactive-example
(module
  ;; table with 0 function slots
  (table $my_table 0 funcref)

  (func (export "run") (result i32)
    ;; Grow the table by 1, setting the initial values to null.
    (table.grow $my_table
      ref.null func
      (i32.const 1)
    )
    (drop)

    (table.size $my_table)
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  const value = result.instance.exports.run();
  console.log(value);
});
```

## Syntax

```plain
table.size identifier
```

- `table.size`
  - : The `table.size` instruction type. Must always be included first.
- `identifier` *[optional]*
  - : The identifier for the table you want to retrieve the size of. This can be one of the following:
    - `name`
      - : An identifying name [set for the table](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) when it was first created. This must begin with a `$` symbol, for example `$my_table`.
    - `index`
      - : The table's index number, for example `0` for the first table in the wasm module, `1` for the second, etc.

    If the `identifier` is omitted, it will default to `0`.

### Type

```plain
[] -> [length]
```

- length
  - : An `i32` equal to the current number of elements contained inside the table.

### Opcodes

| Instruction  | Binary format             | Example text => binary             |
| ------------ | ------------------------- | ---------------------------------- |
| `table.size` | `0xFC 16:u32 𝑥:table_idx` | `table.size 0` => `0xfc 0x10 0x00` |

## Description

`table.size` is used to return the size of a table.

A wasm table size can be retrieved via JavaScript using the [`table.length`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Table/length) property.

## Examples

### Observing increases in table size

This example shows how to create a table and observe its size as the table grows using `table.size`.

#### JavaScript

In our script, we start by grabbing a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output results to. We then define an `obj` object containing a function called `output()` that adds a given value to the `textContent` of a given element.

We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the `obj` object in the process.

When the result is returned, we invoke the exported Wasm `run()` function available on the WebAssembly [`Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) object, passing it the `outputElem` element as a parameter.

```html hidden live-sample___basic-usage
<p></p>
```

```js live-sample___basic-usage
const outputElem = document.querySelector("p");

const obj = {
  output(elem, val) {
    elem.textContent += `${val} `;
  },
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), {
  obj,
}).then((result) => {
  value = result.instance.exports.run(outputElem);
});
```

#### Wasm

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has two parameters, an [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md) and an `i32`.

Next, we define a `table` that stores function references (hence `funcref` being specified) and is empty.

Finally, we export the `run()` function, which takes an `externref` named `$elem` as a parameter. Inside the function body, we:

- Use `table.grow` to grow the table size by `1`, with an initial `ref.null` value.
- Call the imported `$output` function, passing it as parameters the `$elem` `externref` passed into the `output()` function, and the return value of the `table.size` instruction. This results in the table size being outputted to the DOM.
- Repeat the last two steps again, resulting in the table being grown by one more element, and the size being outputted to the DOM again.

```wat live-sample___basic-usage
(module
  ;; Import output function
  (import "obj" "output" (func $output (param externref) (param i32)))

  ;; Define an initially empty table of funcrefs
  (table 0 funcref)

  (func (export "run") (param $elem externref)
    ;; Grow the table by 1, setting the initial values to null.
    (table.grow
      ref.null func
      (i32.const 1)
    )
    (drop)

    ;; Call the output function, to output the table size to the DOM
    (call $output
      (local.get $elem)
      (table.size)
    )

    ;; Grow the table by 1, setting the initial values to null.
    (table.grow
      ref.null func
      (i32.const 1)
    )
    (drop)

    ;; Call the output function, to output the table size to the DOM
    (call $output
      (local.get $elem)
      (table.size)
    )
  )
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size)

This makes sense, as each time the `output()` function is run from inside the wasm module, the value passed into it as its second parameter is printed into our result `<p>` in the DOM. Each value is the table size at each point — `1` and `2` respectively.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/size)

## See also

- [`table.grow`](WebAssembly-Reference-Table-grow--0534531caf.md)
- [`table.set`](WebAssembly-Reference-Table-set--6248ccb1bb.md)
