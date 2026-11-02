---
title: 'MDN — fill: Wasm table instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 48102e3f1713eed257baf8d557fb951c26cc38cc512c98216f900a915f75290d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 660
---

# MDN — fill: Wasm table instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly.Instance](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md) · [grow: Wasm table instruction](WebAssembly-Reference-Table-grow--0534531caf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/fill/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/table/fill/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.table_fill`

## Reference text

The **`table.fill`** [table instruction](WebAssembly-Reference-Table--f777f59676.md) sets a range of table elements to the same value.

[MDN InteractiveExample — Wat Demo: table.fill](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill)

```wat interactive-example
(module
  ;; Define function type
  (type $ret_i32 (func (result i32)))

  ;; Define table with 3 function slots
  (table $my_table 3 funcref)

  ;; Define basic function that returns an i32
  (func $f1 (result i32)
    (i32.const 42)
  )

  (elem declare func $f1)

  (func (export "run") (result i32)
    ;; Set the function referenced in every table element to $f1
    (table.fill $my_table
      (i32.const 0)
      (ref.func $f1)
      (i32.const 3)
    )

    ;; Call the function referenced in slot 2
    (call_indirect (type $ret_i32) (i32.const 2))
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
table.fill identifier
```

- `table.fill`
  - : The `table.fill` instruction type. Must always be included first.
- `identifier` *[optional]*
  - : The identifier for the table you want to fill. This can be one of the following:
    - `name`
      - : An identifying name [set for the table](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) when it was first created. This must begin with a `$` symbol, for example `$my_table`.
    - `index` *[optional]*
      - : The table's index number, for example `0` for the first table in the wasm module, `1` for the second, etc.

    If the `identifier` is omitted, it will default to `0`.

### Type

```plain
[index, value, length] -> []
```

- `index`
  - : The index of the first element to store the reference in. This must be an `i32` value, for example `(i32.const 0)`.
- `value`
  - : The reference to store in the table. This must be of the same [type](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) that the table is defined with.
- `length`
  - : The number of elements to store the value to, starting at `index`. This must be an `i32` value.

### Traps

`table.fill` traps if:

- `index` + `length` is greater than [`table.size`](WebAssembly-Reference-Table-size--b7a09cddcc.md).

### Binary encoding

| Instruction  | Binary format | Example text => binary                                                                                        |
| ------------ | ------------- | ------------------------------------------------------------------------------------------------------------- |
| `table.fill` | `0xfc 17:u32` | `(table.fill 0 (i32.const 0) (ref.func $f1) (i32.const 3))` => `0xfc 0x11 0x00 0x41 0x00 0xd2 0x00 0x41 0x03` |

## Examples

### Demonstrating `table.fill` behavior

This example demonstrates that, when all of the elements of a table are referenced in a `table.fill` instruction, all of those elements will reference the same value.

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

Next, we define a function type called `$ret_i32` that returns an `i32`, and a `table` that stores function references (hence `funcref` being specified) and has three elements.

We now define a basic function that returns an `i32`, and forward-declare it using `(elem declare func $f1)` so it can be referenced later on.

Finally, we export the `run()` function, which takes an `externref` named `$elem` as a parameter. Inside the function body, we:

- Use `table.fill` to store a reference to the `$f1` function in every table slot. Note how we've set the `starting_index` to `0` and the `element_span` to the result of the [`table.size`](WebAssembly-Reference-Table-size--b7a09cddcc.md) instruction to guarantee that we'll fill _all_ of the table elements.
- Call the imported `$output` function, passing it as parameters the `$elem` `externref` passed into the `output()` function, and the return value of the function referenced in the first table slot. This results in the value being outputted to the DOM.
- Repeat the last step another couple of times to output the return values of the functions stored in the other table elements to the DOM.

```wat live-sample___basic-usage
(module
  ;; Import output function
  (import "obj" "output" (func $output (param externref) (param i32)))

  ;; Define function type
  (type $ret_i32 (func (result i32)))

  ;; Define an initially empty table of funcrefs with three slots
  (table $func_table 3 funcref)

  ;; Define basic function that returns an i32
  (func $f1 (result i32)
    (i32.const 42)
  )

  (elem declare func $f1)

  (func (export "run") (param $elem externref)
    ;; Set the function referenced in every table element to $f1
    (table.fill $func_table
      (i32.const 0) ;; starting index
      (ref.func $f1)
      (table.size $func_table) ;; Number of slots, not end index
    )

    ;; Call the output function, to output the return values of
    ;; the functions referenced in each table element to the DOM
    (call $output
      (local.get $elem)
      (call_indirect (type $ret_i32) (i32.const 0))
    )

    (call $output
      (local.get $elem)
      (call_indirect (type $ret_i32) (i32.const 1))
    )

    (call $output
      (local.get $elem)
      (call_indirect (type $ret_i32) (i32.const 2))
    )
  )
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill)

This proves that all of the table elements now reference the `$f1` function, which returns `42`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Table/fill)

## See also

- [`table.grow`](WebAssembly-Reference-Table-grow--0534531caf.md)
- [`table.set`](WebAssembly-Reference-Table-set--6248ccb1bb.md)
- [`table.size`](WebAssembly-Reference-Table-size--b7a09cddcc.md)
