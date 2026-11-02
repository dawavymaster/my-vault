---
title: 'MDN — elem: Wasm definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df214df5fb512e5965f4644e13a1c2ada1bd34706659fde48f0d1929edc5d375
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1402
---

# MDN — elem: Wasm definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [data: Wasm definition](WebAssembly-Reference-Definitions-data--7dd3057433.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/elem/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/elem/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.elem`

## Reference text

The **`elem`** [definition](WebAssembly-Reference-Definitions--a53468ddeb.md) declares an **element segment**, which is a series of references that can be copied into a Wasm [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md). They provide a way to initialize a table on instantiation, analogous to [data segments](WebAssembly-Reference-Definitions-data--7dd3057433.md) for Wasm [memories](WebAssembly-Reference-Definitions-memory--b0d51973e9.md).

[MDN InteractiveExample — Wat Demo: elem](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem)

```wat interactive-example
(module
  ;; table with 2 slots
  (table $return_values 2 funcref)

  ;; Define functions
  (func $f1 (result i32)
    i32.const 42
  )
  (func $f2 (result i32)
    i32.const 100
  )

  ;; initialize table slots actively
  (elem (table $return_values) (offset i32.const 0) func $f1 $f2)

  (func (export "accessTable") (param $index i32) (result i32)
    (local.get $index)
    (call_indirect (result i32))
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  const value = result.instance.exports.accessTable(1);
  console.log(value);
});
```

In the above example, we define a table with two slots, define two functions, then initialize the table immediately using an `elem` definition written in the active form, specifying the index value of the `table`. We then declare and export a function called `accessTable()`, which calls one of the functions referenced in our table, specifying the element number to call as its parameter. We invoke that function in JavaScript, then log the returned value to the console.

## Syntax

```plain
;; Active form, table initialized on instantiation
elem name table_identifier offset value_type element_list

;; Passive form, initialized later via table.init
elem name value_type element_list

;; Declarative form, declares already existing reference(s)
elem name declare value_type element_list
```

- `elem`
  - : The `elem` definition type. Must always be included first.
- `name` *[optional]*
  - : An optional identifying name for the elem. This must begin with a `$` symbol, for example `$my_table`. If this is omitted, the `elem` can be identified (for example when calling `elem.drop`) by its index, for example `0` for the first `elem` in the wasm module, `1` for the second, etc.
