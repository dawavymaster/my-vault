---
title: MDN — keyPoints
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/keyPoints
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: da5cd2b980b55952f3ec9c05c0ae986569650fd50bdc1cbe7faccbf9b3b651a5
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 214
---

# MDN — keyPoints

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [`<number>` CSS type](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) · [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md) · [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/keyPoints) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/keypoints/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/keypoints/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `svg.elements.animateMotion.keyPoints`

## Reference text

The **`keyPoints`** attribute indicates, in the range [0,1], how far the object is along the path for each associated value in [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md).

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg
  viewBox="0 0 120 120"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <path
    d="M10,110 A120,120 -45 0,1 110 10 A120,120 -45 0,1 10,110"
    stroke="lightgrey"
    stroke-width="2"
    fill="none"
    id="motionPath" />
  <circle cx="10" cy="110" r="3" fill="lightgrey" />
  <circle cx="110" cy="10" r="3" fill="lightgrey" />

  <circle r="5" fill="red">
    <animateMotion
      dur="3s"
      repeatCount="indefinite"
      keyPoints="0;0.5;1"
      keyTimes="0;0.15;1"
      calcMode="linear">
      <mpath href="#motionPath" />
    </animateMotion>
  </circle>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/keyPoints)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>[number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) [; [number](../web-css/Web-CSS-Reference-Values-number--b3ba697ee0.md) ]* ;?</td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

- `<number> [; <number>] ;?`
  - : This value defines a semicolon-separated list of floating point values between 0 and 1 and indicates how far along the motion path the object shall move at the moment in time specified by corresponding [keyTimes](Web-SVG-Reference-Attribute-keyTimes--979f579b16.md) value. The distance is calculated along the path specified by the [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) attribute. Each progress value in the list corresponds to a value in the `keyTimes` attribute list.

    If a list of key points is specified, there must be exactly as many values in the `keyPoints` list as in the `keyTimes` list.

    If there's a semicolon at the end of the value, optionally followed by white space, both the semicolon and the trailing white space are ignored.

    If there are any errors in the value specification (i.e., bad values, too many or too few values), then that's an error.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/keyPoints)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/keyPoints)
