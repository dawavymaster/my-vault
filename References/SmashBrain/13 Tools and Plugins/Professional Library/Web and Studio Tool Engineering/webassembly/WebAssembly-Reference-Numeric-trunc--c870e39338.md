---
title: 'MDN — trunc: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 23311f2c68416308268ad9188902bdec44d9d4ff43bb366a41890b961bf60f0a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 513
---

# MDN — trunc: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [floor: Wasm numeric instruction](WebAssembly-Reference-Numeric-floor--cf4ca132a0.md) · [trunc_f32_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md) · [trunc_f32_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/trunc/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.trunc`

## Reference text

The **`trunc`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _truncate_, is used for getting the value of a floating point number without its fractional part.

`trunc` differs from [**`floor`**](WebAssembly-Reference-Numeric-floor--cf4ca132a0.md) when used on negative numbers — `floor` will round down in those cases while `trunc` will round up.

There are separate truncate instructions that truncate the fractional part of a floating point and convert it to an integer:

- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_s`](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)
- [`trunc_f64_u`](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)

[MDN InteractiveExample — Wat Demo: trunc](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main

    f32.const -2.7 ;; load a number onto the stack
    f32.trunc ;; discard everything after the decimal point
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
value_type.trunc
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `trunc`:
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `f32x4`
      - `f64x2`
- `trunc`
  - : The `trunc` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input] -> [output]
```

- `input`
  - : The input value.
- `output`
  - : The output value, which will be a floating point type.

For a non-SIMD `trunc`, these will be basic numeric values such as `14.3` or `3.0`.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `trunc`, these will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `i32x4 100.5 6.0 7.8 83.1`. Each lane of the output pushed to the stack is equal to the input value's corresponding lane with the fractional part removed.

### Binary encoding

| Instruction   | Binary format  | Example text => binary       |
| ------------- | -------------- | ---------------------------- |
| `f32.trunc`   | `0x8f`         | `f32.trunc` => `0x8f`        |
| `f64.trunc`   | `0x9d`         | `f64.trunc` => `0x9d`        |
| `f32x4.trunc` | `0xfd 105:u32` | `f32x4.trunc` => `0xfd 0x69` |
| `f64x2.trunc` | `0xfd 122:u32` | `f64x2.trunc` => `0xfd 0x7a` |

## Examples

### SIMD `trunc` example

In this example, we demonstrate running `trunc` on a SIMD value and outputting one of the lane values of the result.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_trunc
<p></p>
```

```js live-sample___simd_trunc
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `f64` parameter. We then declare a SIMD `f64x2` value and use `f64x2.trunc` to remove the fractional part of each lane. Finally we extract the value stored in lane `1` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_trunc
(module
  ;; Import output function
  (import "obj" "output" (func $output (param f64)))

  (func $main
    ;; load a SIMD value onto the stack
    v128.const f64x2 3.9 2000.1

    f64x2.trunc ;; truncate each value
    f64x2.extract_lane 1 ;; Extract a value from the result
    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc)

`2000` is output because this is the result of removing the fractional part from lane 1 of the input value (`2000.1`).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/trunc)

## See also

- [`trunc_f32_s`](WebAssembly-Reference-Numeric-trunc_f32_s--7f1ca94a0b.md)
- [`trunc_f32_u`](WebAssembly-Reference-Numeric-trunc_f32_u--507016ba16.md)
- [`trunc_f64_s`](WebAssembly-Reference-Numeric-trunc_f64_s--d42f6754ed.md)
- [`trunc_f64_u`](WebAssembly-Reference-Numeric-trunc_f64_u--9602ff218e.md)
