---
title: MDN — How to highlight a paragraph that comes after a heading
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_para_after_h1
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 1ae21bfc5ec9497abb7e3d7f1bded29510ea87bdb56be02cfd8cf22c4f2d11c3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 190
---

# MDN — How to highlight a paragraph that comes after a heading

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic CSS selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md) · [Combinators](Learn_web_development-Core-Styling_basics-Combinators--559ec5cac0.md) · [CSS selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) · [`<h1>–<h6>` HTML section heading elements](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) · [`<p>` HTML paragraph element](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_para_after_h1) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_para_after_h1/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_para_after_h1/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you can find out how to highlight a paragraph that comes directly after a heading.

## Styling the first paragraph after a heading

A common pattern is to style the first paragraph in an article differently to the ones that come after it. Usually this first paragraph will come right after a heading, and if this is the case in your design you can use that combination of elements to target the paragraph.

## The next-sibling combinator

CSS has a group of [CSS Selectors](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) which are referred to as **combinators**, because they select things based on a combination of selectors. In our case, we will use the [next-sibling combinator](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/Next-sibling_combinator). This combinator selects an element based on it being next to another element. In our HTML we have a [h1](../web-html/Web-HTML-Reference-Elements-Heading_Elements--6534e8f235.md) followed by a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md). The `<p>` is the next sibling of the `<h1>` so we can select it with `h1 + p`.

```html live-sample___highlight_h1_plus_para
<div class="wrapper">
  <h1>A heading</h1>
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

```css live-sample___highlight_h1_plus_para
.wrapper h1 + p {
  font-weight: bold;
  font-size: 130%;
  color: rebeccapurple;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_para_after_h1)

## See also

- [Learn CSS: Basic selectors](Learn_web_development-Core-Styling_basics-Basic_selectors--408f881c39.md)
- [Learn CSS: Combinators](Learn_web_development-Core-Styling_basics-Combinators--559ec5cac0.md)
