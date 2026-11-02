---
title: 'MDN — ge_s: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a2f8893cafe7033cbaa684f77ef9be40d18f693e9969e051b7fa0b7ccdc14086
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 546
---

# MDN — ge_s: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [ge: Wasm numeric instruction](WebAssembly-Reference-Numeric-ge--e1aef482e1.md) · [ge_u: Wasm numeric instruction](WebAssembly-Reference-Numeric-ge_u--6b2a65e7d7.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ge_s/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/ge_s/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.ge_s`

## Reference text

The **`ge_s`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _greater or equal signed_, checks if a signed integer is greater than or equal to another signed integer.

There are other `ge` instructions available:

- [**`ge_u`**](WebAssembly-Reference-Numeric-ge_u--6b2a65e7d7.md) for comparing unsigned integers.
- [**`ge`**](WebAssembly-Reference-Numeric-ge--e1aef482e1.md) for comparing floating point numbers.

[MDN InteractiveExample — Wat Demo: ge_s](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s)

```wat interactive-example
(module
  (import "env" "log_bool" (func $log_bool (param i32)))
  (func $main
    ;; load 10 and 3 onto the stack
    i32.const 10
    i32.const 3

    i32.ge_s ;; check if 10 is greater than or equal to 3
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
value_type.ge_s
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `ge_s`:
    - `i32`
    - `i64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `i8x16`
      - `i16x8`
      - `i32x4`
      - `i64x2`
- `ge_s`
  - : The `ge_s` instruction. Must always be included after the `value_type` and a period (`.`).

### Type

```plain
[input1, input2] -> [output]
```

- `input1`
  - : The first input value.
- `input2`
  - : The second input value.
- `output`
  - : The output value, which will be an integer type.

For a non-SIMD `ge_s`, the inputs will be basic numeric values such as `3` or `12`. If the first input is greater than or equal to the second input, `1` will be pushed on to the stack as an output, otherwise `0` will be pushed on to the stack.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `ge_s`, the inputs will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `i32x4 2 30 86 120`. Each lane of the output pushed to the stack is a `1` or `0` indicating whether the corresponding lane of the first input value is greater than or equal to the corresponding lane of the second input value.

### Binary encoding

| Instruction  | Binary format  | Example text => binary           |
| ------------ | -------------- | -------------------------------- |
| `i32.ge_s`   | `0x4e`         | `i32.ge_s` => `0x4e`             |
| `i64.ge_s`   | `0x59`         | `i64.ge_s` => `0x59`             |
| `i8x16.ge_s` | `0xfd 43:u32`  | `i8x16.ge_s` => `0xfd 0x2b`      |
| `i16x8.ge_s` | `0xfd 53:u32`  | `i16x8.ge_s` => `0xfd 0x35`      |
| `i32x4.ge_s` | `0xfd 63:u32`  | `i32x4.ge_s` => `0xfd 0x3f`      |
| `i64x2.ge_s` | `0xfd 219:u32` | `i64x2.ge_s` => `0xfd 0xdb 0x01` |

## Examples

### SIMD `ge_s` example

In this example, we demonstrate using `ge_s` to test whether one SIMD lane value is greater than or equal to the same lane value in another SIMD value.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_ge_s
<p></p>
```

```js live-sample___simd_ge_s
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `i32` parameter. We then declare two SIMD `i32x4` values, then check whether the first one's lane values are greater than or equal to the second using `i32x4.ge_s`. Finally we extract the value stored in lane `3` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_ge_s
(module
  ;; Import output function
  (import "obj" "output" (func $output (param i32)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const i32x4 20 12 15 102
    v128.const i32x4 20 12 15 100

    ;; check whether the first value is greater than or equal to the second
    i32x4.ge_s
    i32x4.extract_lane 3 ;; Extract a value from the result

    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s)

The result is `1` because the value stored in lane `3` of the first input value is greater than or equal to the value stored in lane `3` of the second input value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/ge_s)

## See also

- [`ge`](WebAssembly-Reference-Numeric-ge--e1aef482e1.md)
- [`ge_u`](WebAssembly-Reference-Numeric-ge_u--6b2a65e7d7.md)
