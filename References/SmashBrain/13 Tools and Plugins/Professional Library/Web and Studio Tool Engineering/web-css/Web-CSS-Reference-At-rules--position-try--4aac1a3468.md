---
title: MDN — `@position-try` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 995726d9a1aa1770d80482d542790448fb1f3af8f97a1d1f39e706bdc1361295
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1340
---

# MDN — `@position-try` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Inset properties](../glossary/Glossary-Inset_properties--f13a06a25a.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) · [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) · [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) · [At-rules](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@position-try/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@position-try/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.position-try`

## Reference text

The **`@position-try`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) is used to define a custom position try fallback option, which can be used to define positioning and alignment for anchor-positioned elements. One or more sets of position try fallback options can be applied to the anchored element via the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property or [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md) shorthand. When the positioned element is moved to a position where it starts to overflow its containing block or the viewport, the browser will select the first position try fallback option it finds that places the positioned element fully back on-screen.

Each position option is named with a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) and contains a descriptor list specifying declarations that define information such as inset position, margin, sizing, and self-alignment. The `<dashed-ident>` is used to reference the custom position option in the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property and [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md) shorthand.

For detailed information on anchor features and position try fallback usage, see the [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module and the [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide.

## Syntax

```css
@position-try --try-option-name {
  descriptor-list
}
```

> [!NOTE]
> The `--try-option-name` is a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) specifying an identifying name for the custom position option, which can then be used to add that fallback option to the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) list.

### Descriptors

The descriptors specify property values that define the behavior of the custom position option, i.e., where it will result in the positioned element being placed.

- `position-anchor`
  - : Specifies a [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property value that defines the anchor element that the positioned element is tethered to, by specifying a [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) value equal to the anchor element's [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) property value.
- `position-area`
  - : Specifies a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md) property value that defines the position of the anchor-positioned element relative to the anchor.
