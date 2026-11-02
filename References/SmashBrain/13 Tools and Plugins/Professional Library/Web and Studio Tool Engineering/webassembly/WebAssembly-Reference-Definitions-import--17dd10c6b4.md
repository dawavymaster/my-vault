---
title: 'MDN — import: Wasm definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/import
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d27840b0f8b5c0de92e6bbe757df39ab326494148cb7798a26891ae30fcac1ef
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1177
---

# MDN — import: Wasm definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [console](../web-api/Web-API-console--614132cbee.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [memory: Wasm definition](WebAssembly-Reference-Definitions-memory--b0d51973e9.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/import) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/import/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/import/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.import`

## Reference text

The **`import`** [definition](WebAssembly-Reference-Definitions--a53468ddeb.md) declares one or more **imports**. Each references a value imported from the host (such as a function or [memory](WebAssembly-Reference-Definitions-memory--b0d51973e9.md)) and makes it available for use in the Wasm module.

[MDN InteractiveExample — Wat Demo: import](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/import)

```wat interactive-example
(module
  ;; full syntax
  (import "console" "log" (func $log (param i32)))
  ;; compact syntax
  (import "importNums"
    (item "num1")
    (item "num3")
    (item "num5")
    (func (result i32))
  )

  (func $main
    call 1 ;; num1
    call 2 ;; num3
    i32.add
    call 3 ;; num5
    i32.mul

    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
const importNums = {
  num1() {
    return 1;
  },
  num3() {
    return 3;
  },
  num5() {
    return 5;
  },
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), {
  importNums,
  console,
});
```

In this example, we define an import object called `importNums` in the JavaScript. It contains three functions, each of which returns an integer. When we instantiate the Wasm module via [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md), we import `importNums` and the built-in [console](../web-api/Web-API-console--614132cbee.md) object.

