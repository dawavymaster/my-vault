---
title: MDN — `inherit` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: bbd8803d926b0cb9ec73c5c92b7d1643bb1328654b8a7d560384173bbd3846f6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — `inherit` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`initial` CSS keyword](Web-CSS-Reference-Values-initial--d348bd4396.md) · [`revert` CSS keyword](Web-CSS-Reference-Values-revert--2246e4698c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/inherit/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/inherit/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.inherit`

## Reference text

The **`inherit`** [CSS](Web-CSS--2f6ea8623d.md) keyword causes the element to take the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the property from its parent element. It can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md).

For [inherited properties](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md), this reinforces the default behavior, and is only needed to override another rule.

> [!NOTE]
> Inheritance is always from the parent element in the document tree, even when the parent element is not the containing block.

## Examples

### Basic usage

In this example, we demonstrate the effect of the `inherit` keyword by comparing two paragraphs with nested elements: the inline elements in one use their browser default styles, while those in the other inherit individual property values from their parent.

#### HTML

We include two identical paragraphs with several inline elements.

```html
<p>
  This paragraph has <em>emphasized text</em>, <strong>strong text</strong>, and
  <a href="#">a link to top</a>.
</p>
<p>
  This paragraph has <em>emphasized text</em>, <strong>strong text</strong>, and
  <a href="#">a link to top</a>.
</p>
```

#### CSS

We don't style the inline elements in the first paragraph, so they use their default browser styles.
In the second paragraph, we set properties on each inline element to `inherit`, so they get the computed styles from the parent [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element.

```css
p:nth-of-type(2) {
  a {
    text-decoration: inherit;
    color: inherit;
  }
  em {
    font-style: inherit;
  }
  strong {
    font-weight: inherit;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit)

### Inheriting all property values

In this example, we use the same HTML as in the previous example to demonstrate the issues that can occur when the `inherit` keyword is applied to all properties.

```html hidden
<p>
  This paragraph has <em>emphasized text</em>, <strong>strong text</strong>, and
  <a href="#">a link to top</a>.
</p>
<p>
  This paragraph has <em>emphasized text</em>, <strong>strong text</strong>, and
  <a href="#">a link to top</a>.
</p>
```

#### CSS

In the second paragraph, instead of setting individual properties to `inherit`, we set the [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) property on all inline elements to `inherit`, so they all get computed styles from their parent [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md).

```css
p:nth-of-type(2) > * {
  all: inherit;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit)

Notice how the inline element inherit all the properties of the parent `<p>`, including the paragraph's block-level [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value. This is likely not the effect you would want.

### Excluding selected elements from a rule

This example demonstrates how the `inherit` keyword can be used to exclude selected elements from a color rule, allowing them to use their parent's color instead.

#### HTML

We include some semantically structured content.

```html
<header>
  <h1>This is my blog</h1>
  <h2>This is the subtitle of my blog in the HEADER</h2>
  <p>My blog is not very interesting</p>
</header>
<main>
  <h2>This first blog post in MAIN</h2>
  <p>I really have nothing to say.</p>
  <section>
    <h2>This second blog post is in a SECTION within MAIN</h2>
    <p>
      It is in a section because it is important even though it isn't the least
      bit interesting.
    </p>
  </section>
</main>
<footer>
  <h2>Contact in FOOTER</h2>
  <p>Find me on Mastodon</p>
  <section>
    <h2>Copyright in SECTION within FOOTER</h2>
    <p>1996</p>
  </section>
</footer>
```

#### CSS

We set the text color of the `<main>` element to `blue` and all `<h2>` elements to `green` in `monospace` font. The `<h2>` elements inside a `<section>` are set to `inherit` their parent's text color.

```css
main {
  color: blue;
}

h2 {
  color: green;
  font-family: monospace;
}

section h2 {
  color: inherit;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit)

The `<h2>` elements are all `green`. However, if they are nested in a [section](../web-html/Web-HTML-Reference-Elements-section--172d75b2e5.md) element, they inherit their color from their parent, which is `blue` within [main](../web-html/Web-HTML-Reference-Elements-main--406ead69db.md). The default text color is black otherwise.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/inherit)

## See also

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md), [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md), and [unset](Web-CSS-Reference-Values-unset--e193069961.md) keywords
- [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md)
