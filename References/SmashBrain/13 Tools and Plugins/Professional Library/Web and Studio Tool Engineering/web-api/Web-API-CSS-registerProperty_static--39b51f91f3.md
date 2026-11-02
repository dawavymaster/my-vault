---
title: 'MDN — CSS: registerProperty() static method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSS/registerProperty_static
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 747c5f83d3474e749cd99fa33bdc5b84519eb109aa81b9f947d14de90c56f7bc
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 294
---

# MDN — CSS: registerProperty() static method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSS](Web-API-CSS--1356f1370b.md) · [CSS: supports() static method](Web-API-CSS-supports_static--8a10e3a39c.md) · [Using the CSS properties and values API](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [`@property` CSS at-rule](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md) · [`syntax` CSS at-rule descriptor](../web-css/Web-CSS-Reference-At-rules--property-syntax--e84711462c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSS/registerProperty_static) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/registerproperty_static/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/css/registerproperty_static/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-static-method`
- browser-compat: `api.CSS.registerProperty_static`

## Reference text

The **`CSS.registerProperty()`** static method registers
[custom properties](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md), allowing for property type checking, default
values, and properties that do or do not inherit their value.

Registering a custom property allows you to tell the browser how the custom property
should behave; what types are allowed, whether the custom property inherits its value,
and what the default value of the custom property is.

## Syntax

```js-nolint
CSS.registerProperty(propertyDefinition)
```

### Parameters

- `propertyDefinition`
  - : An object containing the following properties:
    - `name`
      - : A string representing the
        [dashed-ident](../web-css/Web-CSS-Reference-Values-dashed-ident--2392119925.md) name of the property being defined.
    - `syntax` *[optional]*
      - : A string representing
        the expected syntax of the defined property. Defaults to `"*"`.
        See the [syntax](../web-css/Web-CSS-Reference-At-rules--property-syntax--e84711462c.md).
    - `inherits`
      - : A boolean value defining whether the defined property should be inherited
        (`true`), or not (`false`). Defaults to `false`.
    - `initialValue` *[optional]*
      - : A string representing
        the initial value of the defined property.

### Return value

`undefined`.

### Exceptions

- `InvalidModificationError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The given `name` has already been registered.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : The given `name` isn't a valid custom property name (starts with two
    dashes, e.g., `--foo`).
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : The required `name` and/or `inherits` dictionary members were
    not provided.

## Examples

The following will register a [custom property](../web-css/Web-CSS-Reference-Properties--bc5a3da729.md),
`--my-color`, using `registerProperty()`, as a color, give it a
default value, and have it not inherit its value:

```js
window.CSS.registerProperty({
  name: "--my-color",
  syntax: "<color>",
  inherits: false,
  initialValue: "#c0ffee",
});
```

In this example, the custom property `--my-color` has been registered using
the syntax `<color>`. We can now use that property to transition a
gradient on hover or focus. Notice that with the registered property, the transition
works, but it doesn't work with the unregistered property!

```css
.registered {
  --my-color: #c0ffee;
  background-image: linear-gradient(to right, white, var(--my-color));
  transition: --my-color 1s ease-in-out;
}

.registered:hover,
.registered:focus {
  --my-color: #b4d455;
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
  font-size: 3vw;
}
```

We can add these styles to some buttons:

```html
<button class="registered">Background Registered</button>
<button class="unregistered">Background Not Registered</button>
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS/registerProperty_static)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS/registerProperty_static)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSS/registerProperty_static)

## See also

- [Using the CSS properties and values API](Web-API-CSS_Properties_and_Values_API-guide--f4f89675a7.md)
- [CSS](Web-API-CSS--1356f1370b.md)
- [CSS.supports()](Web-API-CSS-supports_static--8a10e3a39c.md)
- [CSS.escape()](https://developer.mozilla.org/en-US/docs/Web/API/CSS/escape_static)
- [CSS factory functions](https://developer.mozilla.org/en-US/docs/Web/API/CSS/factory_functions_static)
- CSS [@property](../web-css/Web-CSS-Reference-At-rules--property--403931287f.md)
