---
title: 'MDN — Input boundary assertion: ^, $'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Input_boundary_assertion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cc0aeb676b7cc9be19d26e0f5ca76911ac51cfb75c9f945d45d0b7fffcd7d7c7
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 475
---

# MDN — Input boundary assertion: ^, $

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) · [RegExp.prototype.sticky](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md) · [Lexical grammar](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) · [Property accessors](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) · [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md) · [Buffer boundary assertion: \A, \z, \Z](Web-JavaScript-Reference-Regular_expressions-Buffer_boundary_asse--925cf08a1d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Input_boundary_assertion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/input_boundary_assertion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/regular_expressions/input_boundary_assertion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-language-feature`
- browser-compat: `javascript.regular_expressions.input_boundary_assertion`

## Reference text

An **input boundary assertion** checks if the current position in the string is an input boundary. An input boundary is the start or end of the string; or, if the `m` flag is set, the start or end of a line.

> [!NOTE]
> To match the start and end of the entire string in `m` mode, use the [buffer boundary assertions](Web-JavaScript-Reference-Regular_expressions-Buffer_boundary_asse--925cf08a1d.md) `\A`, `\z`, and `\Z`.

## Syntax

```regex
^
$
```

## Description

`^` asserts that the current position is the start of input. `$` asserts that the current position is the end of input. Both are _assertions_, so they don't consume any characters.

More precisely, `^` asserts that the character to the left is out of bounds of the string; `$` asserts that the character to the right is out of bounds of the string. If the [`m`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/RegExp/multiline) flag is set, `^` also matches if the character to the left is a [line terminator](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md) character, and `$` also matches if the character to the right is a line terminator.

Unless the `m` flag is set, these assertions only make sense when no characters are expected to the left or right of them. For example, `f^o` never matches because it's not possible for `^` to both be at the start of the string and have a character to its left.

These assertions don't change the match locations when the `y` flag is used — see also [anchored sticky flag](Web-JavaScript-Reference-Global_Objects-RegExp-sticky--55b8bc1729.md).

## Examples

### Removing trailing slashes

The following example removes trailing slashes from a URL string:

```js
function removeTrailingSlash(url) {
  return url.replace(/\/$/, "");
}

removeTrailingSlash("https://example.com/"); // "https://example.com"
removeTrailingSlash("https://example.com/docs/"); // "https://example.com/docs"
```

### Matching file extensions

The following example checks file types by matching the file extension, which always comes at the end of the string:

```js
function isImage(filename) {
  return /\.(?:png|jpe?g|webp|avif|gif)$/i.test(filename);
}

isImage("image.png"); // true
isImage("image.jpg"); // true
isImage("image.pdf"); // false
```

### Matching entire input

Sometimes you want to make sure that your regex matches the entire input, not just a substring of the input. For example, if you are determining if a string is a valid [identifier](Web-JavaScript-Reference-Lexical_grammar--6f54382a9f.md), you can add input boundary assertions to both ends of the pattern:

```js
function isValidIdentifier(str) {
  return /^[$_\p{ID_Start}][$_\p{ID_Continue}]*$/u.test(str);
}

isValidIdentifier("foo"); // true
isValidIdentifier("$1"); // true
isValidIdentifier("1foo"); // false
isValidIdentifier("  foo  "); // false
```

This function is useful when doing codegen (generating code using code), because you can use valid identifiers differently from other string properties, such as [dot notation](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md) instead of [bracket notation](Web-JavaScript-Reference-Operators-Property_accessors--e8dd699cbf.md):

```js
const variables = ["foo", "foo:bar", "  foo  "];

function toAssignment(key) {
  if (isValidIdentifier(key)) {
    return `globalThis.${key} = undefined;`;
  }
  // JSON.stringify() escapes quotes and other special characters
  return `globalThis[${JSON.stringify(key)}] = undefined;`;
}

const statements = variables.map(toAssignment).join("\n");

console.log(statements);
// globalThis.foo = undefined;
// globalThis["foo:bar"] = undefined;
// globalThis["  foo  "] = undefined;
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Input_boundary_assertion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Regular_expressions/Input_boundary_assertion)

## See also

- [Assertions](Web-JavaScript-Guide-Regular_expressions-Assertions--d83066c9e5.md) guide
- [Regular expressions](Web-JavaScript-Reference-Regular_expressions--e4506ce21b.md)
- [Buffer boundary assertion: `\A`, `\z`, `\Z`](Web-JavaScript-Reference-Regular_expressions-Buffer_boundary_asse--925cf08a1d.md)
- [Word boundary assertion: `\b`, `\B`](Web-JavaScript-Reference-Regular_expressions-Word_boundary_assert--e46f78e163.md)
- [Lookahead assertion: `(?=...)`, `(?!...)`](Web-JavaScript-Reference-Regular_expressions-Lookahead_assertion--f3bd976eac.md)
- [Lookbehind assertion: `(?<=...)`, `(?<!...)`](Web-JavaScript-Reference-Regular_expressions-Lookbehind_assertion--9a8e4d9090.md)
