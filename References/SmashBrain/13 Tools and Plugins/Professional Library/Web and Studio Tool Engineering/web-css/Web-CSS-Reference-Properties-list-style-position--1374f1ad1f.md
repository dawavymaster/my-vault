---
title: MDN — `list-style-position` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: df3a009e083f549bda4ec5b336ece5b8755c47557170394890f5efde8e7e37bb
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 187
---

# MDN — `list-style-position` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`list-style` CSS property](Web-CSS-Reference-Properties-list-style--6a9651798c.md) · [`list-style-image` CSS property](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) · [`list-style-type` CSS property](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style-position/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style-position/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.list-style-position`

## Reference text

The **`list-style-position`** [CSS](Web-CSS--2f6ea8623d.md) property sets the position of the [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) relative to a list item.

[MDN InteractiveExample — CSS Demo: list-style-position](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

```css interactive-example-choice
list-style-position: inside;
```

```css interactive-example-choice
list-style-position: outside;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div>
    <p>NASA Notable Missions</p>
    <ul class="transition-all" id="example-element">
      <li>Apollo 11: First Human Landing</li>
      <li>City in Space: The International Space Station</li>
      <li>Great Observatory: The Hubble Space Telescope</li>
      <li>Everlasting Mars Rovers</li>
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

## Syntax

```css
/* Keyword values */
list-style-position: inside;
list-style-position: outside;

/* Global values */
list-style-position: inherit;
list-style-position: initial;
list-style-position: revert;
list-style-position: revert-layer;
list-style-position: unset;
```

### Values

This property is specified as one of the following keyword values:

- `inside`
  - : The [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) is the first element among the list item's contents.
- `outside`
  - : The [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) is outside the principal block box. This is the default value for [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md).

## Description

This property is applied to list items, i.e., elements with `{{cssxref("display")}}: list-item;`. [By default](https://html.spec.whatwg.org/multipage/rendering.html#lists) this includes [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements. Because this property is inherited, it can be set on the parent element (normally [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)) to let it apply to all list items.

If a block element is the first child of a list element declared as `list-style-position: inside`, then the block element is placed on the line after the marker-box.

It is often more convenient to use the shorthand [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

## Examples

### Setting list item position

#### HTML

```html
<p>List 1</p>
<ul class="inside">
  <li>List Item 1-1</li>
  <li>List Item 1-2</li>
  <li>List Item 1-3</li>
  <li>List Item 1-4</li>
</ul>
<p>List 2</p>
<ul class="outside">
  <li>List Item 2-1</li>
  <li>List Item 2-2</li>
  <li>List Item 2-3</li>
  <li>List Item 2-4</li>
</ul>
<p>List 3</p>
<ul class="inside-img">
  <li>List Item 3-1</li>
  <li>List Item 3-2</li>
  <li>List Item 3-3</li>
  <li>List Item 3-4</li>
</ul>
```

#### CSS

```css
.inside {
  list-style-position: inside;
  list-style-type: square;
}

.outside {
  list-style-position: outside;
  list-style-type: circle;
}

.inside-img {
  list-style-position: inside;
  list-style-image: url("star-solid.gif");
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-position)

## See also

- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md) shorthand
- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property
- [list-style-image](Web-CSS-Reference-Properties-list-style-image--8af21a7c54.md) property
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
