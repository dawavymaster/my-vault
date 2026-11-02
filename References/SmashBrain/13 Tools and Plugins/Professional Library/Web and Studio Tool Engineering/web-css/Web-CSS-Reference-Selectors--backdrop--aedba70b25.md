---
title: MDN — `::backdrop` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 585c4b09283980fc3c075bebe1464546faf8a10994d5956a54ec99cd85bb0d3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 329
---

# MDN — `::backdrop` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Viewport](../glossary/Glossary-Viewport--80a2af57d9.md) · [Element: requestFullscreen() method](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [HTMLDialogElement: showModal() method](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) · [HTMLElement: showPopover() method](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) · [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_backdrop/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_backdrop/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.backdrop`

## Reference text

The **`::backdrop`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) is a box the size of the [viewport](../glossary/Glossary-Viewport--80a2af57d9.md), which is rendered immediately beneath any element being presented in the [top layer](https://developer.mozilla.org/en-US/docs/Glossary/top%20layer).

[MDN InteractiveExample — CSS Demo: ::backdrop](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop)

```css interactive-example
button {
  font-size: 1.2rem;
  padding: 5px 15px;
}

dialog::backdrop {
  background-color: salmon;
}
```

```html interactive-example
<button id="showDialogBtn">Show a dialog</button>

<dialog id="favDialog">
  <form method="dialog">
    <p>The background shown outside of this dialog is a backdrop.</p>
    <button id="confirmBtn">Close the dialog</button>
  </form>
</dialog>
```

```js interactive-example
const showDialogBtn = document.getElementById("showDialogBtn");
const favDialog = document.getElementById("favDialog");

showDialogBtn.addEventListener("click", () => favDialog.showModal());
```

## Syntax

```css
::backdrop {
  /* ... */
}
```

## Description

Backdrops appear in the following instances:

- Elements which have been placed in fullscreen mode using the [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) method.
- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) elements that have been shown in the top layer via a [HTMLDialogElement.showModal()](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) call.
- [Popover](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) elements that have been shown in the top layer via a [HTMLElement.showPopover()](../web-api/Web-API-HTMLElement-showPopover--9377b18059.md) call.

When multiple elements have been placed into the top layer, each one has its own `::backdrop` pseudo-element.

```css
/* Backdrop is only displayed when dialog is opened with dialog.showModal() */
dialog::backdrop {
  background: rgb(255 0 0 / 25%);
}
```

Elements are placed in a last-in/first out (LIFO) stack in the top layer. The `::backdrop` pseudo-element makes it possible to obscure, style, or completely hide everything located below a top layer element.

`::backdrop` neither inherits from nor is inherited by any other elements. No restrictions are made on what properties apply to this pseudo-element.

## Examples

### Styling a modal dialog's backdrop

In this example, we use the `::backdrop` pseudo-element to style the backdrop that is used when a modal [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md) is open.

#### HTML

We include a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) that, when clicked, will open the included `<dialog>`. When the `<dialog>` is opened, we give focus to the button that closes the dialog:

```html
<dialog>
  <button autofocus>Close</button>
  <p>This modal dialog has a beautiful backdrop!</p>
</dialog>
<button>Show the dialog</button>
```

#### CSS

We add a background to the backdrop, creating a colorful donut using [CSS gradients](Web-CSS-Reference-Values-gradient--e8134947df.md):

```css
::backdrop {
  background-image:
    radial-gradient(
      circle,
      white 0 5vw,
      transparent 5vw 20vw,
      white 20vw 22.5vw,
      #eeeeee 22.5vw
    ),
    conic-gradient(
      #272b66 0 50grad,
      #2d559f 50grad 100grad,
      #9ac147 100grad 150grad,
      #639b47 150grad 200grad,
      #e1e23b 200grad 250grad,
      #f7941e 250grad 300grad,
      #662a6c 300grad 350grad,
      #9a1d34 350grad 400grad,
      #43a1cd 100grad 150grad,
      #ba3e2e
    );
}
```

#### JavaScript

The dialog is opened modally using the [`.showModal()`](../web-api/Web-API-HTMLDialogElement-showModal--120b4d756c.md) method and closed using the [`.close()`](https://developer.mozilla.org/en-US/docs/Web/API/HTMLDialogElement/close) method.

```js
const dialog = document.querySelector("dialog");
const showButton = document.querySelector("dialog + button");
const closeButton = document.querySelector("dialog button");

// "Show the dialog" button opens the dialog modally
showButton.addEventListener("click", () => {
  dialog.showModal();
});

// "Close" button closes the dialog
closeButton.addEventListener("click", () => {
  dialog.close();
});
```

#### Results

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::backdrop)

## See also

- [:fullscreen](Web-CSS-Reference-Selectors--fullscreen--c0649c1f30.md)
- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
- [dialog](../web-html/Web-HTML-Reference-Elements-dialog--decf8a60a2.md)
- [`popover`](../web-html/Web-HTML-Reference-Global_attributes-popover--bc11a15ac2.md) HTML global attribute
- [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
- [Popover API](../web-api/Web-API-Popover_API--416c138a35.md)
