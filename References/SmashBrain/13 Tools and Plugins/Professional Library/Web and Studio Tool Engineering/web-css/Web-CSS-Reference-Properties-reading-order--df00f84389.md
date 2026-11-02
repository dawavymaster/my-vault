---
title: MDN — `reading-order` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 50b00c92cd49844a1018f30e836f1c6d7da8b2aaa49ac7541e7de7a5a3be6baa
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 789
upstream_status:
- experimental
---

# MDN — `reading-order` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Reading order](../glossary/Glossary-Reading_order--001dcc504f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [CSS grid layout](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) · [`grid-auto-flow` CSS property](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md) · [`grid-row` CSS property](Web-CSS-Reference-Properties-grid-row--9323df9494.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/reading-order/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/reading-order/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.reading-order`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

The **`reading-order`** [CSS](Web-CSS--2f6ea8623d.md) property enables changing the order in which a child of a [reading flow container](../glossary/Glossary-Reading_order--001dcc504f.md) is read relative to its element siblings.

## Syntax

```css
/* <integer> values */
reading-order: 1;
reading-order: -1;

/* Global values */
reading-order: inherit;
reading-order: initial;
reading-order: revert;
reading-order: revert-layer;
reading-order: unset;
```

### Value

- [&lt;integer&gt;](Web-CSS-Reference-Values-integer--909c18c811.md)
  - : Represents the ordinal group the element belongs to.

## Description

When an element's [block](https://developer.mozilla.org/en-US/docs/Glossary/Block/CSS), [flex](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md), or [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) parent container has a [reading-flow](Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md) property set to a value other than `normal`, the `reading-order` property can be used to set the element's [reading flow](../glossary/Glossary-Reading_order--001dcc504f.md) position relative to that of its siblings.

For reading and navigation, elements inside a block, flex, or grid container are sorted by ascending `reading-order` value. If multiple siblings have the same `reading-order` value, those items are sorted according to the container's `reading-flow`. Siblings not given an explicit `reading-order` value are assigned the default value of `0`, which puts all the children of a reading flow container in the same ordinal group by default.

Sibling elements are ordered starting from the lowest numbered ordinal group to the highest. Therefore, to cause an element to be read out after its siblings, you could set a `reading-order` value or `1` or more on it. To cause an element to be read out before its siblings, you could set a `reading-order` value or `-1` or less on it.

The `reading-order` defines the reading and tabbing order, but has no effect on visual order.

### Interaction with `tabindex`

If a set of reading flow container child elements that are not normally focusable are made focusable with [`tabindex="0"`](../web-html/Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) attributes, their reading order will be modified as expected by the `reading-flow` and `reading-order` properties, in just the same way as interactive elements such as [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) or [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md).

However, any attempt to modify the tabbing order of a reading flow container's content using positive `tabindex` values will be ignored — overridden by the effects of `reading-flow` and `reading-order`. You generally shouldn't be using these anyway; see [Don't Use Tabindex Greater than 0](https://adrianroselli.com/2014/11/dont-use-tabindex-greater-than-0.html). The `reading-flow` and `reading-order` properties provide a much better way to modify tabbing order if required.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

## Examples

### Grid row order

This example demonstrates using `reading-order` to control the positions of individual grid items within a grid container's reading order. One grid item has a `reading-order` value that is lower than the default `0`, so will be read out before its sibling elements. Another has a higher `reading-order` value set, so will be read out after the others, regardless of source or display order.

#### HTML

In our markup we have six [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements contained inside a wrapper [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

```html
<div class="wrapper">
  <a href="#">Item 1</a>
  <a class="bottom" href="#">Item 2</a>
  <a href="#">Item 3</a>
  <a class="top" href="#">Item 4</a>
  <a href="#">Item 5</a>
  <a href="#">Item 6</a>
</div>
```

#### CSS

On the `<div>`, we set the [grid-auto-flow](Web-CSS-Reference-Properties-grid-auto-flow--b7e516be9e.md) property to `dense`, therefore items may display out of source order. The `reading-order` property on the `<a>` element with a class of `top` is set to `-1`, therefore "Item 4" will be the first item in reading flow. The `reading-order` property on the `<a>` element with a class of `bottom` is set to `21`, therefore "Item 4" will be the last item in the reading order. The remaining items will be visited in between, in grid row order, as the `<div>` element's [reading-flow](Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md) property is set to [grid-rows](Web-CSS-Reference-Properties-grid-row--9323df9494.md).

```css
.wrapper {
  display: grid;
  grid-template-columns: repeat(3, 150px);
  grid-auto-flow: dense;
  reading-flow: grid-rows;
}

.top {
  reading-order: -1;
}

.bottom {
  reading-order: 21;
}
```

#### Result

The above demo renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

Try tabbing through the links. Note how "Item 4" is tabbed to first and "Item 2" is tabbed to last because of their modified `reading-order` values. In between, the items are tabbed to in grid row order.

### Source order override

In this example, the odd-numbered items have a lower `reading-order` value set, so will be read out before the others in a group, regardless of source or display order.

#### HTML

In our markup, we have five `<a>` elements contained inside a wrapper [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md).

```html
<div class="wrapper">
  <a href="#">Item 1</a>
  <a href="#">Item 2</a>
  <a href="#">Item 3</a>
  <a href="#">Item 4</a>
  <a href="#">Item 5</a>
</div>
```

#### CSS

The `<div>` element's `reading-flow` property is set to `source-order`, which allows `reading-order` to be used to override the default source reading order. The odd-numbered `<a>` elements have a `reading-order` value of `-1`, therefore they are read out before the even-numbered items.

```css
.wrapper {
  reading-flow: source-order;
}

.wrapper > a {
  display: block;
}

.wrapper a:nth-child(odd) {
  reading-order: -1;
}
```

#### Result

The above demo renders as follows:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

Try tabbing through the links, and note how "Item 1", "Item 3", and "Item 5" are tabbed to first because of their modified `reading-order`. After that, the items are tabbed to in source order.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/reading-order)

## See also

- [reading-flow](Web-CSS-Reference-Properties-reading-flow--7cf73970ed.md)
- [CSS `reading-flow` examples](https://chrome.dev/reading-flow-examples/) via chrome.dev
