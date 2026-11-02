---
title: MDN — `all` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 5da2cbf8f22d39928c0efdbde96096f2e92839389fde766c304f3a3a42fdca0b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 913
---

# MDN — `all` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Inheritance](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md) · [Introduction to the CSS cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/all/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/all/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-shorthand-property`
- browser-compat: `css.properties.all`

## Reference text

The **`all`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property resets all of an element's properties except [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [CSS Custom Properties](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md). It can set properties to their initial or inherited values, or to the values specified in another cascade layer or stylesheet origin.

[MDN InteractiveExample — CSS Demo: all](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

```css interactive-example-choice
/* no all property */
```

```css interactive-example-choice
all: initial;
```

```css interactive-example-choice
all: inherit;
```

```css interactive-example-choice
all: unset;
```

```css interactive-example-choice
all: revert;
```

```html interactive-example
<section id="default-example">
  <div class="example-container-bg">
    <div class="example-container">
      <p id="example-element">
        This paragraph has a font size of 1.5rem and a color of gold. It also
        has 1rem of vertical margin set by the user-agent. The parent of the
        paragraph is a &lt;div&gt; with a dashed blue border.
      </p>
    </div>
  </div>
</section>
```

```css interactive-example
#example-element {
  color: gold;
  padding: 10px;
  font-size: 1.5rem;
  text-align: left;
  width: 100%;
}

.example-container {
  border: 2px dashed #2d5ae1;
}

.example-container-bg {
  background-color: #77767b;
  padding: 20px;
}
```

## Constituent properties

This property is a shorthand for all CSS properties except for [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md), [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md), and [custom properties](Web-CSS-Guides-Cascading_variables-Using_custom_properties--46efc5bf2c.md).

## Syntax

```css
/* Global values */
all: initial;
all: inherit;
all: unset;
all: revert;
all: revert-layer;
```

### Values

The `all` property is specified as one of the CSS global keyword values. Note that none of these values affect the [unicode-bidi](Web-CSS-Reference-Properties-unicode-bidi--1449b132f7.md) and [direction](Web-CSS-Reference-Properties-direction--2b4002ad01.md) properties.

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
  - : Specifies that all the element's properties should be changed to their [initial values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md).
- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
  - : Specifies that all the element's properties should be changed to their [inherited values](Web-CSS-Guides-Cascade-Inheritance--9f998281b2.md).
- [unset](Web-CSS-Reference-Values-unset--e193069961.md)
  - : Specifies that all the element's properties should be changed to their inherited values if they inherit by default, or to their initial values if not.
- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
  - : Specifies behavior that depends on the stylesheet origin to which the declaration belongs:
    - If the rule belongs to the [author origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md), the `revert` value rolls back the [cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) to the user level, so that the [specified values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) are calculated as if no author-level rules were specified for the element. For purposes of `revert`, the author origin includes the Override and Animation origins.
    - If the rule belongs to the [user origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md), the `revert` value rolls back the [cascade](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md) to the user-agent level, so that the [specified values](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) are calculated as if no author-level or user-level rules were specified for the element.
    - If the rule belongs to the [user-agent origin](Web-CSS-Guides-Cascade-Introduction--7e4399a250.md), the `revert` value acts like `unset`.
- [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
  - : Specifies that all the element's properties should roll back the cascade to a previous [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md), if one exists. If no other cascade layer exists, the element's properties will roll back to the matching rule, if one exists, in the current layer or to a previous [style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md).

## Formal definition

[MDN CSSInfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

## Examples

In this example, the CSS file contains styling for the [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) element in addition to some styling for the parent `<body>` element. Various outputs in the Results subsection demonstrate how the styling of the `<blockquote>` element is affected when different values are applied to the `all` property inside the `blockquote` rule.

### HTML

```html
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

### CSS

```css
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
  margin: 0;
  padding: 0;
}

blockquote {
  background-color: skyblue;
  color: red;
}
```

### Results

#### A. No `all` property

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

This is the scenario in which no `all` property is set inside the `blockquote` rule. The [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) element uses the browser's default styling which gives it a margin, together with a specific background and text color as specified in the stylesheet. It also behaves as a _block_ element: the text that follows it is beneath it.

#### B. `all: initial`

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
  all: initial;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

With the `all` property set to `initial` in the `blockquote` rule, the [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) element doesn't use the browser default styling anymore: it is an _inline_ element now (initial value), its [`background-color`](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is `transparent` (initial value), its [`font-size`](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is `medium`, and its [`color`](Web-CSS-Reference-Properties-color--f108db4a3a.md) is `black` (initial value).

#### C. `all: inherit`

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
  all: inherit;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

In this case, the [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) element doesn't use the browser default styling. Instead, it inherits style values from its parent [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element: it is a _block_ element now (inherited value), its [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is `#F0F0F0` (inherited value), its [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is `small` (inherited value), and its [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) is `blue` (inherited value).

#### D. `all: unset`

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
  all: unset;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

When the `unset` value is applied to the `all` property in the `blockquote` rule, the [blockquote](../web-html/Web-HTML-Reference-Elements-blockquote--506412081b.md) element doesn't use the browser default styling. Because [`background-color`](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is a non-inherited property and [`font-size`](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) and [`color`](Web-CSS-Reference-Properties-color--f108db4a3a.md) are inherited properties, the `<blockquote>` element is an _inline_ element now (initial value), its [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) is `transparent` (initial value), but its [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) is still `small` (inherited value), and its [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) is `blue` (inherited value).

#### E. `all: revert`

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
  all: revert;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

When the `all` property is set to `revert` in the `blockquote` rule, the `blockquote` rule is considered to be non-existent and the styling property values are inherited from the ones applied to the parent element `<body>`. So the `<blockquote>` element gets styled as a _block_ element, with [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) `#F0F0F0`, [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) `small`, and [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) `blue` - all values inherited from the `body` rule.

#### F. `all: revert-layer`

```html hidden
<blockquote id="quote">
  Lorem ipsum dolor sit amet, consectetur adipiscing elit.
</blockquote>
Phasellus eget velit sagittis.
```

```css hidden
body {
  font-size: small;
  background-color: #f0f0f0;
  color: blue;
}
blockquote {
  background-color: skyblue;
  color: red;
  all: revert-layer;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

There are no cascade layers defined in the CSS file, so the `<blockquote>` element inherits its style from the matching `body` rule. The `<blockquote>` element here is styled as a _block_ element, with [background-color](Web-CSS-Reference-Properties-background-color--6a508a7d92.md) `#F0F0F0`, [font-size](Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) `small`, and [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) `blue` - all values inherited from the `body` rule. This scenario is an example of the case when `all` set to `revert-layer` behaves the same as when `all` is set to `revert`.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/all)

## See also

CSS global keyword values: [initial](Web-CSS-Reference-Values-initial--d348bd4396.md), [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md), [unset](Web-CSS-Reference-Values-unset--e193069961.md), [revert](Web-CSS-Reference-Values-revert--2246e4698c.md), [revert-layer](Web-CSS-Reference-Values-revert-layer--11c6f5ff4b.md)
