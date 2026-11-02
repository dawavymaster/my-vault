---
title: MDN — State machine
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/State_machine
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 139b1e813ce37e6217f1905bedd6a7541f48ac3bc5920618ea89991c6a6d63da
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 295
---

# MDN — State machine

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/State_machine) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/state_machine/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/state_machine/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A state machine is a mathematical abstraction used to design algorithms. A state machine reads a set of inputs and changes to a different state based on those inputs.

A state is a description of the status of a system waiting to execute a transition. A transition is a set of actions to execute when a condition is fulfilled or an event received. In a state diagram, circles represent each possible state and arrows represent transitions between states.

Looking at the final state, you can discern something about the series of inputs leading to that state.

There are two types of basic state machines:

- deterministic finite state machine
  - : This kind allows only one possible transition for any allowed input. This is like the "if" [statement](https://developer.mozilla.org/en-US/docs/Glossary/statement) in that `if x then doThis else doThat` is not possible. The computer must perform _one_ of the two options.
- non-deterministic finite state machine
  - : Given some state, an input can lead to more than one different state.

_Figure 1: Deterministic Finite State Machine._

[Source image: The machine transitions from state 1 to state 2 for input X and from state 1 to state 3 for input Y](https://developer.mozilla.org/en-US/docs/Glossary/State_machine/statemachine1.png)

In _Figure 1_, the state begins in State 1; the state changes to State 2 given input 'X', or to State 3 given input 'Y'.

_Figure 2: Non-Deterministic Finite State Machine._

[Source image: The machine may remain in state 1, transitioning to itself, or may transition from state 1 to state 2 for input X](https://developer.mozilla.org/en-US/docs/Glossary/State_machine/statemachine2.png)

In _Figure 2_, given input 'X', the state can persist or change to State 2.

Note that any [regular expression](https://developer.mozilla.org/en-US/docs/Glossary/regular%20expression) can be represented by a state machine.

## See also

- [Finite-state machine](https://en.wikipedia.org/wiki/Finite-state_machine) on Wikipedia
- [UML state machine](https://en.wikipedia.org/wiki/UML_state_machine) on Wikipedia
- [Moore machine](https://en.wikipedia.org/wiki/Moore_machine) on Wikipedia
- [Mealy machine](https://en.wikipedia.org/wiki/Mealy_machine) on Wikipedia
