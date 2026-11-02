---
title: MDN — How to highlight the first paragraph
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_para
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: de05b3a3b323e07195ce12b9e7b360ac455874f221683c4172b982b538b69414
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 205
---

# MDN — How to highlight the first paragraph

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Pseudo-classes and pseudo-elements](Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md) · [Pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_para) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_first_para/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/learn_web_development/howto/solve_css_problems/highlight_first_para/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `learn-faq`

## Reference text

In this guide you can find out how to highlight the first paragraph inside a container.

## Styling the first paragraph

You would like to make the first paragraph larger and bold. You could add a class to the first paragraph and select it that way, however using a pseudo-class selector is more flexible — it means that you can target the paragraph based on its location in the document, and you won't have to manually move the class if the source order changes.

## Using a pseudo-class

A [pseudo-class](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) acts as if you have applied a class; however, rather than using a class selector CSS selects based on the document structure. There are a number of different pseudo-classes that can select different things. In our case we are going to use [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child). This will select the element that is the first-child of a parent.

```html live-sample___highlight_first_para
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

```css live-sample___highlight_first_para
.wrapper p:first-child {
  font-weight: bold;
  font-size: 130%;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Learn_web_development/Howto/Solve_CSS_problems/Highlight_first_para)

You can try changing [:first-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:first-child) to [:last-child](https://developer.mozilla.org/en-US/docs/Web/CSS/:last-child) in the live example above, and you will select the last paragraph.

Whenever you need to target something in your document, you can check to see if one of the available [pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) can do it for you.

## See also

- The [pseudo-classes](../web-css/Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) reference page.
- [Learn CSS: Pseudo-classes and pseudo-elements.](Learn_web_development-Core-Styling_basics-Pseudo_classes_and_elem--49c81f49de.md)