In the Wasm module, we import the `console` object's `log()` function using the "full" syntax, and the `importNums` object's `num1()`, `num3()`, and `num5()` functions using the [compact import syntax](#compact_import_sections). We run a function called `main()` that runs `num1()` and `num3()` and then adds the values they return together. It then multiplies the result by the value returned by `num5()`. We then log the final result to the console.

## WAT syntax

```plain
;; full syntax
import namespace value type

;; compact form 1
import namespace
  item value type
  item value type
  ...

;; compact form 2
import namespace
  item value
  item value
  ...
  type
```

- `import`
  - : The `import` keyword. Must always be included first.
- `item`
  - : The `item` keyword. Included at the start of each value definition line when using [compact import syntax](#compact_import_sections).
- `namespace`
  - : The name of the object in the host that contains the value being imported.
- `value`
  - : The name of the value being imported. This is a property within the object identified by the `namespace`.
- `type`
  - : The type of the imported value, which can optionally include an identifier that can be used to reference the imported value in the rest of the Wasm module. The `type` can be one of the following external types:
    - [`func`](WebAssembly-Reference-Definitions-types-func--db96a1d063.md)
      - : Declares a function signature.
    - [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md)
      - : Declares a Wasm global.
    - [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md)
      - : Declares a Wasm memory.
    - [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md)
      - : Declares a Wasm table.
    - [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md)
      - : Declares a Wasm tag.

## Description

When you want to use values defined in the host in a Wasm module, you can make them available via `import` definitions.

For example, the following snippet shows how we might define a function and a [`WebAssembly.Global`](WebAssembly-Reference-JavaScript_interface-Global--193c9e0c52.md) in JavaScript and select them to be imported when a Wasm module is instantiated:

```js
const importObj = {
  myFunc() {
    return 42;
  },
  myGlobal: new WebAssembly.Global({ value: "i32", mutable: true }, 0),
};

WebAssembly.instantiateStreaming(fetch("module.wasm"), importObj).then(
  (obj) => {
    // ...
  },
);
```

In the Wasm module, we would define the imports like this:

```wat
(import "importObj" "myFunc" (func (result i32)))
(import "importObj" "myGlobal" (global $my_global (mut i32)))
```

You can include as many `import` statements in a module as required. The imported values can then be used in the same way as values defined directly in the module. For example:

```wat
...

global.get $my_global
call 0

...
```

If the imported value is given a name identifier (as with the `global` value in the previous example), it can be referenced using its name or index value. If it doesn't have a name identifier (as with the `func` value in the previous example), it can be referenced only by its index value. Bear in mind that name identifiers are text format syntactic sugar. Once compiled, the module will use the index values behind the scenes.

Imported and defined items use the same index space. In the next snippet, we show an imported table followed by a defined table:

```wat
(import "importObj" "myTable" (table $table1 1 10 funcref))
(table $table2 2 8 externref)
```

In this case, the imported table appears first, so it is available at index 0. The defined table appears second, so it is available at index 1.

### Import types

You can import the following external types into a Wasm module.

#### Function

When importing a function, the `type` field is a [`func`](WebAssembly-Reference-Definitions-types-func--db96a1d063.md):

```wat
(import "importObj" "myFunc" (func $my_func (param i32) (result i32)))
```

or

```wat
(type $my_func_type (func (param i32) (result i32)))
(import "importObj" "myFunc" (func $my_func (type $my_func_type)))
```

This includes:

- An optional function identifier
- A list of parameter types
- A list of result types

#### Global

When importing a global, the `type` field is a [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md):

```wat
(import "importObj" "myGlobal" (global $my_global i32))
```

or

```wat
(import "importObj" "myGlobal" (global $my_global (mut i32)))
```

This includes:

- An optional global identifier
- The [data type](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) of the global, preceded by the `mut` flag if the global is mutable.

#### Memory

When importing a memory, the `type` field is a [`memory`](WebAssembly-Reference-Definitions-memory--b0d51973e9.md):

```wat
(import "importObj" "mem" (memory $my_mem 1 10 shared))
```

This includes:

- An optional memory identifier
- An initial size, in units of 64KiB pages
- A maximum size, required if you specify `shared`
- The `shared` keyword, which denotes a shared memory

#### Table

When importing a table, the `type` field is a [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md):

```wat
(import "importObj" "myTable" (table $my_table 1 10 funcref))
```

This includes:

- An optional table identifier
- An initial size
- An optional maximum size
- The [value type](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) stored by the table

#### Tag

When importing a tag, the `type` field is a [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md):

```wat
(import "importObj" "tag" (tag $my_tag (param i32)))
```

This includes:

- An optional tag identifier
- One or more values specifying the represented exception type's parameters and their types (each is written with the keyword `param` followed by any [Wasm type](WebAssembly-Reference-Value_types--6997daaadf.md))

### Compact import sections

One problem with the "full" `import` syntax is that you specify the namespace and value for every import. This is not so much of an issue for trivial examples; however, for larger Wasm modules you usually have a small number of namespaces and a larger number of values to import.

For example:

```wat
(import "importObj" "func1" (func $f1 (result i32)))
(import "importObj" "func2" (func $f2 (result i32)))
(import "importObj" "func3" (func $f3 (result i32)))
(import "importObj" "func4" (func $f4 (result i32)))
...
```

In such examples, repeating the namespace and possibly also the type creates wasteful redundancy in the module's binary encoding (and also in the text format).

To cut down on this redundancy and reduce the binary file size, you can use the compact import syntax. There are two forms, one that deduplicates the namespace, and one that deduplicates both the namespace and the type. Let's consider the following example:

```wat
(import "importNums" "num1" (func $n1 (result i32)))
(import "importNums" "num3" (func $n3 (result i32)))
(import "importNums" "num5" (func $n5 (result i32)))
```

The following sections show how to rewrite these imports using the compact forms.

> [!NOTE]
> The compact import text format provides a hint to Wasm tooling to use a given compact import binary encoding. There is nothing to stop the tooling from parsing one of the compact text formats and emitting the non-compact binary format.

#### Compact form 1: Deduplicate namespace

In the first form, the namespace is written once, after the `import` keyword. You then write each value inside that namespace on its own line, followed by the value's type as before. The text format includes the keyword `item` at the start of each value line.

```wat
(import "importNums"
  (item "num1" (func $n1 (result i32)))
  (item "num3" (func $n3 (result i32)))
  (item "num5" (func $n5 (result i32)))
)
```

#### Compact form 2: Deduplicate namespace and type

Because each imported function in this example has the same `type`, we can deduplicate that as well. In the second form, each value is included after the `item` keyword as before, but we only include the `type` once, on its own line at the bottom of the `item` lines.

```wat
(import "importNums"
  (item "num1")
  (item "num3")
  (item "num5")
  (func (result i32))
)
```

It is important to note that in the second form, you can't specify name identifiers for the different values in the text format, therefore you have to use index values when referring to them:

```wat
...

call 0
call 1
call 2

...
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/import)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/import)

## See also

- [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md)
- [`WebAssembly.Global`](WebAssembly-Reference-JavaScript_interface-Global--193c9e0c52.md)
- [`WebAssembly.Memory`](WebAssembly-Reference-JavaScript_interface-Memory--bd99a4bd2d.md)
- [`WebAssembly.Table`](WebAssembly-Reference-JavaScript_interface-Table--815951fb2b.md)
- [`WebAssembly.Tag`](WebAssembly-Reference-JavaScript_interface-Tag--8835d5cc2b.md)
