---
title: MDN — Stacking without the z-index property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_without_z-index
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6d20e799f23b2d3ca98327432bd5e19b11254903bd3535a10bdd6980024816ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 195
---

# MDN — Stacking without the z-index property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) · [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md) · [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md) · [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md) · [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md) · [`flex` CSS property](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_without_z-index) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_without_z-index/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/positioned_layout/stacking_without_z-index/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

When the [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) property is not specified on any element, elements are stacked in the following order (from bottom to top):

1. The background and borders of the root element.
2. Descendant non-positioned elements, in order of appearance in the HTML.
3. Descendant positioned elements, in order of appearance in the HTML.

See [types of positioning](Web-CSS-Reference-Properties-position--eb23718820.md) for an explanation of positioned and non-positioned elements.

Keep in mind, when the [order](Web-CSS-Reference-Properties-order--b618d756a5.md) property alters rendering from the _order of appearance in the HTML_ within [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md) containers, it similarly affects the order for stacking context.

## Example

In this example, DIV #1 through DIV #4 are positioned elements. DIV #5 is static, and so is drawn below the other four elements, even though it comes later in the HTML markup.

### HTML

```html
<div id="abs1" class="absolute">
  <strong>DIV #1</strong><br />position: absolute;
</div>
<div id="rel1" class="relative">
  <strong>DIV #2</strong><br />position: relative;
</div>
<div id="rel2" class="relative">
  <strong>DIV #3</strong><br />position: relative;
</div>
<div id="abs2" class="absolute">
  <strong>DIV #4</strong><br />position: absolute;
</div>
<div id="sta1" class="static">
  <strong>DIV #5</strong><br />position: static;
</div>
```

### CSS

```css
strong {
  font-family: sans-serif;
}

div {
  padding: 10px;
  border: 1px dashed;
  text-align: center;
}

.static {
  position: static;
  height: 80px;
  background-color: #ffffcc;
  border-color: #999966;
}

.absolute {
  position: absolute;
  width: 150px;
  height: 350px;
  background-color: #ffdddd;
  border-color: #990000;
  opacity: 0.7;
}

.relative {
  position: relative;
  height: 80px;
  background-color: #ccffcc;
  border-color: #669966;
  opacity: 0.7;
}

#abs1 {
  top: 10px;
  left: 10px;
}

#rel1 {
  top: 30px;
  margin: 0px 50px;
}

#rel2 {
  top: 15px;
  left: 20px;
  margin: 0px 50px;
}

#abs2 {
  top: 10px;
  right: 10px;
}

#sta1 {
  background-color: #ffffcc;
  margin: 0px 50px;
}
```

## Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Positioned_layout/Stacking_without_z-index)

## See also

- [Understanding z-index](Web-CSS-Guides-Positioned_layout-Understanding_z-index--8a1e2f1ba1.md)
- [Using z-index](Web-CSS-Guides-Positioned_layout-Using_z-index--8b6f2f0740.md)
- [Stacking context](Web-CSS-Guides-Positioned_layout-Stacking_context--16209137e3.md)
- [Stacking floating elements](Web-CSS-Guides-Positioned_layout-Stacking_floating_elements--169c7c04b1.md)
- [CSS positioned layout](Web-CSS-Guides-Positioned_layout--463ace1036.md) module
