---
title: MDN — `animation-name` CSS property
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 521d01cabc2826806e5875c1b856ed5e2b529f5320e96f41a5c67491b961b388
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 353
---

# MDN — `animation-name` CSS property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [`@keyframes` CSS at-rule](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) · [`animation` CSS property](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) · [`animation-composition` CSS property](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-name/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/properties/animation-name/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-property`
- browser-compat: `css.properties.animation-name`

## Reference text

The **`animation-name`** [CSS](Web-CSS--2f6ea8623d.md) property specifies the names of one or more [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rules that describe the animation to apply to an element. Multiple `@keyframes` at-rules are specified as a comma-separated list of names. If the specified name does not match any `@keyframes` at-rule, no properties are animated.

It is often convenient to use the shorthand property [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md) to set all animation properties at once.

[MDN InteractiveExample — CSS Demo: animation-name](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

```css interactive-example-choice
animation-name: none;
```

```css interactive-example-choice
animation-name: slide;
```

```css interactive-example-choice
animation-name: bounce;
```

```html interactive-example
<section class="flex-column" id="default-example">
  <div class="animating" id="example-element"></div>
</section>
```

```css interactive-example
#example-element {
  animation-direction: alternate;
  animation-duration: 1s;
  animation-iteration-count: infinite;
  animation-timing-function: ease-in;
  background-color: #1766aa;
  border-radius: 50%;
  border: 5px solid #333333;
  color: white;
  height: 150px;
  margin: auto;
  margin-left: 0;
  width: 150px;
}

@keyframes slide {
  from {
    background-color: orange;
    color: black;
    margin-left: 0;
  }
  to {
    background-color: orange;
    color: black;
    margin-left: 80%;
  }
}

@keyframes bounce {
  from {
    background-color: orange;
    color: black;
    margin-top: 0;
  }
  to {
    background-color: orange;
    color: black;
    margin-top: 40%;
  }
}
```

## Syntax

```css
/* No animation */
animation-name: none;

/* Single animation */
animation-name: test_05;
animation-name: -specific;
animation-name: "sliding-vertically";

/* Multiple animations */
animation-name: test1, animation4;
animation-name:
  none,
  -moz-specific,
  sliding;

/* Global values */
animation-name: inherit;
animation-name: initial;
animation-name: revert;
animation-name: revert-layer;
animation-name: unset;
```

### Values

This property is specified as one or more comma-separated values:

- `none`
  - : A special keyword denoting no keyframes. It can be used to deactivate an animation without changing the ordering of the other identifiers, or to deactivate animations coming from the cascade.
- [&lt;custom-ident&gt;](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md)
  - : An unquoted name identifying the animation. This identifier is composed of a combination of case-sensitive letters `a` to `z`, numbers `0` to `9`, underscores (`_`), and/or dashes (`-`). The first non-dash character must be a letter. Also, two dashes are forbidden at the beginning of the identifier. Furthermore, the identifier can't be `none`, `unset`, `initial`, or `inherit`.
- [&lt;string&gt;](Web-CSS-Reference-Values-string--e0166458c2.md)
  - : A series of characters following the same rules as custom identifiers, as described above, except that they are surrounded by either double (") or single (') quotes. If using a quoted string for both the `animation-name` and the corresponding [@keyframes](Web-CSS-Reference-At-rules--keyframes--e7aae5152e.md) at-rule name, `none`, global keywords, and names starting with an underscore or double dashes are valid, though not recommended.

> [!NOTE]
> When you specify multiple comma-separated values on an `animation-*` property, they are applied to the animations in the order in which the `animation-name`s appear. For situations where the number of animations and `animation-*` property values do not match, see [Setting multiple animation property values](Web-CSS-Guides-Animations-Using--529aa3a3f6.md).

## Formal definition

[MDN cssinfo](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

## Examples

### Naming an animation

This animation has an `animation-name` of `rotate`.

#### HTML

```html
<div class="box"></div>
```

#### CSS

```css
.box {
  background-color: rebeccapurple;
  border-radius: 10px;
  width: 100px;
  height: 100px;
}

.box:hover {
  animation-name: rotate;
  animation-duration: 0.7s;
}

@keyframes rotate {
  0% {
    transform: rotate(0);
  }
  100% {
    transform: rotate(360deg);
  }
}
```

#### Result

Hover over the rectangle to start the animation.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

See [CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Properties/animation-name)

## See also

- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- JavaScript [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) API
- Other related animation properties: [animation](Web-CSS-Reference-Properties-animation--7e44d06d6b.md), [animation-composition](Web-CSS-Reference-Properties-animation-composition--95960b16eb.md), [animation-delay](Web-CSS-Reference-Properties-animation-delay--3a107b39e2.md), [animation-direction](Web-CSS-Reference-Properties-animation-direction--821971ca7e.md), [animation-duration](Web-CSS-Reference-Properties-animation-duration--5a4069b32a.md), [animation-fill-mode](Web-CSS-Reference-Properties-animation-fill-mode--63f7ee882e.md), [animation-iteration-count](Web-CSS-Reference-Properties-animation-iteration-count--1394df7611.md), [animation-play-state](Web-CSS-Reference-Properties-animation-play-state--632355d19f.md), [animation-timeline](Web-CSS-Reference-Properties-animation-timeline--ea949c4e6a.md), [animation-timing-function](Web-CSS-Reference-Properties-animation-timing-function--1309c043c4.md)
