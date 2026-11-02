---
title: 'MDN — DOMImplementation: createHTMLDocument() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createHTMLDocument
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1b8d3400417289abbd0640910354d79d1483a46d5a572f2b1bc71f7e6c2fe8f1
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 178
---

# MDN — DOMImplementation: createHTMLDocument() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [`<iframe>` HTML inline frame element](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) · [`<title>` HTML document title element](../web-html/Web-HTML-Reference-Elements-title--b784dd339b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createHTMLDocument) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domimplementation/createhtmldocument/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/domimplementation/createhtmldocument/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.DOMImplementation.createHTMLDocument`

## Reference text

The
**`DOMImplementation.createHTMLDocument()`** method creates a
new HTML [Document](Web-API-Document--50ea3a2869.md).

## Syntax

```js-nolint
createHTMLDocument()
createHTMLDocument(title)
```

### Parameters

- `title` *[optional]*
  - : A string containing the title to give the new HTML document.

### Return value

A new HTML [Document](Web-API-Document--50ea3a2869.md) object.

## Examples

This example creates a new HTML document and inserts it into an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) in the current document.

Here's the HTML for this example:

```html live-sample___new-doc
<button id="create-doc">Create new document</button>
<iframe id="theFrame" src="about:blank"></iframe>
```

The JavaScript implementation of `makeDocument()` follows:

```js live-sample___new-doc
function makeDocument() {
  const frame = document.getElementById("theFrame");

  const doc = document.implementation.createHTMLDocument("New Document");
  const p = doc.createElement("p");
  p.textContent = "This is a new paragraph.";

  try {
    doc.body.appendChild(p);
  } catch (e) {
    console.log(e);
  }

  // Copy the new HTML document into the frame

  const destDocument = frame.contentDocument;
  const srcNode = doc.documentElement;
  const newNode = destDocument.importNode(srcNode, true);

  destDocument.replaceChild(newNode, destDocument.documentElement);
}

document.getElementById("create-doc").addEventListener("click", makeDocument);
```

The code handles creating the new HTML document and inserting some content
into it. `createHTMLDocument()` constructs a new HTML document
whose [title](../web-html/Web-HTML-Reference-Elements-title--b784dd339b.md) is `"New Document"`. Then we create a
new paragraph element with some simple content, and then the new paragraph gets inserted
into the new document.

`destDocument` stores the `contentDocument` of the frame; this is the document into
which we'll be injecting the new content. The next two lines handle importing the
contents of our new document into the new document's context. Finally, `destDocument.replaceChild` actually
replaces the contents of the frame with the new document's contents.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createHTMLDocument)

The returned document is pre-constructed with the following HTML:

```html
<!doctype html>
<html lang="en-US">
  <head>
    <meta charset="UTF-8" />
    <title>title</title>
  </head>
  <body>
    …
  </body>
</html>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createHTMLDocument)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation/createHTMLDocument)

## See also

- The [DOMImplementation](https://developer.mozilla.org/en-US/docs/Web/API/DOMImplementation) interface it belongs to.
