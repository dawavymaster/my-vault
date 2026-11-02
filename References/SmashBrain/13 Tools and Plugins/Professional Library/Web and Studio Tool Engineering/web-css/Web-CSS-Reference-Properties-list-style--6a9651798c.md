---
title: MDN — `list-style` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: cd42239991b64ae204bee6aa3fbe2d76f3ad7691592b42c70614dc3a371e0cbd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 588
---

# MDN — `list-style` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [ARIA: list role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.list-style`

## Reference text

The **`list-style`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property allows you to set all the list style properties at once.

[MDN InteractiveExample — CSS Demo: list-style](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

```css interactive-example-choice
list-style: square;
```

```css interactive-example-choice
list-style: inside;
```

```css interactive-example-choice
list-style: url("/shared-assets/images/examples/rocket.svg");
```

```css interactive-example-choice
list-style: none;
```

```css interactive-example-choice
list-style: georgian inside url("/shared-assets/images/examples/rocket.svg");
```

```css interactive-example-choice
list-style: georgian outside url("/non-existent.svg");
```

```html interactive-example
<section class="default-example" id="default-example">
  <div>
    <p>NASA Notable Missions</p>
    <ul class="transition-all" id="example-element">
      <li>Apollo</li>
      <li>Hubble</li>
      <li>Chandra</li>
      <li>Cassini-Huygens</li>
      <li>Spitzer</li>
    </ul>
  </div>
</section>
```

```css interactive-example
.default-example {
  font-size: 1.2rem;
}

#example-element {
  width: 100%;
  background: #be094b;
  color: white;
}

section {
  text-align: left;
  flex-direction: column;
}

hr {
  width: 50%;
  color: lightgray;
  margin: 0.5em;
}

.note {
  font-size: 0.8rem;
}

.note a {
  color: #009e5f;
}

@counter-style space-counter {
  symbols: "\1F680" "\1F6F8" "\1F6F0" "\1F52D";
  suffix: " ";
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md)
- [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)

## Syntax

```css
/* type */
list-style: square;

/* image */
list-style: url("../img/shape.png");

/* position */
list-style: inside;

/* two values */
list-style: georgian outside;
list-style: url("img/pip.svg") inside;

/* three values */
list-style: lower-roman url("img/shape.png") outside;

/* Keyword value */
list-style: none;

/* Global values */
list-style: inherit;
list-style: initial;
list-style: revert;
list-style: revert-layer;
list-style: unset;
```

The `list-style` property is specified as one, two, or three values in any order. If [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) and [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) are both set, the `list-style-type` is used as a fallback if the image is unavailable.

### Values

- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)
  - : A `<counter-style>`, [string](Web-CSS-Reference-Values-string--e0166458c2.md), or `none`. If omitted in the shorthand, it defaults to `disc`. See [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md).
- [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md)
  - : An [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image) or `none`. If omitted, it defaults to `none`. See [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md).
- [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
  - : Either `inside` or `outside`. If omitted, it defaults to `outside`. See [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md).
- `none`
  - : No list style is used.

## Description

The `list-style` property lets you customize the appearance of list items. The values of this property are applied to list items, including [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements and elements with `{{cssxref("display")}}: list-item;`.

### List style inheritance

Because the [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) longhand property is inherited, `list-style` can be set on a parent element (normally [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)) to make the same list styling apply to its list items. However, user-agent stylesheets set `list-style-type` on `<ul>`, `<ol>`, and [menu](../web-html/Web-HTML-Reference-Elements-menu--5ecc8573d8.md) elements, so nested lists use these default values instead of inheriting the ancestor list's `list-style`. The [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md) and [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) values normally inherit into nested lists. To make nested lists inherit the marker type as well, set `list-style` or `list-style-type` to `inherit` on the nested list elements.

For example, in cases like this:

```html live-sample___list-style-inherit
<ul>
  <li>One</li>
  <li>Two</li>
  <li>
    Three
    <ul>
      <li>Four</li>
      <li>Five</li>
      <li>Six</li>
    </ul>
  </li>
</ul>
```

Where a custom style is set on the outer list:

```css live-sample___list-style-inherit
body > ul {
  list-style: square;
}
```

The inner list won't inherit the custom style unless you set it to inherit:

```css live-sample___list-style-inherit
ul ul {
  list-style: inherit;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## Accessibility

Safari does not recognize ordered or unordered lists as lists in the accessibility tree if they have a `list-style` value of `none`, unless the list is nested within the [nav](../web-html/Web-HTML-Reference-Elements-nav--d0fb363bf0.md) navigation element. This [behavior is intentional](https://webkit.org/b/170179#c1) and is not considered a bug.

To ensure lists are announced as lists, include [`role="list"`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-list_role--3743061cbc.md) to [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) and [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) elements, especially if the list is not nested in a `<nav>`. This restores list semantics without affecting the design:

```html
<ul role="list">
  <li>An item</li>
  <li>Another item</li>
</ul>
```

If an ARIA `role` is not an option for your code, CSS can be used instead. Adding non-empty [pseudo-content](Web-CSS-Reference-Properties-content--d4510d39ad.md) such as text or images before each list item can restore list semantics, but impacts the visual appearance. Safari determines if the added pseudo-content suffices as accessible content, restoring list semantics if so. Generally, Safari considers text and images as sufficient, which is why the `content: "+ ";` shown below works (but requires additional styling to not affect the design).

```css
ul {
  list-style: none;
}

ul li::before {
  content: "+ ";
}
```

A declaration of `content: "";` (an empty string) is ignored, as are `content` values that contain only spaces, such as `content: " ";`.

These CSS workarounds should only be used when an HTML solution is unavailable, and only after testing to ensure that they don't result in unexpected behaviors that may negatively impact user experience.

- ['Fixing' Lists](https://www.scottohara.me/blog/2019/01/12/lists-and-safari.html) (2023)
- [VoiceOver and list-style-type: none](https://gerardkcohen.me/writing/2017/voiceover-list-style-type.html) (2017)
- [Understanding WCAG: Create content that can be presented in different ways](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding success criterion 1.3.1: Info and relationships | WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/info-and-relationships.html)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## Examples

### Setting list style type and position

#### HTML

```html
List 1
<ul class="one">
  <li>List Item1</li>
  <li>List Item2</li>
  <li>List Item3</li>
</ul>
List 2
<ul class="two">
  <li>List Item A</li>
  <li>List Item B</li>
  <li>List Item C</li>
</ul>
```

#### CSS

```css
.one {
  list-style: circle;
}

.two {
  list-style: square inside;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style)

## See also

- Component properties: [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md), [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md), and [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
