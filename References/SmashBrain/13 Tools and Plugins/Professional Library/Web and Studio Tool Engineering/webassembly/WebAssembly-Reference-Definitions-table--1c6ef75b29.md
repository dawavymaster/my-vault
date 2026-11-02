---
title: 'MDN — table: Wasm definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3216844338ed34c6a746a16738e39e4b57dfc05a2dfe255ccf11ee85a72a5e06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 917
---

# MDN — table: Wasm definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [WebAssembly.Instance](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [fill: Wasm table instruction](WebAssembly-Reference-Table-fill--661b2af2a9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/table/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/table/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.table`

## Reference text

The **`table`** [definition](WebAssembly-Reference-Definitions--a53468ddeb.md) creates a new table.

[MDN InteractiveExample — Wat Demo: table](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table)

```wat interactive-example
(module
  ;; Define function type
  (type $ret_i32 (func (result i32)))

  ;; table with 2 function slots
  (table $return_values 2 funcref)

  ;; Define functions of that type
  (func $f1 (type $ret_i32)
    (i32.const 42)
  )
  (func $f2 (type $ret_i32)
    (i32.const 100)
  )

  ;; Actively initialize table slots
  (elem (i32.const 0) $f1 $f2)

  (func (export "accessTable") (param $index i32) (result i32)
    (local.get $index)
    (call_indirect (type $ret_i32))
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  const value = result.instance.exports.accessTable(1);
  console.log(value);
});
```

## Syntax

```plain
table name index_type initial_size max_size type
```

- `table`
  - : The `table` definition type. Must always be included first.
- `name` *[optional]*
  - : An optional identifying name for the table. This must begin with a `$` symbol, for example `$my_table`. If this is omitted, the table can be identified by its index, for example `0` for the first table in the wasm module, `1` for the second, etc.

- `index_type` *[optional]*
  - : An integer value type that indicates what index type the table will have. Possible values are:
    - [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md)
      - : References will be stored at 32-bit indexes. Pointers used to identify table indexes (for example when using [`init`](WebAssembly-Reference-Table-init--91bc5c1474.md)) will be `i32` values.
    - [`i64`](WebAssembly-Reference-Value_types-i64--cd0f83d894.md)
      - : References will be stored at 64-bit indexes. Pointers used to identify table indexes (for example when using `init`) will be `i64` values.

    If omitted, `index_type` defaults to `i32`.

- `initial_size`
  - : An integer representing the initial size of the table.
- `max_size` *[optional]*
  - : An integer representing the maximum size the table is allowed to grow to. If this is not included, the table has no maximum size, and its growth is limited only by system constraints such as available memory.
- `type`
  - : The name of the value type to store. See [`elem` > `value_type`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md).

## Description

WebAssembly tables allow storage of reference values separate from byte-oriented WebAssembly memories. The primary use-case is for storing function references that can be used with `call_indirect` to support indirect function calls for languages that have them, although just about any kind of reference can be stored.

The `table` definition creates a new table.

A table has to be given an initial size and storage type. This example creates a table with two storage slots, which will only store references to functions created inside Wasm (signified by [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)):

```wat
(table 2 funcref)
```

Optionally, you can also provide an identifier, which can be used to identify the table elsewhere, and a maximum growth size. For example:

```wat
(table $my_table 2 10 funcref)
```

The following defines a function type, defines a basic function with that type that returns an `i32`, and forward-declares it using `(elem declare func $f1)` so it can be referenced later on.

```wat
(type $ret_i32 (func (result i32)))

(func $f1 (type $ret_i32)
  (i32.const 42)
)

(elem declare func $f1)
```

To call a function referenced in a table, you have to reference the table and the index value the function reference is stored at. The following example uses `call_indirect`:

```wat
(call_indirect (type $ret_i32) (local.get $index))
```

It is possible to mutate tables at runtime using instructions like [`table.set`](WebAssembly-Reference-Table-set--6248ccb1bb.md) and [`table.fill`](WebAssembly-Reference-Table-fill--661b2af2a9.md), and retrieve values using [`table.get`](WebAssembly-Reference-Table-get--2bb2616361.md).

