---
title: MDN — `::details-content` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 42076c91a4df81f97ccef34d67c053013bcccaba4d721338b85eb0d091163edc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 309
---

# MDN — `::details-content` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`content-visibility` CSS property](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) · [`transition` CSS property](Web-CSS-Reference-Properties-transition--5d723926a0.md) · [`transition-behavior` CSS property](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_details-content/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_details-content/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.details-content`

## Reference text

The **`::details-content`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) represents the expandable/collapsible contents of a [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.

[MDN InteractiveExample — CSS Demo: ::details-content](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content)

```css interactive-example
details[open]::details-content {
  color: dodgerblue;
  padding: 0.5em;
  border: thin solid grey;
}
```

```html interactive-example
<details open>
  <summary>Example summary</summary>
  <p>Lorem ipsum dolor sit amet consectetur adipisicing elit.</p>
  <p>
    Architecto cupiditate ea optio modi quas sequi, esse libero asperiores
    debitis eveniet commodi hic ad.
  </p>
</details>
```

## Syntax

```css
selector::details-content
```

## Examples

### Basic example

This example demonstrates basic usage of the `::details-content` pseudo-element to style the content of a [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element.

#### HTML

Our `<details>` element includes a [summary](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md) element, whose contents will always be visible. The details content includes a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element.

```html
<details>
  <summary>Click me</summary>
  <p>Here is some content</p>
</details>
```

#### CSS

We set a [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) on the `::details-content` pseudo-element:

```css
details::details-content {
  background-color: #a29bfe;
}
```

#### Result

Click on the summary to view the detail contents.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content)

### Transition example

In this example the `::details-content` pseudo-element is used to set a transition on the content of the [details](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) element so that it smoothly fades into view when expanded, and fades out again when collapsed.

#### HTML

The HTML is the same as in the previous example.

```html
<details>
  <summary>Click me</summary>
  <p>Here is some content</p>
</details>
```

#### CSS

To achieve our transition, we specify two separate transitions inside the [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) shorthand property:

- The [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) property is given a basic transition over `600ms` to create the fade-in/fade-out effect.
- The [content-visibility](Web-CSS-Reference-Properties-content-visibility--14e369d9af.md) property (which is toggled between `hidden` and `visible` when the `<details>` content is expanded/collapsed) is given a `600ms` transition with the [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) value `allow-discrete` specified. This opts the browser into having a transition started on `content-visibility`, the animation behavior of which is [discrete](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md). The effect is that the content is visible for the entire duration of the transition, allowing other transitions to be seen. If this transition was not included, the content would immediately disappear when the `<details>` content was collapsed — you wouldn't see the smooth fade-out.

```css
details::details-content {
  opacity: 0;
  transition:
    opacity 600ms,
    content-visibility 600ms allow-discrete;
}

details[open]::details-content {
  opacity: 1;
}
```

#### Result

To see the animation, toggle the visibility of the detail contents by clicking on the summary.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::details-content)

## See also

- [`<details>`](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md)
- [`<summary>`](../web-html/Web-HTML-Reference-Elements-summary--cd700ab5a7.md)
