---
title: MDN — How to add a shadow to an element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_shadow
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6c404cd128244305eac73c48595e83ada28370a817ec56db972c0b588ecef572
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 209
---

# MDN — How to add a shadow to an element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Advanced styling effects](Learn_web_development-Core-Styling_basics-Advanced_styling_effect--e6334b2834.md) · [Box-shadow generator](../web-css/Web-CSS-Guides-Backgrounds_and_borders-Box-shadow_generator--816a0e3408.md) · [`box-shadow` CSS property](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) · [`text-shadow` CSS property](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_shadow) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/add_a_shadow/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/add_a_shadow/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you can find out how to add a shadow to any box on your page.

## Adding box shadows

Shadows are a common design feature that can help elements stand out on your page. In CSS, shadows on the boxes of elements are created using the [box-shadow](../web-css/Web-CSS-Reference-Properties-box-shadow--3671c335c8.md) property (if you want to add a shadow to the text itself, you need [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)).

The `box-shadow` property takes a number of values:

- The offset on the x-axis
- The offset on the y-axis
- A blur radius
- A spread radius
- A color
- The `inset` keyword

In the example below we have set the X and Y axes to 5px, the blur to 10px and the spread to 2px. I am using a semi-transparent black as my color. Play with the different values to see how they change the shadow.

```html live-sample___box-shadow-button
<div class="wrapper">
  <button class="shadow">box-shadow</button>
</div>
```

```css hidden live-sample___box-shadow-button
.wrapper {
  height: 150px;
  display: flex;
  align-items: center;
  justify-content: center;
}

button {
  padding: 5px 10px;
  border: 0;
  border-radius: 5px;
  font-weight: bold;
  font-size: 140%;
  background-color: #db1f48;
  color: white;
}
```

```css live-sample___box-shadow-button
.shadow {
  box-shadow: 5px 5px 10px 2px rgb(0 0 0 / 0.8);
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Add_a_shadow)

> [!NOTE]
> We are not using `inset` in this example, this means that the shadow is the default drop shadow with the box on top of the shadow. Inset shadows appear inside the box as if the content were pushed back into the page.

## See also

- The [Box shadow generator](../web-css/Web-CSS-Guides-Backgrounds_and_borders-Box-shadow_generator--816a0e3408.md)
- [Learn CSS: Advanced styling effects](Learn_web_development-Core-Styling_basics-Advanced_styling_effect--e6334b2834.md)
