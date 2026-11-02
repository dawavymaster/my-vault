---
title: MDN — Unicode
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Glossary/Unicode
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50a980bea7d49e4326f2c6081413ad3b4f4c6a01723bed67a81b191d86f19bd7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 169
---

# MDN — Unicode

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [UTF-16](Glossary-UTF-16--3319fd0697.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Glossary/Unicode) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/unicode/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/glossary/unicode/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `glossary-definition`

## Reference text

Unicode is a standard [character set](https://developer.mozilla.org/en-US/docs/Glossary/Character%20set) that numbers and defines [characters](https://developer.mozilla.org/en-US/docs/Glossary/Character) from the world's different languages, writing systems, and symbols.

By assigning each character a number, programmers can create [character encodings](https://developer.mozilla.org/en-US/docs/Glossary/Character%20encoding), to let computers store, process, and transmit any combination of languages in the same file or program.

Before Unicode, it was difficult and error-prone to mix languages in the same data. For example, one character set would store Japanese characters, and another would store the Arabic alphabet. If it was not clearly marked which parts of the data were in which character set, other programs and computers would display the text incorrectly, or damage it during processing. If you've ever seen text where characters like curly quotes (&ldquo;&rdquo;) were replaced with gibberish like `Ã‚Â£`, then you've seen this problem, known as [Mojibake](https://en.wikipedia.org/wiki/Mojibake).

The most common Unicode character encoding on the Web is [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8). Other encodings exist, like [UTF-16](Glossary-UTF-16--3319fd0697.md) or the obsolete UCS-2, but UTF-8 is recommended.

## See also

- [Unicode](https://en.wikipedia.org/wiki/Unicode) on Wikipedia
- [The Unicode Standard: A Technical Introduction](https://www.unicode.org/standard/principles.html)
