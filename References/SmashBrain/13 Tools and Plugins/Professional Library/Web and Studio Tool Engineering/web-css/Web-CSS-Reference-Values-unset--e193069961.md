---
title: MDN — `unset` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 58712698a3d2babdd5c7cee78225b64c886b5e6e7ffac4014c444f372307cc21
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 247
---

# MDN — `unset` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [`border` CSS property](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) · [`color` CSS property](Web-CSS-Reference-Properties-color--f108db4a3a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/unset/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/unset/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.unset`

## Reference text

The **`unset`** [CSS](Web-CSS--2f6ea8623d.md) keyword resets a property to its inherited value if the property naturally inherits from its parent, and to its [initial value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) if not. In other words, it behaves like the [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md) keyword in the first case, when the property is an [inherited property](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md), and like the [initial](Web-CSS-Reference-Values-initial--d348bd4396.md) keyword in the second case, when the property is a [non-inherited property](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md).

**`unset`** can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md).

## Examples

### Color

[`color`](Web-CSS-Reference-Properties-color--f108db4a3a.md) is an inherited property.

#### HTML

```html
<p>This text is red.</p>
<div class="foo">
  <p>This text is also red.</p>
</div>
<div class="bar">
  <p>This text is green (default inherited value).</p>
</div>
```

#### CSS

```css
.foo {
  color: blue;
}

.bar {
  color: green;
}

p {
  color: red;
}

.bar p {
  color: unset;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset)

### Border

[`border`](Web-CSS-Reference-Properties-border--0cf5caaf6b.md) is a non-inherited property.

#### HTML

```html
<p>This text has a red border.</p>
<div>
  <p>This text has a red border.</p>
</div>
<div class="bar">
  <p>This text has a black border (initial default, not inherited).</p>
</div>
```

#### CSS

```css
div {
  border: 1px solid green;
}

p {
  border: 1px solid red;
}

.bar p {
  border-color: unset;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/unset)

## See also

- Use the [initial](Web-CSS-Reference-Values-initial--d348bd4396.md) keyword to set a property to its initial value.
- Use the [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md) keyword to make an element's property the same as its parent.
- Use the [revert](Web-CSS-Reference-Values-revert--2246e4698c.md) keyword to reset a property to the value established by the user-agent stylesheet (or by user styles, if any exist).
- Use the [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md) keyword to reset a property to the value established in a previous cascade layer.
- Use the [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md) keyword to reset a property to the value of an earlier matching style rule.
- The [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md) property lets you reset all properties to their initial, inherited, reverted, or unset state at once.
