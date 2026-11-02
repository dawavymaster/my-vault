---
title: 'MDN — SyntaxError: string literal contains an unescaped line break'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/String_literal_EOL
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 83e22173c3153363e5e5177979651fb54b235bcf065406e283ca66b3aec70ef8
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 278
---

# MDN — SyntaxError: string literal contains an unescaped line break

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Grammar and types](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Addition (+)](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md) · [Template literals (Template strings)](Web-JavaScript-Reference-Template_literals--6996f824dc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Errors/String_literal_EOL) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/string_literal_eol/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/errors/string_literal_eol/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-error`

## Reference text

The JavaScript error "string literal contains an unescaped line break" occurs when there is an unterminated
[string literal](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) somewhere. String literals must be enclosed by single
(`'`) or double (`"`) quotes and cannot split across multiple lines.

## Message

```plain
SyntaxError: Invalid or unexpected token (V8-based)
SyntaxError: '' string literal contains an unescaped line break (Firefox)
SyntaxError: Unexpected EOF (Safari)
```

## Error type

[SyntaxError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/SyntaxError)

## What went wrong?

There is an unterminated
[string literal](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md) somewhere. String literals must be
enclosed by single (`'`) or double (`"`) quotes. JavaScript makes
no distinction between single-quoted strings and double-quoted strings.
[Escape sequences](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) work
in strings created with either single or double quotes.
To fix this error, check if:

- you have opening and closing quotes (single or double) for your string literal,
- you have escaped your string literal correctly,
- your string literal isn't split across multiple lines.

## Examples

### Multiple lines

You can't split a string across multiple lines like this in JavaScript:

```js-nolint example-bad
const longString = "This is a very long string which needs
                    to wrap across multiple lines because
                    otherwise my code is unreadable.";
// SyntaxError: unterminated string literal
```

Instead, use the [+ operator](Web-JavaScript-Reference-Operators-Addition--9a426ec62d.md),
a backslash, or [template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md).
The `+` operator variant looks like this:

```js example-good
const longString =
  "This is a very long string which needs " +
  "to wrap across multiple lines because " +
  "otherwise my code is unreadable.";
```

Or you can use the backslash character ("\\") at the end of each line to indicate that
the string will continue on the next line. Make sure there is no space or any other
character after the backslash (except for a line break), or as an indent; otherwise it
will not work. That form looks like this:

```js example-good
const longString =
  "This is a very long string which needs \
to wrap across multiple lines because \
otherwise my code is unreadable.";
```

Another possibility is to use [template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md).

```js example-good
const longString = `This is a very long string which needs 
to wrap across multiple lines because 
otherwise my code is unreadable.`;
```

## See also

- [string literal](Web-JavaScript-Guide-Grammar_and_types--665bcce0dd.md)
- [Template literals](Web-JavaScript-Reference-Template_literals--6996f824dc.md)
