---
title: MDN — `<display-inside>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 2155943e4025ef4662c3ddd390a1d9c1358158592aa27c5ef5d4455306a55a06
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 408
---

# MDN — `<display-inside>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) · [CSS flexible box layout](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md) · [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md) · [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md) · [`float` CSS property](Web-CSS-Reference-Properties-float--aff2662e61.md) · [`position` CSS property](Web-CSS-Reference-Properties-position--eb23718820.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-inside/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/display-inside/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `['css.properties.display.flow-root', 'css.properties.display.table', 'css.properties.display.flex', 'css.properties.display.grid', 'css.properties.display.ruby']`
- spec-urls: `https://drafts.csswg.org/css-display/#typedef-display-inside`

## Reference text

These keywords specify the element's inner [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) type, which defines the type of formatting context that lays out its contents (assuming it is a non-replaced element). These keywords are used as values of the `display` property, and can be used for legacy purposes as a single keyword, or as defined in the Level 3 specification alongside a value from the [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md) keywords.

## Syntax

Valid `<display-inside>` values:

- `flow`
  - : The element lays out its contents using flow layout (block-and-inline layout).

    If its outer display type is `inline`, and it is participating in a block or inline formatting context, then it generates an inline box. Otherwise it generates a block container box.

    Depending on the value of other properties (such as [position](Web-CSS-Reference-Properties-position--eb23718820.md), [float](Web-CSS-Reference-Properties-float--aff2662e61.md), or [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)) and whether it is itself participating in a block or inline formatting context, it either establishes a new [block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) (BFC) for its contents or integrates its contents into its parent formatting context.

- `flow-root`
  - : The element generates a block element box that establishes a new [block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md), defining where the formatting root lies.
- `table`
  - : These elements behave like HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) elements. It defines a block-level box.
- `flex`
  - : The element behaves like a block element and lays out its content according to the [flexbox model](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md).
- `grid`
  - : The element behaves like a block element and lays out its content according to the [grid model](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md).
- `ruby`
  - : The element behaves like an inline element and lays out its content according to the ruby formatting model. It behaves like the corresponding HTML [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) elements.

> [!NOTE]
> Browsers that support the two value syntax, on finding the inner value only, such as when `display: flex` or `display: grid` is specified, will set their outer value to `block`. This will result in expected behavior; for example if you specify an element to be `display: grid`, you would expect that the box created on the grid container would be a block level box.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside)

## Examples

In this example the parent box has been given `display: flow-root` and so establishes a new BFC and contains the floated item.

### HTML

```html
<div class="box">
  <div class="float">I am a floated box!</div>
  <p>I am content inside the container.</p>
</div>
```

### CSS

```css
.box {
  background-color: rgb(224 206 247);
  border: 5px solid rebeccapurple;
  display: flow-root;
}

.float {
  float: left;
  width: 200px;
  height: 150px;
  background-color: white;
  border: 1px solid black;
  padding: 10px;
}
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/display-inside)

## See also

- [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display)
  - [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
  - [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
  - [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
  - [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Basic Concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
