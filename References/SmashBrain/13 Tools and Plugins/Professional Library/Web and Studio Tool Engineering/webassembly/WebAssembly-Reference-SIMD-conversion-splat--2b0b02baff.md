---
title: 'MDN — splat: Wasm SIMD conversion instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/splat
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 56818db192411c446447a4b4b7e42f6f97b28e7c865d043c3bc40c33ccd3713b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 181
---

# MDN — splat: Wasm SIMD conversion instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly SIMD conversion instructions](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/splat) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/splat/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/simd/conversion/splat/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.splat`

## Reference text

The **`splat`** [SIMD conversion instruction](WebAssembly-Reference-SIMD-conversion--c748dd9087.md) copies the same value to all lanes of a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretation.

[MDN InteractiveExample — Wat Demo: splat](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/splat)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main
    (local $s v128)
    f32.const 16.2
    f32x4.splat
    local.set $s

    local.get $s
    f32x4.extract_lane 0
    call $log ;; log the result

    local.get $s
    f32x4.extract_lane 1
    call $log ;; log the result

    local.get $s
    f32x4.extract_lane 2
    call $log ;; log the result

    local.get $s
    f32x4.extract_lane 3
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { console });
```

## Syntax

```plain
value_type.splat
```

- `value_type`
  - : The type of value the instruction is being run on. The following [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations support `splat`:
    - `i8x16`
    - `i16x8`
    - `i32x4`
    - `i64x2`
    - `f32x4`
    - `f64x2`
- `splat`
  - : The `splat` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input, value] -> [output]
```

- `input`
  - : The input `v128` value interpretation.
- `value`
  - : The value you want to copy to all lanes of the `v128`.
- `output`
  - : The resulting `v128` value interpretation after all lanes of the input value have been set to the `value`.

### Binary encoding

| Instruction   | Binary format | Example text => binary       |
| ------------- | ------------- | ---------------------------- |
| `i8x16.splat` | `0xfd 15:u32` | `i8x16.splat` => `0xfd 0x0f` |
| `i16x8.splat` | `0xfd 16:u32` | `i16x8.splat` => `0xfd 0x10` |
| `i32x4.splat` | `0xfd 17:u32` | `i32x4.splat` => `0xfd 0x11` |
| `i64x2.splat` | `0xfd 18:u32` | `i64x2.splat` => `0xfd 0x12` |
| `f32x4.splat` | `0xfd 19:u32` | `f32x4.splat` => `0xfd 0x13` |
| `f64x2.splat` | `0xfd 20:u32` | `f64x2.splat` => `0xfd 0x14` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/splat)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD/conversion/splat)
