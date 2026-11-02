---
title: MDN — `<display-box>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ad17db16789e2ff197b29dcddace4f3b8d8c35985a9c63104af267da6b2a4b92
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 368
---

# MDN — `<display-box>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) · [`visibility` CSS property](Web-CSS-Reference-Properties-visibility--1a31c14c53.md) · [`<display-inside>` CSS type](Web-CSS-Reference-Values-display-inside--6487ff3002.md) · [`<display-internal>` CSS type](Web-CSS-Reference-Values-display-internal--571fcfcd70.md) · [`<display-legacy>` CSS type](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md) · [`<display-outside>` CSS type](Web-CSS-Reference-Values-display-outside--f15554de45.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-box/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-box/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.properties.display.contents`

## Reference text

These keywords define whether an element generates display boxes at all.

## Syntax

Valid `<display-box>` values:

- `contents`
  - : These elements don't produce a specific box by themselves. They are replaced by their pseudo-box and their child boxes. Please note that the CSS Display Level 3 spec defines how the `contents` value should affect "unusual elements" — elements that aren't rendered purely by CSS box concepts such as replaced elements. See [Appendix B: Effects of display: contents on Unusual Elements](https://drafts.csswg.org/css-display/#unbox) for more details.

    _Due to a bug in browsers this will currently remove the element from the accessibility tree — screen readers will not look at what's inside. See the [Accessibility](#accessibility) section below for more details._

- `none`
  - : Turns off the display of an element so that it has no effect on layout (the document is rendered as though the element did not exist). All descendant elements also have their display turned off.
    To have an element take up the space that it would normally take, but without actually rendering anything, use the [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property instead.

## Accessibility

Current implementations in most browsers will remove from the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) any element with a `display` value of `contents`. This will cause the element — and in some browser versions, its descendant elements — to no longer be announced by screen reading technology. This is incorrect behavior according to the [CSSWG specification](https://drafts.csswg.org/css-display/#the-display-properties).

- [More accessible markup with display: contents | Hidde de Vries](https://hidde.blog/more-accessible-markup-with-display-contents/)
- [Display: Contents Is Not a CSS Reset | Adrian Roselli](https://adrianroselli.com/2018/05/display-contents-is-not-a-css-reset.html)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box)

## Examples

In this first example, the paragraph with a class of secret is set to `display: none`; the box and any content is now not rendered.

### display: none

#### HTML

```html
<p>Visible text</p>
<p class="secret">Invisible text</p>
```

#### CSS

```css
p.secret {
  display: none;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box)

### display: contents

In this example the outer [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) has a 2-pixel red border and a width of 300px. However it also has `display: contents` specified therefore this `<div>` will not be rendered, the border and width will no longer apply, and the child element will be displayed as if the parent had never existed.

#### HTML

```html
<div class="outer">
  <div>Inner div.</div>
</div>
```

#### CSS

```css
.outer {
  border: 2px solid red;
  width: 300px;
  display: contents;
}

.outer > div {
  border: 1px solid green;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-box)

## See also

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
  - [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
  - [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
  - [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)

- [Display: Contents Is Not a CSS Reset | Adrian Roselli](https://adrianroselli.com/2018/05/display-contents-is-not-a-css-reset.html)
- [More accessible markup with display: contents](https://hidde.blog/more-accessible-markup-with-display-contents/) by Hidde de Vries (2018)
