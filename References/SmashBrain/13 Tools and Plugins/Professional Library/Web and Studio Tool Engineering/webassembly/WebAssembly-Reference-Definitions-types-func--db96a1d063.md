---
title: 'MDN — func: Wasm type definition'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/types/func
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7e1441f2631377fd92d7555e26053ec30b8ea6084f107e0675d01fdd3413de84
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 327
---

# MDN — func: Wasm type definition

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Understanding WebAssembly text format](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md) · [WebAssembly control flow instructions](WebAssembly-Reference-Control_flow--b213bc2c22.md) · [table: Wasm definition](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) · [WebAssembly value types](WebAssembly-Reference-Value_types--6997daaadf.md) · [funcref: Wasm value type](WebAssembly-Reference-Value_types-funcref--334a525042.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/types/func) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/types/func/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/definitions/types/func/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `webassembly-instruction`
- browser-compat: `webassembly.definitions.func`

## Reference text

The **`func`** type definition declares a function signature: a list of parameter types and a list of result types.

## Syntax

```wat
;; Declare a named function type
(type $bin_op (func (param i32) (param i32) (result i32)))

;; A function inheriting that signature
(func $add (type $bin_op) (param $a i32) (param $b i32) (result i32)
  local.get $a
  local.get $b
  i32.add)

;; A call_indirect site using the same type
(call_indirect (type $bin_op))
```

## Description

A function type maps a sequence of parameter [value types](WebAssembly-Reference-Value_types--6997daaadf.md) to a sequence of result value types. Either list may be empty.

Function types appear in three places:

- **Function declarations**: Every [`func`](WebAssembly-Guides-Understanding_the_text_format--bb3cf3dba4.md) has a type. You can either inline `param` and `result` clauses, or reference a named type with `(type $name)`. When both are present, they must agree. Inlining a function type on a declaration is equivalent to writing a separate function type and referencing it.
- **Indirect calls**: [`call_indirect`](WebAssembly-Reference-Control_flow--b213bc2c22.md) takes a function type and dispatches through a [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) of [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) values. The engine checks at runtime that the indexed function's type matches the declared type and traps otherwise.
- **Imports**: Function imports declare a type that must be provided for a function.

Function types use [structural equality](https://en.wikipedia.org/wiki/Structural_type_system): two function types are identical if and only if their parameter and result type sequences match element-for-element. The identity of the type index or the module it came from does not matter. A `call_indirect` will therefore succeed against a callee whose type was declared independently in another module, as long as the parameter and result sequences are the same.

## Examples

### Sharing a function type across two functions and a dispatcher

The following module declares a single `$bin_op` type and uses it for two functions and a `call_indirect` site:

```wat
(module
  (type $bin_op (func (param i32) (param i32) (result i32)))

  (func $add (type $bin_op) (param $a i32) (param $b i32) (result i32)
    local.get $a
    local.get $b
    i32.add)

  (func $mul (type $bin_op) (param $a i32) (param $b i32) (result i32)
    local.get $a
    local.get $b
    i32.mul)

  (table 2 funcref)
  (elem (i32.const 0) $add $mul)

  (func (export "dispatch") (param $op i32) (param $a i32) (param $b i32) (result i32)
    local.get $a
    local.get $b
    local.get $op
    call_indirect (type $bin_op)))
```

Calling `dispatch(0, 3, 4)` invokes `$add` and returns `7`; calling `dispatch(1, 3, 4)` invokes `$mul` and returns `12`. Passing an index that points to a function with a different signature traps.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/types/func)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Definitions/types/func)

## See also

- [`funcref`](WebAssembly-Reference-Value_types-funcref--334a525042.md) value type
- [`table`](WebAssembly-Reference-Definitions-table--1c6ef75b29.md) definition
