---
title: MDN — `@keyframes` CSS at-rule
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8c0f0331360a7aafc0bd664cdf8995893decd0891b76f5b946dc1a56cc3ce459
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 573
---

# MDN — `@keyframes` CSS at-rule

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md) · [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@keyframes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/at-rules/@keyframes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-at-rule`
- browser-compat: `css.at-rules.keyframes`

## Reference text

The **`@keyframes`** [CSS](Web-CSS--2f6ea8623d.md) [at-rule](Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) controls the intermediate steps in a CSS animation sequence by defining styles for keyframes (or waypoints) along the animation sequence. This gives more control over the intermediate steps of the animation sequence than [transitions](Web-CSS-Guides-Transitions--20447be368.md).

## Syntax

```css
@keyframes slide-in {
  from {
    transform: translateX(0%);
  }

  to {
    transform: translateX(100%);
  }
}
```

### Values

- `<keyframes-name>`
  - : A case-sensitive [custom-ident](Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) or string naming the keyframe list.
- `from`
  - : Equivalent to the value `0%`.
- `to`
  - : Equivalent to the value `100%`.
- [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A percentage through the animation sequence at which the specified keyframe should occur.
- [timeline-range-name](Web-CSS-Reference-Values-timeline-range-name--65e16fa8c0.md) [&lt;percentage&gt;](Web-CSS-Reference-Values-percentage--0da59b43b6.md)
  - : A percentage through the specified [animation-range](Web-CSS-Reference-Properties-animation-range--7fffec50d3.md) at which the specified keyframe should occur.

## Description

To use keyframes, create a `@keyframes` rule with a name that is then used by the [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md) property to match an animation to its keyframe declaration. Each `@keyframes` rule contains a style list of [keyframe selectors](Web-CSS-Reference-Selectors-Keyframe_selectors--11635bdc40.md), which specify percentages along the animation when the keyframe occurs, and a block containing the styles for that keyframe.

You can list the keyframe percentages in any order; they will be handled in the order they should occur.

JavaScript can access the `@keyframes` at-rule with the CSS object model interface [CSSKeyframesRule](../web-api/Web-API-CSSKeyframesRule--3942b02b0d.md).

### Valid keyframe lists

If a keyframe rule doesn't specify the start or end states of the animation (that is, `0%`/`from` and `100%`/`to`), browsers will use the element's existing styles for the start/end states. This can be used to animate an element from its initial state and back.

Properties that can't be animated in keyframe rules are ignored, but supported properties will still be animated.

### Resolving duplicates

If multiple keyframe sets exist for a given name, the last one encountered by the parser is used. `@keyframes` rules don't cascade, so animations never derive keyframes from more than one rule set.

If a given animation time offset is duplicated, all keyframes in the `@keyframes` rule for that percentage are used for that frame. There is cascading within a `@keyframes` rule if multiple keyframes specify the same percentage values.

### When properties are left out of some keyframes

Properties that aren't specified in every keyframe are interpolated if possible — properties that can't be interpolated are dropped from the animation. For example:

```css
@keyframes identifier {
  0% {
    top: 0;
    left: 0;
  }
  30% {
    top: 50px;
  }
  68%,
  72% {
    left: 50px;
  }
  100% {
    top: 100px;
    left: 100%;
  }
}
```

Here, the [top](Web-CSS-Reference-Properties-top--7c0d87a01f.md) property animates using the `0%`, `30%`, and `100%` keyframes, and [left](Web-CSS-Reference-Properties-left--07d3f9e195.md) animates using the `0%`, `68%`, `72%` and `100%` keyframes.

### When a keyframe is defined multiple times

If a keyframe is defined multiple times but not all affected properties are in each keyframe, all values specified in these keyframes are considered. For example:

```css
@keyframes identifier {
  0% {
    top: 0;
  }
  50% {
    top: 30px;
    left: 20px;
  }
  50% {
    top: 10px;
  }
  100% {
    top: 0;
  }
}
```

In this example, at the `50%` keyframe, the values used are `top: 10px` and `left: 20px`.

### `!important` in a keyframe

Declarations in a keyframe qualified with the [important](Web-CSS-Reference-Values-important--6b6df3ee0b.md) flag set are ignored.

```css
@keyframes important1 {
  0% {
    margin-top: 50px;
  }
  50% {
    margin-top: 150px !important; /* ignored */
  }
  100% {
    margin-top: 100px;
  }
}

@keyframes important2 {
  from {
    margin-top: 50px;
    margin-bottom: 100px;
  }
  to {
    margin-top: 150px !important; /* ignored */
    margin-bottom: 50px;
  }
}
```

## Formal syntax

[MDN csssyntax](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes)

## Examples

### CSS animation examples

See [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) and [scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md) for examples.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@keyframes)

## See also

- [animation-name](Web-CSS-Reference-Properties-animation-name--ab72a78739.md)
- [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [CSS scroll-driven animation timelines](Web-CSS-Guides-Scroll-driven_animations-Timelines--109d7050bd.md)
- [Understanding timeline range names](Web-CSS-Guides-Scroll-driven_animations-Timeline_range_names--257879f121.md)
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [CSS scroll-driven animations](Web-CSS-Guides-Scroll-driven_animations--64b7aa6ef6.md) module
- [AnimationEvent](../web-api/Web-API-AnimationEvent--b6f27cb49f.md)
- [Animate elements on scroll with Scroll-driven animations](https://developer.chrome.com/docs/css-ui/scroll-driven-animations)
