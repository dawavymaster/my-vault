---
title: 'MDN — ne: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b53f0c337a588d7c1c3666e608ea0e75d69ccd22ac8297a08ce91e1a95bb9a96
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 470
---

# MDN — ne: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ne/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ne/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ne`

## Reference text

The **`ne`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _not equal_, checks if two numbers are not equal.

[MDN InteractiveExample — Wat Demo: ne](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne)

```wat interactive-example
(module
  (import "env" "log_bool" (func $log_bool (param i32)))
  (func $main
    ;; load `10` and `2` onto the stack
    i32.const 10
    i32.const 2

    i32.ne ;; check if `10` is not equal to `2`
    call $log_bool ;; log the result
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";

function log_bool(value) {
  console.log(Boolean(value));
  // Expected output: true
}

await WebAssembly.instantiateStreaming(fetch(url), {
  env: { log_bool },
});
```

## Syntax

```plain
value_type.ne
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `ne`:
    - `i32`
    - `i64`
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `i8x16`
      - `i16x8`
      - `i32x4`
      - `i64x2`
      - `f32x4`
      - `f64x2`
- `ne`
  - : The `ne` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : A value indicating whether the two input values are not equal.

For a non-SIMD `ne`, the input values will be basic numeric values such as `3` or `3.5`. If the two input values are not equal, `1` will be pushed on to the stack as an output, otherwise `0` will be pushed on to the stack.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `ne`, the input values will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `f32x4 0x9 0xa 0xb 0xc`. Each lane of the output pushed to the stack is a `1` or `0` indicating whether the corresponding lanes of the two input values are not equal.

### Binary encoding

| Instruction | Binary format  | Example text => binary         |
| ----------- | -------------- | ------------------------------ |
| `i32.ne`    | `0x47`         | `i32.ne` => `0x47`             |
| `i64.ne`    | `0x52`         | `i64.ne` => `0x52`             |
| `f32.ne`    | `0x5c`         | `f32.ne` => `0x5c`             |
| `f64.ne`    | `0x62`         | `f64.ne` => `0x62`             |
| `i8x16.ne`  | `0xfd 36:u32`  | `i8x16.ne` => `0xfd 0x24`      |
| `i16x8.ne`  | `0xfd 46:u32`  | `i16x8.ne` => `0xfd 0x2e`      |
| `i32x4.ne`  | `0xfd 56:u32`  | `i32x4.ne` => `0xfd 0x38`      |
| `i64x2.ne`  | `0xfd 215:u32` | `i64x2.ne` => `0xfd 0xd7 0x01` |
| `f32x4.ne`  | `0xfd 66:u32`  | `f32x4.ne` => `0xfd 0x42`      |
| `f64x2.ne`  | `0xfd 72:u32`  | `f64x2.ne` => `0xfd 0x48`      |

## Examples

### SIMD non-equality testing

In this example, we demonstrate checking two SIMD values for non-equality.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_ne
<p></p>
```

```js live-sample___simd_ne
const outputElem = document.querySelector("p");

const obj = {
  output(val) {
    outputElem.textContent += val;
  },
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), {
  obj,
});
```

#### Wasm

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `f64` parameter. We then declare two SIMD `f64x2` values and use `f64x2.ne` to check whether they are equal. Finally we extract the value stored in lane `1` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_ne
(module
  ;; Import output function
  (import "obj" "output" (func $output (param i64)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const i64x2 20 12
    v128.const i64x2 20 400000

    i64x2.ne ;; check non-equality
    i64x2.extract_lane 1 ;; Extract a value from the result
    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne)

`1` is output because the values in lane `1` of the two input values are not equal.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ne)
