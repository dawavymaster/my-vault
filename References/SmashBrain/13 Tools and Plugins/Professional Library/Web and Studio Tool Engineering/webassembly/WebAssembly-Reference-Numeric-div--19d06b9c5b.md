---
title: 'MDN — div: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e06366b6a768c99553e635107e3b06b6cdb0ee0e89e2ca673a35263392232a36
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 398
---

# MDN — div: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/div/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/div/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.div`

## Reference text

The **`div`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _division_, is used for dividing one number by another, similar to the **`/`** operator in other languages.

[MDN InteractiveExample — Wat Demo: div](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))
  (func $main
    ;; load `12` and `3` onto the stack
    i32.const 12
    i32.const 3

    i32.div_u ;; divide one number by the other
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
value_type.div
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `div`:
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `f32x4`
      - `f64x2`
- `div`
  - : The `div` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The dividend.
- `input2`
  - : The divisor.
- `output`
  - : The quotient of the two input values.

For a non-SIMD `div`, these will be basic numeric values such as `3` or `3.5`.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `div`, these will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `f32x4 0x9 0xa 0xb 0xc`. Each lane of the output pushed to the stack is the result of the division of the first input's corresponding lane by the second input's corresponding lane.

### Binary encoding

| Instruction | Binary format  | Example text => binary          |
| ----------- | -------------- | ------------------------------- |
| `f32.div`   | `0x95`         | `f32.div` => `0x95`             |
| `f64.div`   | `0xa3`         | `f64.div` => `0xa3`             |
| `f32x4.div` | `0xfd 231:u32` | `f32x4.div` => `0xfd 0xe7 0x01` |
| `f64x2.div` | `0xfd 243:u32` | `f64x2.div` => `0xfd 0xf3 0x01` |

## Examples

### SIMD division

In this example, we demonstrate dividing one SIMD value by another and outputting one of the lane values of the resulting quotient.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_div
<p></p>
```

```js live-sample___simd_div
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `f32` parameter. We then declare two SIMD `f32x4` values, then divide the first by the second using `f32x4.div`. Finally we extract the value stored in lane `3` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_div
(module
  ;; Import output function
  (import "obj" "output" (func $output (param f32)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const f32x4 20 12 15 100
    v128.const f32x4 5 3 3 3

    f32x4.div ;; divide the first value by the second
    f32x4.extract_lane 3 ;; Extract a value from the result

    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div)

The result is `33.3...`, because the value stored in lane `3` of output value is the result of `100 / 3`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/div)
