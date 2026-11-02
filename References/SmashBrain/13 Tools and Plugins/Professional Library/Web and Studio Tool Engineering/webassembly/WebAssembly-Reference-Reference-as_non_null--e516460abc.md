---
title: 'MDN — as_non_null: Wasm reference instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/as_non_null
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f06cc79bc5665bf4499fc1c8cb3b55de7cbe18dd4ba6e97a6eb31746785b3dec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — as_non_null: Wasm reference instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly reference instructions](WebAssembly-Reference-Reference--1bc01482a8.md) · [cast: Wasm reference instruction](WebAssembly-Reference-Reference-cast--8368abd2d0.md) · [is_null: Wasm reference instruction](WebAssembly-Reference-Reference-is_null--3b75461462.md) · [null: Wasm reference instruction](WebAssembly-Reference-Reference-null--569194abb3.md) · [externref: Wasm value type](WebAssembly-Reference-Value_types-externref--5564a9a979.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/as_non_null) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/as_non_null/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/reference/as_non_null/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ref_as_non_null`

## Reference text

The **`ref.as_non_null`** [reference instruction](WebAssembly-Reference-Reference--1bc01482a8.md) converts a nullable reference into a non-nullable one, trapping if the reference is null.

[MDN InteractiveExample — Wat Demo: ref.as_non_null](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/as_non_null)

```wat interactive-example
(module
  (import "console" "log" (func $log (param externref)))
  (global $greeting (import "js" "greeting") externref)

  ;; Only accepts non-null references
  (func $log_non_null (param $value (ref extern))
    (call $log (local.get $value))
  )

  (func $main
    ;; $greeting is nullable, so convert it before passing it on
    (call $log_non_null
      (ref.as_non_null (global.get $greeting))
    )
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), {
  console,
  js: { greeting: "Hello!" },
});
```

## WAT syntax

```plain
ref.as_non_null
```

- `ref.as_non_null`
  - : The `ref.as_non_null` instruction.

### Immediates

None.

### Operand stack

```plain
[input:(ref null heap_type)] -> [output:(ref heap_type)]
```

- `input`
  - : A nullable reference, for example a [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) or an [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md).
- `output`
  - : The same reference, typed as non-nullable.

### Traps

If the operand is a null reference, the instruction traps.

### Binary encoding

| Instruction       | Binary format | Example text => binary      |
| ----------------- | ------------- | --------------------------- |
| `ref.as_non_null` | `0xd4`        | `ref.as_non_null` => `0xd4` |

## Description

The `ref.as_non_null` instruction checks that a reference isn't null and gives it a non-nullable type, such as `(ref extern)` instead of `(ref null extern)`. Use it when you have a nullable reference that you need to pass to a function, store in a local, or return from a function whose type only accepts non-null references. Examples of such nullable references include references to nullable globals, locals, or table elements.

If the reference is null, `ref.as_non_null` traps. When Wasm code is called from JavaScript, a trap is reported as a [`WebAssembly.RuntimeError`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/JavaScript_interface/RuntimeError) exception. In the example above, passing `null` as the `greeting` value would cause instantiation to fail with a `RuntimeError`, because the trap happens in the start function.

To check whether a reference is null without trapping, use [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/as_non_null)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Reference/as_non_null)

## See also

- [`ref.is_null`](WebAssembly-Reference-Reference-is_null--3b75461462.md)
- [`ref.null`](WebAssembly-Reference-Reference-null--569194abb3.md)
- [`ref.cast`](WebAssembly-Reference-Reference-cast--8368abd2d0.md)
