---
title: 'MDN — drop: Wasm elem instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem/drop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd748510f77bac6d69fb8e28e505178fa88aba99c5e214db5a392d78fc9cf8bf
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — drop: Wasm elem instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [elem: Wasm definition](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md) · [init: Wasm table instruction](WebAssembly-Reference-Table-init--91bc5c1474.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem/drop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/elem/drop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/elem/drop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.elem_drop`

## Reference text

The **`elem.drop`** [elem instruction](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem) discards the data contained by a [passive](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) `elem` segment, freeing up its memory, after being used in a [`table.init`](WebAssembly-Reference-Table-init--91bc5c1474.md).

> [!NOTE]
> [Active](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) `elem` segments are dropped automatically during module instantiation, and therefore are not available to drop via `elem.drop`.

[MDN InteractiveExample — Wat Demo: elem.drop](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem/drop)

```wat interactive-example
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
    ;; segment data no longer needed
    elem.drop $funcs
  )

  (func (export "accessTable") (param $index i32) (result i32)
    local.get $index
    call_indirect (result i32)
  )
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}")).then((result) => {
  result.instance.exports.init();
  const value = result.instance.exports.accessTable(1);
  console.log(value);
});
```

In the above example, we define a `table`, two functions, and an `elem` called `$funcs` that references the two functions. We then invoke `table.init` to copy the references from the `$funcs` `elem` over to the `table`. With this done, the `elem` is no longer needed, so we call `elem.drop` to free up the memory it was using.

## Syntax

```plain
elem.drop identifier
```

- `elem.drop`
  - : The `elem.drop` instruction type. Must always be included first.
- `identifier`
  - : The identifier for the `elem` you want to drop. This can be one of the following:
    - `name`
      - : An identifying name [set for the `elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) when it was first defined. This must begin with a `$` symbol, for example `$my_elem`.
    - `index`
      - : The elem's index number, for example `0` for the first elem in the wasm module, `1` for the second, etc.

### Type

```plain
[] -> []
```

### Binary encoding

| Instruction | Binary format           | Example text => binary            |
| ----------- | ----------------------- | --------------------------------- |
| `elem.drop` | `0xfc 13:u32 x:elemidx` | `elem.drop 0` => `0xfc 0x0d 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem/drop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Elem/drop)

## See also

- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
- [`elem`](WebAssembly-Reference-Definitions-elem--1ab88fa902.md) definition
- [WebAssembly table instructions](WebAssembly-Reference-Table--f777f59676.md)
