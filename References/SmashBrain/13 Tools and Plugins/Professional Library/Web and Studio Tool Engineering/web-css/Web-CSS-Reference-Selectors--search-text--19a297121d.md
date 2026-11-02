---
title: MDN — `::search-text` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e266f900d93f14a90929751cb981e8fd827d8db9f0c76555f463b60a3001102d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 593
upstream_status:
- experimental
---

# MDN — `::search-text` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`text-decoration` CSS property](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) · [`text-decoration-color` CSS property](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_search-text/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_search-text/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.search-text`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text)

The **`::search-text`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) applies styles to search results identified by the user agent's "Find" or "Find in page" text search feature.

[MDN InteractiveExample — CSS Demo: ::search-text](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text)

```css interactive-example
p::search-text {
  color: crimson;
  background-color: wheat;
}
```

```html interactive-example
<p>
  Using your browser's "Find in page" functionality, find a word or phrase that
  appears in this sentence, and note how, in supporting browsers, each result is
  highlighted using the specified custom styles.
</p>
```

## Syntax

```css
::search-text {
  /* ... */
}
```

## Description

Most browsers include some kind of in-page text search functionality, usually labeled "Find" or "Find in page". The `::search-text` pseudo-element, one of the [highlight pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md), allows you to apply a [limited set of styles](#allowable_properties) to the text results highlighted by the browser search functionality.

Not all browsers and browser versions highlight search results using in-page highlights that are stylable with CSS. In such cases, `::search-text` may be unimplemented or just ignored.

Using `::search-text` as a selector on its own will style browser search results appearing _anywhere_ on a page. If you want to only style browser search results appearing inside certain elements, you can combine `::search-text` with other selectors, for example `section::search-text`.

Additionally, `::search-text` can be combined with the [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) to provide specific styles to the currently-focused search result, for example:

```css
p::search-text {
  color: white;
  background-color: purple;
}

p::search-text:current {
  background-color: crimson;
}
```

### Inheritance model

The `::search-text` pseudo-element follows a special inheritance model common to all highlight pseudo-elements, wherein styles are inherited from both their parent elements and the pseudo-elements of their parents. For more details on how this inheritance works, see the [Highlight pseudo-elements inheritance](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) section.

### Allowable properties

A limited subset of CSS properties can be used with `::search-text`:

- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md)
- The [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) shorthand and associated longhand properties:
  - [text-decoration-line](Web-CSS-Reference-Properties-text-decoration-line--5c44bb29c5.md): the `grammar-error`, `spelling-error`, `line-through`, `none`, and `underline` values only.
  - [text-decoration-color](Web-CSS-Reference-Properties-text-decoration-color--8a0268d7b8.md)
  - [text-decoration-style](Web-CSS-Reference-Properties-text-decoration-style--82d6eedde8.md)
  - [text-decoration-thickness](Web-CSS-Reference-Properties-text-decoration-thickness--465694ba61.md)
  - [text-decoration-skip-ink](Web-CSS-Reference-Properties-text-decoration-skip-ink--118753128d.md)
- [text-underline-offset](Web-CSS-Reference-Properties-text-underline-offset--57ae41e39f.md)
- [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)

## Accessibility

**Override text search result styles sparingly**, especially when doing so for purely aesthetic reasons. For people experiencing cognitive concerns or who are less technologically literate, unexpected changes to these styles may hurt their understanding of the functionality.

A primary use case of `::search-text` is to increase color contrast compared to the default browser styling. When customizing highlighted text, it is important to ensure that the [contrast ratio between the foreground and background colors](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) is great enough for people to be able to perceive the content of the highlighted text.

## Examples

### Custom styles for text search results

This example shows how to use `::search-text` and `:current` to create custom styles for your browser's "Find in page" search results.

#### HTML

The HTML consists of a basic paragraph of text. We won't show the HTML source, both for brevity, and so that it is easier to navigate the search results in the rendered example.

```html hidden live-sample___custom-search-results
<p>
  Lorem ipsum dolor sit amet, consectetur adipiscing elit. Donec finibus est
  eget eros congue pellentesque. Etiam a augue accumsan, scelerisque nisl sit
  amet, lobortis nulla. Aliquam condimentum eu orci eu elementum. Donec
  porttitor quam et posuere commodo. Mauris rhoncus diam a scelerisque molestie.
  Integer sollicitudin risus dui, ut sagittis lorem laoreet eget. Duis eget
  pretium enim. Morbi tristique, diam sit amet gravida finibus, metus ex
  tincidunt nibh, ac volutpat urna purus et arcu. Donec risus risus, semper vel
  purus sit amet, gravida vestibulum est. Sed et tristique urna. Nam vel mi eget
  nisi consectetur elementum. Aenean faucibus aliquam cursus. Morbi posuere
  tincidunt velit, et sagittis quam sagittis in. Nam eget ante ultrices, auctor
  dui vel, euismod lacus. Vivamus tincidunt, sem ac sodales aliquet, tortor
  tortor consequat diam, nec tempor mi dui vel eros. Aliquam ac erat et metus
  egestas scelerisque.
</p>
```

#### CSS

In our CSS, we start by styling the `::search-text` pseudo-element. We give it custom [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), and [text-shadow](Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md) styles.

```css hidden live-sample___custom-search-results
html {
  font-family: "Helvetica", "Arial";
}

p {
  font-size: 1.5rem;
  line-height: 1.5;
  width: 90%;
  margin: 0 auto;
}
@layer no-support {
  body::before {
    background-color: wheat;
    display: block;
    text-align: center;
    padding: 1em 0;
  }
  @supports not selector(:current) {
    body::before {
      content: "Your browser doesn't support the :current pseudo-class.";
    }
  }
  @supports not selector(::search-text) {
    body::before {
      content: "Your browser doesn't support the ::search-text pseudo-element.";
    }
  }
}
```

```css live-sample___custom-search-results
::search-text {
  background-color: purple;
  color: white;
  text-shadow: 1px 1px 1px black;
}
```

Finally, we style the currently-focused search result via `::search-text:current`, providing it with a different `background-color` and some [text-decoration](Web-CSS-Reference-Properties-text-decoration--3a070b8a3a.md) styles so that it is distinguishable from the rest of the results.

```css live-sample___custom-search-results
::search-text:current {
  background-color: crimson;
  text-decoration-line: underline;
  text-decoration-color: yellow;
  text-decoration-thickness: 3px;
}
```

#### Result

The example renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text)

Try using the browser's find in page interface to find a word that appears multiple times in the example text, such as "aliquam", "amet", or "tortor". Move between the previous and next results to check out the `:current` styling.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::search-text)

## See also

- [:current](Web-CSS-Reference-Selectors--current--158e2f6174.md)
- [Highlight pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)
- [CSS pseudo-elements](Web-CSS-Guides-Pseudo-elements--65c0340b34.md) module
