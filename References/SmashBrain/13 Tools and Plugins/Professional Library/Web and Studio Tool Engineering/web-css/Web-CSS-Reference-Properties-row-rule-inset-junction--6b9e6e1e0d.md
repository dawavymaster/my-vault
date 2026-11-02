---
title: MDN — `row-rule-inset-junction` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 990923c4cb3966dfe63609e67360c7c57d90cf3d843d9068c819c3ef7d7e253a
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 796
upstream_status:
- experimental
---

# MDN — `row-rule-inset-junction` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) · [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) · [`column-gap` CSS property](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) · [`column-rule-color` CSS property](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md) · [`column-rule-inset-junction` CSS property](Web-CSS-Reference-Properties-column-rule-inset-junction--e814fb3703.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-rule-inset-junction/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/row-rule-inset-junction/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.row-rule-inset-junction`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

The **`row-rule-inset-junction`** [CSS](Web-CSS--2f6ea8623d.md) [shorthand](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md) property can be used to offset both the left and right endpoints of row rule segments that are [junction endpoints](Web-CSS-Reference-Properties-column-rule-inset-junction-end--6777282295.md); that is, endpoints at gap junctions where rule segments intersect.

[MDN InteractiveExample — CSS Demo: row-rule-inset-junction](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

```css interactive-example-choice
row-rule-inset-junction: 0;
```

```css interactive-example-choice
row-rule-inset-junction: 10px;
```

```css interactive-example-choice
row-rule-inset-junction: 0.5em -0.5em;
```

```css interactive-example-choice
row-rule-inset-junction: overlap-join;
```

```css interactive-example-choice
row-rule-inset-junction: overlap-join 10px;
```

```html interactive-example
<section id="default-example">
  <div id="example-element">
    <i>A</i>
    <i>B</i>
    <i>C</i>
    <i>D</i>
    <i>E</i>
    <i>F</i>
    <i>G</i>
    <i>H</i>
    <i>I</i>
    <i>J</i>
    <i>K</i>
    <i>L</i>
  </div>
</section>
```

```css interactive-example
#example-element {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  rule: solid thick lightpink;
  row-rule-color: magenta;
  row-rule-break: intersection;
  gap: 1.5em;
  rule-overlap: row-over-column;
  border: 1px solid rebeccapurple;
  margin: auto;
  rule-visibility-items: around;
}
#example-element i {
  background-color: #efefef;
  padding: 1em;
}
```

## Constituent properties

This property is a shorthand for the following CSS properties:

- [row-rule-inset-junction-end](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-end)
- [row-rule-inset-junction-start](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-start)

## Syntax

```css
/* Keywords */
row-rule-inset-junction: overlap-join;

/* <length-percentage> values */
row-rule-inset-junction: 0;
row-rule-inset-junction: 1em;
row-rule-inset-junction: -5px;
row-rule-inset-junction: -25%;

/* Two values */
row-rule-inset-junction: 0 1em;
row-rule-inset-junction: -5px -25%;
row-rule-inset-junction: overlap-join 10px;

/* Global values */
row-rule-inset-junction: inherit;
row-rule-inset-junction: initial;
row-rule-inset-junction: revert;
row-rule-inset-junction: revert-layer;
row-rule-inset-junction: unset;
```

### Values

This property is specified as one or two values from the following list:

- `overlap-join`
  - : Specifies that the junction segment should extend across the column-rule, resolving to half the [column-gap](Web-CSS-Reference-Properties-column-gap--aabc9e1304.md) value plus half the used [column-rule-width](Web-CSS-Reference-Properties-column-rule-width--7227ff008e.md) value.
- [length-percentage](https://developer.mozilla.org/en-US/docs/Web/CSS/length-percentage)
  - : Specifies the size of the inset. Percentage values are relative to the junction endpoint, which is the `column-gap` value.

## Description

The `row-rule-inset-junction` shorthand property can be used to set the [row-rule-inset-junction-start](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-start) and [row-rule-inset-junction-end](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset-junction-end) properties, insetting or outsetting both the start and end edges of junction segment endpoints occurring at the left and right (or right and left is right to left languages) of row rule segments.

If one value is specified, both properties are set to that value. If two values are specified, `-start` is set to the first value and `-end` is set to the second. Positive values reduce (or inset) the segment size, while negative values and the [`overlap-join` keyword](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction-end#the_overlap-join_value) increase (or outset) it. The default value is `0`.

The `row-rule-inset-junction` property is a constituent property of a few [shorthand properties](Web-CSS-Guides-Cascade-Shorthand_properties--25222d9387.md):

- To inset both row and column segment junction endpoints, the `row-rule-inset-junction` shorthand property, along with the [column-rule-inset-junction](Web-CSS-Reference-Properties-column-rule-inset-junction--e814fb3703.md) shorthand property, can be set using the [rule-inset-junction](Web-CSS-Reference-Properties-rule-inset-junction--d4f35c817c.md) shorthand.

- To inset both row cap and junction segment endpoints, the `row-rule-inset-junction` shorthand property, along with the [row-rule-inset-cap](Web-CSS-Reference-Properties-row-rule-inset-cap--5db752d378.md) shorthand property, can be set using the [row-rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset) shorthand.

All segment endpoints, including this property's `-cap` and `-column` equivalents, can be set using the [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset) shorthand.

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

## Examples

### Basic usage

This example demonstrates setting `row-rule-inset-junction` to inset the edges of junction segments on flex containers.

#### HTML

The markup includes two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, each containing seven children. The only difference between the two containers is that the second one has an added `column` class.

```html
<h1>Insetting junction row rule endpoints</h1>
<article>
  <section>
    <h2>flex-direction: row</h2>
    <div class="flexbox">
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
    </div>
  </section>
  <section>
    <h2>flex-direction: column</h2>
    <div class="flexbox column">
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
      <div></div>
    </div>
  </section>
</article>
```

```html hidden
<p>
  <label
    >Change the size of the inset.
    <input type="range" min="-40" max="16" value="16" id="inset"
  /></label>
  <output id="o">16px</output>
</p>
```

#### CSS

We use the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to turn the `.flexbox` elements into flex containers. We balance the items into three flex lines using [flex-wrap](Web-CSS-Reference-Properties-flex-wrap--7d668a6935.md) and [flex-line-count](Web-CSS-Reference-Properties-flex-line-count--c1e11912e5.md). We define a light blue [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) to paint both column and row gaps, then overwrite the [row-rule-color](Web-CSS-Reference-Properties-row-rule-color--aa01d95301.md), setting darker `blue` row gap decorations. We also set the [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md) property to `row-over-column` to ensure the row segments are drawn on top of the column segments when the segments overlap. Finally, we set the `row-rule-inset-junction` to `16px`, setting the start and end to the same value.

```css
.flexbox {
  display: flex;
  flex-wrap: balance;
  flex-line-count: 3;
  gap: 20px;
  rule: 5px solid lightblue;
  row-rule-color: blue;
  rule-overlap: row-over-column;

  row-rule-inset-junction: 16px;
}
```

We also set the [flex-direction](Web-CSS-Reference-Properties-flex-direction--fdb55e33d7.md) on the `.column` container to `column`, changing the main axis of the flex container to run up and down the page and making the items flow in columns rather than rows.

```css
.column {
  flex-direction: column;
}
```

The rest of the CSS is hidden for brevity.

```css hidden
h1,
article {
  font-family: sans-serif;
  text-align: center;
}
h1 {
  font-size: 1.25em;
}
h2 {
  font-size: 1em;
}
article {
  display: flex;
  gap: 5vw;
  rule: 1px solid black;
  width: 100vw;
}
section {
  flex-basis: 45vw;
}
.flexbox > div {
  border: 1px solid green;
  background-color: lime;
  flex: 1 1 auto;
  height: 30px;
}
output {
  display: inline-block;
  width: 2em;
}
p {
  margin-top: 2.5em;
}
@layer no-support {
  @supports not (row-rule-inset-junction: 16px) {
    body::before {
      content: "Your browser doesn't support the row-rule-inset-junction property";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

```js hidden live-sample___basic
const inset = document.getElementById("inset");
const containers = document.querySelectorAll(".flexbox");
const output = document.getElementById("o");

inset.addEventListener("input", () => {
  const val = `${inset.value}px`;
  containers[0].style.rowRuleInsetJunction = val;
  containers[1].style.rowRuleInsetJunction = val;
  output.innerText = val;
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

Change the size of the inset. Note that this property affects only row rules split into multiple segments. When a row rule is a single segment that spans the container, the segment has two cap endpoints and no junction endpoints, and remains unaffected by changes to the `row-rule-inset-junction` value.

### With grid layout

This example demonstrates using the `row-rule-inset-junction` to inset the start and end row junction segment endpoints to two different values on a grid container.

#### HTML

We include the [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element as a container with several [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) children which will each be converted into a grid item.

```html live-sample___junctions
<ul id="ul">
  <li>1</li>
  <li>2</li>
  <li>3</li>
  <li>4</li>
  <li>5</li>
  <li>6</li>
  <li>7</li>
  <li>8</li>
  <li>9</li>
  <li>10</li>
  <li>11</li>
  <li>12</li>
  <li>13</li>
  <li>15</li>
  <li>16</li>
  <li>17</li>
  <li>18</li>
  <li>19</li>
  <li>20</li>
  <li>21</li>
  <li>22</li>
  <li>23</li>
</ul>
```

```html hidden live-sample___junctions
<p>
  <label
    >Change the <code>-start</code> value.
    <input type="range" min="-40" max="40" value="16" id="start" data-unit="px"
  /></label>
  <output id="og">16px</output>
</p>
<p>
  <label
    >Change the <code>-end</code> value.
    <input type="range" min="-40" max="40" value="0" id="end" data-unit="px"
  /></label>
  <output id="ow">0px</output>
</p>
```

#### CSS

We turn the `<ul>` into a grid container by setting the [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `grid`. The [grid-template-columns](Web-CSS-Reference-Properties-grid-template-columns--74a11edb9b.md) property specifies that the grid has six columns. We remove the bullets with [list-style-type](Web-CSS-Reference-Properties-list-style-type--39a80a7b98.md) and set the row and column gaps to `20px` with the [gap](Web-CSS-Reference-Properties-gap--19bf0cc7a8.md) shorthand. We set the color, size, and line style of all the rules using the [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand, then change just the column rule color with the [column-rule-color](Web-CSS-Reference-Properties-column-rule-color--dd165974e2.md) property.

We break the row rules at every intersection using the [row-rule-break](Web-CSS-Reference-Properties-row-rule-break--18d5cf6196.md) property. If the row rules didn't break, there would be no row junction segments to style!

Finally, we set the start of each row junction to be inset by `16px` and the end to not be inset using the `row-rule-inset-junction` property.

We also set the 6th grid item to span three columns.

```css live-sample___junctions live-sample___percents
ul {
  display: grid;
  grid-template-columns: repeat(6, auto);
  list-style-type: "";
  gap: 20px;
  rule: 10px solid olive;
  column-rule-color: palegoldenrod;
  row-rule-break: intersection;

  row-rule-inset-junction: 16px 0;
}

li:nth-of-type(8) {
  grid-column-end: span 3;
}
```

The rest of the CSS is hidden for brevity.

```css hidden live-sample___junctions live-sample___percents
ul {
  border: 1px solid;
  place-items: center;
  width: 95vw;
  padding: 0;
}
li {
  text-align: center;
  font-family: sans-serif;
  background-color: #ededed;
  padding: 2em 1em;
  width: 100%;
  box-sizing: border-box;
}

li code {
  display: block;
  margin: 0 auto;
  text-align: left;
  width: 30vw;
}
output {
  font-family: monospace;
}
input {
  accent-color: olive;
}
@layer no-support {
  @supports not (row-rule-inset-junction: 16px) {
    body::before {
      content: "Your browser doesn't support the row-rule-inset-junction property";
      background-color: wheat;
      display: block;
      text-align: center;
      padding: 1rem 0;
    }
  }
}
```

```js hidden live-sample___junctions
const ul = document.querySelector("ul");
const startSize = document.getElementById("start");
const og = document.getElementById("og");
const endSize = document.getElementById("end");
const ow = document.getElementById("ow");
const cell = document.querySelector("li:nth-of-type(8)");
let text = "";
function update() {
  ul.style.rowRuleInsetJunction =
    text = `${startSize.value}px ${endSize.value}px`;
  cell.innerHTML = `<code>rule-inset-cap: ${text};</code>`;
}

update();

startSize.addEventListener("input", () => {
  og.innerText = `${startSize.value}px`;
  update();
});

endSize.addEventListener("input", () => {
  ow.innerText = `${endSize.value}px`;
  update();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/row-rule-inset-junction)

## See also

- [column-rule-inset-junction](Web-CSS-Reference-Properties-column-rule-inset-junction--e814fb3703.md) shorthand
- [row-rule-inset-cap](Web-CSS-Reference-Properties-row-rule-inset-cap--5db752d378.md) shorthand
- [row-rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/row-rule-inset) shorthand
- [rule-inset](https://developer.mozilla.org/en-US/docs/Web/CSS/rule-inset) shorthand
- [row-rule-break](Web-CSS-Reference-Properties-row-rule-break--18d5cf6196.md)
- [rule-break](Web-CSS-Reference-Properties-rule-break--d88abf6b69.md) shorthand
- [rule-overlap](Web-CSS-Reference-Properties-rule-overlap--859db67066.md)
- [rule-visibility-items](Web-CSS-Reference-Properties-rule-visibility-items--8e540a1228.md)
- [rule](Web-CSS-Reference-Properties-rule--b36613b631.md) shorthand
- [CSS gaps](Web-CSS-Guides-Gaps--a6854bc75f.md) module
