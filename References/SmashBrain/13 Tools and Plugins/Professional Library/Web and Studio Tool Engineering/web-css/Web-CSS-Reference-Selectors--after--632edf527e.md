---
title: MDN — `::after` CSS pseudo-element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6f3d8543797477bd6c2b68161e8d470ba50921f38ae53904056aa634ac7a5b18
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 599
---

# MDN — `::after` CSS pseudo-element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`content` CSS property](Web-CSS-Reference-Properties-content--d4510d39ad.md) · [`z-index` CSS property](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) · [`::before` CSS pseudo-element](Web-CSS-Reference-Selectors--before--6ca277e890.md) · [`::marker` CSS pseudo-element](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) · [Pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_after/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_doublecolon_after/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-element`
- browser-compat: `css.selectors.after`

## Reference text

In CSS, **`::after`** creates a [pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) that is the last child of the selected element. It is often used to add cosmetic content to an element with the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property. It is inline by default.

[MDN InteractiveExample — CSS Demo: ::after](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

```css interactive-example
a::after {
  content: " (" attr(href) ")";
}

.dead-link {
  text-decoration: line-through;
}

.dead-link::after {
  content: url("/shared-assets/images/examples/warning.svg");
  display: inline-block;
  width: 12px;
  height: 12px;
}
```

```html interactive-example
<p>
  The sailfish is named for its sail-like dorsal fin and is widely considered
  the fastest fish in the ocean.
  <a href="https://en.wikipedia.org/wiki/Sailfish"
    >You can read more about it here</a
  >.
</p>

<p>
  The red lionfish is a predatory scorpionfish that lives on coral reefs of the
  Indo-Pacific Ocean and more recently in the western Atlantic.
  <a href="" class="dead-link">You can read more about it here</a>.
</p>
```

## Syntax

```css-nolint
::after {
  content: /* value */;
  /* properties */
}
```

## Description

The `::after` pseudo-element is an inline box generated as an immediate child of the element it is associated with, or the "originating element". It is often used to add cosmetic content to an element via the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property, such as icons, quote marks, or other decoration.

`::after` pseudo-elements can't be applied to _[replaced elements](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements)_ such as [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md), whose contents are determined by external resources and not affected by the current document's styles.

An `::after` pseudo-element with a [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) value of `list-item` behaves like a list item, and can therefore generate a [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element just like an [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) element.

If the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property is not specified, has an invalid value, or has `normal` or `none` as a value, then the `::after` pseudo-element is not rendered. It behaves as if `display: none` is set.

> [!NOTE]
> The [Selectors Level 3](https://drafts.csswg.org/selectors-3/#gen-content) specification introduced the double-colon notation `::after` to distinguish [pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) from [pseudo-elements](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md). Browsers also accept single-colon notation `:after`, introduced in CSS2.

By default, the `::before` and `::after` pseudo-elements share the same stacking context as their parent. If no [z-index](Web-CSS-Reference-Properties-z-index--251e9b18fb.md) is explicitly set, the `::after` pseudo-element's generated content will appear above the `::before` pseudo-element's generated content because `::after` is rendered later in the DOM flow.

## Accessibility

Using an `::after` pseudo-element to add content is discouraged, as it is not reliably accessible to screen readers.

## Examples

### Basic usage

Let's create two classes: one for boring paragraphs and one for exciting ones. We can use these classes to add pseudo-elements to the end of paragraphs.

#### HTML

```html
<p class="boring-text">Here is some plain old boring text.</p>
<p>Here is some normal text that is neither boring nor exciting.</p>
<p class="exciting-text">Contributing to MDN is fun.</p>
```

#### CSS

```css
.exciting-text::after {
  content: " <- EXCITING!";
  color: darkgreen;
  font-weight: bolder;
}

.boring-text::after {
  content: " <- BORING";
  color: darkviolet;
  font-weight: bolder;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

### Decorative example

We can style text or images in the [content](Web-CSS-Reference-Properties-content--d4510d39ad.md) property almost any way we want.

#### HTML

```html
<span class="ribbon">Look at the orange box after this text. </span>
```

#### CSS

```css
.ribbon {
  background-color: #5bc8f7;
}

.ribbon::after {
  content: "This is a fancy orange box.";
  background-color: #ffba10;
  border-color: black;
  border-style: dotted;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

### Tooltips

This example uses `::after`, in conjunction with the [`attr()`](Web-CSS-Reference-Values-attr--68550c2d17.md) CSS expression and a `data-description` [custom data attribute](../web-html/Web-HTML-Reference-Global_attributes-data--7e27deb45f.md), to create tooltips. No JavaScript is required!

We can also support keyboard users with this technique, by adding a `tabindex` of `0` to make each `span` keyboard focusable, and using a CSS `:focus` selector. This shows how flexible `::before` and `::after` can be, though for the most accessible experience a semantic disclosure widget created in some other way (such as with [details and summary](../web-html/Web-HTML-Reference-Elements-details--dfab6d31e7.md) elements) is likely to be more appropriate.

#### HTML

```html
<p>
  Here we have some
  <span tabindex="0" data-description="collection of words and punctuation">
    text
  </span>
  with a few
  <span tabindex="0" data-description="small popups that appear when hovering">
    tooltips</span
  >.
</p>
```

#### CSS

```css
span[data-description] {
  position: relative;
  text-decoration: underline;
  color: blue;
  cursor: help;
}

span[data-description]:hover::after,
span[data-description]:focus::after {
  content: attr(data-description);
  position: absolute;
  left: 0;
  top: 24px;
  min-width: 200px;
  border: 1px #aaaaaa solid;
  border-radius: 10px;
  background-color: #ffffcc;
  padding: 12px;
  color: black;
  font-size: 14px;
  z-index: 1;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

### `::after::marker` nested pseudo-elements

The `::after::marker` [nested pseudo-element](Web-CSS-Reference-Selectors-Pseudo-elements--4bf71bd00a.md) selects the list [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) of an `::after` pseudo-element that is itself a list item, that is, it has its [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property set to `list-item`.

In this demo, we generate extra list items before and after a list navigation menu using `::before` and `::after` (setting them to `display: list-item` so they behave like list items). We then use `ul::before::marker` and `ul::after::marker` to give their list markers a different color.

#### HTML

```html
<ul>
  <li><a href="#">Introduction</a></li>
  <li><a href="#">Getting started</a></li>
  <li><a href="#">Understanding the basics</a></li>
</ul>
```

#### CSS

```css
ul {
  font-size: 1.5rem;
  font-family: "Helvetica", "Arial", sans-serif;
}

ul::before,
ul::after {
  display: list-item;
  color: orange;
}

ul::before {
  content: "Start";
}

ul::after {
  content: "End";
}

ul::before::marker,
ul::after::marker {
  color: red;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

While the list bullets of the three navigation items are generated because they are `<li>` elements, "Start" and "End" have been inserted via pseudo-elements and `::marker` is used to style their bullets.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/::after)

## See also

- [::before](Web-CSS-Reference-Selectors--before--6ca277e890.md)
- [content](Web-CSS-Reference-Properties-content--d4510d39ad.md)
