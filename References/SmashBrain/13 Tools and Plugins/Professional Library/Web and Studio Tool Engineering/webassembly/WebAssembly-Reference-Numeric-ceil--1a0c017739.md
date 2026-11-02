---
title: 'MDN — ceil: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cadc73c56ad30bf742404e3a27f765295d2dad366a31ae8c96ccee471f14edb7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 389
---

# MDN — ceil: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ceil/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ceil/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ceil`

## Reference text

The **`ceil`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) is used for getting the value of a number rounded up to the next integer.

[MDN InteractiveExample — Wat Demo: ceil](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main

    f32.const 2.7 ;; load a number onto the stack
    f32.ceil ;; round up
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
value_type.ceil
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `ceil`:
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `f32x4`
      - `f64x2`
- `ceil`
  - : The `ceil` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input value.
- `output`
  - : The output value.

For a non-SIMD `ceil`, these will be basic numeric values such as `14.3` or `3.0`.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `ceil`, these will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `f32x4 1.9 2.5 0.5 12.1`. Each lane of the output pushed to the stack is the rounded up value of the corresponding lane in the input.

### Binary encoding

| Instruction  | Binary format  | Example text => binary      |
| ------------ | -------------- | --------------------------- |
| `f32.ceil`   | `0x8d`         | `f32.ceil` => `0x8d`        |
| `f64.ceil`   | `0x9b`         | `f64.ceil` => `0x9b`        |
| `f32x4.ceil` | `0xfd 103:u32` | `f32x4.ceil` => `0xfd 0x67` |
| `f64x2.ceil` | `0xfd 116:u32` | `f64x2.ceil` => `0xfd 0x74` |

## Examples

### SIMD `ceil` example

In this example, we demonstrate running `ceil` on a SIMD value and outputting one of the lane values of the result.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_ceil
<p></p>
```

```js live-sample___simd_ceil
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `f64` parameter. We then declare a SIMD `f64x2` value and use `f64x2.ceil` to round each lane up to the nearest integer. Finally we extract the value stored in lane `1` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_ceil
(module
  ;; Import output function
  (import "obj" "output" (func $output (param f64)))

  (func $main
    ;; load a SIMD value onto the stack
    v128.const f64x2 3.9 2000.1

    f64x2.ceil ;; round up each value
    f64x2.extract_lane 1 ;; Extract a value from the result
    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil)

`2001` is output because this is the result of rounding up lane 1 of the input value (`2000.1`) to the nearest integer.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ceil)
