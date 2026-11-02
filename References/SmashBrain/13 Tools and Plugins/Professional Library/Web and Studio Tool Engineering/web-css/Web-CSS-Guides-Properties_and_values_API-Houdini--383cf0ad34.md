---
title: MDN — CSS Houdini
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API/Houdini
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3cf7e13e8cdee81b2dee1071cc9ee49a07d0eda90de988f970d7067a74afb203
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 402
---

# MDN — CSS Houdini

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md) · [Using the CSS Painting API](../web-api/Web-API-CSS_Painting_API-Guide--f54b6c1c01.md) · [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md) · [Using the CSS properties and values API](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md) · [Using the CSS Typed Object Model](../web-api/Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Properties_and_values_API/Houdini) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/houdini/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/properties_and_values_api/houdini/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

**CSS Houdini** is a set of APIs that expose parts of the CSS engine, enabling developers to create CSS extensions. These extensions might polyfill features that are not yet available in browsers, experiment with new layout techniques, or add creative borders and other effects.

While many Houdini examples showcase the creative possibilities of the APIs, there are many practical use cases. For example, you can use Houdini to create advanced custom properties with type checking and default values.

## Basic example

A regular [CSS custom property](Web-CSS-Reference-Properties--bc5a3da729.md) consists of a property name and a value. Therefore I might create a custom property called `--background-color` and expect it to be given a color value. The value is then used in the CSS as if it were the color value.

```css
:root {
  --background-color: blue;
}

.box {
  background-color: var(--background-color);
}
```

In the above example however, there is nothing to stop someone using some other value for this property, perhaps setting it to a length. Having done so, anywhere that the property is used would have no background color as `background-color: 12px` is not valid. When browsers come across CSS they don't recognize as valid they throw that line away.

Using [@property](Web-CSS-Reference-At-rules--property--403931287f.md) however, we can declare the custom property with a [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md) of `<color>`. This shows that we need this property to have a value which is a valid color.

```css
@property --background-color {
  syntax: "<color>";
  inherits: false;
  initial-value: blue;
}
```

## Houdini worklets

A feature of Houdini is the [Worklet](../web-api/Web-API-Worklet--769d95ef3b.md). A worklet is a module, written in JavaScript, that extends CSS using one of the Houdini APIs. You can see an example worklet on the [PaintWorkletGlobalScope.registerPaint()](../web-api/Web-API-PaintWorkletGlobalScope-registerPaint--7fabf4d66c.md) page. Once a worklet has been registered you can use it in CSS just like any other value. This means that even if you are not a JavaScript developer, you can access Houdini APIs by using worklets other people have created.

## Reference

### CSS at-rule and descriptors

The [@property](Web-CSS-Reference-At-rules--property--403931287f.md) at-rule allows you to register an advanced custom property.

- [@property](Web-CSS-Reference-At-rules--property--403931287f.md)
- [inherits](Web-CSS-Reference-At-rules--property-inherits--b192a8f397.md)
- [initial-value](Web-CSS-Reference-At-rules--property-initial-value--881654bc38.md)
- [syntax](Web-CSS-Reference-At-rules--property-syntax--e84711462c.md)

### Houdini API references

- [CSS Properties and Values API](../web-api/Web-API-CSS_Properties_and_Values_API--ce8349c6b7.md)
- [CSS Typed Object Model API](../web-api/Web-API-CSS_Typed_OM_API--1bdf47c04d.md)
- [CSS Painting API](../web-api/Web-API-CSS_Painting_API--b1974a3ce8.md)
- [Worklet](../web-api/Web-API-Worklet--769d95ef3b.md) reference

### Houdini guides

- [Properties and Values API Guide](../web-api/Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md)
- [Typed OM API Guide](../web-api/Web-API-CSS_Typed_OM_API-Guide--207bca4a54.md)
- [Using the CSS Painting API](../web-api/Web-API-CSS_Painting_API-Guide--f54b6c1c01.md)

## See also

- [A Practical Overview of CSS Houdini](https://www.smashingmagazine.com/2020/03/practical-overview-css-houdini/)
- [Smarter custom properties with Houdini's new API](https://web.dev/articles/css-props-and-vals)
