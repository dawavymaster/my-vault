---
title: MDN — RAIL
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/RAIL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: faf7dd435f2d02ad1f51c1a382a1917ca5ec53dc4b6ab1262acf1f8c834aecb8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 161
---

# MDN — RAIL

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Recommended Web Performance Timings: How long is too long?](../web-performance/Web-Performance-Guides-How_long_is_too_long--7857dfe74a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/RAIL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rail/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rail/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

**RAIL**, an acronym for **Response, Animation, Idle, and Load**, is a performance model originated by the Google Chrome team in 2015, focused on user experience and performance within the browser. The performance mantra of RAIL is "Focus on the user; the end goal isn't to make your site perform fast on any specific device, it's to make users happy." There are 4 stages of interaction: page load, idle, response to input, and scrolling and animation. In acronym order, the main tenets are:

- **Response**
  - : Respond to users immediately, acknowledging any user input in **100ms** or less.
- **Animation**
  - : When animating, render each frame in under **16ms**, aiming for consistency and avoiding jank.
- **Idle**
  - : When using the main JavaScript thread, work in chunks for less than **50ms** to free up the thread for user interactions.
- **Load**
  - : Deliver interactive content in less than **5 second**.

## See also

- [Recommended Web Performance Timings: How long is too long](../web-performance/Web-Performance-Guides-How_long_is_too_long--7857dfe74a.md)
