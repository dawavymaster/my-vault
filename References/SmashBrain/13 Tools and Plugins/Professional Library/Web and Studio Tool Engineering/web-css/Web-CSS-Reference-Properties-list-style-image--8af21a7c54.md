---
title: MDN — `list-style-image` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 26e8385f71f3b88990ca18b86f6352db4c53bc255b8f87ab5b4e45a5eacbef3a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — `list-style-image` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) · [`list-style` CSS property](Web-CSS-Reference-Properties-list-style--6a9651798c.md) · [`list-style-position` CSS property](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style-image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/list-style-image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.list-style-image`

## Reference text

The **`list-style-image`** [CSS](Web-CSS--2f6ea8623d.md) property sets an image to be used as the list item marker.

It is often more convenient to use the shorthand [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md).

[MDN InteractiveExample — CSS Demo: list-style-image](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

```css interactive-example-choice
list-style-image: url("/shared-assets/images/examples/rocket.svg");
```

```css interactive-example-choice
list-style-image: none;
```

```html interactive-example
<section class="default-example" id="default-example">
  <div>
    <p>NASA Notable Missions</p>
    <ul class="transition-all unhighlighted" id="example-element">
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

> [!NOTE]
> This property is applied to list items, i.e., elements with `{{cssxref("display")}}: list-item;` [by default](https://html.spec.whatwg.org/multipage/rendering.html#lists) this includes [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) elements. Because this property is inherited, it can be set on the parent element (normally [ol](../web-html/Web-HTML-Reference-Elements-ol--d71f44885f.md) or [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md)) to let it apply to all list items.

## Syntax

```css
/* Keyword value */
list-style-image: none;

/* <url> values */
list-style-image: url("star-solid.gif");

/* valid image values */
list-style-image: linear-gradient(to left bottom, red, blue);

/* Global values */
list-style-image: inherit;
list-style-image: initial;
list-style-image: revert;
list-style-image: revert-layer;
list-style-image: unset;
```

### Values

This property is specified as a single value from the following list:

- [image](https://developer.mozilla.org/en-US/docs/Web/CSS/image)
  - : A valid image to use as the marker.
- `none`
  - : Specifies that no image is used as the marker. If this value is set, the marker defined in [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) will be used instead. This is the default value for [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

## Examples

### Using a url value

This example has a star as a marker, which we include using the [&lt;url&gt;](Web-CSS-Reference-Values-url_value--400b4d5840.md) image function.

#### HTML

```html
<ul>
  <li>Item 1</li>
  <li>Item 2</li>
</ul>
```

#### CSS

```css
ul {
  list-style-image: url("star-solid.gif");
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

### Using a gradient

This example has a [CSS gradient](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) as a marker, which we create uses the [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md) image function.

#### HTML

```html
<ul>
  <li>Item 1</li>
  <li>Item 2</li>
</ul>
```

#### CSS

```css
ul {
  font-size: 200%;
  list-style-image: linear-gradient(to left bottom, red, blue);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/list-style-image)

## See also

- [list-style](Web-CSS-Reference-Properties-list-style--6a9651798c.md) shorthand
- [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) property
- [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md) property
- [::marker](Web-CSS-Reference-Selectors--marker--63e857b3fa.md) pseudo-element
- [CSS lists and counters](Web-CSS-Guides-Lists--d8a05b0195.md) module
- [CSS counter styles](Web-CSS-Guides-Counter_styles--14e515aa8a.md) module