- `table_identifier` *[optional]*
  - : An identifier representing the `table` instance to place the table elements into, which must be preceded by the `table` keyword to be interpreted as a `table_identifier`. This can be one of:
    - `name`
      - : An identifying name [set for the `table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) when it was first defined. This must begin with a `$` symbol and be preceded by a `table` keyword, for example `(table $my_table)`.
    - `index`
      - : An [`i32`](WebAssembly-Reference-Value_types-i32--57445b0ec9.md) value representing the index number of the table, for example `(table 0)` for the first table in the module, `(table 1)` for the second, etc.

    > [!NOTE]
    > When writing an active form `elem` definition, the `offset` must be included, but the `table_identifier` can be omitted, in which case it defaults to `(table 0)`.

- `offset` *[optional]*
  - : An integer representing the offset at which to start placing the elements into the `table`. This value can be any [constant expression](https://webassembly.github.io/spec/core/valid/instructions.html#valid-constant), meaning that it can include structures like arithmetic expressions as well as numeric values.

    The full syntax includes the `offset` keyword before the value, for example `(offset i32.const 0)`, although the keyword can be omitted in the abbreviated form, for example `(i32.const 0)`.

- `declare` *[optional]*
  - : A keyword that identifies the `elem` definition as being of the declarative form, meaning that it declares references that will be used at runtime (for example, by `ref.func`), without them being inserted into a table.
- `value_type`
  - : A value type that defines which type of reference will be stored in this table. All references in the `element_list` must match this type. The value can be any reference type, such as:
    - `func`
      - : An abbreviation that more concisely declares a list of non-nullable function references. For example `func $my_func` is equivalent to `(ref func) (ref.func $my_func)`.
    - [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
      - : Function references, for example `(ref.func $my_func)`, `(ref null func)`, `(ref func)`.
    - [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
      - : External value references, for example `(ref.null extern)`, `(ref null extern)`.
    - [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md)
      - : Exception references, for example `(ref.null extern)`.
    - `eqref`, `structref`, `arrayref`, `anyref`
      - : References to garbage collection (GC) values.
    - `nullref`, `nullfuncref`, `nullexternref`
      - : Null references.
- `element_list`
  - : A space-separated list of references to be stored in the `table`.

## Description

Wasm `elem` definitions define a series of references. There are three forms of `elem` definition:

- [Active form](#active_form)
- [Passive form](#passive_form)
- [Declarative form](#declarative_form)

### Active form

An active element definition is used to define an element segment that is immediately written into a previously-defined [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) on instantiation and then discarded. In active form, a table first needs to be defined:

```wat
(table $return_values 2 funcref)
```

You then declare an `elem` definition that includes the references to store. In this case, we are storing function references in the `table`:

```wat
(func $f1 (result i32)
  i32.const 42
)
(func $f2 (result i32)
  i32.const 100
)

(elem (table $return_values) (i32.const 0) func $f1 $f2)
```

This `elem` definition includes the `value_type` to be stored (`func`), and the `element_list` to store in the table (`$f1 $f2`). Most significantly, it includes a number indicating the offset to start writing the references at — `(i32.const 0)` — which indicates the first slot of the table.

We've also included a `table_identifier` — `(table $return_values)` — to indicate the table to write the references to, although in this basic example there is only one table, so this is not necessary.

> [!NOTE]
> Active `elem` segments are dropped automatically during module instantiation, and therefore are not available to drop via [`elem.drop`](WebAssembly-Reference-Elem-drop--133f054e17.md).

### Passive form

In passive form, the `elem` definition declares the references that should be stored in the table in the same way as in active form. The main difference is that, in passive form, you don't specify the `table_identifier` or `offset` value. This means that the references are not stored in the `table` immediately. Instead, this part of the process is handled manually using a [`table.init`](WebAssembly-Reference-Table-init--91bc5c1474.md) instruction.

Let's see what this looks like in code. We include the `elem` definition in a similar manner to the active form example, except that this time we don't include the `table_identifier`. Instead, we include a `name` value (`$funcs`) to identify the `elem` later on.

```wat
(elem $funcs funcref (ref.func $f1) (ref.func $f2))
```

We can then call `table.init`, referencing the `elem` `name`, to copy the references into the specified table:

```wat
(func (export "init")
  i32.const 0    ;; destination table index
  i32.const 0    ;; offset into elem segment
  i32.const 2    ;; number of elements to copy
  table.init $funcs
)
```

After `table.init` has been called, the `elem` segment is no longer needed, so [`elem.drop`](WebAssembly-Reference-Elem-drop--133f054e17.md) can be called to free up the memory it was using:

```wat
elem.drop $funcs
```

> [!NOTE]
> You can see a full working example at [Passive `elem` example](#passive_elem_example).

### Declarative form

The declarative form of `elem` is used when you want to use a reference in your code without putting it into a table. It allows you to create a reference that can be referenced via `ref.func`:

```wat
(module
  ;; Create a reference to the $add function
  (elem declare func $add)

  (func $add (param i32 i32) (result i32)
    local.get 0
    local.get 1
    i32.add
  )

  (func (export "getRef") (result funcref)
    ;; only valid because of the declarative elem above
    ref.func $add
  )
)
```

This was added to the language because normally you can only reference functions with `ref.func` that have been made referenceable, for example in a [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) definition or by being imported from the JavaScript host. Declarative `elem` definitions exist to make some functions referenceable that otherwise wouldn't be.

## Examples

### Passive `elem` example

This example shows how you can use the passive form of `elem` to defer copying the specified references to the table on instantiation, later adding them using the [`table.init`](WebAssembly-Reference-Table-init--91bc5c1474.md) instruction.

#### JavaScript

In our script, we start by grabbing a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output results to. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method. When the result is returned, we invoke the exported Wasm `init()` function (which as you'll see later, runs `table.init`), then run the exported `accessTable()` function, passing it the number `0` as a parameter. Finally, we set the `accessTable()` function's return value to the `<p>` element's `textContent` value so we can inspect it.

```html hidden live-sample___basic-usage
<p></p>
```

```js live-sample___basic-usage
const output = document.querySelector("p");

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.init();
  const value = result.instance.exports.accessTable(1);
  output.textContent = value;
});
```

#### Wasm

In our Wasm module, we first define a `table` with two slots, then define two functions called `$f1` and `$f2`, which return the values defined within. Next, we include an `elem` definition called `$funcs`, which references the `$f1` and `$f2` functions.

Finally, we export two functions:

- `init()`: Runs a `table.init` instruction to store the functions referenced in the `$funcs` `elem` in the `table`.
- `accessTable()`: Takes an `i32` named `$index` as a parameter, and returns an `i32`. Inside the function body, we use `call_indirect` to call the function referenced in the table at the index value `$index`.

```wat live-sample___basic-usage
(module
  (table $return_values 2 funcref)

  (func $f1 (result i32)
    i32.const 42
  )
  (func $f2 (result i32)
    i32.const 100
  )

  (elem $funcs funcref (ref.func $f1) (ref.func $f2))

  (func (export "init")
    i32.const 0    ;; destination table index
    i32.const 0    ;; offset into elem segment
    i32.const 2    ;; number of elements to copy
    table.init $funcs
  )

  (func (export "accessTable") (param $index i32) (result i32)
    local.get $index
    call_indirect (result i32)
  )
)
```

#### Result

The outputted value is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem)

This makes sense, as the exported `accessTable()` function has an index value passed into it. Inside the Wasm module, we call the function available at that index in the defined table, which returns the value we see output.

Note that we have to call `init()` before we call `accessTable()`, to initialize the table with references. If we didn't do that, the program would error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/elem)

## See also

- [`elem.drop`](WebAssembly-Reference-Elem-drop--133f054e17.md) instruction
- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
- [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md)
