---
title: MDN — `<line-style>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 37d8f6d67883712976c81ceba6ed57517d366d5bb3dca6774973eae6c1017f75
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 776
---

# MDN — `<line-style>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) · [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/line-style/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/line-style/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.line-style`
- spec-urls: `https://drafts.csswg.org/css-backgrounds/#typedef-line-style`

## Reference text

The **`<line-style>`** [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) value type represents keyword values that define the style of a line, or the lack of a line. The `<line-style>` keyword values are used in the following longhand and shorthand [border](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) and [gap decoration](Web-CSS-Guides-Gaps--a6854bc75f.md) properties:

- [border](Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md)
- [border-block](Web-CSS-Reference-Properties-border-block--ef07351146.md), [border-block-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-style)
- [border-block-end](Web-CSS-Reference-Properties-border-block-end--603f90a41a.md), [border-block-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-end-style)
- [border-block-start](Web-CSS-Reference-Properties-border-block-start--f10fa38622.md), [border-block-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-block-start-style)
- [border-bottom](Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), [border-bottom-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-bottom-style)
- [border-inline](Web-CSS-Reference-Properties-border-inline--9115bf9977.md), [border-inline-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-style)
- [border-inline-end](Web-CSS-Reference-Properties-border-inline-end--43b4c2cc49.md), [border-inline-end-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-end-style)
- [border-inline-start](Web-CSS-Reference-Properties-border-inline-start--49faa0fb13.md), [border-inline-start-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-inline-start-style)
- [border-left](Web-CSS-Reference-Properties-border-left--440e8723b7.md), [border-left-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-left-style)
- [border-right](Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md), [border-right-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-right-style)
- [border-top](Web-CSS-Reference-Properties-border-top--07fd6388c7.md), [border-top-style](https://developer.mozilla.org/en-US/docs/Web/CSS/border-top-style)
- [column-rule](Web-CSS-Reference-Properties-column-rule--fa88431bb7.md), [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md)
- [row-rule](Web-CSS-Reference-Properties-row-rule--66d6bf476d.md), [row-rule-style](Web-CSS-Reference-Properties-row-rule-style--d387e4300a.md)

## Syntax

### Values

The `<line-style>` enumerated type is specified using one of the values listed below:

- `none`
  - : Displays no line. The [used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the line width is `0` even if a width value is specified. In the case of table cell and border collapsing, the `none` value has the _lowest_ priority. If any other conflicting border is set, it will be displayed. The `none` value is similar to `hidden`.
- `hidden`
  - : Displays no line. The [used value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) of the line width is `0` even if a width value is specified. In the case of table cell and border collapsing, the `hidden` value has the _highest_ priority. If any other conflicting border is set, it won't be displayed. The `hidden` value is similar to `none`, but `hidden` is not a valid value for outline styles.
- `dotted`
  - : Displays a series of round dots. The radius of the dots is half the computed value of the line's width. The spacing of the dots is not defined by the specification and is implementation-specific.
- `dashed`
  - : Displays a series of short square-ended dashes or line segments. The exact size and length of the segments are not defined by the specification and are implementation-specific.
- `solid`
  - : Displays a single, straight solid line.
- `double`
  - : Displays two straight lines with some space between them. The length of the lines adds up to the pixel size defined by the line's width.
- `groove`
  - : Displays a border with a carved appearance. This value is the opposite of `ridge`.
- `ridge`
  - : Displays a border with an extruded appearance. This value is the opposite of `groove`.
- `inset`
  - : Displays a border that makes the element appear embedded. This value is the opposite of `outset`. When applied to a table cell border and [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) is set to `collapsed`, this value behaves like `groove`.
- `outset`
  - : Displays a border that makes the element appear embossed. This value is the opposite of `inset`. When applied to a table cell with [border-collapse](https://developer.mozilla.org/en-US/docs/Web/CSS/border-collapse) set to `collapsed`, this value behaves like `ridge`.

> [!NOTE]
> When `<outline-style>` is used as the value type for [outline](Web-CSS-Reference-Properties-outline--293c0829fe.md) and [outline-style](Web-CSS-Reference-Properties-outline-style--90654d8de8.md) properties, it is similar to `<line-style>`, but does not support `hidden` and includes the `auto` value. When `auto` is set, the user-agent defined `<line-style>` value is used.

## Formal syntax

[MDN CSSSyntaxRaw](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style)

## Examples

The first example demonstrates all the `<line-style>` keyword values. The second example demonstrates how some line style colors may display in unexpected ways.

### Defining line styles

This example shows all the `<line-style>` values as values for the CSS [border-style](Web-CSS-Reference-Properties-border-style--d125c3721e.md) and [column-rule-style](Web-CSS-Reference-Properties-column-rule-style--b7a3ce85df.md) properties.

#### HTML

This example uses multiple [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, each with a class representing the `<line-style>` value that is being demonstrated.

```html
<div class="{line-style}">
  <p>{line-style}</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
```

```html hidden
<div class="none">
  <p>none</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="hidden">
  <p>hidden</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="dotted">
  <p>dotted</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="dashed">
  <p>dashed</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="solid">
  <p>solid</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="double">
  <p>double</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="groove">
  <p>groove</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="ridge">
  <p>ridge</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="inset">
  <p>inset</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
<div class="outset">
  <p>outset</p>
  <p>a b c d e f g h i j k l m n o p q r s t u v w x y z</p>
</div>
```

#### CSS

In the CSS for this example, the border and the column-rule for all the `<p>` elements is defined to have a width of `7px` and the style value of `double`. For each paragraph, the `double` value is then overridden by specifying a different `<line-style>` value for the `border-style` and `column-rule-style` properties.

```css hidden
div {
  display: flex;
  gap: 1em;
  list-style: none;
  align-items: center;
}
div:first-of-type {
  display: none;
}

p:first-of-type {
  text-align: center;
  line-height: 5em;
}
p {
  width: 10em;
  height: 5em;
  background-color: palegoldenrod;
}
```

```css
p {
  padding: 5px;
  border: double 7px #bada55;
}
p + p {
  columns: 3;
  column-gap: 20px;
  column-rule: double 7px;
  border-color: black;
}
.none p {
  border-style: none;
  column-rule-style: none;
}
.hidden p {
  border-style: hidden;
  column-rule-style: hidden;
}
.dotted p {
  border-style: dotted;
  column-rule-style: dotted;
}
.dashed p {
  border-style: dashed;
  column-rule-style: dashed;
}
.solid p {
  border-style: solid;
  column-rule-style: solid;
}
.double p {
  border-style: double;
  column-rule-style: double;
}
.groove p {
  border-style: groove;
  column-rule-style: groove;
}
.ridge p {
  border-style: ridge;
  column-rule-style: ridge;
}
.inset p {
  border-style: inset;
  column-rule-style: inset;
}
.outset p {
  border-style: outset;
  column-rule-style: outset;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style)

Notice that the black border is not always black.

### Defining line styles and colors

This example demonstrates line-style and color choice. With some `<line-style>` keyword values, the color of the line may not be what you expect. To create the required "3D" effect of `groove`, `ridge`, `inset`, and `outset` styles when displaying these values in black or white, user agents use different color calculations than any other color-line combinations.

#### CSS

The four sides of each `<div>` have a different `<line-style>` value, and each list item has a different [&lt;color&gt;](Web-CSS-Reference-Values-color_value--d48afe8bad.md) value. We use [generated content](Web-CSS-Reference-Properties-content--d4510d39ad.md) to display the CSS declared inline.

```css hidden live-sample___line_style_colors
body {
  display: flex;
  flex-wrap: wrap;
  gap: 1em;
  text-transform: uppercase;
  font-family: monospace;
}
```

```css live-sample___line_style_colors
div {
  border-width: 10px;
  border-style: inset groove ridge outset;
  padding: 5px;
}
```

#### JavaScript

The JavaScript dynamically creates [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, each with a different `border-color` set.

```js live-sample___line_style_colors
// prettier-ignore
const colors = [
  "#000000", "#000001", "#ffffff",
  "#ff00ff", "#ffff00", "#00ffff",
  "#cc33cc", "#cccc33", "#33cccc",
  "#ff0000", "#00ff00", "#0000ff",
  "#cc3333", "#33cc33", "#3333cc",
  "#993333", "#339933", "#333399",
];

for (const c of colors) {
  const div = document.createElement("div");
  div.style.borderColor = c;
  div.textContent = c;
  document.body.appendChild(div);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style)

Notice that the almost-black color of `#000001` may be different from the actual black, and the contrast between the dark and light edges is more noticeable when using lighter colors.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/line-style)

## See also

- [line-width](Web-CSS-Reference-Values-line-width--a2541619d9.md) data type
- [CSS backgrounds and borders](Web-CSS-Guides-Backgrounds_and_borders--4e4f6dd022.md) module
- [CSS basic user interface](Web-CSS-Guides-Basic_user_interface--039476bb61.md) module
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
- [CSS multi-column layout](Web-CSS-Guides-Multicol_layout--8f627d03da.md) module
