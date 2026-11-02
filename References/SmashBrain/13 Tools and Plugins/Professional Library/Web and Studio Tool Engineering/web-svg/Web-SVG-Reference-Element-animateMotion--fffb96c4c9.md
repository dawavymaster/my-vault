---
title: MDN — <animateMotion>
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 201ea0bb92180ee7513b3fd203216cfcf070e343430992504abdb8e1dd70e78e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 227
---

# MDN — <animateMotion>

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [SVG: Scalable Vector Graphics](Web-SVG--08f1599d21.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [SVG Attribute reference](Web-SVG-Reference-Attribute--f1085f013b.md) · [accumulate](Web-SVG-Reference-Attribute-accumulate--6720447413.md) · [additive](Web-SVG-Reference-Attribute-additive--9d7f6f6511.md) · [begin](Web-SVG-Reference-Attribute-begin--4ced0038db.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/animatemotion/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/element/animatemotion/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-element`
- browser-compat: `svg.elements.animateMotion`

## Reference text

The **`<animateMotion>`** [SVG](Web-SVG--08f1599d21.md) element provides a way to define how an element moves along a motion path.

> [!NOTE]
> To reuse an existing path, it will be necessary to use an [mpath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mpath) element inside the `<animateMotion>` element instead of the [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) attribute.

## Usage context

[MDN svginfo](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion)

## Attributes

- [keyPoints](Web-SVG-Reference-Attribute-keyPoints--142f6e0e9f.md)
  - : This attribute indicates, in the range \[0,1], how far the object is along the path for each associated value in [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md).
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md)\*; _Default value_: none; _Animatable_: **no**
- [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md)
  - : This attribute defines the path of the motion, using the same syntax as the [d](Web-SVG-Reference-Attribute-d--44968ae390.md) attribute.
    _Value type_: **\<string>**; _Default value_: none; _Animatable_: **no**
- [rotate](Web-SVG-Reference-Attribute-rotate--7437ac4111.md)
  - : This attribute defines a rotation applied to the element animated along a path, usually to make it pointing in the direction of the animation.
    _Value type_: [**\<number>**](Web-SVG-Guides-Content_type--09af16a30a.md) | `auto` | `auto-reverse`; _Default value_: `0`; _Animatable_: **no**

> [!NOTE]
> For `<animateMotion>`, the default value for the [calcMode](Web-SVG-Reference-Attribute-calcMode--ae08655018.md) attribute is `paced`.

### Animation Attributes

- [Animation timing attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
  - : [begin](Web-SVG-Reference-Attribute-begin--4ced0038db.md), [dur](Web-SVG-Reference-Attribute-dur--5d4c9fbd81.md), [end](Web-SVG-Reference-Attribute-end--db85f9d291.md), [min](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/min), [max](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/max), [restart](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/restart), [repeatCount](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/repeatCount), [repeatDur](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/repeatDur), [fill](Web-SVG-Reference-Attribute-fill--913823b09f.md)
- [Animation value attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
  - : [calcMode](Web-SVG-Reference-Attribute-calcMode--ae08655018.md), [values](Web-SVG-Reference-Attribute-values--1e05383ab9.md), [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md), [keySplines](Web-SVG-Reference-Attribute-keySplines--93fdafaf87.md), [from](Web-SVG-Reference-Attribute-from--645ad01534.md), [to](Web-SVG-Reference-Attribute-to--32e0565c87.md), [by](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/by)
- [Other Animation attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
  - : Most notably: [attributeName](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/attributeName), [additive](Web-SVG-Reference-Attribute-additive--9d7f6f6511.md), [accumulate](Web-SVG-Reference-Attribute-accumulate--6720447413.md)
- [Animation event attributes](Web-SVG-Reference-Attribute--f1085f013b.md)
  - : Most notably: `onbegin`, `onend`, `onrepeat`

## DOM Interface

This element implements the [SVGAnimateMotionElement](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimateMotionElement) interface.

## Example

```css hidden
html,
body,
svg {
  height: 100%;
  margin: 0;
  padding: 0;
  display: block;
}
```

```html
<svg viewBox="0 0 200 100" xmlns="http://www.w3.org/2000/svg">
  <path
    fill="none"
    stroke="lightgrey"
    d="M20,50 C20,-50 180,150 180,50 C180-50 20,150 20,50 z" />

  <circle r="5" fill="red">
    <animateMotion
      dur="10s"
      repeatCount="indefinite"
      path="M20,50 C20,-50 180,150 180,50 C180-50 20,150 20,50 z" />
  </circle>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateMotion)

## See also

- [mpath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mpath)
