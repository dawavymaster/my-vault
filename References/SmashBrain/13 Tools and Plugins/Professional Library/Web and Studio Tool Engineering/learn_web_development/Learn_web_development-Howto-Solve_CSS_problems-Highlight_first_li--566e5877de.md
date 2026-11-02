---
title: MDN — How to highlight the first line of a paragraph
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_line
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: fa5973c26330b579a2ff53a34d4b4fe0a3ad783d451cafe46b816ff35ecf227c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 323
---

# MDN — How to highlight the first line of a paragraph

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [CSS selector structure](../web-css/Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) · [`::first-line` CSS pseudo-element](../web-css/Web-CSS-Reference-Selectors--first-line--ac44483be4.md) · [Pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_line) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_first_line/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_first_line/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you will find out how to highlight the first line of text in a paragraph, even if you don't know how long that line will be.

## Styling the first line of text

You would like to make the first line of a paragraph larger and bold. Wrapping a `<span>` around the first line means that you can style it however, if the first line becomes shorter due to a smaller viewport size, the styled text will wrap onto the next line.

## Using a pseudo-element

A [pseudo-element](https://developer.mozilla.org/en-US/docs/Web/CSS/pseudo-elements) can take the place of the `<span>`; however, it is more flexible — the exact content selected by a pseudo-element is calculated once the browser has rendered the content, so it will work even if the viewport size changes.

In this case we need to use the [::first-line](../web-css/Web-CSS-Reference-Selectors--first-line--ac44483be4.md) pseudo-element. It selects the first formatted line of each paragraph, meaning that you can style it as you require.

```html live-sample___highlight_first_line
<div class="wrapper">
  <p>
    Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
    daikon amaranth tatsoi tomatillo melon azuki bean garlic.
  </p>

  <p>
    Gumbo beet greens corn soko endive gumbo gourd. Parsley shallot courgette
    tatsoi pea sprouts fava bean collard greens dandelion okra wakame tomato.
    Dandelion cucumber earthnut pea peanut soko zucchini.
  </p>
</div>
```

```css live-sample___highlight_first_line
.wrapper p::first-line {
  font-weight: bold;
  font-size: 130%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_line)

> [!NOTE]
> All pseudo-elements act in this way. They behave as if you had inserted an element into the document, but they do so dynamically based on the content as it displays at runtime.

## Combining pseudo-elements with other selectors

In the example above, the pseudo-element selects the first line of every paragraph. To select only the first line of the first paragraph, you can combine it with another selector. In this case, we use the [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child) [pseudo-class](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md). This allows us to select the first line of the first child of `.wrapper` if that first child is a paragraph.

```html live-sample___highlight_first_line2
<div class="wrapper">
  <p>
    Veggies es bonus vobis, proinde vos postulo essum magis kohlrabi welsh onion
    daikon amaranth tatsoi tomatillo melon azuki bean garlic.
  </p>

  <p>
    Gumbo beet greens corn soko endive gumbo gourd. Parsley shallot courgette
    tatsoi pea sprouts fava bean collard greens dandelion okra wakame tomato.
    Dandelion cucumber earthnut pea peanut soko zucchini.
  </p>
</div>
```

```css live-sample___highlight_first_line2
.wrapper p:first-child::first-line {
  font-weight: bold;
  font-size: 130%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_line)

> [!NOTE]
> When combining pseudo-elements with other selectors in a [complex](../web-css/Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) or [compound](../web-css/Web-CSS-Guides-Selectors-Selector_structure--812e621b00.md) selector, the pseudo-elements must appear after all the other components in the selector in which they appear.

## See also

- The [pseudo-elements](https://developer.mozilla.org/en-US/docs/Web/CSS/pseudo-elements) reference page.
- [Learn CSS: Pseudo-classes and pseudo-elements](Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md).
