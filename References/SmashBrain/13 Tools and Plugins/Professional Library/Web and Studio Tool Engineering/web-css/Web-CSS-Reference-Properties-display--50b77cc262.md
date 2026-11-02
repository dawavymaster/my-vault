---
title: MDN — `display` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 690dc39595d10810395a6a3ed7c1637e09b545e8f8439037b4f3bc4fee6d273d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2606
---

# MDN — `display` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [What is accessibility?](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) · [Perceivable](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Animatable CSS properties](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/display/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/display/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.display`

## Reference text

The **`display`** [CSS](Web-CSS--2f6ea8623d.md) property sets whether an element is treated as a [block or inline box](Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md) and the layout used for its children, such as [flow layout](Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md), [grid](Web-CSS-Guides-Grid_layout--4bc4fb2e41.md) or [flex](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md).

Formally, the **`display`** property sets an element's inner and outer _display types_. The outer type sets an element's participation in [flow layout](Web-CSS-Guides-Display-Flow_layout--2c40249bfe.md); the inner type sets the layout of children. Some values of `display` are fully defined in their own individual specifications; for example the detail of what happens when `display: flex` is declared is defined in the CSS Flexible Box Model specification.

[MDN InteractiveExample — CSS Demo: display](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

```css interactive-example-choice
display: block;
```

```css interactive-example-choice
display: inline flow-root;
```

```css interactive-example-choice
display: none;
```

```css interactive-example-choice
display: flex;
```

```css interactive-example-choice
display: grid;
```

```css interactive-example-choice
display: grid-lanes;
```

```html interactive-example
<p>
  Apply different <code>display</code> values on the dashed orange-bordered
  <code>div</code>, which contains three child elements.
</p>
<section class="default-example" id="default-example">
  <div class="example-container">
    Some text A.
    <div id="example-element">
      <div class="child">Child 1</div>
      <div class="child">Child 2</div>
      <div class="child">Child 3</div>
    </div>
    Some text B.
  </div>
</section>
```

```css interactive-example
.example-container {
  width: 100%;
  height: 100%;
}

code {
  background: #88888888;
}

#example-element {
  border: 3px dashed orange;
}

.child {
  display: inline-block;
  padding: 0.5em 1em;
  background-color: #ccccff;
  border: 1px solid #ababab;
  color: black;
}
```

## Syntax

```css
/* short display */
display: none;
display: contents;
display: block;
display: flow-root;
display: inline;
display: inline-block;
display: list-item;
display: inline list-item;
display: flex;
display: inline-flex;
display: grid;
display: inline-grid;
display: grid-lanes;
display: inline-grid-lanes;
display: table;
display: inline-table;

/* full display */
display: block flow;
display: block flow-root;
display: inline flow;
display: inline flow-root;
display: block flow list-item;
display: inline flow list-item;
display: block flex;
display: inline flex;
display: block grid;
display: inline grid;
display: block grid-lanes;
display: inline grid-lanes;
display: block table;
display: inline table;

/* global values */
display: inherit;
display: initial;
display: revert;
display: revert-layer;
display: unset;
```

The CSS `display` property is specified using keyword values.

## Grouped values

The keyword values can be grouped into six value categories.

### Outside

- [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md)
  - : These keywords specify the element's outer display type, which is essentially its role in flow layout:
    - `block`
      - : The element generates a block box, generating line breaks both before and after the element when in the normal flow.
    - `inline`
      - : The element generates one or more inline boxes that do not generate line breaks before or after themselves. In normal flow, the next element will be on the same line if there is space.

> [!NOTE]
> When a display property is specified with only an **outer** value (e.g., `display: block` or `display: inline`), the inner value defaults to `flow` (e.g., `display: block flow` and `display: inline flow`).

> [!NOTE]
> You may use the single-value syntax as a fallback for multi-keyword syntax, for example `display: inline flex` could have the following fallback
>
> ```css
> .container {
>   display: inline-flex;
>   display: inline flex;
> }
> ```
>
> See [Using the multi-keyword syntax with CSS display](Web-CSS-Guides-Display-Multi-keyword_syntax--86028d8cc7.md) for more information.

### Inside

- [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md)
  - : These keywords specify the element's inner display type, which defines the type of formatting context that its contents are laid out in (assuming it is a non-replaced element). When one of these keywords is used by itself as a single value, the element's outer display type defaults to `block` (with the exception of `ruby`, which defaults to `inline`).
    - `flow`
      - : The element lays out its contents using flow layout (block-and-inline layout).

        If its outer display type is `inline`, and it is participating in a block or inline formatting context, then it generates an inline box. Otherwise it generates a block box.

        Depending on the value of other properties (such as [position](Web-CSS-Reference-Properties-position--eb23718820.md), [float](Web-CSS-Reference-Properties-float--aff2662e61.md), or [overflow](https://developer.mozilla.org/en-US/docs/Web/CSS/overflow)) and whether it is itself participating in a block or inline formatting context, it either establishes a new [block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md) (BFC) for its contents or integrates its contents into its parent formatting context.

    - `flow-root`
      - : The element generates a block box that establishes a new [block formatting context](Web-CSS-Guides-Display-Block_formatting_context--9311693afb.md), defining where the formatting root lies.
    - `table`
      - : These elements behave like HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) elements. It defines a block-level box.
    - `flex`
      - : The element behaves like a block-level element and lays out its content according to the [flexbox model](Web-CSS-Guides-Flexible_box_layout--e0fc27343d.md).
    - `grid`
      - : The element behaves like a block-level element and lays out its content according to the [grid model](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md).
    - `grid-lanes`
      - : The element behaves like a block-level element and lays out its content using grid lanes layout. Columns are defined by [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) and behave like a strict grid, while items are packed in the block direction to fill gaps between items of different sizes. See [Grid lanes layout](Web-CSS-Guides-Grid_layout-Grid_lanes--496411b92f.md) for details.
    - `ruby`
      - : The element behaves like an inline-level element and lays out its content according to the ruby formatting model. It behaves like the corresponding HTML [ruby](../web-html/Web-HTML-Reference-Elements-ruby--fbbd3f524c.md) elements.

> [!NOTE]
> When a display property is specified with only an **inner** value (e.g., `display: flex` or `display: grid`), the outer value defaults to `block` (e.g., `display: block flex` and `display: block grid`).

### List Item

- [&lt;display-listitem&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/display-listitem)
  - : The element generates a block box for the content and a separate list-item inline box.

A single value of `list-item` will cause the element to behave like a list item.
This can be used together with [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) and [list-style-position](Web-CSS-Reference-Properties-list-style-position--1374f1ad1f.md).

`list-item` can also be combined with any [&lt;display-outside&gt;](Web-CSS-Reference-Values-display-outside--f15554de45.md) keyword and the `flow` or `flow-root` [&lt;display-inside&gt;](Web-CSS-Reference-Values-display-inside--6487ff3002.md) keyword.

> [!NOTE]
> If no inner value is specified, it will default to `flow`.
> If no outer value is specified, the principal box will have an outer display type of `block`.

### Internal

- [&lt;display-internal&gt;](Web-CSS-Reference-Values-display-internal--571fcfcd70.md)
  - : Some layout models such as `table` and `ruby` have a complex internal structure, with several different roles that their children and descendants can fill.
    This section defines those "internal" display values, which only have meaning within that particular layout mode.
    - `table-row-group`
      - : These elements behave like [tbody](../web-html/Web-HTML-Reference-Elements-tbody--2055da80f5.md) HTML elements.
    - `table-header-group`
      - : These elements behave like [thead](../web-html/Web-HTML-Reference-Elements-thead--39c072ad44.md) HTML elements.
    - `table-footer-group`
      - : These elements behave like [tfoot](../web-html/Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md) HTML elements.
    - `table-row`
      - : These elements behave like [tr](../web-html/Web-HTML-Reference-Elements-tr--dc4f21adb3.md) HTML elements.
    - `table-cell`
      - : These elements behave like [td](../web-html/Web-HTML-Reference-Elements-td--c2b3782eca.md) HTML elements.
    - `table-column-group`
      - : These elements behave like [colgroup](../web-html/Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md) HTML elements.
    - `table-column`
      - : These elements behave like [col](../web-html/Web-HTML-Reference-Elements-col--19342324c8.md) HTML elements.
    - `table-caption`
      - : These elements behave like [caption](../web-html/Web-HTML-Reference-Elements-caption--c22ea24ba7.md) HTML elements.
    - `ruby-base`
      - : These elements behave like [rb](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rb) HTML elements.
    - `ruby-text`
      - : These elements behave like [rt](../web-html/Web-HTML-Reference-Elements-rt--9dba00d271.md) HTML elements.
    - `ruby-base-container`
      - : These elements are generated as anonymous boxes.
    - `ruby-text-container`
      - : These elements behave like [rtc](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/rtc) HTML elements.

### Box

- [&lt;display-box&gt;](Web-CSS-Reference-Values-display-box--2e587b0fe3.md)
  - : These values define whether an element generates display boxes at all.
    - `contents`
      - : These elements don't produce a specific box by themselves. They are replaced by their pseudo-box and their child boxes. Please note that the CSS Display Level 3 spec defines how the `contents` value should affect "unusual elements" — elements that aren't rendered purely by CSS box concepts such as replaced elements. See [Appendix B: Effects of display: contents on Unusual Elements](https://drafts.csswg.org/css-display/#unbox) for more details.

    - `none`
      - : Turns off the display of an element so that it has no effect on layout (the document is rendered as though the element did not exist). All descendant elements also have their display turned off.
        To have an element take up the space that it would normally take, but without actually rendering anything, use the [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md) property instead.

### Precomposed

- [&lt;display-legacy&gt;](Web-CSS-Reference-Values-display-legacy--bd8d1ae772.md)
  - : CSS 2 used a single-keyword, precomposed syntax for the `display` property, requiring separate keywords for block-level and inline-level variants of the same layout mode.
    - `inline-block`
      - : The element generates a block box that will be flowed with surrounding content as if it were a single inline box (behaving much like a replaced element would).

        It is equivalent to `inline flow-root`.

    - `inline-table`
      - : The `inline-table` value does not have a direct mapping in HTML. It behaves like an HTML [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element, but as an inline box, rather than a block-level box. Inside the table box is a block-level context.

        It is equivalent to `inline table`.

    - `inline-flex`
      - : The element behaves like an inline-level element and lays out its content according to the flexbox model.

        It is equivalent to `inline flex`.

    - `inline-grid`
      - : The element behaves like an inline-level element and lays out its content according to the grid model.

        It is equivalent to `inline grid`.

    - `inline-grid-lanes`
      - : The element behaves like an inline-level element and lays out its content using grid lanes layout. Rows are defined by [grid-template-rows](Web-CSS-Reference-Properties-grid-template-rows--7db6aeaff5.md) and behave like a strict grid, while items are packed in the inline direction to fill gaps between items of different sizes. See [Grid lanes layout](Web-CSS-Guides-Grid_layout-Grid_lanes--496411b92f.md) for details.

        It is equivalent to `inline grid-lanes`.

### Which syntax should you use?

The [CSS display module](Web-CSS-Guides-Display--e14f15843d.md) describes a multi-keyword syntax for values you can use with the `display` property to explicitly define **outer** and **inner** display.
The single keyword values (precomposed `<display-legacy>` values) are supported for backward-compatibility.

For example, using two values you can specify an inline flex container as follows:

```css
.container {
  display: inline flex;
}
```

This can also be specified using the legacy single value:

```css
.container {
  display: inline-flex;
}
```

For more information on these changes, see the [Using the multi-keyword syntax with CSS display](Web-CSS-Guides-Display-Multi-keyword_syntax--86028d8cc7.md) guide.

## Description

The individual pages for the different types of value that `display` can have set on it feature multiple examples of those values in action — see the [Syntax](#syntax) section. In addition, see the following material, which covers the various values of display in depth.

### Multi-keyword values

- [Using the multi-keyword syntax with CSS display](Web-CSS-Guides-Display-Multi-keyword_syntax--86028d8cc7.md)

### CSS Flow Layout (display: block, display: inline)

- [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md)
- [Flow layout and overflow](Web-CSS-Guides-Display-Flow_layout_and_overflow--3050cc820e.md)
- [Flow layout and writing modes](Web-CSS-Guides-Display-Flow_layout_and_writing_modes--bf504194e0.md)
- [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md)
- [In flow and out of flow](Web-CSS-Guides-Display-In_flow_and_out_of_flow--bab8e9663a.md)

### display: flex

- [Basic concepts of flexbox](Web-CSS-Guides-Flexible_box_layout-Basic_concepts--045069fbb6.md)
- [Aligning items in a flex container](Web-CSS-Guides-Flexible_box_layout-Aligning_items--cd42585023.md)
- [Controlling ratios of flex items along the main axis](Web-CSS-Guides-Flexible_box_layout-Controlling_flex_item_ratios--2f8486adda.md)
- [Mastering wrapping of flex items](Web-CSS-Guides-Flexible_box_layout-Wrapping_items--f5e9f9d301.md)
- [Ordering flex items](Web-CSS-Guides-Flexible_box_layout-Ordering_items--0bbc13d99e.md)
- [Relationship of flexbox to other layout methods](Web-CSS-Guides-Flexible_box_layout-Relationship_with_other_layout--35b01bc9d8.md)
- [Typical use cases of flexbox](Web-CSS-Guides-Flexible_box_layout-Use_cases--c25ab51f5c.md)

### display: grid

- [Basic concepts of grid layout](Web-CSS-Guides-Grid_layout-Basic_concepts--8380416561.md)
- [Relationship to other layout methods](Web-CSS-Guides-Grid_layout-Relationship_with_other_layout_methods--abbe281e58.md)
- [Line-based placement](Web-CSS-Guides-Grid_layout-Line-based_placement--5d70959501.md)
- [Grid template areas](Web-CSS-Guides-Grid_layout-Grid_template_areas--a5bc110bc2.md)
- [Layout using named grid lines](Web-CSS-Guides-Grid_layout-Named_grid_lines--103c613951.md)
- [Auto-placement in grid layout](Web-CSS-Guides-Grid_layout-Auto-placement--906bf64cee.md)
- [Aligning items in CSS grid layout](Web-CSS-Guides-Grid_layout-Box_alignment--e046ba9b0f.md)
- [Grids, logical values and writing modes](Web-CSS-Guides-Grid_layout-Logical_values_and_writing_modes--d956d1d2cc.md)
- [CSS grid layout and accessibility](Web-CSS-Guides-Grid_layout-Accessibility--0d19cf0837.md)
- [Realizing common layouts using grids](Web-CSS-Guides-Grid_layout-Common_grid_layouts--7ba831bacf.md)
- [Grid lanes layout](Web-CSS-Guides-Grid_layout-Grid_lanes--496411b92f.md)

### Animating display

[Supporting browsers](#browser_compatibility) animate `display` with a [discrete animation type](Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md). This generally means that the property will flip between two values 50% through animating between the two.

There is one exception, which is when animating to or from `display: none`. In this case, the browser will flip between the two values so that the animated content is shown for the entire animation duration. So for example:

- When animating `display` from `none` to `block` (or another visible `display` value), the value will flip to `block` at `0%` of the animation duration so it is visible throughout.
- When animating `display` from `block` (or another visible `display` value) to `none`, the value will flip to `none` at `100%` of the animation duration so it is visible throughout.

This behavior is useful for creating entry/exit animations where you want to for example remove a container from the DOM with `display: none`, but have it fade out with [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity) rather than disappearing immediately.

When animating `display` with [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md), you need to provide the starting `display` value in an explicit keyframe (for example using `0%` or `from`). See [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) for an example.

When animating `display` with [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md), two additional features are needed:

- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) provides starting values for properties you want to transition from when the animated element is first shown. This is needed to avoid unexpected behavior. By default, CSS transitions are not triggered on an element's first style update or when the `display` type changes from `none` to another type.
- [`transition-behavior: allow-discrete`](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) needs to be set on the [transition-property](https://developer.mozilla.org/en-US/docs/Web/CSS/transition-property) declaration (or the [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md) shorthand) to enable `display` transitions.

For examples of transitioning the `display` property, see the [`@starting-style`](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md) and [`transition-behavior`](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md) pages.

## Accessibility

### display: none

Using a `display` value of `none` on an element will remove it from the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md). This will cause the element and all its descendant elements to no longer be announced by screen reading technology.

If you want to visually hide the element, a more accessible alternative is to use [a combination of properties](https://webaim.org/techniques/css/invisiblecontent/) to remove it visually from the screen but still make it available to assistive technology such as screen readers.

While `display: none` hides content from the accessibility tree, elements that are hidden but are referenced from visible elements' `aria-describedby` or `aria-labelledby` attributes are exposed to assistive technologies.

### display: contents

Current implementations in some browsers will remove from the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md) any element with a `display` value of `contents` (but descendants will remain). This will cause the element itself to no longer be announced by screen reading technology. This is incorrect behavior according to the [CSS specification](https://drafts.csswg.org/css-display/#valdef-display-contents).

- [More accessible markup with display: contents | Hidde de Vries](https://hidde.blog/more-accessible-markup-with-display-contents/)
- [Display: Contents Is Not a CSS Reset | Adrian Roselli](https://adrianroselli.com/2018/05/display-contents-is-not-a-css-reset.html)

### Tables

In some browsers, changing the `display` value of a [table](../web-html/Web-HTML-Reference-Elements-table--70dc05a810.md) element to `block`, `grid`, or `flex` will alter its representation in the [accessibility tree](../learn_web_development/Learn_web_development-Core-Accessibility-What_is_accessibility--ca43c25d81.md). This will cause the table to no longer be announced properly by screen reading technology.

- [Hidden content for better a11y | Go Make Things](https://gomakethings.com/articles/hidden-content-for-better-a11y/)
- [MDN Understanding WCAG, Guideline 1.3 explanations](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable--7bc9c3c97e.md)
- [Understanding Success Criterion 1.3.1 | W3C Understanding WCAG 2.0](https://www.w3.org/TR/UNDERSTANDING-WCAG20/content-structure-separation-programmatic.html)

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

## Examples

### display value comparison

In this example we have two block-level container elements, each one with three inline children. Below that, we have a select menu that allows you to apply different `display` values to the containers, allowing you to compare and contrast how the different values affect the element's layout, and that of their children.

We have included [padding](Web-CSS-Reference-Properties-padding--304cfc6ba6.md) and [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) on the containers and their children, so that it is easier to see the effect the display values are having.

#### HTML

```html
<article class="container">
  <span>First</span>
  <span>Second</span>
  <span>Third</span>
</article>

<article class="container">
  <span>First</span>
  <span>Second</span>
  <span>Third</span>
</article>

<div>
  <label for="display">Choose a display value:</label>
  <select id="display">
    <option selected>block</option>
    <option>block flow</option>
    <option>inline</option>
    <option>inline flow</option>
    <option>flow</option>
    <option>flow-root</option>
    <option>block flow-root</option>
    <option>table</option>
    <option>block table</option>
    <option>flex</option>
    <option>block flex</option>
    <option>grid</option>
    <option>block grid</option>
    <option>grid-lanes</option>
    <option>block grid-lanes</option>
    <option>list-item</option>
    <option>block flow list-item</option>
    <option>inline flow list-item</option>
    <option>block flow-root list-item</option>
    <option>inline flow-root list-item</option>
    <option>contents</option>
    <option>none</option>
    <option>inline-block</option>
    <option>inline flow-root</option>
    <option>inline-table</option>
    <option>inline table</option>
    <option>inline-flex</option>
    <option>inline flex</option>
    <option>inline-grid</option>
    <option>inline grid</option>
    <option>inline-grid-lanes</option>
    <option>inline grid-lanes</option>
  </select>
</div>
```

#### CSS

```css
html {
  font-family: "Helvetica", "Arial", sans-serif;
  letter-spacing: 1px;
  padding-top: 10px;
}

article {
  background-color: red;
}

article span {
  background-color: black;
  color: white;
  margin: 1px;
}

article,
span {
  padding: 10px;
  border-radius: 7px;
}

article,
div {
  margin: 20px;
}
```

#### JavaScript

```js
const articles = document.querySelectorAll(".container");
const select = document.querySelector("select");

function updateDisplay() {
  articles.forEach((article) => {
    article.style.display = select.value;
  });
}

select.addEventListener("change", updateDisplay);

updateDisplay();
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

Note that some multi-keyword values are added for illustration which have the following equivalents:

- `block` = `block flow`
- `inline` = `inline flow`
- `flow` = `block flow`
- `flow-root` = `block flow-root`
- `table` = `block table`
- `flex` = `block flex`
- `grid` = `block grid`
- `list-item` = `block flow list-item`
- `inline-block` = `inline flow-root`
- `inline-table` = `inline table`
- `inline-flex` = `inline flex`
- `inline-grid` = `inline grid`

You can find more examples in the pages for each separate display type under [Grouped values](#grouped_values).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/display)

## See also

- [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md), [float](Web-CSS-Reference-Properties-float--aff2662e61.md), [position](Web-CSS-Reference-Properties-position--eb23718820.md)
- [grid](Web-CSS-Reference-Properties-grid--92e48df561.md), [flex](Web-CSS-Reference-Properties-flex--8a44a2eb92.md)
- [CSS ruby layout](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Ruby_layout) module
- SVG [display](../web-svg/Web-SVG-Reference-Attribute-display--ad1647e7c9.md) attribute
- [Block and inline layout in normal flow](Web-CSS-Guides-Display-Block_and_inline_layout--b41eda4125.md)
- [Introduction to formatting contexts](Web-CSS-Guides-Display-Formatting_contexts--134cfa760a.md)
- [Grid lanes layout](Web-CSS-Guides-Grid_layout-Grid_lanes--496411b92f.md)
