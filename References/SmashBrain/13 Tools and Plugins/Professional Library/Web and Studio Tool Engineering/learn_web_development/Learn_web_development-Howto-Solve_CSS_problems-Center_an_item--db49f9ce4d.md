---
title: MDN — How to center an item
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Center_an_item
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 7c21df8ce944cdf244792ed5a0093ed8a74b25a94ba30260c9e48e2f82491ac4
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 188
---

# MDN — How to center an item

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) · [Box alignment in flexbox](../web-css/Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md) · [Box alignment in grid layout](../web-css/Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md) · [CSS flexible box layout](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`align-items` CSS property](../web-css/Web-CSS-Reference-Properties-align-items--a05351cdc5.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Center_an_item) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/center_an_item/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/center_an_item/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you can find out how to center an item inside another element, both horizontally and vertically.

## Center a box

To center one box inside another using CSS you will need to use [CSS box alignment](../web-css/Web-CSS-Guides-Box_alignment--002ccb327f.md) properties on the parent container. As these alignment properties do not yet have browser support for block and inline layout you will need to make the parent a [flex](../web-css/Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) or [grid](../web-css/Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) container to turn on the ability to use alignment.

In the example below we have given the parent container `display: flex`; then set [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md) to center to align it horizontally, and [align-items](../web-css/Web-CSS-Reference-Properties-align-items--a05351cdc5.md) to center to align it vertically.

```html live-sample___center
<div class="wrapper">
  <div class="box">center me!</div>
</div>
```

```css live-sample___center
.wrapper {
  height: 200px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.box {
  background-color: rgb(69 164 181);
  border-radius: 5px;
  padding: 10px;
  color: white;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Center_an_item)

> [!NOTE]
> You can use this technique to do any kind of alignment of one or more elements inside another. In the example above you can try changing the values to any valid values for [justify-content](../web-css/Web-CSS-Reference-Properties-justify-content--63a1418125.md) and [align-items](../web-css/Web-CSS-Reference-Properties-align-items--a05351cdc5.md).

## See also

- [Box alignment in flexbox](../web-css/Web-CSS-Guides-Box_alignment-In_flexbox--4c2696d4de.md)
- [Box alignment in grid layout](../web-css/Web-CSS-Guides-Box_alignment-In_grid_layout--764d808a9f.md)
