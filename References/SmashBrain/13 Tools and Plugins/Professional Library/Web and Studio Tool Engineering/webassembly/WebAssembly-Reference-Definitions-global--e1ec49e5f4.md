---
title: 'MDN — global: Wasm definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/global
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2ba7cb1abc46cf891c52c3cc59d8d242391652c9029d75cef1c6f8b0bfea973c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 432
---

# MDN — global: Wasm definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WebAssembly definitions](WebAssembly-Reference-Definitions--a53468ddeb.md) · [WebAssembly.Global](WebAssembly-Reference-JavaScript_interface-Global--193c9e0c52.md) · [WebAssembly.Global() constructor](WebAssembly-Reference-JavaScript_interface-Global-Global--600111ddd2.md) · [externref: Wasm value type](WebAssembly-Reference-Value_types-externref--5564a9a979.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md) · [v128: Wasm value type](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/global) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/global/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/global/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.global`

## Reference text

The **`global`** [definition](WebAssembly-Reference-Definitions--a53468ddeb.md) declares a new global variable.

[MDN InteractiveExample — Wat Demo: global](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/global)

```wat interactive-example
(module
  (import "console" "log" (func $log (param i32)))

  ;; Import a global variable from js
  (import "env" "from_js" (global $from_js i32))

  ;; Create a global variable
  (global $from_wasm (mut i32) (i32.const 10))

  (func $main
    ;; Set $from_wasm to a different value
    i32.const 20
    global.set $from_wasm

    ;; Load both global variables onto the stack
    global.get $from_js
    global.get $from_wasm

    i32.add ;; Add up both globals
    call $log ;; Log the result
  )
  (start $main)
)
```

```js interactive-example
const url = "{%wasm-url%}";
const from_js = new WebAssembly.Global({ value: "i32", mutable: false }, 5);
await WebAssembly.instantiateStreaming(fetch(url), {
  console,
  env: { from_js },
});
```

## Syntax

```plain
global identifier type initial_value
```

- `global`
  - : The `global` definition type. Must always be included first.
- `identifier` *[optional]*
  - : An identifying name for the global. This must begin with a `$` symbol, for example `$my_global`.
- `type`
  - : The type of global to create. This consists of a `data_type`, optionally preceded by the `mut` keyword:
    - `mut` *[optional]*
      - : The `mut` flag. If included, the global is mutable — it can be set to a different value after initialization via the [`global.set`](WebAssembly-Reference-Variables-global-set--c029b0168d.md) instruction.
    - `data_type`
      - : The data type of the global. This can be one of the following:
        - `i32`
        - `i64`
        - `f32`
        - `f64`
        - [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md)
        - [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md)
        - [`externref`](WebAssembly-Reference-Value_types-externref--5564a9a979.md)
        - Other reference types such as structs (for example, `structref`), exceptions (for example, `exnref`), `i31` (`i31ref`), etc.
- `initial_value`
  - : The initializer for the new global. Its value can be:
    - A literal value, for example `i32.const 0`.
    - A [`global.get`](WebAssembly-Reference-Variables-global-get--9b0b94d09e.md) of another global.
    - Any other [constant expression](https://webassembly.github.io/spec/core/valid/instructions.html#valid-constant).

    The `initial_value` type must be the same as the declared [`type`](#type).

## Description

The WebAssembly `global` definition enables globally-scoped variables to be defined inside a Wasm module. Global variables can be:

- Retrieved via [`global.get`](WebAssembly-Reference-Variables-global-get--9b0b94d09e.md) and used from anywhere inside the module.
- Mutated via [`global.set`](WebAssembly-Reference-Variables-global-set--c029b0168d.md), provided the [`mut`](#mut) flag was included when the global was declared. Attempting to mutate a non-mutable variable results in a validation error.
- Exported to pass them into JavaScript. For example:

  ```wat
  (global $my_global (mut i32) (i32.const 0))
  (export "my_global" (global $my_global))
  ```

> [!NOTE]
> If a global contains a [`v128`](WebAssembly-Reference-Value_types-v128--a2cb69c576.md) (SIMD) or exception (`exnref`) type, you can export it, but attempting to read the global's value via JavaScript will result in a `TypeError`.

### Creating globals from JavaScript

It is also possible to create a Wasm global from within the JavaScript host using the [`WebAssembly.Global()`](WebAssembly-Reference-JavaScript_interface-Global-Global--600111ddd2.md) constructor then importing it into the module.

For example:

```js
const myGlobal = new WebAssembly.Global({ value: "i32", mutable: true }, 0);

const { instance } = await WebAssembly.instantiateStreaming(
  fetch("example.com/module"),
  {
    env: { myGlobal },
  },
);
```

### Sharing globals between modules

It is possible to share globals declared inside Wasm modules, or inside the JavaScript host, between multiple modules.

For example, the state of the global created below is shared between two different modules:

```js
const shared = new WebAssembly.Global({ value: "i32", mutable: true }, 0);

const modA = await instantiate(bytesA, { env: { shared } });
const modB = await instantiate(bytesB, { env: { shared } });
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/global)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/global)

## See also

- [`global.get`](WebAssembly-Reference-Variables-global-get--9b0b94d09e.md)
- [`global.set`](WebAssembly-Reference-Variables-global-set--c029b0168d.md)
- [`WebAssembly.Global`](WebAssembly-Reference-JavaScript_interface-Global--193c9e0c52.md) JavaScript interface
