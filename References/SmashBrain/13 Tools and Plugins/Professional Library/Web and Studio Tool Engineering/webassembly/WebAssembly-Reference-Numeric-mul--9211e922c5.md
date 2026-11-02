---
title: 'MDN — mul: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 0fc2e9e3530d03c7db9d915858e3387a7ee17fbc34adf0271c081ce50c0d6357
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 442
---

# MDN — mul: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extract_lane_s: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane_s--cff1420e18.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/mul/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/mul/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.mul`

## Reference text

The **`mul`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _multiplication_, is used for multiplying one number by another number, similar to the **`*`** operator in other languages.

[MDN InteractiveExample — Wat Demo: mul](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    ;; load `10` and `3` onto the stack
    i32.const 10
    i32.const 3

    i32.mul ;; multiply one number by the other
    call $log ;; log the result
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
await WebAssembly.instantiateStreaming(fetch(url), { console });
```

## Syntax

```plain
value_type.mul
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `mul`:
    - `i32`
    - `i64`
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `i16x8`
      - `i32x4`
      - `i64x2`
      - `f32x4`
      - `f64x2`
- `mul`
  - : The `mul` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : The product of the two input values.

For a non-SIMD `mul`, these will be basic numeric values such as `3` or `3.5`.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `mul`, these will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `f32x4 0x9 0xa 0xb 0xc`. Each lane of the output pushed to the stack is the product of the two inputs' corresponding lane values being multiplied together.

### Binary encoding

| Instruction | Binary format  | Example text => binary          |
| ----------- | -------------- | ------------------------------- |
| `i32.mul`   | `0x6c`         | `i32.mul` => `0x6c`             |
| `i64.mul`   | `0x7e`         | `i64.mul` => `0x7e`             |
| `f32.mul`   | `0x94`         | `f32.mul` => `0x94`             |
| `f64.mul`   | `0xa2`         | `f64.mul` => `0xa2`             |
| `i16x8.mul` | `0xfd 149:u32` | `i16x8.mul` => `0xfd 0x95 0x01` |
| `i32x4.mul` | `0xfd 181:u32` | `i32x4.mul` => `0xfd 0xb5 0x01` |
| `i64x2.mul` | `0xfd 213:u32` | `i64x2.mul` => `0xfd 0xd5 0x01` |
| `f32x4.mul` | `0xfd 230:u32` | `f32x4.mul` => `0xfd 0xe6 0x01` |
| `f64x2.mul` | `0xfd 242:u32` | `f64x2.mul` => `0xfd 0xf2 0x01` |

## Examples

### SIMD multiplication

In this example, we demonstrate multiplying one SIMD value by another and outputting one of the lane values of the resulting product.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_mul
<p></p>
```

```js live-sample___simd_mul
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `i32` parameter. We then declare two SIMD `i16x8` values, then multiply the first by the second using `i16x8.mul`. Finally we extract the value stored in lane `7` of the output value using the [`extract_lane_s`](WebAssembly-Reference-SIMD-extract-extract_lane_s--cff1420e18.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_mul
(module
  ;; Import output function
  (import "obj" "output" (func $output (param i32)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const i16x8 20 12 15 2 400 2 1 12
    v128.const i16x8 18 34 3 5 9 20 21 9

    i16x8.mul ;; multiply the two values
    i16x8.extract_lane_s 7 ;; Extract a value from the result

    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul)

The result is `108`, because the value stored in lane `3` of output value is the result of `12 * 9`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/mul)
