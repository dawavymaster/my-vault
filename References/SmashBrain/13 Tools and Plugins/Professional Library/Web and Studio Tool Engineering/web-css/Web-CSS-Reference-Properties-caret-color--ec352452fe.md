---
title: MDN — `caret-color` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c7109a70f0f7c602500b31b2f707c4d59ad1f7dac4b92f841ba8441d976168c0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 659
---

# MDN — `caret-color` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [`animation-duration` CSS property](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) · [`appearance` CSS property](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) · [`background-color` CSS property](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) · [`caret` CSS property](Web-CSS-Reference-Properties-caret--a7cf554199.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/caret-color/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/caret-color/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.caret-color`

## Reference text

The **`caret-color`** [CSS](Web-CSS--2f6ea8623d.md) property sets the color of the **insertion caret**, sometimes referred to as the **text input cursor**. This is the visible marker appearing at the insertion point where the next character typed will be added or where the next character deleted will be removed.

The `caret-color` property can also be set as part of the [caret](Web-CSS-Reference-Properties-caret--a7cf554199.md) shorthand property.

[MDN InteractiveExample — CSS Demo: caret-color](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

```css interactive-example-choice
caret-color: red;
```

```css interactive-example-choice
caret-color: auto;
```

```css interactive-example-choice
caret-color: transparent;
```

```html interactive-example
<section class="default-example container" id="default-example">
  <div>
    <p>Enter text in the field to see the caret:</p>
    <p><input id="example-element" type="text" /></p>
  </div>
</section>
```

```css interactive-example
#example-element {
  font-size: 1.2rem;
}
```

## Syntax

```css
/* Keyword values */
caret-color: auto;
caret-color: transparent;
caret-color: currentColor;

/* <color> values */
caret-color: red;
caret-color: #5729e9;
caret-color: rgb(0 200 0);
caret-color: hsl(228deg 4% 24% / 80%);

/* Global values */
caret-color: inherit;
caret-color: initial;
caret-color: revert;
caret-color: revert-layer;
caret-color: unset;
```

### Values

This property is specified as a single value from the following list:

- `auto`
  - : Generally resolves to [`currentColor`](Web-CSS-Reference-Values-color_value--d48afe8bad.md), the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) of the text that will be modified.

- [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
  - : The color of the caret.

## Description

An insertion caret is a visible indicator of the spot within editable text — or within an element that accepts text input — where content will be inserted (or deleted) by the user. The caret is typically a thin vertical line indicating where the addition or deletion of characters will occur. It generally blinks (flashes on and off), so it is more noticeable. The caret only appears when the editable element has focus. By default, this caret is the color of the text. The `caret-color` property can be used to set the color of this caret to something other than the `currentColor`, or to reset a colored caret back to its default.

The `auto` value sets the insertion caret to `currentColor`, which is the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) of the text that is being added or deleted. User agents may choose a different color to ensure good visibility and contrast with the surrounding content, taking into account the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color), [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md), shadows, and other factors. In practice, however, all browsers use the current color by default, and when `caret-color` is set to `auto`. You can set any valid `<color>` as the value.

### Understanding insertion carets

The insertion caret, and therefore this property, only applies to text or elements that can accept text input. The caret appears in focused user interface elements where users can update content, such as [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements that accept freeform text, the [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element, and elements with the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set.

The caret may appear in `<input>` elements of type `password`, `text`, `search`, `tel`, and `email`. No caret exists with date, `color`, `hidden`, `radio`, or `checkbox` input types. Some browsers display a caret with the `number` input type. It is possible in some browsers to make a caret appear in elements that never have text content — for example, by setting [`appearance: none`](Web-CSS-Reference-Properties-appearance--57c927fd1b.md) and adding the `contenteditable` attribute. However, this is not recommended.

A caret may be displayed in an editable element or its descendants, provided the editability is not disabled, for example by setting a descendant element's `contentEditable` attribute to `false`. If an element is not editable or selectable, for example if [user-select](Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md) is set to `none`, the caret should not appear.

### Caret versus cursor

There are multiple types of carets. The insertion caret is the only type affected by the `caret-color` property.

Many browsers have a **navigation caret**, which acts similarly to an insertion caret but can be moved around in non-editable text.

The mouse cursor image shown for certain [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md) property values (for example, `auto` or `text`) may resemble a caret, but it's not. It's a cursor.

### Animating from `auto`

Generally, when the `caret-color` is set to or defaults to `auto`, user agents use `currentColor`, which is animatable. However, `auto` is not an animatable value by default: when animating or transitioning the `caret-color` from `auto` to any color value, no interpolation happens. The animation is [discrete](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md); the color switches from or to the `currentColor` color at the midpoint of the [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md) or [transition-duration](Web-CSS-Reference-Properties-transition-duration--b84ad2dc91.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

## Examples

### Setting a custom caret color

#### HTML

```html
<input value="This field uses a default caret." size="64" />
<input class="custom" value="I have a custom caret color!" size="64" />
<p contenteditable class="custom">
  This paragraph can be edited, and its caret has a custom color as well!
</p>
```

#### CSS

```css
input {
  caret-color: auto;
  display: block;
  margin-bottom: 0.5em;
}

input.custom {
  caret-color: orange;
}

p.custom {
  caret-color: green;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-color)

## See also

- [caret-animation](Web-CSS-Reference-Properties-caret-animation--b81d86a42f.md), [caret-shape](Web-CSS-Reference-Properties-caret-shape--6242b9972e.md)
- [caret](Web-CSS-Reference-Properties-caret--a7cf554199.md) shorthand
- [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)
- [text-emphasis](Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md)
- [cursor](Web-CSS-Reference-Properties-cursor--b04630c553.md)
- [text-emphasis](Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md)
- CSS [&lt;color&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/color) data type
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) element
- HTML [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute
