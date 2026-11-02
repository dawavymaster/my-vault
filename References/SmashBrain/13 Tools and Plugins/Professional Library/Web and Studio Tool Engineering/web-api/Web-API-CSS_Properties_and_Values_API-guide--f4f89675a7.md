---
title: MDN — Using the CSS properties and values API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API/guide
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d2b7bae17d3d2db49e8fcc5f076accd623105d6ed93844d18ce272cdf156958c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 606
---

# MDN — Using the CSS properties and values API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS: registerProperty() static method](Web-API-CSS-registerProperty_static--39b51f91f3.md) · [Houdini APIs](Web-API-Houdini_APIs--160601f317.md) · [CSS: Cascading Style Sheets](../web-css/Web-CSS--2f6ea8623d.md) · [Registering custom properties in CSS](../web-css/Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md) · [At-rules](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md) · [`@property` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API/guide) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_properties_and_values_api/guide/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css_properties_and_values_api/guide/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`
- browser-compat: `api.CSS.registerProperty_static`

## Reference text

[MDN DefaultAPISidebar — CSS Properties and Values API](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API/guide)

The **CSS Properties and Values API** — part of the [CSS Houdini](Web-API-Houdini_APIs--160601f317.md) umbrella of APIs — allows the registration of [CSS custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking, default values, and properties that do or do not inherit their value.

## Registering a custom property

Registering a custom property allows you to tell the browser how the custom property should behave; what types are allowed, whether the custom property inherits its value, and what the default value of the custom property is. There are two ways to register a property, in [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) or in [CSS](../web-css/Web-CSS--2f6ea8623d.md).

### CSS.registerProperty

The following will register a [custom property](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md) named `--my-prop` using [CSS.registerProperty](Web-API-CSS-registerProperty_static--39b51f91f3.md). `--my-prop` will use the CSS color syntax, it will have a default value of `#c0ffee`, and it will not inherit its value:

```js
window.CSS.registerProperty({
  name: "--my-prop",
  syntax: "<color>",
  inherits: false,
  initialValue: "#c0ffee",
});
```

### @property

The same registration can take place in CSS. The following will register a [custom property](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md) named `--my-prop` using the [@property](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md) [at-rule](../web-css/Web-CSS-Guides-Syntax-At-rules--2742f2b06e.md). `--my-prop` will use the CSS color syntax, it will have a default value of `#c0ffee`, and it will not inherit its value:

```css
@property --my-prop {
  syntax: "<color>";
  inherits: false;
  initial-value: #c0ffee;
}
```

## Using registered custom properties

One of the advantages of registering a property is that the browser now knows how to handle your custom property through things like transitions! When a property isn't registered, the browser doesn't know how to treat it, so it assumes that any value can be used and therefore can't animate it. When a property has a registered syntax, though, the browser can optimize around that syntax, including being able to animate it!

In this example, the custom property `--registered` has been registered using the syntax `<color>` and then used in a linear gradient. That property is then transitioned on hover or focus to a different color. Notice that the transition works with the registered property but not the unregistered one!

### HTML

```html
<button class="registered">Background Registered</button>
<button class="unregistered">Background Not Registered</button>
```

### CSS

```css
.registered {
  --registered: #c0ffee;
  background-image: linear-gradient(to right, white, var(--registered));
  transition: --registered 1s ease-in-out;
}

.registered:hover,
.registered:focus {
  --registered: #b4d455;
}

.unregistered {
  --unregistered: #c0ffee;
  background-image: linear-gradient(to right, white, var(--unregistered));
  transition: --unregistered 1s ease-in-out;
}

.unregistered:hover,
.unregistered:focus {
  --unregistered: #b4d455;
}

button {
  height: 40vh;
  display: block;
  width: 100%;
  font-size: 3vw;
}
```

### JavaScript

```js
window.CSS.registerProperty({
  name: "--registered",
  syntax: "<color>",
  inherits: false,
  initialValue: "red",
});
```

### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API/guide)

While not functionally accurate, a good way to think about the difference between the unregistered property in the above example and the registered property is the difference between a [custom-ident](../web-css/Web-CSS-Reference-Values-custom-ident--632ccc44ab.md) and a number when trying to animate [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md). You cannot transition or animate from `auto` to a number because the browser doesn't know the value of `auto` until it's calculated. With an unregistered property, the browser likewise doesn't know what the value _may be_ until it's calculated, and because of that, it can't set up a transition from one value to another. When registered, though, you've told the browser what type of value it should expect, and because it knows that, it can then set up the transitions properly.

## Gotchas

There are two gotchas when registering a property. The first is that, once a property is registered, there's no way to update it, and trying to re-register it with [JavaScript](../web-javascript/Web-JavaScript--814772e047.md) will throw an error indicating it's already been defined.

Second, unlike standard properties, registered properties aren't validated when they're parsed. Rather, they're validated when they're computed. That means both that invalid values won't appear as invalid when inspecting the element's properties, and that including an invalid property after a valid one won't fall back to the valid property. An invalid property will, however, fall back to its registered default.

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS_Properties_and_Values_API/guide)

## See also

- [Registering custom properties with CSS](../web-css/Web-CSS-Guides-Properties_and_values_API-Registering_properties--78e9fb17c1.md)
