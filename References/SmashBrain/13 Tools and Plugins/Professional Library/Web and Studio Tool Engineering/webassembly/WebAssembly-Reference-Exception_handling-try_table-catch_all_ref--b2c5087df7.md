---
title: 'MDN — catch_all_ref: try_table clause'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch_all_ref
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e01602e98c8d7c9d00dfbcb24e5adea925dc148d787c5f7e1d658f54e21ab812
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 411
---

# MDN — catch_all_ref: try_table clause

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [tag: Wasm definition](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) · [throw: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) · [throw_ref: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) · [try_table: Wasm exception handling instruction](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) · [catch: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) · [catch_all: try_table clause](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch_all_ref) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/try_table/catch_all_ref/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/exception_handling/try_table/catch_all_ref/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.instructions.try_table.catch_all_ref`

## Reference text

The **`catch_all_ref`** clause catches any exception and pushes an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value representing the exception to the stack.

[MDN InteractiveExample — Wat Demo: catch_all_ref](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch_all_ref)

```wat interactive-example
(module
  ;; Import the error tag and the log function
  (tag $my_error (import "env" "my_error") (param i32))
  (import "env" "log" (func $log))

  (func $try_and_catch (param $value i32)
    ;; Define a variable to store an exnref
    (local $err exnref)
    ;; catch_all_ref catches any exception thrown and pushes an exnref
    (block $handler (result exnref)
      (try_table (catch_all_ref $handler)
        (call $might_throw (local.get $value))
      )
      (return)
    )
    ;; Save exnref before calling log to notify user
    ;; that exception has been thrown
    (local.set $err)
    (call $log)
    ;; Restore exnref
    (local.get $err)
    ;; rethrow original exception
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
  (export "try_and_catch" (func $try_and_catch))
)
```

```js interactive-example
// Define error tag in JS
const myErrorTag = new WebAssembly.Tag({ parameters: ["i32"] });

// Import the tag and the log function into the module
const env = {
  my_error: myErrorTag,
  log() {
    console.log("An error was caught!");
  },
};

WebAssembly.instantiateStreaming(fetch("{%wasm-url%}"), { env }).then(
  // Negative value causes function to throw
  (result) => result.instance.exports.try_and_catch(-1),
);
```

## Syntax

```plain
catch_all_ref block_identifier
```

- `catch_all_ref`
  - : The `catch_all_ref` clause.
- `block_identifier`
  - : The identifier for the [`block`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/block) to branch to when the exception is caught. This can be:
    - An identifying name, as defined by the identifier of the corresponding block.
    - A block index number — `0` to identify the innermost block, `1` for the next innermost, etc.

### Type

```plain
[] -> [exception_ref]
```

- `exception_ref`
  - : An [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value representing the thrown exception.

This value is not pushed onto the stack directly at the site of the `catch_all_ref` clause, rather it is pushed onto the stack at the site of the block branched to when the exception is thrown.

### Binary encoding

| Clause          | catch_all_ref type byte |
| --------------- | ----------------------- |
| `catch_all_ref` | `0x03`                  |

`catch_all_ref` is not a standalone instruction — instead, it is encoded as a clause within a `try_table` instruction with a byte of `0x03`. A `try_table` with a single `catch_all_ref` clause:

```wat
(try_table (catch_all_ref $handler) ... )
```

would be encoded like this:

```plain
... 0x01 0x03 0x00 ...
```

## Description

The `catch_all_ref` clause can be included inside a [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) block to catch any thrown exceptions. When an exception is thrown, the code branches to the specified `block`, at which point an [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) value representing the thrown exception is pushed to the stack.

The exception can then be rethrown using a [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction.

`catch_all_ref` is useful when you want to report that some kind of exception has been thrown, but you also want to rethrow the exception. You might for example want to perform an action such as cleanup or logging but then still let users know that an error occurred.

The referenced block must declare a result type that matches the pushed `exnref`. In the example shown earlier, the block branched to when the exception is caught specifies an `exnref` type in its `result`:

```wat
(block $handler (result exnref)
  ...
)
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch_all_ref)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Exception_handling/try_table/catch_all_ref)

## See also

- [`throw`](WebAssembly-Reference-Exception_handling-throw--345c64a154.md) instruction
- [`throw_ref`](WebAssembly-Reference-Exception_handling-throw_ref--867296f685.md) instruction
- [`try_table`](WebAssembly-Reference-Exception_handling-try_table--8a2586ee3a.md) instruction
  - [`catch`](WebAssembly-Reference-Exception_handling-try_table-catch--84ad615503.md) clause
  - [`catch_all`](WebAssembly-Reference-Exception_handling-try_table-catch_all--4729751363.md) clause
  - [`catch_ref`](WebAssembly-Reference-Exception_handling-try_table-catch_ref--96ca3028b9.md) clause
- [`exnref`](WebAssembly-Reference-Value_types-exnref--db03b9d1d1.md) type
- [`tag`](WebAssembly-Reference-Definitions-tag--66a1d2a3e7.md) definition
