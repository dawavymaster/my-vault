---
title: 'MDN — func: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/func
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 386142d56c77e47a3d2bac7462bd6cf1404a712b4548b550b9db83333f972955
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 277
---

# MDN — func: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [global: Wasm definition](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [null: Wasm reference instruction](WebAssembly-Reference-Reference-null--569194abb3.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/func) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/func/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/func/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_func`

## Reference text

The **`ref.func`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) creates a reference to a given function.

[MDN InteractiveExample — Wat Demo: ref.func](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/func)

```wat interactive-example
(module
  (func $double (param i32) (result i32)
    (i32.mul (local.get 0) (i32.const 2))
  )
  ;; Make $double referenceable by ref.func
  (elem declare func $double)

  (func (export "getDouble") (result funcref)
    ref.func $double
  )
)
```

```js interactive-example
const url = "{%wasm-url%}";
const { instance } = await WebAssembly.instantiateStreaming(fetch(url));

// The returned funcref can be called like a JavaScript function
const double = instance.exports.getDouble();
console.log(double(21));
```

## WAT syntax

```plain
ref.func function
```

- `ref.func`
  - : The `ref.func` instruction.

### Immediates

- `function`
  - : The function to create a reference to. This can be the function's name, for example `$my_function`, or its index.

### Operand stack

```plain
[] -> [output:(ref function_type)]
```

- `output`
  - : A non-null reference to `function`. Its type is a reference to the function's type, which can be used anywhere a [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) is expected.

### Binary encoding

| Instruction | Binary format     | Example text => binary      |
| ----------- | ----------------- | --------------------------- |
| `ref.func`  | `0xd2 x:func_idx` | `ref.func 0` => `0xd2 0x00` |

## Description

The `ref.func` instruction creates a reference to a function defined in or imported into the module. You can store the reference in a table, pass it to another function, or return it to JavaScript, where it can be called like a regular JavaScript function.

A module only validates if every function used with `ref.func` inside a function body is also referenced somewhere outside the function bodies: for example, in an export, a [`global`](WebAssembly-Reference-Definitions-global--e1ec49e5f4.md) initializer, or an [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) segment. If a function isn't otherwise referenced, you can declare it with a declarative `elem` segment, such as `(elem declare func $my_function)`.

Because `ref.func` is a constant instruction, it can also be used in constant expressions, such as the initializer of a `global` or an item in an `elem` segment.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/func)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/func)

## See also

- [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
- [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md)
- [`ref.null`](WebAssembly-Reference-Reference-null--569194abb3.md)