### External references

You can also store external references defined in JavaScript inside a Wasm table, by specifying the [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md) keyword. For example:

```wat
(table $my_table 2 10 externref)
```

### Multiple tables

You can create multiple tables in the same Wasm module, for example:

```wat
(table $table_1 1 2 funcref)

(table $table_2 1 2 funcref)
```

You could use a function like this to populate each table with a different function:

```wat
(func $populate
  (table.set $table_1
    (i32.const 0)
    (ref.func $f1)
  )
  (table.set $table_2
    (i32.const 0)
    (ref.func $f2)
  )
)
```

You could then call the `$populate` function and use `call_indirect` to call the functions referenced in each table. The following snippet references the tables by their [identifying name](#name):

```wat
(func (export "accessTable")
  (call $populate)
  (call_indirect $table_1 (type $ret_i32) (i32.const 0))
  (call_indirect $table_2 (type $ret_i32) (i32.const 0))

  ...
)
```

But you could instead reference the tables by their index values (`0` specifies the first table in the module, `1` the second table, etc.):

```wat
(call_indirect 0 (type $ret_i32) (i32.const 0))
(call_indirect 1 (type $ret_i32) (i32.const 0))
```

If you don't specify an identifying name _or_ an index, the index `0` is assumed:

```wat
;; Accesses the table with index 0
(call_indirect (type $ret_i32) (i32.const 0))
```

## Examples

### Creating a basic table

This example shows how to create a basic table, store a couple of functions in it, and then call a function from the table.

#### JavaScript

In our script, we start by grabbing a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output results to. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method. When the result is returned, we invoke the exported Wasm `accessTable()` function available on the WebAssembly [`Instance`](WebAssembly-Reference-JavaScript_interface-Instance--4880acd255.md) [`exports`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/Instance/exports) object, passing it the number `0` as a parameter. Finally, we set the `accessTable()` function's return value to the `<p>` element's `textContent` value so we can inspect it.

```html hidden live-sample___basic-usage
<p></p>
```

```js live-sample___basic-usage
const output = document.querySelector("p");

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  const value = result.instance.exports.accessTable(0);
  output.textContent = value;
});
```

#### Wasm

In our Wasm module, we first define a function `type` called `$ret_i32`, which returns an `i32` value. We then define two functions based on this type called `$f1` and `$f2`, which return the values defined within. Next, we define a `table` called `$return_values` with two slots, which stores function references (hence `funcref` being specified), and initialize it by filling the two slots with references to the `$f1` and `$f2` functions.

Finally, we export the `accessTable()` function, which takes an `i32` named `$index` as a parameter, and returns an `i32`. Inside the function body, we use `call_indirect` to call the function referenced in the table at the index value `$index`.

```wat live-sample___basic-usage
(module
  (type $ret_i32 (func (result i32)))
  (func $f1 (type $ret_i32)
    (i32.const 42)
  )
  (func $f2 (type $ret_i32)
    (i32.const 100)
  )

  (table $return_values 2 funcref)
  (elem (i32.const 0) $f1 $f2)

  (func (export "accessTable") (param $index i32) (result i32)
    (call_indirect (type $ret_i32) (local.get $index))
  )
)
```

#### Result

The outputted value is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table)

This makes sense, as the exported `accessTable()` function has an index value passed into it. Inside the Wasm module, we call the function available at that index in the defined table, which returns the value we see output.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/table)

## See also

- [`table.fill`](WebAssembly-Reference-Table-fill--661b2af2a9.md)
- [`table.get`](WebAssembly-Reference-Table-get--2bb2616361.md)
- [`table.grow`](WebAssembly-Reference-Table-grow--0534531caf.md)
- [`table.set`](WebAssembly-Reference-Table-set--6248ccb1bb.md)
- [`table.size`](WebAssembly-Reference-Table-size--b7a09cddcc.md)
