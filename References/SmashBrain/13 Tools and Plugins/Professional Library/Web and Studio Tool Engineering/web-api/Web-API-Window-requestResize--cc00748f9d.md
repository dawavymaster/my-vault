---
title: 'MDN — Window: requestResize() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/requestResize
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bed26dc9a3d74d55aeccb779b0b71315e765915bc3466c5c5b7aad7a5cdfd47c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 733
upstream_status:
- experimental
---

# MDN — Window: requestResize() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Document: DOMContentLoaded event](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Window](Web-API-Window--0813be973f.md) · [Window: load event](Web-API-Window-load_event--2e859ee927.md) · [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) · [`frame-sizing` CSS property](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestResize) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/requestresize/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/requestresize/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.requestResize`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestResize)

The **`requestResize()`** method of the [Window](Web-API-Window--0813be973f.md) interface updates the size information shared by an embedded document with its embedding parent, but only if the embedded document has opted in to sharing its size information via the [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) meta tag.

## Syntax

```js-nolint
requestResize()
```

### Parameters

None.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `NotAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - The `requestResize()` method was called from a top-level (non-embedded) document.
    - The embedding element is not an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
    - The embedded document has not opted in to sharing its layout size by including a [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) tag.

> [!NOTE]
> If the parent document doesn't set the [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property on the embedding `<iframe>`, no exception is thrown, but the `<iframe>` will not be resized.

## Description

For security and privacy reasons, [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) elements do not by default expose any information to the parent document about the size of the content in the document they are embedding.

To enable responsive sizing of `<iframe>` elements based on their content, the [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md) tag can be included in an embedded document to opt it in to sharing its size information with the parent document. The [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property can then be set on the `<iframe>` to cause it to adopt the same horizontal or vertical size as the embedded document's actual layout size (termed the **internal layout intrinsic size** in the spec). This ensures that the document content fits seamlessly into its embedding `<iframe>`, avoiding unnecessary scrollbars.

The embedded document's layout size is automatically reported once when its [DOMContentLoaded](Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event fires, and again when the [Window](Web-API-Window--0813be973f.md) object's [load](Web-API-Window-load_event--2e859ee927.md) event fires.

In other circumstances, you can call the `requestResize()` method from the embedded document to make it report an updated layout size; this is typically done from within the event handler that caused the embedded content to change size. If the `<iframe>` is sized using `frame-sizing`, it will then update its size automatically so that it still neatly contains the embedded content.

## Examples

### Using `requestResize()`

This example shows how the `requestResize()` method can be used to automatically resize an `<iframe>` when the layout size of its embedded document content changes.

We have two documents, the main `index.html` document, and the embedded `frame.html` document.

#### The main `index.html`

The `index.html` document's HTML contains a heading and an `<iframe>`, into which is embedded the `frame.html` document:

```html
<h1>Responsive iframes — basic example</h1>

<iframe src="frame.html"></iframe>
```

In the `index.html` CSS, we give the `<iframe>` a `frame-sizing` value of `content-block-size`. Because the `<iframe>` has a horizontal `writing-mode`, its `height` will be set to the embedded document's layout height.

```css
iframe {
  frame-sizing: content-block-size;
  border: 2px solid gray;
}
```

#### The embedded `frame.html`

The `frame.html` document includes a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element with a [`tabindex`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) value of `0` set so that it is focusable. It contains a heading and some paragraphs. The document also includes the `<meta name="responsive-embedded-sizing" />` tag, which opts it in to sharing its content layout size with the parent document. Finally, we include a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element containing some JavaScript to control the demo.

```html
<head>
  <!-- ... -->

  <meta name="responsive-embedded-sizing" />

  <!-- ... -->
</head>
<body>
  <div tabindex="0">
    <h1>This is my frame</h1>
    <p>This is the content of my discontent.</p>
    <p>This is some more content.</p>
  </div>
  <script>
    /* ... */
  </script>
</body>
```

The script inside `frame.html` starts by grabbing a reference to the `<div>` element. It then sets `click` and `keydown` event listeners on the `<div>`, both of which run a custom function called `addParagraph()` when the event fires.

```js
const divElem = document.querySelector("div");
divElem.addEventListener("click", addParagraph);
window.addEventListener("keydown", addParagraph);
```

The `addParagraph()` function generates a new paragraph element and appends it to the end of the `<div>` as a child, increasing its height. It then calls `requestResize()` so that the new size is reported to the parent document.

```js
function addParagraph() {
  const para = document.createElement("p");
  para.textContent = "New content.";
  divElem.appendChild(para);
  window.requestResize();
}
```

#### Result

Open our [`requestResize()` demo](https://mdn.github.io/dom-examples/responsive-iframe-sizing/js-request-resize/) in a separate tab to see it in action ([see the source code](https://github.com/mdn/dom-examples/tree/main/responsive-iframe-sizing/js-request-resize)).

Even though no explicit `height` has been set on the `<iframe>`, it is sized to the right height to exactly contain its embedded document, with no scroll bars. Try clicking on the content or focusing it and pressing a key on the keyboard. As a new paragraph is added to the `<div>`, the `<div>` grows in height, but the `<iframe>` also grows in height to match it.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestResize)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/requestResize)

## See also

- [frame-sizing](../web-css/Web-CSS-Reference-Properties-frame-sizing--755d0453c6.md) CSS property
- [CSS box sizing](../web-css/Web-CSS-Guides-Box_sizing--0696515fd8.md) module
- [`<meta name="responsive-embedded-sizing">`](../web-html/Web-HTML-Reference-Elements-meta-name-responsive-embedded-sizing--732501216b.md)
