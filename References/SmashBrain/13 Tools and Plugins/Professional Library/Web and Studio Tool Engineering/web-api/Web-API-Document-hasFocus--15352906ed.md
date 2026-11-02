---
title: 'MDN — Document: hasFocus() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Document/hasFocus
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b90ba0c08a337d68317df74e6caf8a3bf16cb97b1be5004fd41fd3588fa89cc0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 189
---

# MDN — Document: hasFocus() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: activeElement property](Web-API-Document-activeElement--321982e57d.md) · [Page Visibility API](Web-API-Page_Visibility_API--f315add42b.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasFocus) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/hasfocus/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/document/hasfocus/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Document.hasFocus`

## Reference text

The **`hasFocus()`** method of the [Document](Web-API-Document--50ea3a2869.md) interface returns a boolean value indicating whether the document or any element inside the document has focus.
This method can be used to determine whether the active element in a document has focus.

> [!NOTE]
> When viewing a document, an element with focus is always the [active element](Web-API-Document-activeElement--321982e57d.md) in the document, but an active element does not necessarily have focus.
> For example, an active element within a popup window that is not the foreground doesn't have focus.

## Syntax

```js-nolint
hasFocus()
```

### Parameters

None.

### Return value

`false` if the active element in the document has no focus;
`true` if the active element in the document has focus.

## Examples

### Checking if the document has focus

The following example checks whether the document has focus or not.
A function called `checkPageFocus()` updates a paragraph element depending on the result of `document.hasFocus()`.
Opening a new window will cause the document to lose focus and switching back to the original window will cause the document to regain focus.

```html live-sample___has-focus
<p id="log">Focus check results are shown here.</p>
<button id="newWindow">Open new window</button>
```

```css hidden live-sample___has-focus
body {
  padding: 1rem;
  background: gray;
  text-align: center;
  font: 1.5rem sans-serif;
}
```

```js live-sample___has-focus
const body = document.querySelector("body");
const log = document.getElementById("log");

function checkDocumentFocus() {
  if (document.hasFocus()) {
    log.textContent = "This document has focus.";
    body.style.background = "white";
  } else {
    log.textContent = "This document does not have focus.";
    body.style.background = "gray";
  }
}

function openWindow() {
  window.open(
    "https://developer.mozilla.org/",
    "MDN",
    "width=640,height=320,left=150,top=150",
  );
}

document.getElementById("newWindow").addEventListener("click", openWindow);
setInterval(checkDocumentFocus, 300);
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasFocus)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasFocus)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Document/hasFocus)

## See also

- [Document.activeElement](Web-API-Document-activeElement--321982e57d.md)
- [Using the Page Visibility API](Web-API-Page_Visibility_API--f315add42b.md)
