---
title: MDN — Keyframe Formats
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Keyframe_Formats
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 80e3c20040b8c3b4add4419477e8f53efb4eed07509c012755994ede7f8e7bec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 596
---

# MDN — Keyframe Formats

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) · [Element: animate() method](Web-API-Element-animate--327b01fe89.md) · [KeyframeEffect: KeyframeEffect() constructor](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md) · [KeyframeEffect: getKeyframes() method](Web-API-KeyframeEffect-getKeyframes--2587f2ce6c.md) · [KeyframeEffect: setKeyframes() method](Web-API-KeyframeEffect-setKeyframes--a8dae7c718.md) · [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Keyframe_Formats) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/keyframe_formats/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/web_animations_api/keyframe_formats/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — Web Animations](https://developer.mozilla.org/en-US/docs/Web/API/Web_Animations_API/Keyframe_Formats)

[Element.animate()](Web-API-Element-animate--327b01fe89.md), [KeyframeEffect()](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md), and [KeyframeEffect.setKeyframes()](Web-API-KeyframeEffect-setKeyframes--a8dae7c718.md) all accept objects formatted to represent a set of keyframes. There are several options to this format, which are explained below.

## Syntax

There are two different ways to format keyframes:

1. An `array` of objects (keyframes) consisting of properties and values to iterate over. This is the canonical format returned by the [getKeyframes()](Web-API-KeyframeEffect-getKeyframes--2587f2ce6c.md) method.

   ```js
   element.animate(
     [
       {
         // from
         opacity: 0,
         color: "white",
       },
       {
         // to
         opacity: 1,
         color: "black",
       },
     ],
     2000,
   );
   ```

   Offsets for each keyframe can be specified by providing an `offset` value.

   ```js
   element.animate(
     [{ opacity: 1 }, { opacity: 0.1, offset: 0.7 }, { opacity: 0 }],
     2000,
   );
   ```

   > [!NOTE]
   > `offset` values, if provided, must be between 0.0 and 1.0 (inclusive) and arranged in ascending order.

   It is not necessary to specify an offset for every keyframe. Keyframes without a specified offset will be evenly spaced between adjacent keyframes.

   The easing to apply between keyframes can be specified by providing an `easing` value as illustrated below.

   ```js
   element.animate(
     [
       { opacity: 1, easing: "ease-out" },
       { opacity: 0.1, easing: "ease-in" },
       { opacity: 0 },
     ],
     2000,
   );
   ```

   In this example, the specified easing only applies from the keyframe where it is specified until the next keyframe. Any `easing` value specified on the `options` argument, however, applies across a single iteration of the animation — for the entire duration.

2. An `object` containing key-value pairs consisting of the property to animate and an `array` of values to iterate over.

   ```js
   element.animate(
     {
       opacity: [0, 1], // [ from, to ]
       color: ["white", "black"], // [ from, to ]
     },
     2000,
   );
   ```

   Using this format, the number of elements in each array does not need to be equal. The provided values will be spaced out independently.

   ```js
   element.animate(
     {
       opacity: [0, 1], // offset: 0, 1
       backgroundColor: ["red", "yellow", "green"], // offset: 0, 0.5, 1
     },
     2000,
   );
   ```

   The special keys `offset`, `easing`, and `composite` (described below) may be specified alongside the property values.

   ```js
   element.animate(
     {
       opacity: [0, 0.9, 1],
       offset: [0, 0.8], // Shorthand for [ 0, 0.8, 1 ]
       easing: ["ease-in", "ease-out"],
     },
     2000,
   );
   ```

   After generating a suitable set of keyframes from the property value lists, each supplied offset is applied to the corresponding keyframe. If there are insufficient values, or if the list contains `null` values, the keyframes without specified offsets will be evenly spaced as with the array format described above.

   If there are too few `easing` or `composite` values, the corresponding list will be repeated as needed.

### Implicit to/from keyframes

The browser can infer the start or end state of an animation by using the current state. By default, if a single keyframe is provided, it's treated as the end state, and the start state is inferred from the element's current computed style. However, you can specify the `offset` to indicate where the provided keyframe should be placed in the animation timeline. For more information, see [`Element.animate()`](Web-API-Element-animate--327b01fe89.md).

```js
// Animate from the current state to translateX(300px)
logo.animate({ transform: "translateX(300px)" }, 1000);
// Animate from translateX(300px) to the current state
logo.animate({ transform: "translateX(300px)", offset: 0 }, 1000);
// Animate from the current state to translateX(300px) and back to the current state
logo.animate({ transform: "translateX(300px)", offset: 0.5 }, 1000);
```

## Attributes

Keyframes specify property-value pairs of the [CSS properties to be animated](../web-css/Web-CSS-Guides-Animations-Animatable_properties--f5d2a1b98f.md). The property names are specified using [camel case](../glossary/Glossary-Camel_case--68838eb0f0.md) so for example [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) becomes `backgroundColor` and [background-position-x](../web-css/Web-CSS-Reference-Properties-background-position-x--ecde65847d.md) becomes `backgroundPositionX`. Shorthand values such as [margin](../web-css/Web-CSS-Reference-Properties-margin--6cbf8101cb.md) are also permitted.

Two exceptional CSS properties are:

- [float](../web-css/Web-CSS-Reference-Properties-float--aff2662e61.md), which must be written as `cssFloat` since "float" is a reserved word in JavaScript. It's just for reference here, this will have no effect on animation since "float" is not an animatable CSS property.
- [offset](../web-css/Web-CSS-Reference-Properties-offset--10af38a227.md), which must be written as `cssOffset` since "offset" represents the keyframe offset as described below.

The following special attributes may also be specified:

- offset
  - : The offset of the keyframe specified as a number between `0.0` and `1.0` inclusive or `null`. This is equivalent to specifying start and end states in percentages in CSS stylesheets using `@keyframes`. If this value is `null` or missing, the keyframe will be evenly spaced between adjacent keyframes.
- easing
  - : The [easing function](../web-css/Web-CSS-Reference-Values-easing-function--5be8c3d93f.md) used from this keyframe until the next keyframe in the series.
- composite
  - : The [KeyframeEffect.composite](https://developer.mozilla.org/en-US/docs/Web/API/KeyframeEffect/composite) operation used to combine the values specified in this keyframe with the underlying value. This will be `auto` if the composite operation specified on the effect is being used.

## See also

- [Web Animations API](Web-API-Web_Animations_API--b6261b54ec.md)
- [Element.animate()](Web-API-Element-animate--327b01fe89.md)
- [KeyframeEffect()](Web-API-KeyframeEffect-KeyframeEffect--74fff209cd.md)
- [KeyframeEffect.setKeyframes()](Web-API-KeyframeEffect-setKeyframes--a8dae7c718.md)
