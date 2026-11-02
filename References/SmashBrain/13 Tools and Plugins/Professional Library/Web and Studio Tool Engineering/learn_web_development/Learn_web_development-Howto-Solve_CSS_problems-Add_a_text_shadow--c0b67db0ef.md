---
title: MDN — How to add a shadow to text
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_text_shadow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 329af830b0bca9632aafc6d1971609d17f52d4cf8c8007deb5b356ad874a3c10
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 182
---

# MDN — How to add a shadow to text

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [How to add a shadow to an element](Learn_web_development-Howto-Solve_CSS_problems-Add_a_shadow--3ef8fd7d16.md) · [Color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) · [`text-shadow` CSS property](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_text_shadow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/add_a_text_shadow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/add_a_text_shadow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide, you'll learn how to add a shadow to any text on your page.

## Adding shadows to text

Our [guide to adding a shadow to boxes](Learn_web_development-Howto-Solve_CSS_problems-Add_a_shadow--3ef8fd7d16.md) explains how to add a shadow to any element on your page. However, that technique only adds shadows to the element's surrounding box. To add a drop shadow to the text itself, you need a different CSS property: [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md).

The `text-shadow` property takes a number of values:

- The offset on the x-axis
- The offset on the y-axis
- A blur radius
- A color

In the example below, we have set the x-axis offset to `2px`, the y-axis offset to `4px`, the blur radius to `4px`, and the color to a semi-transparent blue. Play with the different values to see how they change the shadow effect.

```html live-sample___text-shadow
<div class="wrapper">
  <h1>Adding a shadow to text</h1>
</div>
```

```css live-sample___text-shadow
h1 {
  color: royalblue;
  text-shadow: 2px 4px 4px rgb(46 91 173 / 0.6);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_text_shadow)

> [!NOTE]
> When adding text shadows, you might unintentionally make the text difficult to read. Ensure that your choices offer sufficient [color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) to keep your text readable.
