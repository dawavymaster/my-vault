---
title: 'MDN — le_u: Wasm numeric instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f169934ded90756b7fb44b588ca3bdd4a84a8c9e05add717dab544b9a340af7c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 533
---

# MDN — le_u: Wasm numeric instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) · [WebAssembly.instantiateStreaming()](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) · [WebAssembly numeric instructions](WebAssembly-Reference-Numeric--db50c885b9.md) · [le: Wasm numeric instruction](WebAssembly-Reference-Numeric-le--e948602d1f.md) · [le_s: Wasm numeric instruction](WebAssembly-Reference-Numeric-le_s--cc07048c7c.md) · [extract_lane: Wasm SIMD extract instruction](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/le_u/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/numeric/le_u/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.le_u`

## Reference text

The **`le_u`** [numeric instruction](WebAssembly-Reference-Numeric--db50c885b9.md), short for _less or equal unsigned_, checks if an unsigned integer is less than or equal to another unsigned integer.

There are other `le` instructions available:

- [**`le_s`**](WebAssembly-Reference-Numeric-le_s--cc07048c7c.md) for comparing signed integers.
- [**`le`**](WebAssembly-Reference-Numeric-le--e948602d1f.md) for comparing floating point numbers.

[MDN InteractiveExample — Wat Demo: le_u](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u)

```wat interactive-example
(module
  (import "env" "log_bool" (func $log_bool (param i32)))
  (func $main
    ;; load 10 and 3 onto the stack
    i32.const 10
    i32.const 3

    i32.le_u ;; check if 10 is less than or equal to 3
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
value_type.le_u
```

- `value_type`
  - : The type of value the instruction is being run on. The following types support `le_u`:
    - `i32`
    - `i64`
    - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) interpretations:
      - `i8x16`
      - `i16x8`
      - `i32x4`
- `le_u`
  - : The `le_u` instruction. Must always be included after the `value_type` and a period (`.`).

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

For a non-SIMD `le_u`, the inputs will be basic numeric values such as `3` or `12`. If the first input is less than or equal to the second input, `1` will be pushed on to the stack, otherwise `0` will be pushed on to the stack.

For a [SIMD](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/SIMD) `le_u`, the inputs will be [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) value interpretations, for example `i32x4 2 30 86 120`. Each lane of the output pushed to the stack is a `1` or `0` indicating whether the corresponding lane of the first input value is less than or equal to the corresponding lane of the second input value.

### Binary encoding

| Instruction  | Binary format | Example text => binary      |
| ------------ | ------------- | --------------------------- |
| `i32.le_u`   | `0x4d`        | `i32.le_u` => `0x4d`        |
| `i64.le_u`   | `0x58`        | `i64.le_u` => `0x58`        |
| `i8x16.le_u` | `0xfd 42:u32` | `i8x16.le_u` => `0xfd 0x2a` |
| `i16x8.le_u` | `0xfd 52:u32` | `i16x8.le_u` => `0xfd 0x34` |
| `i32x4.le_u` | `0xfd 62:u32` | `i32x4.le_u` => `0xfd 0x3e` |

## Examples

### SIMD `le_u` example

In this example, we demonstrate using `le_u` to test whether one SIMD lane value is less than or equal to the same lane value in another SIMD value.

#### JavaScript

In our script, we grab a reference to a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element that we will output our result to, then define an object for import into Wasm containing a single function that writes a value to the output `<p>`. We then compile and instantiate our Wasm module using the [`WebAssembly.instantiateStreaming()`](WebAssembly-Reference-JavaScript_interface-instantiateStreaming_s--e77e62cbb4.md) method, importing the object in the process.

```html hidden live-sample___simd_le_u
<p></p>
```

```js live-sample___simd_le_u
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

In our Wasm module, we first import the JavaScript `output()` function, making sure to declare that it has an `i32` parameter. We then declare two SIMD `i32x4` values, then check whether the first one's lane values are less than or equal to the second using `i32x4.le_u`. Finally we extract the value stored in lane `3` of the output value using the [`extract_lane`](WebAssembly-Reference-SIMD-extract-extract_lane--bf1e483ddc.md) instruction, and output it to the DOM by calling the imported `output()` function.

```wat live-sample___simd_le_u
(module
  ;; Import output function
  (import "obj" "output" (func $output (param i32)))

  (func $main
    ;; load two SIMD values onto the stack
    v128.const i32x4 20 12 15 102
    v128.const i32x4 20 12 15 100

    ;; check whether the first value is less than or equal to the second
    i32x4.le_u
    i32x4.extract_lane 3 ;; Extract a value from the result

    call $output
  )

  (start $main)
)
```

#### Result

The output is as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u)

The result is `0` because the value stored in lane `3` of the first input value is not less than or equal to the value stored in lane `3` of the second input value.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Numeric/le_u)

## See also

- [`le`](WebAssembly-Reference-Numeric-le--e948602d1f.md)
- [`le_s`](WebAssembly-Reference-Numeric-le_s--cc07048c7c.md)
