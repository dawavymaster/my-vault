---
title: 'MDN — min: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bd9daba8edd6b50070687180c814159c3c45001274db3e4919ea3af84f6b16f4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 474
---

# MDN — min: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [min_s: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-min_s--16a2097038.md) · [min_u: Wasm SIMD arithmetic instruction](WebAssembly-Reference-SIMD-arithmetic-min_u--b7d4689837.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/min/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/min/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.min`

## Reference text

The **`min`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md) is used for getting the lower of two numbers.

[MDN InteractiveExample — Wat Demo: min](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min)

```wat interactive-example
(module
  (import "console" "log" (func $log (param f32)))
  (func $main
    ;; load 10 and 2 onto the stack
    f32.const 10
    f32.const 2

    f32.min ;; calculate the lower number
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
value_type.min
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `min`:
    - `f32`
    - `f64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `f32x4`
      - `f64x2`
- `min`
  - : The `min` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : The output value.

For a non-SIMD `min`, the inputs will be basic numeric values such as `3.0` or `3.5`, and the `output` will be the smaller of `input1` and `input2`.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `min`, the inputs will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `f32x4 2.0 30 86.9 120`. Each lane of the output pushed to the stack is the smaller of the corresponding lanes in the input values.

### Binary encoding

| Instruction | Binary format  | Example text => binary          |
| ----------- | -------------- | ------------------------------- |
| `f32.min`   | `0x96`         | `f32.min` => `0x96`             |
| `f64.min`   | `0xa4`         | `f64.min` => `0xa4`             |
| `f32x4.min` | `0xfd 232:u32` | `f32x4.min` => `0xfd 0xe8 0x01` |
| `f64x2.min` | `0xfd 244:u32` | `f64x2.min` => `0xfd 0xf4 0x01` |

## Examples

### SIMD `min` example

In this example, we demonstrate using `min` to return the smaller value of the same lane index from two SIMD values.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_min
<p></p>
```

```js live-sample___simd_min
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `f32` parameter. We then declare two SIMD `f32x4` values, then use `f32x4.min` to return a new `f32x4` value that contains the lower lane value out of the two inputs in each case. Finally we extract the value stored in lane `3` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_min
(module
  ;; Import output function
  (import "obj" "output" (func $output (param f32)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const f32x4 20 0 1015 1000
    v128.const f32x4 4 38 15 108

    ;; Return a new f32x4 containing the highest lane value in each case
    f32x4.min
    f32x4.extract_lane 3 ;; Extract a value from the result

    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min)

The result is `108`. This is because the value stored in lane `3` of the first input value is `1000`, and the value stored in lane `3` of the second input value is `108`. Since `108` is less than `1000`, the new `f32x4` value outputted by the `f32x4.min` instruction has `108` set in lane `3`, which we then extract and output to the DOM.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/min)

## See also

- [`min_s`](WebAssembly-Reference-SIMD-arithmetic-min_s--16a2097038.md)
- [`min_u`](WebAssembly-Reference-SIMD-arithmetic-min_u--b7d4689837.md)
