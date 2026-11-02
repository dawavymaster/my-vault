---
title: MDN — Animatable CSS properties
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations/Animatable_properties
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 87d8f41a8ca0534fc5c85bd308089e4897eb4b5c39559448e2ebb717cd5e796b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 414
---

# MDN — Animatable CSS properties

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) · [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) · [Using CSS animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md) · [CSS transitions](Web-CSS-Guides-Transitions--20447be368.md) · [Using CSS transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md) · [`@starting-style` CSS at-rule](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Animations/Animatable_properties) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animations/animatable_properties/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/animations/animatable_properties/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[CSS Animations](Web-CSS-Guides-Animations--e40e6db0ad.md) and [Transitions](Web-CSS-Guides-Transitions--20447be368.md) rely on the concept of **animatable** properties, and all CSS properties are animatable unless otherwise specified. Each property's _animation type_ determines how values [combine](https://drafts.csswg.org/css-values/#combining-values) - interpolate, add, or accumulate - for this property. Transitions only involve interpolation, whereas animations may use all three combination methods.

> [!NOTE]
> The animation type for each CSS property is listed in its "Formal definition" table (E.g., [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color)).

> [!NOTE]
> The interpolation method for each CSS data type is described in its "Interpolation" section (E.g., [&lt;length&gt;](Web-CSS-Reference-Values-length--3aea6e399e.md)).

## Animation types

There are mainly four animation types as defined in the [Web Animations](https://drafts.csswg.org/web-animations-1/#animating-properties) specification:

- Not animatable
  - : The property is not animatable. It is not processed when listed in an animation keyframe and is unaffected by transitions.

    > [!NOTE]
    > An animation effect targeting only properties that are not animatable will still exhibit the usual behavior for an animation effect (E.g., firing the [animationstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/animationstart_event) event).

- Discrete
  - : The property's values are not additive, and interpolation swaps from the start value to the end value at `50%`. Specifically, denoting by `p` the progress value:
    - If `p < 0.5`, then `V_result = V_start`;
    - If `p ≥ 0.5`, then `V_result = V_end`.

- By computed value
  - : Corresponding individual components of the computed values are combined using the indicated procedure for that value type. If the number of components or the types of corresponding components do not match, or if any component value uses discrete animation and the two corresponding values do not match, then the property values combine as discrete.

- Repeatable list
  - : Same as by computed value except that if the two lists have differing numbers of items, they are first repeated to the least common multiple numbers of items. Each item is then combined by computed value. If a pair of values cannot be combined or any component value uses discrete animation, then the property values combine as discrete.

Some properties have specific interpolation behavior not covered by these four types. In this case, refer to the property's "Interpolation" section (E.g., [visibility](Web-CSS-Reference-Properties-visibility--1a31c14c53.md)).

## Animating custom properties

For custom properties registered using the [registerProperty()](../web-api/Web-API-CSS-registerProperty_static--39b51f91f3.md) method, the animation type is by computed value, with the computed value type [determined](https://drafts.css-houdini.org/css-properties-values-api/#calculation-of-computed-values) by the property's syntax definition.

For unregistered custom properties, the animation type is discrete.

## See also

- [transition-behavior](Web-CSS-Reference-Properties-transition-behavior--9d63e930b9.md)
- [@starting-style](Web-CSS-Reference-At-rules--starting-style--09664ab03a.md)
- [CSS animations](Web-CSS-Guides-Animations--e40e6db0ad.md) module
- [Using CSS Animations](Web-CSS-Guides-Animations-Using--529aa3a3f6.md)
- [Using CSS Transitions](Web-CSS-Guides-Transitions-Using--eab0150103.md)
