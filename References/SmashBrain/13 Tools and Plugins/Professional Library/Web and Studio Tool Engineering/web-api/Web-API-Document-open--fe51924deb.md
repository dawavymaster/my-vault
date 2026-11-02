---
title: 'MDN — Document: open() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/open
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 84af63f1903736b545b5474309c9b91ef9e9e9dbfd8c92a78890e300d6435086
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 279
---

# MDN — Document: open() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md) · [Same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/open) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/open/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/open/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.open`

## Reference text

The **`Document.open()`** method opens a document for
[writing](https://developer.mozilla.org/en-US/docs/Web/API/Document/write).

This does come with some side effects. For example:

- All event listeners currently registered on the document, nodes inside the document,
  or the document's window are removed.
- All existing nodes are removed from the document.

## Syntax

```js-nolint
open()
```

### Parameters

None.

### Return value

A `Document` object instance.

## Examples

The following simple code opens the document and replaces its content with a number of
different HTML fragments, before closing it again.

```js
document.open();
document.write("<p>Hello world!</p>");
document.write("<p>I am a fish</p>");
document.write("<p>The number is 42</p>");
document.close();
```

## Notes

An automatic `document.open()` call happens when
[document.write()](https://developer.mozilla.org/en-US/docs/Web/API/document/write) is called after the page has loaded.

### Content Security

This method is subject to the same [same-origin policy](../web-security/Web-Security-Defenses-Same-origin_policy--4710be36ce.md) as other properties, and does not work if doing so would change the document's origin.

## Three-argument document.open()

There is a lesser-known and little-used three-argument version of
`document.open()`, which is an alias of [Window.open()](Web-API-Window-open--d2ca9b46c1.md) (see
its page for full details).

This call, for example opens github.com in a new window, with its opener set to
`null`:

```js
document.open("https://www.github.com", "", "noopener=true");
```

## Two-argument document.open()

Browsers used to support a two-argument `document.open()`, with the
following signature:

```js
document.open(type, replace);
```

Where `type` specified the MIME type of the data you are writing (e.g.
`text/html`) and replace if set (i.e., a string of `"replace"`)
specified that the history entry for the new document would replace the current history
entry of the document being written to.

This form is now obsolete; it won't throw an error, but instead just forwards to
`document.open()` (i.e., is the equivalent of just running it with no
arguments). The history-replacement behavior now always happens.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/open)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/open)

## See also

- [Document](Web-API-Document--50ea3a2869.md)
- [Window.open()](Web-API-Window-open--d2ca9b46c1.md)
