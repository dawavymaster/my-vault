---
title: MDN — href
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4accefb308b0558b95e9570a7bcefc9ac328d83dbc8eae083769db6eed922fde
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1204
---

# MDN — href

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Basic shapes with shape-outside](../web-css/Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md) · [Content type](Web-SVG-Guides-Content_type--09af16a30a.md) · [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) · [<a>](Web-SVG-Reference-Element-a--808a2fe716.md) · [<animate>](Web-SVG-Reference-Element-animate--d9c99ed604.md) · [<animateMotion>](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/href/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/svg/reference/attribute/href/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `svg-attribute`
- browser-compat: `['svg.elements.a.href', 'svg.elements.animate.href', 'svg.elements.animateMotion.href', 'svg.elements.animateTransform.href', 'svg.elements.feImage.href', 'svg.elements.image.href', 'svg.elements.linearGradient.href', 'svg.elements.mpath.href', 'svg.elements.pattern.href', 'svg.elements.radialGradient.href', 'svg.elements.script.href', 'svg.elements.set.href', 'svg.elements.textPath.href', 'svg.elements.use.href']`

## Reference text

The **`href`** attribute defines a link to a resource as a reference [URL](Web-SVG-Guides-Content_type--09af16a30a.md). The exact meaning of that link depends on the context of each element using it.

> [!NOTE]
> Specifications before SVG 2 defined an [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute, which is now rendered obsolete by the `href` attribute. If you need to support earlier browser versions, the deprecated `xlink:href` attribute can be used as a fallback in addition to the `href` attribute, e.g., `<use href="some-id" xlink:href="some-id" x="5" y="5" />`.

You can use this attribute with the following SVG elements:

- [a](Web-SVG-Reference-Element-a--808a2fe716.md)
- [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md)
- [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md)
- [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform)
- [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage)
- [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md)
- [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md)
- [mpath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mpath)
- [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md)
- [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md)
- [script](Web-SVG-Reference-Element-script--eeef1447ab.md)
- [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set)
- [textPath](Web-SVG-Reference-Element-textPath--757425084c.md)
- [use](Web-SVG-Reference-Element-use--b16e1da4ab.md)

## Example

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 160 40" xmlns="http://www.w3.org/2000/svg">
  <a href="https://developer.mozilla.org/">
    <text x="10" y="25">MDN Web Docs</text>
  </a>
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href)

## In SVG

### a

For [a](Web-SVG-Reference-Element-a--808a2fe716.md), `href` defines the location of the referenced object, expressed as a URL reference.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### animate, animateMotion, animateTransform, set

For the [animate](Web-SVG-Reference-Element-animate--d9c99ed604.md), [animateMotion](Web-SVG-Reference-Element-animateMotion--fffb96c4c9.md), [animateTransform](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/animateTransform), and [set](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/set), `href` defines a URL referring to the element which is the target of this animation element and which therefore will be modified over time.

The URL must point to exactly one target element which is capable of being the target of the given animation element. If the URL points to multiple target elements, if the given target element is not capable of being a target of the given animation element, or if the given target element is not part of the current document, then the animation element will not affect any target element. However, the animation element will still operate normally with regard to its timing properties. Specifically, TimeEvents are dispatched and the animation element can be used as syncbase in an identical fashion to when the URL refers to a valid target element.

If the `href` attribute or the deprecated [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) attribute is not provided, then the target element will be the immediate parent element of the current animation element. If both `xlink:href` and `href` are specified, the value of the latter attribute is used.

Refer to the descriptions of the individual animation elements for any restrictions on what types of elements can be targets of particular types of animations.

Except for any SVG-specific rules explicitly mentioned in this specification, the normative definition for this attribute is the SMIL Animation specification. In particular, see [SMIL Animation: Specifying the animation target](https://www.w3.org/TR/smil-animation/#SpecifyingAnimationTarget).

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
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

### feImage

For [feImage](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/feImage), `href` defines a URL referring to an image resource or to an element. If both, the [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href) and the `href` attribute are specified, the latter overrides the former.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### image

For [image](Web-SVG-Reference-Element-image--eaee3ac2cb.md), `href` defines a URL referring to the image to render.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

```css hidden
html,
body,
svg {
  height: 100%;
}
```

```html
<svg viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
  <image href="fxlogo.png" x="0" y="0" height="100" width="100" />
</svg>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href)

### linearGradient/radialGradient

For [linearGradient](Web-SVG-Reference-Element-linearGradient--b644dd0828.md) or [radialGradient](Web-SVG-Reference-Element-radialGradient--e446ede516.md), `href` defines URL referring to a template gradient element; to be valid, the reference must be to a different `<linearGradient>` or `<radialGradient>` element.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### mpath

For [mpath](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/mpath), `href` defines a URL referring to the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element or [basic shape](../web-css/Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md) which defines the motion path.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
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

### pattern

For [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md), `href` defines a URL referring to a different `<pattern>` element within the current SVG document. Any attributes which are defined on the referenced element which are not defined on this element are inherited by this element. If this element has no children, and the referenced element does (possibly due to its own `href` attribute), then this element inherits the children from the referenced element. Inheritance can be indirect to an arbitrary level; thus, if the referenced element inherits attributes or children due to its own `href` attribute, then the current element can inherit those attributes or children. On the [pattern](Web-SVG-Reference-Element-pattern--5e0d223c5b.md) element, the `href` attribute is animatable.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### script

For [script](Web-SVG-Reference-Element-script--eeef1447ab.md), `href` defines a URL referring to an external resource containing the script code.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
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

### textPath

For [textPath](Web-SVG-Reference-Element-textPath--757425084c.md), `href` defines a URL referring to the [path](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Element/path) element or [basic shape](../web-css/Web-CSS-Guides-Shapes-Using_shape-outside--3bd630745f.md) onto which the text will be rendered if no [path](Web-SVG-Reference-Attribute-path--124fb9ba48.md) attribute is provided. On the [textPath](Web-SVG-Reference-Element-textPath--757425084c.md) element, the `href` attribute is animatable.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

### use

For [use](Web-SVG-Reference-Element-use--b16e1da4ab.md), `href` defines a URL referring to an element or fragment within an SVG document to be cloned.

The `<use>` element can reference an entire SVG document by specifying an `href` value without a fragment. Such references are taken to be referring to the root element of the referenced document.

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">Value</th>
      <td>
        <code
          ><a href="Web-SVG-Guides-Content_type--09af16a30a.md">&#x3C;url></a></code
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Default value</th>
      <td><em>None</em></td>
    </tr>
    <tr>
      <th scope="row">Animatable</th>
      <td>Yes</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/href)

## See also

- [xlink:href](https://developer.mozilla.org/en-US/docs/Web/SVG/Reference/Attribute/xlink:href)
