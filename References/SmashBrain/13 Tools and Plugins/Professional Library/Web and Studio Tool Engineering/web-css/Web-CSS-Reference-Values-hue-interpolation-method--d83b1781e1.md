---
title: MDN — `<hue-interpolation-method>` CSS type
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: c67bee5ddb28f64892b12818fb47daf81392cb89bed7aeff6e12abe4c0458840
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 558
---

# MDN — `<hue-interpolation-method>` CSS type

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) · [`<color-interpolation-method>` CSS type](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) · [`linear-gradient()` CSS function](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md) · [`<hue>` CSS type](Web-CSS-Reference-Values-hue--ef87b32ae2.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/hue-interpolation-method/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/hue-interpolation-method/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-type`
- browser-compat: `css.types.gradient.conic-gradient.hue_interpolation_method`
- spec-urls: `https://drafts.csswg.org/css-color/#hue-interpolation`

## Reference text

The **`<hue-interpolation-method>`** [CSS](Web-CSS--2f6ea8623d.md) [data type](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) represents the algorithm used for interpolation between [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) values.
The interpolation method specifies how to find a midpoint between two hue values based on a color wheel.
It is used as a component of the [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md) data type.

When interpolating `<hue>` values, the hue interpolation algorithm defaults to [`shorter`](#shorter).

## Syntax

A `<hue-interpolation-method>` value consists of the name of a hue interpolation algorithm followed by a literal token `hue`:

```plain
shorter hue
longer hue
increasing hue
decreasing hue
```

### Values

Any pair of hue angles correspond to two radii on the [color wheel](https://developer.mozilla.org/en-US/docs/Glossary/color%20wheel), which cut the circumference into two possible arcs for interpolation. Both arcs start at the first radius and end at the second radius, but one goes clockwise and the other goes counterclockwise.

> [!NOTE]
> The following descriptions and illustrations are based on color wheels in which hue angles increase in a clockwise direction. Be aware that there are color wheels where an increase in angles will be a counterclockwise operation.

For a pair of hue angles `θ1` and `θ2` normalized to the range `[0deg, 360deg)`, there are four algorithms to determine which arc is used when interpolating from `θ1` to `θ2`:

- `shorter`
  - : Use the shorter arc. When the two radii coincide, the arc degenerates to a single point. When both arcs have the same lengths:
    - If `θ1 < θ2`, use the clockwise arc;
    - If `θ1 > θ2`, use the counterclockwise arc.

    | `θ1 = 45deg`, `θ2 = 135deg`                                        | `θ1 = 135deg`, `θ2 = 45deg`                                        |
    | ------------------------------------------------------------------ | ------------------------------------------------------------------ |
    | [Source image: shorter with θ1 = 45deg and θ2 = 135deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/shorter_increasing.png) | [Source image: shorter with θ1 = 135deg and θ2 = 45deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/shorter_decreasing.png) |

- `longer`
  - : Use the longer arc. When the two radii coincide:
    - If `θ1 ≤ θ2`, the arc becomes the full circumference with a clockwise orientation.
    - If `θ1 > θ2`, the arc becomes the full circumference with a counterclockwise orientation.

    When both arcs have the same lengths:
    - If `θ1 < θ2`, use the clockwise arc;
    - If `θ1 > θ2`, use the counterclockwise arc.

    | `θ1 = 45deg`, `θ2 = 135deg`                                      | `θ1 = 135deg`, `θ2 = 45deg`                                      |
    | ---------------------------------------------------------------- | ---------------------------------------------------------------- |
    | [Source image: longer with θ1 = 45deg and θ2 = 135deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/longer_decreasing.png) | [Source image: longer with θ1 = 135deg and θ2 = 45deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/longer_increasing.png) |

- `increasing`
  - : Use the clockwise arc. When the two radii coincide, the arc degenerates to a single point.

    | `θ1 = 45deg`, `θ2 = 135deg`                                           | `θ1 = 135deg`, `θ2 = 45deg`                                          |
    | --------------------------------------------------------------------- | -------------------------------------------------------------------- |
    | [Source image: increasing with θ1 = 45deg and θ2 = 135deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/shorter_increasing.png) | [Source image: increasing with θ1 = 135deg and θ2 = 45deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/longer_increasing.png) |

- `decreasing`
  - : Use the counterclockwise arc. When the two radii coincide, the arc degenerates to a single point.

    | `θ1 = 45deg`, `θ2 = 135deg`                                          | `θ1 = 135deg`, `θ2 = 45deg`                                           |
    | -------------------------------------------------------------------- | --------------------------------------------------------------------- |
    | [Source image: decreasing with θ1 = 45deg and θ2 = 135deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/longer_decreasing.png) | [Source image: decreasing with θ1 = 135deg and θ2 = 45deg](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method/shorter_decreasing.png) |

As there are only two arcs to choose from, these algorithms are pairwise equivalent under certain circumstances. Specifically:

- If `0deg < θ2 - θ1 < 180deg` or `θ2 - θ1 < -180deg`, `shorter` and `increasing` are equivalent, whereas `longer` and `decreasing` are equivalent.
- If `-180deg < θ2 - θ1 < 0deg` or `θ2 - θ1 > 180deg`, `shorter` and `decreasing` are equivalent, whereas `longer` and `increasing` are equivalent.

A notable feature of `increasing` and `decreasing` is that when the hue angle difference passes through `180deg` during transition or animation, the arc will not flip to the other side like `shorter` and `longer` do.

## Formal syntax

[MDN CSSSyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method)

## Examples

### Comparing hue interpolation algorithms

The following example shows the effect of using different hue interpolation algorithms in a [linear-gradient()](Web-CSS-Reference-Values-gradient-linear-gradient--2618c5cd59.md).

#### HTML

```html
<div class="hsl">
  <p>HSL</p>
</div>
<div class="hsl-increasing">
  <p>HSL increasing</p>
</div>
<div class="hsl-decreasing">
  <p>HSL decreasing</p>
</div>
<div class="hsl-shorter">
  <p>HSL shorter</p>
</div>
<div class="hsl-longer">
  <p>HSL longer</p>
</div>
<div class="hsl-named">
  <p>HSL named</p>
</div>
<div class="hsl-named-longer">
  <p>HSL named (longer)</p>
</div>
```

#### CSS

```css hidden
div {
  border: 1px solid black;
  height: 50px;
  margin: 10px;
  width: 90%;
}
p {
  color: white;
  margin: 6px;
}

/* Fallback styles */
.hsl,
.hsl-shorter,
.hsl-named {
  background: linear-gradient(
    to right,
    hsl(39 100% 50%),
    hsl(46 100% 50%),
    hsl(53 100% 50%),
    hsl(60 100% 50%)
  );
}
.hsl-increasing {
  background: linear-gradient(
    to right,
    hsl(190 100% 50%),
    hsl(225 100% 50%),
    hsl(260 100% 50%),
    hsl(295 100% 50%),
    hsl(330 100% 50%),
    hsl(365 100% 50%),
    hsl(400 100% 50%),
    hsl(435 100% 50%),
    hsl(470 100% 50%),
    hsl(505 100% 50%),
    hsl(540 100% 50%)
  );
}
.hsl-decreasing,
.hsl-longer,
.hsl-named-longer {
  background: linear-gradient(
    to right,
    hsl(399 100% 50%),
    hsl(368 100% 50%),
    hsl(337 100% 50%),
    hsl(307 100% 50%),
    hsl(276 100% 50%),
    hsl(245 100% 50%),
    hsl(214 100% 50%),
    hsl(183 100% 50%),
    hsl(152 100% 50%),
    hsl(122 100% 50%),
    hsl(91 100% 50%),
    hsl(60 100% 50%)
  );
}
```

```css
.hsl {
  background: linear-gradient(
    to right in hsl,
    hsl(39deg 100% 50%),
    hsl(60deg 100% 50%)
  );
}
.hsl-increasing {
  background: linear-gradient(
    to right in hsl increasing hue,
    hsl(190deg 100% 50%),
    hsl(180deg 100% 50%)
  );
}
.hsl-decreasing {
  background: linear-gradient(
    to right in hsl decreasing hue,
    hsl(39deg 100% 50%),
    hsl(60deg 100% 50%)
  );
}
.hsl-shorter {
  background: linear-gradient(
    to right in hsl shorter hue,
    hsl(39deg 100% 50%),
    hsl(60deg 100% 50%)
  );
}
.hsl-longer {
  background: linear-gradient(
    to right in hsl longer hue,
    hsl(39deg 100% 50%),
    hsl(60deg 100% 50%)
  );
}
.hsl-named {
  background: linear-gradient(to right in hsl, orange, yellow);
}
.hsl-named-longer {
  background: linear-gradient(to right in hsl longer hue, orange, yellow);
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/hue-interpolation-method)

## See also

- [&lt;color-interpolation-method&gt;](Web-CSS-Reference-Values-color-interpolation-method--09d4da12bb.md)
- [hue](Web-CSS-Reference-Values-hue--ef87b32ae2.md) data type
