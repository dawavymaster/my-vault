---
title: MDN — Delta
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Delta
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1e595e4db22cbf9aa14b0bee74e04e8bd2541c30e2c9544224a313ac816f216d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 157
---

# MDN — Delta

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [WheelEvent](../web-api/Web-API-WheelEvent--3e0ea6b3b0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Delta) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/delta/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/delta/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

The term **delta** refers to the difference between two values or states.

The name originates from the Greek letter Δ (delta), which is equivalent to the letter _D_ in the Roman alphabet. _Delta_ refers to the use of the letter Δ as a shorthand for _difference_.

The term _delta_ is commonly used when communicating changes in speed, position, or acceleration of a physical or virtual object. It's also used when describing changes in the volume or frequency of sound waves.

For example, when describing how far an object on the screen moves left-to-right, one might use the term _delta x_ or _Δx_.

Likewise, given the new value of _X_ and its old value, you might compute the delta like this:

```js
let deltaX = newX - oldX;
```

More commonly, you receive the delta and use it to update a saved previous condition:

```js
let newX = oldX + deltaX;
```

For example, mouse wheel events [WheelEvent](../web-api/Web-API-WheelEvent--3e0ea6b3b0.md) offer the amount the wheel moved since the last event in its [deltaX](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaX), [deltaY](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaY), and [deltaZ](https://developer.mozilla.org/en-US/docs/Web/API/WheelEvent/deltaZ) properties.
