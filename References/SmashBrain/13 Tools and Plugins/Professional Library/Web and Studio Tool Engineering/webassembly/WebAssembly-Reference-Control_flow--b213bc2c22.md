---
title: MDN — WebAssembly control flow instructions
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c6bc70aeafaa587588af5d839cc48f847280a8abc8641cf6543431d5e11b8189
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 245
---

# MDN — WebAssembly control flow instructions

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/control_flow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/webassembly/reference/control_flow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

WebAssembly control flow instructions.

- [`block`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/block)
  - : Creates a label that can later be branched out of with a [`br`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/br).
- [`br`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/br)
  - : Branches to a `loop`, `block`, or `if`.
- [`br_if`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/br_if)
  - : Branches to a `loop`, `block`, or `if`, based on a boolean condition.
- [`br_table`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/br_table)
  - : Branches to different `loop`, `block`, or `if` statements, based on an argument.
- [`call`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/call)
  - : Calls a function.
- [`drop`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/drop)
  - : Pops a value from the stack, and discards it.
- [`end`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/end)
  - : Can be used to end a `block`, `loop`, `if`, or `else`.
- [`if...else`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/if...else)
  - : Executes a statement if the last item on the stack is true (non-zero).
- [`loop`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/loop)
  - : Creates a label that can later be branched to with a [`br`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/br).
- [`nop`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/nop)
  - : Does nothing.
- [`return`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/return)
  - : Returns from a function.
- [`select`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/select)
  - : Selects one of its first two operands based on a boolean condition.
- [`unreachable`](https://developer.mozilla.org/en-US/docs/WebAssembly/Reference/Control_flow/unreachable)
  - : Denotes a point in code that should not be reachable.
