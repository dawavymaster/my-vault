---
title: MDN — end
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: a0bf0676a8906c536a6373d20a28568087373f5082b23dc745abb846a705ac43
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 520
---

# MDN — end

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: DOMContentLoaded event](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) · [Element: auxclick event](../web-api/Web-API-Element-auxclick_event--7020df6a04.md) · [Element: beforeinput event](../web-api/Web-API-Element-beforeinput_event--12027d4ebf.md) · [Element: blur event](../web-api/Web-API-Element-blur_event--6ff9d8d26b.md) · [Element: click event](../web-api/Web-API-Element-click_event--d744aafd10.md) · [Element: input event](../web-api/Web-API-Element-input_event--250b05ab6d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/end/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/end/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- spec-urls: `https://svgwg.org/specs/animations/#EndAttribute`

## Reference text

The **`end`** attribute defines an end value for the animation that can constrain the active duration.

You can use this attribute with the following SVG elements:

- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)

## Usage notes

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Value</th>
      <td><code>&#x3C;end-value-list></code></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>No</td>
    </tr>
  </tbody>
</table>

The `<end-value-list>` is a semicolon-separated list of values. Each value can be one of the following:

- `<offset-value>`
  - : This value defines a [clock-value](Web-SVG-Guides-Content_type--09af16a30a.md) that represents a point in time relative to the beginning of the SVG document (usually the [load](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/load_event) or [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event). Negative values are valid.
- `<syncbase-value>`
  - : This value defines a _syncbase_ and an optional offset from that _syncbase_. The element's animation end time is defined relative to the begin or active end of another animation.

    A valid syncbase-value consists of an ID reference to another animation element followed by a dot and either `begin` or `end` to identify whether to synchronize with the beginning or active end of the referenced animation element. An optional offset value as defined in `<offset-value>` can be appended.

- `<event-value>`
  - : This value defines an event and an optional offset that determines the time at which the element's animation should end. The animation end time is defined relative to the time that the specified event is fired.

    A valid event-value consists of an element ID followed by a dot and one of the supported events for that element. All valid events (not necessarily supported by all elements) are defined by the DOM and HTML specifications. Those are:
    - [focus](https://developer.mozilla.org/en-US/docs/Web/API/Element/focus_event)
    - [blur](../web-api/Web-API-Element-blur_event--6ff9d8d26b.md)
    - [focusin](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusin_event)
    - [focusout](https://developer.mozilla.org/en-US/docs/Web/API/Element/focusout_event)
    - [activate](https://developer.mozilla.org/en-US/docs/Web/API/Element/DOMActivate_event)
    - [auxclick](../web-api/Web-API-Element-auxclick_event--7020df6a04.md)
    - [click](../web-api/Web-API-Element-click_event--d744aafd10.md)
    - [dblclick](https://developer.mozilla.org/en-US/docs/Web/API/Element/dblclick_event)
    - [mousedown](../web-api/Web-API-Element-mousedown_event--83f9e3e2e2.md)
    - [mouseenter](../web-api/Web-API-Element-mouseenter_event--810d951d8f.md)
    - [mouseleave](../web-api/Web-API-Element-mouseleave_event--1ecb9a2bd3.md)
    - [mousemove](../web-api/Web-API-Element-mousemove_event--91b7a9afc4.md)
    - [mouseout](../web-api/Web-API-Element-mouseout_event--32527dfa98.md)
    - [mouseover](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseover_event)
    - [mouseup](https://developer.mozilla.org/en-US/docs/Web/API/Element/mouseup_event)
    - [wheel](../web-api/Web-API-Element-wheel_event--4e1097ed75.md)
    - [beforeinput](../web-api/Web-API-Element-beforeinput_event--12027d4ebf.md)
    - [input](../web-api/Web-API-Element-input_event--250b05ab6d.md)
    - [keydown](../web-api/Web-API-Element-keydown_event--7523c4fd47.md)
    - [keyup](../web-api/Web-API-Element-keyup_event--239c5a6572.md)
    - [compositionstart](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionstart_event)
    - [compositionupdate](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionupdate_event)
    - [compositionend](https://developer.mozilla.org/en-US/docs/Web/API/Element/compositionend_event)
    - [load](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/load_event)
    - [unload](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/unload_event)
    - [abort](https://developer.mozilla.org/en-US/docs/Web/API/SVGElement/abort_event)
    - [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/error_event)
    - [select](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select_event)
    - [resize](../web-api/Web-API-Window-resize_event--6c708211e3.md)
    - [scroll](../web-api/Web-API-Element-scroll_event--e0fdf572f6.md)
    - [beginEvent](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/beginEvent_event)
    - [endEvent](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endEvent_event)
    - [repeatEvent](../web-api/Web-API-SVGAnimationElement-repeatEvent_event--2242c10cd7.md)

    An optional offset value as defined in `<offset-value>` can be appended.

- `<repeat-value>`
  - : This value defines a qualified repeat event. The element animation end time is defined relative to the time that the repeat event is raised with the specified iteration value.

    A valid repeat value consists of an element ID followed by a dot and the function `repeat()` with an integer value specifying the number of repetitions as parameter. An optional offset value as defined in `<offset-value>` can be appended.

- `<accessKey-value>`
  - : This value defines an access key that should trigger the end of the animation. The element animation will end when the user presses the specified key.

    A valid accessKey-value consists of the function `accessKey()` with the character to be input as parameter. An optional offset value as defined in `<offset-value>` can be appended.

- `<wallclock-sync-value>`
  - : This value defines the animation end time as a real-world clock time.

    A valid wallclock-sync-value consists of the function `wallclock()` with a time value as parameter. The time syntax is based upon the syntax defined in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html).

- `indefinite`
  - : The end of the animation will be determined by an [SVGAnimationElement.endElement()](https://developer.mozilla.org/en-US/docs/Web/API/SVGAnimationElement/endElement) method call.

## Examples

### Offset example

```html
<svg
  width="120"
  height="120"
  viewBox="0 0 120 120"
  xmlns="http://www.w3.org/2000/svg">
  <!-- animated rectangles -->
  <rect x="10" y="35" height="15" width="0">
    <animate
      attributeType="XML"
      attributeName="width"
      to="100"
      begin="0s"
      end="8s"
      fill="freeze" />
  </rect>

  <rect x="10" y="60" height="15" width="0">
    <animate
      attributeType="XML"
      attributeName="width"
      to="75"
      begin="0s"
      end="6s"
      fill="freeze" />
  </rect>

  <rect x="10" y="85" height="15" width="0">
    <animate
      attributeType="XML"
      attributeName="width"
      to="50"
      begin="0s"
      end="4s"
      fill="freeze" />
  </rect>

  <!-- grid -->
  <text x="10" y="20" text-anchor="middle">0s</text>
  <line x1="10" y1="25" x2="10" y2="105" stroke="grey" stroke-width=".5" />
  <text x="35" y="20" text-anchor="middle">2s</text>
  <line x1="35" y1="25" x2="35" y2="105" stroke="grey" stroke-width=".5" />
  <text x="60" y="20" text-anchor="middle">4s</text>
  <line x1="60" y1="25" x2="60" y2="105" stroke="grey" stroke-width=".5" />
  <text x="85" y="20" text-anchor="middle">6s</text>
  <line x1="85" y1="25" x2="85" y2="105" stroke="grey" stroke-width=".5" />
  <text x="110" y="20" text-anchor="middle">8s</text>
  <line x1="110" y1="25" x2="110" y2="105" stroke="grey" stroke-width=".5" />

  <line x1="10" y1="30" x2="110" y2="30" stroke="grey" stroke-width=".5" />
  <line x1="10" y1="105" x2="110" y2="105" stroke="grey" stroke-width=".5" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end)

### Event example

```html
<svg
  width="120"
  height="120"
  viewBox="0 0 120 120"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <!-- animated rectangle -->
  <rect x="10" y="35" height="15" width="0">
    <animate
      attributeType="XML"
      attributeName="width"
      from="0"
      to="100"
      begin="0s"
      end="endButton.click"
      dur="8s"
      repeatCount="indefinite"
      fill="freeze" />
  </rect>

  <!-- trigger -->
  <rect
    id="endButton"
    cursor="pointer"
    x="19.5"
    y="62.5"
    rx="5"
    height="25"
    width="80"
    fill="#EFEFEF"
    stroke="black"
    stroke-width="1" />

  <text x="60" y="80" text-anchor="middle" pointer-events="none">
    Click me.
  </text>

  <!-- grid -->
  <text x="10" y="20" text-anchor="middle">0s</text>
  <line x1="10" y1="25" x2="10" y2="55" stroke="grey" stroke-width=".5" />
  <text x="35" y="20" text-anchor="middle">2s</text>
  <line x1="35" y1="25" x2="35" y2="55" stroke="grey" stroke-width=".5" />
  <text x="60" y="20" text-anchor="middle">4s</text>
  <line x1="60" y1="25" x2="60" y2="55" stroke="grey" stroke-width=".5" />
  <text x="85" y="20" text-anchor="middle">6s</text>
  <line x1="85" y1="25" x2="85" y2="55" stroke="grey" stroke-width=".5" />
  <text x="110" y="20" text-anchor="middle">8s</text>
  <line x1="110" y1="25" x2="110" y2="55" stroke="grey" stroke-width=".5" />

  <line x1="10" y1="30" x2="110" y2="30" stroke="grey" stroke-width=".5" />
  <line x1="10" y1="55" x2="110" y2="55" stroke="grey" stroke-width=".5" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end)

### Accesskey example

```html
<svg
  width="120"
  height="120"
  viewBox="0 0 120 120"
  xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink">
  <!-- animated rectangles -->
  <rect x="10" y="35" height="15" width="0">
    <animate
      attributeType="XML"
      attributeName="width"
      from="0"
      to="100"
      begin="0s"
      end="accessKey(e)"
      dur="8s"
      repeatCount="indefinite"
      fill="freeze" />
  </rect>

  <!-- trigger -->
  <text x="60" y="80" text-anchor="middle" pointer-events="none">
    Hit the "s" key
  </text>

  <!-- grid -->
  <text x="10" y="20" text-anchor="middle">0s</text>
  <line x1="10" y1="25" x2="10" y2="55" stroke="grey" stroke-width=".5" />
  <text x="35" y="20" text-anchor="middle">2s</text>
  <line x1="35" y1="25" x2="35" y2="55" stroke="grey" stroke-width=".5" />
  <text x="60" y="20" text-anchor="middle">4s</text>
  <line x1="60" y1="25" x2="60" y2="55" stroke="grey" stroke-width=".5" />
  <text x="85" y="20" text-anchor="middle">6s</text>
  <line x1="85" y1="25" x2="85" y2="55" stroke="grey" stroke-width=".5" />
  <text x="110" y="20" text-anchor="middle">8s</text>
  <line x1="110" y1="25" x2="110" y2="55" stroke="grey" stroke-width=".5" />

  <line x1="10" y1="30" x2="110" y2="30" stroke="grey" stroke-width=".5" />
  <line x1="10" y1="55" x2="110" y2="55" stroke="grey" stroke-width=".5" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end)

_This example is embedded in an iFrame. If you want to activate the key events, you have to click on it first._

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/end)
