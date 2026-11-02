---
title: 'MDN — Window: confirm() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8a329208d74df2cfd70c5144251e56729d22eaa720e5c99af608ba6dbedc2418
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 208
---

# MDN — Window: confirm() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Window: alert() method](Web-API-Window-alert--b0356be752.md) · [Window: open() method](Web-API-Window-open--d2ca9b46c1.md) · [Window: prompt() method](Web-API-Window-prompt--d3501707b2.md) · [`<dialog>` HTML dialog element](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) · [`<pre>` HTML preformatted text element](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/confirm/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/window/confirm/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Window.confirm`

## Reference text

`window.confirm()` instructs the browser to display a dialog with an optional message, and to wait until the user either confirms or cancels the dialog.

Under some conditions — for example, when the user switches tabs — the browser may not actually display a dialog, or may not wait for the user to confirm or cancel the dialog.

## Syntax

```js-nolint
confirm()
confirm(message)
```

### Parameters

- `message` *[optional]*
  - : A string you want to display in the confirmation dialog.

### Return value

A boolean indicating whether OK (`true`) or Cancel (`false`) was selected.
If a browser is ignoring in-page dialogs, then the returned value is always `false`.

## Examples

### Confirming before an action

The following example shows how to check the returned value of a confirmation dialog.
When the user clicks the OK button, we call [window.open()](Web-API-Window-open--d2ca9b46c1.md), and if the user clicks Cancel, we print some text to a [pre](../web-html/Web-HTML-Reference-Elements-pre--104b655c5c.md) element.

```html live-sample___confirm
<button id="windowButton">Open new tab</button>
<pre id="log"></pre>
```

```js live-sample___confirm
const windowButton = document.querySelector("#windowButton");
const log = document.querySelector("#log");

windowButton.addEventListener("click", () => {
  if (window.confirm("Do you want to open in new tab?")) {
    window.open("https://developer.mozilla.org/en-US/docs/Web/API/Window/open");
  } else {
    log.innerText = "Glad you're staying!";
  }
});
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm)

## Notes

Dialog boxes are modal windows — they prevent the user from accessing the rest of the program's interface until the dialog box is closed.
For this reason, you should not overuse any function that creates a dialog box or a modal window.
Alternatively, a [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element can be used for confirmations.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Window/confirm)

## See also

- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) element
- [window.alert()](Web-API-Window-alert--b0356be752.md)
- [window.prompt()](Web-API-Window-prompt--d3501707b2.md)
- [Never Use a Warning When you Mean Undo](https://alistapart.com/article/neveruseawarning/) on A List Apart (2017)
