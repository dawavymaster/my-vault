---
title: MDN — `:fullscreen` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:fullscreen
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bc10f08b05e5db2d98eb3ee0e5d79e513f6fa4799e6b98bde3f25e11c7f57b06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — `:fullscreen` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: exitFullscreen() method](../web-api/Web-API-Document-exitFullscreen--db4854b362.md) · [Document: fullscreenElement property](../web-api/Web-API-Document-fullscreenElement--0e4792070c.md) · [Element: requestFullscreen() method](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md) · [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md) · [Guide to the Fullscreen API](../web-api/Web-API-Fullscreen_API-Guide--435a2c4677.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:fullscreen) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_fullscreen/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_fullscreen/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.fullscreen`

## Reference text

The **`:fullscreen`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches every element that is currently in fullscreen mode. If multiple elements have been put into fullscreen mode, this selects them all.

## Syntax

```css
:fullscreen {
  /* ... */
}
```

## Usage notes

The `:fullscreen` pseudo-class lets you configure your stylesheets to automatically adjust the size, style, or layout of content when elements switch back and forth between fullscreen and traditional presentations.

## Examples

### Styling a fullscreen element

This example applies a different background color to a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element, depending on whether or not it is in fullscreen mode. It includes a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) to toggle fullscreen on and off.

```html
<div class="element">
  <h1><code>:fullscreen</code> pseudo-class demo</h1>

  <p>
    This demo uses the <code>:fullscreen</code> pseudo-class to automatically
    change the background color of the <code>.element</code> div.
  </p>

  <p>
    Normally, the background is light yellow. In fullscreen mode, the background
    is light pink.
  </p>

  <button class="toggle">Toggle Fullscreen</button>
</div>
```

The `:fullscreen` pseudo-class is used to override the [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) of the `<div>` when it is in fullscreen mode.

```css
.element {
  background-color: lightyellow;
}

.element:fullscreen {
  background-color: lightpink;
}
```

The following JavaScript provides an event handler function that toggles fullscreen when the `<button>` is clicked.

```js
document.querySelector(".toggle").addEventListener("click", (event) => {
  if (document.fullscreenElement) {
    // If there is a fullscreen element, exit full screen.
    document.exitFullscreen();
    return;
  }
  // Make the .element div fullscreen.
  document.querySelector(".element").requestFullscreen();
});
```

```css hidden
.element {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-family: sans-serif;
  padding: 1.2em;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:fullscreen)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:fullscreen)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:fullscreen)

## See also

- [::backdrop](Web-CSS-Reference-Selectors--backdrop--aedba70b25.md)
- [:xr-overlay](Web-CSS-Reference-Selectors--xr-overlay--f7384f314c.md)
- [CSS selectors](Web-CSS-Guides-Selectors--7e03e72fb3.md) module
- [Guide to the Fullscreen API](../web-api/Web-API-Fullscreen_API-Guide--435a2c4677.md)
- [Fullscreen API](../web-api/Web-API-Fullscreen_API--d7f5a06dc0.md)
- DOM API: [Element.requestFullscreen()](../web-api/Web-API-Element-requestFullscreen--3504e4d927.md), [Document.exitFullscreen()](../web-api/Web-API-Document-exitFullscreen--db4854b362.md), [Document.fullscreenElement](../web-api/Web-API-Document-fullscreenElement--0e4792070c.md)
- [`allowfullscreen`](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) attribute
