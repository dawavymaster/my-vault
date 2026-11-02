---
title: MDN — `<angle>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c8a0021ad5d85f7d4ae6a0651e26cac48b4932f99ba0959e3076f53f1d2035b6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 551
---

# MDN — `<angle>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md) · [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md) · [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`transform` CSS property](Web-CSS-Reference-Properties-transform--5b65cb0acf.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/angle/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/angle/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.angle`

## Reference text

The **`<angle>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents an angle value expressed in degrees, gradians, radians, or turns. It is used, for example, in [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md)s and in some [transform](Web-CSS-Reference-Properties-transform--5b65cb0acf.md) functions.

[MDN InteractiveExample — CSS Demo: &lt;angle&gt;](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)

```css interactive-example-choice
transform: rotate(45deg);
```

```css interactive-example-choice
transform: rotate(3.1416rad);
```

```css interactive-example-choice
transform: rotate(-50grad);
```

```css interactive-example-choice
transform: rotate(1.75turn);
```

```html interactive-example
<section class="default-example" id="default-example">
  <div class="transition-all" id="example-element">
    This box can rotate to different angles.
  </div>
</section>
```

```css interactive-example
#example-element {
  background-color: #0118f3;
  padding: 0.75em;
  width: 180px;
  height: 120px;
  color: white;
}
```

## Syntax

The `<angle>` data type consists of a [&lt;number&gt;](Web-CSS-Reference-Values-number--b3ba697ee0.md) followed by one of the units listed below. As with all dimensions, there is no space between the unit literal and the number.
While some legacy uses accept a unitless `0`, you should always include a unit for zero values, such as: `0deg`, `0grad`, `0rad`, or `0turn`.

Optionally, it may be preceded by a single `+` or `-` sign. Positive numbers represent clockwise angles, while negative numbers represent counterclockwise angles. For static properties of a given unit, any angle can be represented by various equivalent values. For example, `90deg` equals `-270deg`, and `1turn` equals `4turn`. For dynamic properties, like when applying an [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) or [transition](Web-CSS-Reference-Properties-transition--5d723926a0.md), the effect will nevertheless be different.

### Units

- `deg`
  - : Represents an angle in [degrees](https://en.wikipedia.org/wiki/Degree_%28angle%29). One full circle is `360deg`. Examples: `0deg`, `90deg`, `14.23deg`.
- `grad`
  - : Represents an angle in [gradians](https://en.wikipedia.org/wiki/Gradian). One full circle is `400grad`. Examples: `0grad`, `100grad`, `38.8grad`.
- `rad`
  - : Represents an angle in [radians](https://en.wikipedia.org/wiki/Radian). One full circle is 2π radians which approximates to `6.2832rad`. `1rad` is 180/π degrees. Examples: `0rad`, `1.0708rad`, `6.2832rad`.
- `turn`
  - : Represents an angle in a number of turns. One full circle is `1turn`. Examples: `0turn`, `0.25turn`, `1.2turn`.

## Examples

### Setting a clockwise right angle

<table class="standard-table">
  <tbody>
    <tr>
      <td>[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)</td>
      <td><code>90deg = 100grad = 0.25turn ≈ 1.5708rad</code></td>
    </tr>
  </tbody>
</table>

### Setting a flat angle

<table class="standard-table">
  <tbody>
    <tr>
      <td>[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)</td>
      <td><code>180deg = 200grad = 0.5turn ≈ 3.1416rad</code></td>
    </tr>
  </tbody>
</table>

### Setting a counterclockwise right angle

<table class="standard-table">
  <tbody>
    <tr>
      <td>[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)</td>
      <td><code>-90deg = -100grad = -0.25turn ≈ -1.5708rad</code></td>
    </tr>
  </tbody>
</table>

### Setting a null angle

<table class="standard-table">
  <tbody>
    <tr>
      <td>[Source illustration — see upstream page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)</td>
      <td><code>0deg = 0grad = 0turn = 0rad</code></td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/angle)

## See also

- [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)
- The [gradient](Web-CSS-Reference-Values-gradient--e8134947df.md) type
- CSS rotation transforms: [`rotate()`](Web-CSS-Reference-Values-transform-function-rotate--537bed9523.md), [`rotate3d()`](Web-CSS-Reference-Values-transform-function-rotate3d--3c0ff6a364.md), [`rotateX()`](Web-CSS-Reference-Values-transform-function-rotateX--8374959fdb.md), [`rotateY()`](Web-CSS-Reference-Values-transform-function-rotateY--f1f9195136.md), and [`rotateZ()`](Web-CSS-Reference-Values-transform-function-rotateZ--0f49641629.md)
- [CSS transforms](Web-CSS-Guides-Transforms--03ddaefe3c.md)
- [Using CSS transforms](Web-CSS-Guides-Transforms-Using--ad5981b56f.md)
- [Using CSS gradients](Web-CSS-Guides-Images-Using_gradients--8aabec735f.md)
