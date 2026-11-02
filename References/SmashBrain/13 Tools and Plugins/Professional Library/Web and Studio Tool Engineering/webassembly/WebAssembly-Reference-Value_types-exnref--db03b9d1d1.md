---
title: 'MDN — exnref: Wasm value type'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/exnref
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ab405a10e00d4e68d81ec88564e2ecd7ace01182f77f5f4e5293967f635085cc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 197
---

# MDN — exnref: Wasm value type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [throw_ref: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch_all_ref: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) · [catch_ref: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) · [WebAssembly.Exception](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/exnref) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/exnref/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/value_types/exnref/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.types.exnref`

## Reference text

The **`exnref`** value type represents a thrown exception in a Wasm module, allowing it to be rethrown.

[MDN InteractiveExample — Wat Demo: exnref](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/exnref)

```wat interactive-example
(module
  ;; Import error tag
  (tag $my_error (import "env" "my_error") (param i32))

  (func $try_and_rethrow (param $value i32)
    ;; Define a variable to store an exnref
    (local $err exnref)

    (block $handler (result i32 exnref)
      (try_table (catch_ref $my_error $handler)
        (call $might_throw (local.get $value))
      )
      (return)
    )

    ;; catch_ref returns error value and exnref
    ;; Stack is now: i32, exnref (exnref on top)
    (local.set $err)      ;; pop exnref
    (drop)                ;; drop the i32 payload
    (local.get $err)      ;; push exnref back
    (throw_ref)
  )

  ;; Function that throws an error of type $my_error
  ;; when its parameter is less than 0
  (func $might_throw (param $value i32)
    (local.get $value)
    (i32.const 0)
    (i32.lt_s)
    (if
      (then
        (i32.const 42)
        (throw $my_error)
      )
    )
  )

  (export "try_and_rethrow" (func $try_and_rethrow))
)
```

```js interactive-example
// Define error tag in JS
const myErrorTag = new WebAssembly.Tag({ parameters: ["i32"] });

// Import the tag into the module
const env = {
  my_error: myErrorTag,
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { env }).then(
  (result) => {
    try {
      // Negative value causes function to throw
      result.instance.exports.try_and_rethrow(-1);
    } catch (e) {
      if (e instanceof WebAssembly.Exception && e.is(myErrorTag)) {
        // 0 is the first payload value, which is equal to 42
        const errorCode = e.getArg(myErrorTag, 0);
        console.log("Error code:", errorCode);
      } else {
        // Throw other errors
        throw e;
      }
    }
  },
);
```

## Syntax

```wat
;; Define variable to hold exnref
(local $err exnref)
```

## Description

The `exnref` type represents a thrown exception in a Wasm module. This value type is returned by the [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) and [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clauses, providing a reference to the exception that was just thrown, and allowing it to be rethrown if required using the [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction.

The [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) JavaScript interface represents a Wasm exception in the JavaScript host.

> [!NOTE]
> You cannot call a Wasm function from JavaScript that has an `exnref` value as a parameter or result. Trying to do so will result in an error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/exnref)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Value_types/exnref)

## See also

- [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction
- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) instruction
  - [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) clause
  - [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clause
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
- [`WebAssembly.Exception`](WebAssembly-Reference-JavaScript_interface-Exception--44ac48e5c7.md) JavaScript interface
