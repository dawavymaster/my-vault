---
title: MDN — Random Number Generator
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/RNG
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c970bb2442b7551fba6d689f05c5f34f5b006f2f4b0d353d1145ed635fd91e56
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 158
---

# MDN — Random Number Generator

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Crypto: getRandomValues() method](../web-api/Web-API-Crypto-getRandomValues--539096a6f3.md) · [`random()` CSS function](../web-css/Web-CSS-Reference-Values-random--1124309d31.md) · [Math.random()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/RNG) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rng/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/rng/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

A **PRNG** (pseudorandom number generator) is an algorithm that outputs numbers in a complex, seemingly unpredictable pattern. Truly random numbers (say, from a radioactive source) are utterly unpredictable, whereas all algorithms are predictable, and a PRNG returns the same numbers when passed the same starting parameters or _seed_.

PRNGs can be used for a variety of applications, such as games.

A cryptographically secure PRNG is a PRNG with certain extra properties making it suitable for use in cryptography. These include:

- that it's computationally unfeasible for an attacker (without knowledge of the seed) to predict its output
- that if an attacker can work out its current state, this should not enable the attacker to work out previously emitted numbers.

Most PRNGs are not cryptographically secure.

## See also

- JavaScript's [Math.random()](../web-javascript/Web-JavaScript-Reference-Global_Objects-Math-random--0b3066f363.md) and CSS's [random()](../web-css/Web-CSS-Reference-Values-random--1124309d31.md) built-in PRNG functions. Note that these are not a cryptographically secure PRNG.
- [Crypto.getRandomValues()](../web-api/Web-API-Crypto-getRandomValues--539096a6f3.md): this is intended to provide cryptographically secure numbers.
- [Pseudorandom number generator](https://en.wikipedia.org/wiki/Pseudorandom_number_generator) on Wikipedia
