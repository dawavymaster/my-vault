---
title: MDN — `caret-animation` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9c7eeb144fd8aa84a2763a7fee703673da42a4aa05d7d36e18b296ddb11a4a04
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 379
upstream_status:
- experimental
---

# MDN — `caret-animation` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`caret` CSS property](Web-CSS-Reference-Properties-caret--a7cf554199.md) · [`caret-color` CSS property](Web-CSS-Reference-Properties-caret-color--ec352452fe.md) · [`caret-shape` CSS property](Web-CSS-Reference-Properties-caret-shape--6242b9972e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/caret-animation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/caret-animation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.caret-animation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

The **`caret-animation`** [CSS](Web-CSS--2f6ea8623d.md) property is used to enable or disable the blinking behavior of the **insertion caret**, the visible marker that appears in editable elements to indicate where the next character will be inserted or deleted.

The `caret-animation` property can also be set as part of the [caret](Web-CSS-Reference-Properties-caret--a7cf554199.md) shorthand property.

> [!NOTE]
> When applying a custom animation to the caret, you should stop the default blinking so that it doesn't interfere with the animation.

## Syntax

```css
/* Keyword values */
caret-animation: auto;
caret-animation: manual;

/* Global values */
caret-animation: inherit;
caret-animation: initial;
caret-animation: revert;
caret-animation: revert-layer;
caret-animation: unset;
```

### Values

This property is specified as one of the following keyword values:

- `auto`
  - : The caret blinks on and off. This is the default (initial) value.
- `manual`
  - : The caret does not blink on and off.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

## Examples

### Basic `caret-animation` usage

This example shows the difference between having `caret-animation` set to `auto` versus `manual` on an editable element.

#### HTML

The markup features two [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) elements with [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) set to make them editable.

```html live-sample___caret-animation-basic
<p contenteditable="true">
  My caret animates because <code>caret-animation</code> is set to
  <code>auto</code>.
</p>
<p contenteditable="true">
  My caret doesn't animate because <code>caret-animation</code> is set to
  <code>manual</code>.
</p>
```

#### CSS

The CSS sets the [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md) value to `red`. It then gives the first paragraph a `caret-animation` value of `auto` and the second paragraph a `caret-animation` value of `manual`.

```css live-sample___caret-animation-basic
p {
  caret-color: red;
}

p:first-of-type {
  caret-animation: auto;
}

p:last-of-type {
  caret-animation: manual;
}
```

#### Result

The rendered result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

Try focusing the two paragraphs to see the difference in caret behavior.

### Creating a custom caret animation

In this example, a custom caret animation is applied to an editable paragraph and a text input.

#### HTML

The markup features a [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) element and two text [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) elements. The `<p>` element has the [`contenteditable`](../web-html/Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md) attribute set on it to make it editable. The paragraph and first text input have a `class` of `custom-caret` set on them.

```html live-sample___caret-animation-custom
<p contenteditable="true" class="custom-caret">
  This paragraph has a custom animation applied to it, plus
  <code>caret-animation: manual</code> to stop the default caret blinking and
  allow the smooth animation to be seen.
</p>

<input
  type="text"
  class="custom-caret"
  value="I've got a custom caret animation" />

<input type="text" value="I've got the default blinking caret" />
```

#### CSS

We first define a set of [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) that change the [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md) from `transparent` to `darkblue`.

```css live-sample___caret-animation-custom
@keyframes custom-caret-animation {
  from {
    caret-color: transparent;
  }

  to {
    caret-color: darkblue;
  }
}
```

We then style the `<p>` and the first `<input>` with the custom `@keyframes` animation, a [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), and a `caret-animation` value of `manual` to turn the default caret blinking behavior off.

```css hidden live-sample___caret-animation-custom
body {
  display: flex;
  flex-direction: column;
}

input {
  margin-bottom: 20px;
}
```

```css live-sample___caret-animation-custom
.custom-caret {
  animation: custom-caret-animation infinite linear alternate 0.75s;
  caret-color: darkblue;
  caret-animation: manual;
}

p,
input {
  font-size: 1.6rem;
}
```

#### Result

The rendered result looks like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

Try focusing the first two elements to see what the custom caret animation looks like. To compare it with the default blinking caret, you can focus the third element.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/caret-animation)

## See also

- [caret-color](Web-CSS-Reference-Properties-caret-color--ec352452fe.md), [caret-shape](Web-CSS-Reference-Properties-caret-shape--6242b9972e.md)
- [caret](Web-CSS-Reference-Properties-caret--a7cf554199.md) shorthand
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