- [Inset property](../glossary/Glossary-Inset_properties--f13a06a25a.md) descriptors
  - : Specify [`anchor()`](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function values that define the position of the anchor-positioned element's edges relative to the anchor element's edge. Inset property descriptors can be set that represent the following properties:
    - [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md)
    - [left](Web-CSS-Reference-Properties-left--07d3f9e195.md)
    - [bottom](Web-CSS-Reference-Properties-bottom--d7c0dcdd85.md)
    - [right](Web-CSS-Reference-Properties-right--3a0610df33.md).
    - [inset-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-start)
    - [inset-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block-end)
    - [inset-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-start)
    - [inset-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline-end)
    - [inset-block](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-block)
    - [inset-inline](https://developer.mozilla.org/en-US/docs/Web/CSS/inset-inline)
    - [inset](Web-CSS-Reference-Values-basic-shape-inset--9318927819.md)
- Margin property descriptors
  - : Specify the margin set on the anchor-positioned element. Margin property descriptors can be set that represent the following properties:
    - [margin-top](Web-CSS-Reference-Properties-margin-top--3d98887bd5.md)
    - [margin-left](Web-CSS-Reference-Properties-margin-left--7f340a3fd2.md)
    - [margin-bottom](Web-CSS-Reference-Properties-margin-bottom--ea3476c239.md)
    - [margin-right](Web-CSS-Reference-Properties-margin-right--2a01f93b03.md)
    - [margin-block-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-start)
    - [margin-block-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-block-end)
    - [margin-inline-start](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-start)
    - [margin-inline-end](https://developer.mozilla.org/en-US/docs/Web/CSS/margin-inline-end)
    - [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md)
    - [margin-block](Web-CSS-Reference-Properties-margin-block--bd6c984f4c.md)
    - [margin-inline](Web-CSS-Reference-Properties-margin-inline--6d3cac4b34.md)
- Sizing property descriptors
  - : Specify [`anchor-size()`](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function values that define the size of the anchor-positioned element relative to the anchor element size. Sizing property descriptors can be set that represent the following properties:
    - [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)
    - [height](Web-CSS-Reference-Properties-height--40f535d07f.md)
    - [min-width](Web-CSS-Reference-Properties-min-width--d983542a20.md)
    - [min-height](Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
    - [max-width](Web-CSS-Reference-Properties-max-width--b49537626f.md)
    - [max-height](Web-CSS-Reference-Properties-max-height--465bc59496.md)
    - [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size)
    - [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size)
    - [min-block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-block-size)
    - [min-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/min-inline-size)
    - [max-block-size](Web-CSS-Reference-Properties-max-block-size--9789fa415f.md)
    - [max-inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/max-inline-size)
- Self-alignment property descriptors
  - : Specify the [`anchor-center`](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) value to align the anchor-positioned element relative to the anchor element's center, in the block or inline direction. [align-self](Web-CSS-Reference-Properties-align-self--da11feb303.md) and [justify-self](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) property descriptors can take the `anchor-center` value.

> [!NOTE]
> When a custom position option is applied to an element, the property values defined in the `@position-try` at-rule descriptor takes precedence over the values set on the element via standard CSS properties.

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try)

## Examples

### Custom position option usage

In this example, we define an anchor element and an anchor-positioned element, then create four named custom position try fallback options. These options are applied to the positioned element to ensure its contents are always visible no matter where the anchor element is within the viewport.

#### HTML

We include two [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements that will become an anchor and an anchor-positioned element:

```html
<div class="anchor">⚓︎</div>

<div class="infobox">
  <p>This is an information box.</p>
</div>
```

#### CSS

We first style the `<body>` element to be very large, so that we can scroll the anchor and the positioned element around in the viewport, both horizontally and vertically:

```css
body {
  width: 1500px;
  height: 500px;
}
```

```css hidden
.anchor {
  font-size: 1.8rem;
  color: white;
  text-shadow: 1px 1px 1px black;
  background-color: hsl(240 100% 75%);
  width: fit-content;
  border-radius: 10px;
  border: 1px solid black;
  padding: 3px;
}
```

The anchor is given an [anchor-name](Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md) and has a [position](Web-CSS-Reference-Properties-position--eb23718820.md) value of `absolute` set on it. We then position it somewhere near the center of the initial `<body>` rendering using [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) and [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) values:

```css
.anchor {
  anchor-name: --my-anchor;
  position: absolute;
  top: 100px;
  left: 350px;
}
```

```css hidden
.infobox {
  color: darkblue;
  background-color: azure;
  border: 1px solid #dddddd;
  padding: 10px;
  border-radius: 10px;
  font-size: 1rem;
}
```

Next, we use the `@position-try` at-rule to define four custom position options, with descriptive [dashed-ident](Web-CSS-Reference-Values-dashed-ident--2392119925.md) names to identify them and describe their purpose. Each one places the positioned element in a specific position around the anchor element and gives it an appropriate `10px` margin between the positioned element and its anchor. The positioning is handled in a variety of ways, to demonstrate the different techniques available:

- The first and last position options use a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md).
- The second position option uses [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) with an [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) value and [justify-self: anchor-center](Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md) to center the positioned element on the anchor in the inline direction.
- The third position option uses [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) with an [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) value, wrapped inside a [calc()](Web-CSS-Reference-Values-calc--245cca13e0.md) function that adds `10px` of spacing (rather than creating the spacing with [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md) like the other options do). It then uses [align-self: anchor-center](Web-CSS-Reference-Properties-align-self--da11feb303.md) to center the positioned element on the anchor in the block direction.

Finally, the left and right position options are given a narrower [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md)

```css
@position-try --custom-left {
  position-area: left;
  width: 100px;
  margin-right: 10px;
}

@position-try --custom-bottom {
  top: anchor(bottom);
  justify-self: anchor-center;
  margin-top: 10px;
  position-area: none;
}

@position-try --custom-right {
  left: calc(anchor(right) + 10px);
  align-self: anchor-center;
  width: 100px;
  position-area: none;
}

@position-try --custom-bottom-right {
  position-area: bottom right;
  margin: 10px 0 0 10px;
}
```

The infobox is given fixed positioning, a [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md) property that references the anchor's `anchor-name` to associate the two together, and it is tethered to the anchor's top edge using a [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md). We also give it a fixed [width](Web-CSS-Reference-Properties-width--b5ceaed3be.md) and some bottom [margin](Web-CSS-Reference-Properties-margin--6cbf8101cb.md). The custom position options are then referenced in the [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md) property to prevent the positioned element from overflowing, or being scrolled out of view, when the anchor gets near the edge of the viewport.

```css
.infobox {
  position: fixed;
  position-anchor: --my-anchor;
  position-area: top;
  width: 200px;
  margin-bottom: 10px;
  position-try-fallbacks:
    --custom-left, --custom-bottom, --custom-right, --custom-bottom-right;
}
```

#### Result

Scroll the page and notice the change in the positioned element's placement as the anchor nears the different edges of the viewport. This is due to different fallback position options being applied.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try)

Let's talk through how these position options work:

- First of all, note that our default position is defined by `position-area: top`. When the infobox isn't overflowing the page in any direction, the infobox sits above the anchor, and the position try fallback options set in the `position-try-fallbacks` property are ignored. Also note that the infobox has a fixed width and bottom margin set. These values will change as different position try fallback options are applied.
- If the infobox starts to overflow, the browser first tries the `--custom-left` position. This moves the infobox to the left of the anchor using `position-area: left`, adjusts the margin to suit, and also gives the infobox a different width.
- Next, the browser tries the `--custom-bottom` position. This moves the infobox to the bottom of the anchor using `top` and `justify-self` instead of a `position-area`, and sets an appropriate margin. It doesn't include a `width` descriptor, so the infobox returns to its default width of `200px` set by the `width` property.
- The browser next tries the `--custom-right` position. This works much the same as the `--custom-left` position, with the same `width` descriptor value applied. However, we are using `left` and `align-self` to place the positioned element instead of a `position-area`. And we are wrapping the `left` value in a `calc()` function inside which we are adding `10px` to create spacing, instead of using `margin`.
- If none of the other try fallback options succeed in stopping the positioned element from overflowing, the browser tries the `--custom-bottom-right` position as a last resort. This places the positioned element to the bottom-right of the anchor using `position-area: bottom right`.

When a position option is applied, its values override the initial values set on the positioned element. For example, the `width` initially set on the positioned element is `200px`, but when the `--custom-right` position option is applied, its width is set to `100px`.

In some cases, we need to set values inside the custom position options to turn off the initial values. The `--custom-bottom` and `--custom-right` options use inset property and `*-self: anchor-center` values to place the positioned element, therefore we remove the previously-set `position-area` value in each case by setting `position-area: none`. If we didn't do this, the initially set `position-area: top` value would still take effect and interfere with the other positioning information.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@position-try)

## See also

- [position-area](Web-CSS-Reference-Properties-position-area--7fb5a4269b.md)
- [position-anchor](Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [position-try-fallbacks](Web-CSS-Reference-Properties-position-try-fallbacks--82a7eb6445.md)
- [position-try](Web-CSS-Reference-Properties-position-try--c4693cbf03.md)
- The [anchor()](Web-CSS-Reference-Values-anchor--2ea48a8528.md) function
- The [anchor-size()](Web-CSS-Reference-Values-anchor-size--f8d37e872b.md) function
- [CSS anchor positioning](Web-CSS-Guides-Anchor_positioning--91b2a2291b.md) module
- [Using CSS anchor positioning](Web-CSS-Guides-Anchor_positioning-Using--5e0a46bf4a.md) guide
- [Fallback options and conditional hiding for overflow](Web-CSS-Guides-Anchor_positioning-Try_options_hiding--b1c1b27caa.md) guide
- [CSSPositionTryRule](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionTryRule)
