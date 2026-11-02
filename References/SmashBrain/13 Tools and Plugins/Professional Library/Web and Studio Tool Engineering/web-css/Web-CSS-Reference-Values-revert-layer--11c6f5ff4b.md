---
title: MDN — `revert-layer` CSS keyword
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: ff7dc91369bd0c96e3bb236ff50c9a86b1b2350b3f69dced4a4dd7939e93e15b
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 560
---

# MDN — `revert-layer` CSS keyword

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md) · [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) · [CSS property value processing](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) · [`@layer` CSS at-rule](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) · [`all` CSS property](Web-CSS-Reference-Properties-all--368d1e3bb1.md) · [CSS data types](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert-layer/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/values/revert-layer/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-keyword`
- browser-compat: `css.types.global_keywords.revert-layer`

## Reference text

The **`revert-layer`** [CSS-wide keyword](Web-CSS-Reference-Values-Data_types--2bc94b08f9.md) rolls back the value of a property in a [cascade layer](Web-CSS-Reference-At-rules--layer--f3dc42e736.md) to the value of the property in a CSS rule matching the element in a previous cascade layer. The value of a property with this keyword is recalculated as if no rules were specified on the target element in the current cascade layer.

If there is no other cascade layer to revert to for the matching CSS rule, the property value rolls back to the [computed value](Web-CSS-Guides-Cascade-Property_value_processing--f9a4ec6dc3.md) derived from the current layer. Furthermore, if there is no matching CSS rule in the current layer, the property value for the element rolls back to the style defined in a previous [style origin](../glossary/Glossary-Style_origin--860a6e1e3d.md).

This keyword can be applied to any CSS property, including the CSS shorthand property [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md).

## Revert-layer vs. revert

The `revert-layer` keyword lets you rollback styles to those specified in previous cascade layers within the [author origin](../glossary/Glossary-Style_origin--860a6e1e3d.md). The [revert](Web-CSS-Reference-Values-revert--2246e4698c.md) keyword, in comparison, lets you roll back styles applied in the author origin to those specified in the user origin or user-agent origin.

The `revert-layer` keyword is ideally meant to be applied to properties within a cascade layer. However, if applied to properties outside a cascade layer, it rolls back property values to any values set by presentational hints (such as `width` and `height` attributes or the `<s>` element in HTML), defaulting to the values established by the user agent's stylesheet or user styles. Unlike the `revert` keyword, which considers presentational hints as part of the author origin and reverts them as well, the `revert-layer` keyword ignores presentational hints outside the cascade layer, so it does not revert them.

## Examples

### Default cascade layer behavior

In the example below, two cascade layers are defined in the CSS, `base` and `special`. By default, rules in the `special` layer will override competing rules in the `base` layer because `special` is listed after `base` in the `@layer` declaration statement.

#### HTML

```html
<p>This example contains a list.</p>

<ul>
  <li class="item feature">Item one</li>
  <li class="item">Item two</li>
  <li class="item">Item three</li>
</ul>
```

#### CSS

```css
@layer base, special;

@layer special {
  .item {
    color: red;
  }
}

@layer base {
  .item {
    color: blue;
  }
  .feature {
    color: green;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer)

All the `<li>` elements match the `item` rule in the `special` layer and are red. This is the default cascade layer behavior, where rules in the `special` layer take precedence over rules in the `base` layer.

### Revert to style in previous cascade layer

Let's examine how the `revert-layer` keyword changes the default cascade layer behavior. For this example, the `special` layer contains an additional `feature` rule targeting the first `<li>` element. The `color` property in this rule is set to `revert-layer`.

#### HTML

```html
<p>This example contains a list.</p>

<ul>
  <li class="item feature">Item one</li>
  <li class="item">Item two</li>
  <li class="item">Item three</li>
</ul>
```

#### CSS

```css
@layer base, special;

@layer special {
  .item {
    color: red;
  }
  .feature {
    color: revert-layer;
  }
}

@layer base {
  .item {
    color: blue;
  }
  .feature {
    color: green;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer)

With `color` set to `revert-layer`, the `color` property value rolls back to the value in the matching `feature` rule in the previous layer `base`, and so 'Item one' is now green.

### Revert to style in previous origin

This example shows the `revert-layer` keyword behavior when there is no cascade layer to revert to _and_ there is no matching CSS rule in the current layer to inherit the property value.

#### HTML

```html
<p>This example contains a list.</p>

<ul>
  <li class="item feature">Item one</li>
  <li class="item">Item two</li>
  <li class="item">Item three</li>
</ul>
```

#### CSS

```css
@layer base {
  .item {
    color: revert-layer;
  }
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer)

The style for all `<li>` elements rolls back to the defaults in the user-agent origin.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Values/revert-layer)

## See also

- [initial](Web-CSS-Reference-Values-initial--d348bd4396.md)
- [inherit](Web-CSS-Reference-Values-inherit--3446314b8e.md)
- [revert](Web-CSS-Reference-Values-revert--2246e4698c.md)
- [revert-rule](Web-CSS-Reference-Values-revert-rule--71a08961e3.md)
- [unset](Web-CSS-Reference-Values-unset--e193069961.md)
- [all](Web-CSS-Reference-Properties-all--368d1e3bb1.md)
- [CSS cascading and inheritance](Web-CSS-Guides-Cascade--6872787679.md) module
