---
title: 'MDN — catch: try_table clause'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8040f9a21cf7da21c514194fdaff15b1fe867d8bb4f6467583719caada877f42
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 441
---

# MDN — catch: try_table clause

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [throw_ref: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch_all: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md) · [catch_all_ref: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/try_table/catch/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/try_table/catch/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.try_table.catch`

## Reference text

The **`catch`** clause catches exceptions matching a specified error [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md), pushing the exception payload to the stack.

[MDN InteractiveExample — Wat Demo: catch](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch)

```wat interactive-example
(module
  ;; Import error tag and console.log
  (tag $my_error (import "env" "my_error") (param i32))
  (import "env" "log" (func $log (param i32)))

  (func $try_and_catch (param $value i32)
    (block $handler (result i32)
      ;; In try_table block, catch thrown exception of type $my_error
      (try_table (catch $my_error $handler)
        (call $might_throw (local.get $value))
      )
      (return)
    )
    ;; Log value returned by handler block
    call $log
  )

  ;; Function that throws an error of type $my_error
  ;; when its parameter is less than 0
  (func $might_throw (param $value i32)
    (local.get $value)
    (i32.const 0)
    (i32.lt_s)
    (if
      (then
        ;; Throw exception with payload of 42
        (i32.const 42)
        (throw $my_error)
      )
    )
  )

  (export "try_and_catch" (func $try_and_catch))
)

```

```js interactive-example
// Define error tag in JS
const myErrorTag = new WebAssembly.Tag({ parameters: ["i32"] });

// Import error tag and console.log into the module
const env = {
  my_error: myErrorTag, // import the tag into the module
  log: console.log,
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { env }).then(
  // Negative value causes function to throw
  (result) => result.instance.exports.try_and_catch(-1),
);
```

## Syntax

```plain
catch tag_identifier block_identifier
```

- `catch`
  - : The `catch` clause.
- `tag_identifier`
  - : The identifier for the exception type to catch. This can be:
    - An identifying name, as defined by the [`identifier`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) of the corresponding tag type.
    - A tag index number — `0` to identify the first specified tag, `1` for the second, etc.
- `block_identifier`
  - : The identifier for the [`block`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/block) to branch to when the exception is caught. This can be:
    - An identifying name, as defined by the identifier of the corresponding block.
    - A block index number — `0` to identify the innermost block, `1` for the next innermost, etc.

### Type

```plain
[] -> [payload*]
```

- `payload*`
  - : Zero or more payload values created by the thrown exception, which typically represent identifying error codes.

These values are not pushed onto the stack directly at the site of the `catch` clause, rather they are pushed onto the stack at the site of the block branched to when the exception is thrown.

### Binary encoding

| Clause  | Catch type byte |
| ------- | --------------- |
| `catch` | `0x00`          |

`catch` is not a standalone instruction — instead, it is encoded as a clause within a `try_table` instruction with a byte of `0x00`. A `try_table` with a single `catch` clause:

```wat
(try_table (catch $my_error $handler) ... )
```

would be encoded like this:

```plain
... 0x01 0x00 0x00 0x00 ...
```

## Description

The `catch` clause can be included inside a [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) block to catch exceptions with a specific error [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md). When such an exception is thrown, the code branches to the specified `block`, at which point the exception's payload values are pushed to the stack.

`catch` is useful when you don't need to rethrow an exception, but you do want to report that a specific exception type has been thrown.

The referenced block must declare a result type that matches the exception's payload. In the example shown earlier, the exception type is defined with a single `i32` parameter in its `tag` definition:

```wat
(tag $my_error (import "env" "my_error") (param i32))
```

When the exception is caught, the block branched to specifies the same data type for its `result`:

```wat
(block $handler (result i32)
  ...
)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch)

## See also

- [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction
- [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction
- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) instruction
  - [`catch_all`](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md) clause
  - [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) clause
  - [`catch_all_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_all_ref--b2c5087df7.md) clause
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
