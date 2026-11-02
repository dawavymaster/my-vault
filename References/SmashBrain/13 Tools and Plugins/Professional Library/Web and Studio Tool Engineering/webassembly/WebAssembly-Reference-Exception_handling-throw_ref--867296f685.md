---
title: 'MDN — throw_ref: Wasm exception handling instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw_ref
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d452033d7063b95649934aa3334de66fe0e257c7c4245f7591bf7f2db0a83859
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 222
---

# MDN — throw_ref: Wasm exception handling instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [WebAssembly exception handling instructions](WebAssembly-Reference-Exception_handling--07fa247445.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) · [catch_all: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw_ref) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/throw_ref/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/throw_ref/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.throw_ref`

## Reference text

The **`throw_ref`** [exception handling](WebAssembly-Reference-Exception_handling--07fa247445.md) instruction rethrows a previously-thrown exception represented by an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value.

[MDN InteractiveExample — Wat Demo: throw_ref](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw_ref)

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

```plain
throw_ref
```

- `throw_ref`
  - : The `throw_ref` instruction.

### Type

```plain
[exception] -> []
```

- `exception`
  - : The exception to rethrow, which must be an `exnref` value.

### Binary encoding

| Instruction | Binary format | Example text => binary |
| ----------- | ------------- | ---------------------- |
| `throw_ref` | `0x0a`        | `throw_ref` => `0x0a`  |

## Description

A `throw_ref` instruction can be used to rethrow a previously-thrown exception, as represented by an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value. Values of type `exnref` are pushed onto the stack by [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) and [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clauses.

Generally, rethrowing exceptions is useful because you might want to perform an action such as cleanup or logging but then still let users know that an error occurred.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw_ref)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw_ref)

## See also

- [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction
- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) instruction
  - [`catch`](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) clause
  - [`catch_all`](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md) clause
  - [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) clause
  - [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clause
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
