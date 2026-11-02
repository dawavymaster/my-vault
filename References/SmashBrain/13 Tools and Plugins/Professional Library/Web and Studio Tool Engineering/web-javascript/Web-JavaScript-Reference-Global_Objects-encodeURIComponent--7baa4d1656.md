---
title: MDN — encodeURIComponent()
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 885d31c8b7dc008cd981287c717f54da15d0f5cbec6efd6ddc963c46dff14219
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — encodeURIComponent()

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Content-Disposition header](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) · [Link header](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md) · [String](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md) · [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/encodeuricomponent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/javascript/reference/global_objects/encodeuricomponent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `javascript-function`
- browser-compat: `javascript.builtins.encodeURIComponent`

## Reference text

The **`encodeURIComponent()`** function encodes a [URI](https://developer.mozilla.org/en-US/docs/Glossary/URI) by replacing each instance of certain characters by one, two, three, or four escape sequences representing the [UTF-8](https://developer.mozilla.org/en-US/docs/Glossary/UTF-8) encoding of the character (will only be four escape sequences for characters composed of two surrogate characters). Compared to [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md), this function encodes more characters, including those that are part of the URI syntax.

[MDN InteractiveExample — JavaScript Demo: encodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent)

```js interactive-example
// Encodes characters such as ?,=,/,&,:
console.log(`?x=${encodeURIComponent("test?")}`);
// Expected output: "?x=test%3F"

console.log(`?x=${encodeURIComponent("шеллы")}`);
// Expected output: "?x=%D1%88%D0%B5%D0%BB%D0%BB%D1%8B"
```

## Syntax

```js-nolint
encodeURIComponent(uriComponent)
```

### Parameters

- `uriComponent`
  - : A string to be encoded as a URI component (a path, query string, fragment, etc.). Other values are [converted to strings](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).

### Return value

A new string representing the provided `uriComponent` encoded as a URI component.

### Exceptions

- [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError)
  - : Thrown if `uriComponent` contains a [lone surrogate](Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md).

## Description

`encodeURIComponent()` is a function property of the global object.

`encodeURIComponent()` uses the same encoding algorithm as described in [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md). It escapes all characters **except**:

```plain
A–Z a–z 0–9 - _ . ! ~ * ' ( )
```

Compared to [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md), `encodeURIComponent()` escapes a larger set of characters. Use `encodeURIComponent()` on user-entered fields from forms sent to the server — this will encode `&` symbols that may inadvertently be generated during data entry for [character references](https://developer.mozilla.org/en-US/docs/Glossary/character%20reference) or other characters that require encoding/decoding. For example, if a user writes `Jack & Jill`, without `encodeURIComponent()`, the ampersand could be interpreted on the server as the start of a new field and jeopardize the integrity of the data.

For [`application/x-www-form-urlencoded`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#application/x-www-form-urlencoded-encoding-algorithm), spaces are to be replaced by `+`, so one may wish to follow an `encodeURIComponent()` replacement with an additional replacement of `%20` with `+`.

## Examples

### Encoding for Content-Disposition and Link headers

The following example provides the special encoding required within UTF-8 [Content-Disposition](../web-http/Web-HTTP-Reference-Headers-Content-Disposition--f1eb4927a3.md) and [Link](../web-http/Web-HTTP-Reference-Headers-Link--1933920007.md) server response header parameters (e.g., UTF-8 filenames):

```js
const fileName = "my file(2).txt";
const header = `Content-Disposition: attachment; filename*=UTF-8''${encodeRFC5987ValueChars(
  fileName,
)}`;

console.log(header);
// "Content-Disposition: attachment; filename*=UTF-8''my%20file%282%29.txt"

function encodeRFC5987ValueChars(str) {
  return (
    encodeURIComponent(str)
      // The following creates the sequences %27 %28 %29 %2A (Note that
      // the valid encoding of "*" is %2A, which necessitates calling
      // toUpperCase() to properly encode). Although RFC3986 reserves "!",
      // RFC5987 does not, so we do not need to escape it.
      .replace(
        /['()*]/g,
        (c) => `%${c.charCodeAt(0).toString(16).toUpperCase()}`,
      )
      // The following are not required for percent-encoding per RFC5987,
      // so we can allow for a little better readability over the wire: |`^
      .replace(/%(7C|60|5E)/g, (str, hex) =>
        String.fromCharCode(parseInt(hex, 16)),
      )
  );
}
```

### Encoding for RFC3986

The more recent [RFC3986](https://datatracker.ietf.org/doc/html/rfc3986) reserves `!`, `'`, `(`, `)`, and `*`, even though these characters have no formalized URI delimiting uses. The following function encodes a string for RFC3986-compliant URL component format. It also encodes `[` and `]`, which are part of the [IPv6](https://developer.mozilla.org/en-US/docs/Glossary/IPv6) URI syntax. An RFC3986-compliant `encodeURI` implementation should not escape them, which is demonstrated in the [`encodeURI()` example](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md).

```js
function encodeRFC3986URIComponent(str) {
  return encodeURIComponent(str).replace(
    /[!'()*]/g,
    (c) => `%${c.charCodeAt(0).toString(16).toUpperCase()}`,
  );
}
```

### Encoding a lone surrogate throws

A [URIError](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/URIError) will be thrown if one attempts to encode a surrogate which is not part of a high-low pair. For example:

```js
// High-low pair OK
encodeURIComponent("\uD800\uDFFF"); // "%F0%90%8F%BF"

// Lone high-surrogate code unit throws "URIError: malformed URI sequence"
encodeURIComponent("\uD800");

// Lone high-surrogate code unit throws "URIError: malformed URI sequence"
encodeURIComponent("\uDFFF");
```

You can use [String.prototype.toWellFormed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/toWellFormed), which replaces lone surrogates with the Unicode replacement character (U+FFFD), to avoid this error. You can also use [String.prototype.isWellFormed()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/String/prototype/isWellFormed) to check if a string contains lone surrogates before passing it to `encodeURIComponent()`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/encodeURIComponent)

## See also

- [decodeURI()](Web-JavaScript-Reference-Global_Objects-decodeURI--403a121960.md)
- [encodeURI()](Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md)
- [decodeURIComponent()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURIComponent)
