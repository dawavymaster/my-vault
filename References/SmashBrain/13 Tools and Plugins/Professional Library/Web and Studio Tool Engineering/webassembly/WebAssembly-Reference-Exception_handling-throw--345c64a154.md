---
title: 'MDN — throw: Wasm exception handling instruction'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8758f5ce7ee793e6d9fb0670bbf12cab7dc309e8e39e018872d93d91726e1e49
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 269
---

# MDN — throw: Wasm exception handling instruction

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [try...catch](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [WebAssembly exception handling instructions](WebAssembly-Reference-Exception_handling--07fa247445.md) · [throw_ref: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/throw/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/throw/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.throw`

## Reference text

The **`throw`** [exception handling](WebAssembly-Reference-Exception_handling--07fa247445.md) instruction throws an exception of a specified type, as defined by a [tag](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition.

[MDN InteractiveExample — Wat Demo: throw](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw)

```wat interactive-example
(module
  ;; Import the error tag from JS
  (tag $my_error (import "env" "my_error") (param i32))

  (func $might_throw (param $value i32)
    ;; If value is negative, run the if block
    (local.get $value)
    (i32.const 0)
    (i32.lt_s)
    (if
      (then
        ;; Push the error code onto the stack, then throw an exception
        (i32.const 42)        ;; error code payload
        (throw $my_error)     ;; throw with the tag
      )
    )
  )
  (export "might_throw" (func $might_throw))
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
      result.instance.exports.might_throw(-1);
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
throw identifier
```

- `throw`
  - : The `throw` instruction.
- `identifier`
  - : An identifier for the exception tag type to throw. This can be:
    - An identifying name, as defined by the [`identifier`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) of the corresponding tag type.
    - A tag index number — `0` to identify the first specified tag, `1` for the second, etc.

### Type

```plain
[payload1, payload2, payloadN] -> []
```

- `payload` values
  - : The payload values, which typically represents identifying error codes.

The payload values can be retrieved when the exception is caught, either by clauses such as [`catch`](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) and [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md), or in JavaScript via a [`try...catch`](../web-javascript/Web-JavaScript-Reference-Statements-try-catch--146f024942.md) statement.

See the [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition reference page for examples of both.

### Binary encoding

| Instruction | Binary format   | Example text => binary                                 |
| ----------- | --------------- | ------------------------------------------------------ |
| `throw`     | `0x08 x:tagidx` | `(throw $tag (i32.const 42))` => `0x41 0x2a 0x08 0x00` |

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/throw)

## See also

- [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction
- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) instruction
  - [`catch`](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) clause
  - [`catch_all`](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md) clause
  - [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) clause
  - [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clause
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
