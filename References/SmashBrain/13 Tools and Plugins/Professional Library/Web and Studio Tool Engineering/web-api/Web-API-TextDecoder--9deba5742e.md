---
title: MDN — TextDecoder
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3f0c74ce8f2a3cdba66b80155a6e5630581c1067f0c43742ae71e885f7cdf992
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 165
---

# MDN — TextDecoder

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [TextDecoder: TextDecoder() constructor](Web-API-TextDecoder-TextDecoder--2607b14268.md) · [TextDecoder: encoding property](Web-API-TextDecoder-encoding--11c6e0eadb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textdecoder/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/textdecoder/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.TextDecoder`

## Reference text

*[worker availability: see upstream page]*

The **`TextDecoder`** interface represents a decoder for a specific text encoding, such as `UTF-8`, `ISO-8859-2`, or `GBK`. A decoder takes an array of bytes as input and returns a JavaScript string.

## Constructor

- [TextDecoder()](Web-API-TextDecoder-TextDecoder--2607b14268.md)
  - : Creates and returns a new `TextDecoder`.

## Instance properties

_The `TextDecoder` interface doesn't inherit any properties._

- [TextDecoder.encoding](Web-API-TextDecoder-encoding--11c6e0eadb.md) *[read-only]*
  - : A string containing the name of the character encoding system that this `TextDecoder` will use.
- [TextDecoder.fatal](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/fatal) *[read-only]*
  - : A boolean indicating whether the error mode is fatal.
- [TextDecoder.ignoreBOM](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/ignoreBOM) *[read-only]*
  - : A boolean indicating whether the [byte order mark](https://www.w3.org/International/questions/qa-byte-order-mark) is ignored.

## Instance methods

_The `TextDecoder` interface doesn't inherit any methods_.

- [TextDecoder.decode()](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder/decode)
  - : Decodes the given bytes into a JavaScript string and returns it.

## Examples

### Decoding UTF-8 text

This example shows how to decode the UTF-8 encoding of the character "𠮷".

```html
<button id="decode">Decode</button>
<button id="reset">Reset</button>
<div id="output"></div>
```

```css hidden
div {
  margin: 1rem 0;
}
```

```js
const utf8decoder = new TextDecoder(); // default 'utf-8'
const encodedText = new Uint8Array([240, 160, 174, 183]);

const output = document.querySelector("#output");
const decodeButton = document.querySelector("#decode");
decodeButton.addEventListener("click", () => {
  output.textContent = utf8decoder.decode(encodedText);
});

const resetButton = document.querySelector("#reset");
resetButton.addEventListener("click", () => {
  window.location.reload();
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder)

### Decoding non-UTF8 text

In this example, we decode the Russian text "Привет, мир!", which means "Hello, world." In our [TextDecoder()](Web-API-TextDecoder-TextDecoder--2607b14268.md) constructor, we specify the Windows-1251 character encoding.

```html
<button id="decode">Decode</button>
<button id="reset">Reset</button>
<div id="decoded"></div>
```

```css hidden
div {
  margin: 1rem 0;
}
```

```js
const win1251decoder = new TextDecoder("windows-1251");
const encodedText = new Uint8Array([
  207, 240, 232, 226, 229, 242, 44, 32, 236, 232, 240, 33,
]);

const decoded = document.querySelector("#decoded");
const decodeButton = document.querySelector("#decode");
decodeButton.addEventListener("click", () => {
  decoded.textContent = win1251decoder.decode(encodedText);
});

const resetButton = document.querySelector("#reset");
resetButton.addEventListener("click", () => {
  window.location.reload();
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/TextDecoder)

## See also

- The [TextEncoder](https://developer.mozilla.org/en-US/docs/Web/API/TextEncoder) interface describing the inverse operation.
