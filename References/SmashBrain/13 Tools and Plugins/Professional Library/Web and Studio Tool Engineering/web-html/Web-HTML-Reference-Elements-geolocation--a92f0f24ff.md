---
title: MDN — `<geolocation>` HTML geolocation element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/geolocation
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8af06cf61934d73e847119df35738b0da8041dace5530ed58dbe2006d10aedad
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1835
upstream_status:
- experimental
---

# MDN — `<geolocation>` HTML geolocation element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Geolocation: getCurrentPosition() method](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) · [Geolocation: watchPosition() method](../web-api/Web-API-Geolocation-watchPosition--63c89573e8.md) · [GeolocationPositionError](../web-api/Web-API-GeolocationPositionError--02a6257f14.md) · [Geolocation API](../web-api/Web-API-Geolocation_API--901036a048.md) · [HTMLGeolocationElement](../web-api/Web-API-HTMLGeolocationElement--a16687beef.md) · [HTMLGeolocationElement: invalidReason property](../web-api/Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/geolocation) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/geolocation/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/geolocation/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.geolocation`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/geolocation)

The **`<geolocation>`** [HTML](Web-HTML--861c0fcac6.md) element creates an interactive control for the user to share their location data with the page.

It provides:

- An intuitive browser-defined UI.
- A process for handling the necessary permissions for the `geolocation` feature.
- API features for accessing location data and responding to received location data and permission changes.

## Attributes

This element includes the [global attributes](Web-HTML-Reference-Global_attributes--780384c16d.md).

- `autolocate` *[experimental]*
  - : A boolean attribute that, when set to `true`, specifies that the browser should immediately retrieve location data when the `<geolocation>` element is rendered, provided permission was previously granted. If set to `false`, location data is not retrieved until the user activates the control. Defaults to `false`.

    If permission was not previously granted, this attribute has no effect.

- `watch` *[experimental]*
  - : A boolean attribute that, when set to `true`, specifies that the browser should retrieve location data whenever the position of the user's device changes. If set to `false`, location data is only retrieved once. Defaults to `false`.

## Description

The `<geolocation>` element provides a declarative browser-defined control for sharing location data. In Chrome, for example, the button features a "map pin" icon and intuitive text ("Use location" in English content).

It also allows for intuitive management of user permissions.
For example, in Chrome, if the user previously denied permission to access location data, or dismissed the permission dialog without making a choice, they are free to press the button again to update their choice.
In cases where they previously denied permission, subsequent dialogs will inform them that they previously didn't allow location data to be shared, and ask them whether they want to continue not allowing it, or to allow it.

A key aspect of the `<geolocation>` element is that it reflects the user's conscious choice, and blocks possible usage that might trick the user into providing their location data unwittingly (see [`<geolocation>` blocking](#geolocation_blocking) for more information).

The element's DOM API interface, [HTMLGeolocationElement](../web-api/Web-API-HTMLGeolocationElement--a16687beef.md), provides features to access returned position data, current permission status, and errors if the data retrieval was unsuccessful, reducing the amount of JavaScript logic that needs to be written. It also has events available to run code in response to location data being received, changes in permission status, and user interactions with the permission dialog.

> [!NOTE]
> For performance reasons, a maximum of three `<geolocation>` elements are allowed on any one page. If this quota is exceeded, all `<geolocation>` elements have their functionality disabled.

### Relationship with the Geolocation API

The [Geolocation API](../web-api/Web-API-Geolocation_API--901036a048.md) provides an older alternative for handling location data. This API has some shortcomings that the `<geolocation>` element aims to solve, most notably that the UI and underlying logic for requesting the data needs to be implemented from scratch each time, and the handling of permissions can be unintuitive.

The `<geolocation>` element uses features of the Geolocation API in the background. By default, the browser requests location data once, as if the [Geolocation.getCurrentPosition()](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) method was called. However, if the `watch` attribute is set to `true`, the browser updates the data whenever the device position changes, as if [Geolocation.watchPosition()](../web-api/Web-API-Geolocation-watchPosition--63c89573e8.md) was called.

If data is successfully retrieved, it is available in the [HTMLGeolocationElement.position](../web-api/Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property, which contains a [GeolocationPosition](https://developer.mozilla.org/en-US/docs/Web/API/GeolocationPosition) object. If data retrieval is unsuccessful, error information is available in the [HTMLGeolocationElement.error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property, which contains a [GeolocationPositionError](../web-api/Web-API-GeolocationPositionError--02a6257f14.md) object.

### Setting the button language

The global [`lang`](Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md) attribute is used by the `<geolocation>` element to select a language for its rendered text. This means that you can set a `lang` attribute directly on the `<geolocation>` element or on one of its ancestors to tell the browser what language to use for the button label.

If no suitable `lang` attribute is set, the browser's preferred language setting is used.

### Including fallback content

You can include fallback content between the `<geolocation>` element's opening and closing tags that will be displayed if it isn't supported. For example, you might include a "Not supported" message:

```html
<geolocation>
  <p>Your browser doesn't support the Geolocation element.</p>
</geolocation>
```

However, a better real-world solution might be to include a regular [button](Web-HTML-Reference-Elements-button--7f37a65258.md) element that uses the Geolocation API to retrieve location data:

```html
<geolocation>
  <button id="fallback">Use location</button>
</geolocation>
```

### `<geolocation>` blocking

One key idea behind the design of the `<geolocation>` element is that it should reflect a user's conscious choice to expose position information, and prevent bad actors from tricking users into activating it, for example via [clickjacking](../web-security/Web-Security-Attacks-Clickjacking--bee057a65d.md). Because of this, the browser keeps a record of so-called **blocker reasons** for each rendered element.

When a blocker is active on a `<geolocation>` element, it is prevented from functioning (blocked), either temporarily or permanently, depending on the reason. When a `<geolocation>` element is blocked, it is said to be invalid. You can check whether it is invalid by querying the [HTMLGeolocationElement.isValid](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/isValid) property. You can also return the reason why it is invalid via the [HTMLGeolocationElement.invalidReason](../web-api/Web-API-HTMLGeolocationElement-invalidReason--b6ccf13a4f.md) property — see that page for a full list of possible reasons.

### Styling restrictions

The `<geolocation>` element has several constraints on the CSS styles that can be applied to it. Some of these constraints are designed to enforce fundamental accessibility, and will result in the button being deactivated if they are not adhered to. Some enforce certain values or value ranges for various properties.

Any properties that are not listed in the following sub-sections, or logically equivalent to a physical property listed in the following sub-sections, are ignored when set on the `<geolocation>` element.

#### Accessibility restrictions

The rendered `<geolocation>` button is deactivated (meaning that pressing it will have no effect) if the following constraints are not adhered to:

- The [color contrast](../web-accessibility/Web-Accessibility-Guides-Understanding_WCAG-Perceivable-Color_con--47d06bfbd1.md) ratio between [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) must be at least 3:1.
- The [font-size](../web-css/Web-CSS-Reference-Properties-font-size--0d1f2d3f6c.md) must not be smaller than the `small` value (in the case of keyword values), or its computed value (in the case of other value types).

#### Value constraints

The following CSS property value constraints are applied to the `<geolocation>` element. If an attempt is made to set these properties to values outside the listed constraints on the `<geolocation>` element, the value is adjusted to equal the constraint (in the case of an exact value constraint) or to equal to nearest computed value upper or lower bound (in the case of a range constraint).

- [opacity](https://developer.mozilla.org/en-US/docs/Web/CSS/opacity)
  - : `1.0`
- [line-height](../web-css/Web-CSS-Reference-Properties-line-height--51671039c0.md)
  - : `normal`
- [white-space](../web-css/Web-CSS-Reference-Properties-white-space--5c79ebd1a5.md)
  - : `nowrap`
- [user-select](../web-css/Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md)
  - : `none`
- [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md)
  - : `auto`
- [box-sizing](../web-css/Web-CSS-Reference-Properties-box-sizing--c355f25fa3.md)
  - : `content-box`
- [vertical-align](../web-css/Web-CSS-Reference-Properties-vertical-align--9e126d3125.md)
  - : `middle`
- [text-emphasis](../web-css/Web-CSS-Reference-Properties-text-emphasis--bc3ba8132d.md)
  - : `initial`
- [text-shadow](../web-css/Web-CSS-Reference-Properties-text-shadow--9335a81d9c.md)
  - : `initial`
- [outline-offset](https://developer.mozilla.org/en-US/docs/Web/CSS/outline-offset)
  - : `0` or greater.
- [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight)
  - : `200` or greater.
- [word-spacing](../web-css/Web-CSS-Reference-Properties-word-spacing--59776ec869.md)
  - : Between `0` and `0.5em`, inclusive.
- [letter-spacing](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md)
  - : Between `-0.05em` and `0.2em`, inclusive.
- [letter-spacing](../web-css/Web-CSS-Reference-Properties-letter-spacing--b75f62b206.md)
  - : Between `-0.05em` and `0.2em`, inclusive.
- [min-height](../web-css/Web-CSS-Reference-Properties-min-height--6cda6dc6cf.md)
  - : `1em` or greater.
- [max-height](../web-css/Web-CSS-Reference-Properties-max-height--465bc59496.md)
  - : `3em` or less. `none` is an accepted value.
- [min-width](../web-css/Web-CSS-Reference-Properties-min-width--d983542a20.md)
  - : The computed value of `fit-content` or less.
- [border-width](../web-css/Web-CSS-Reference-Properties-border-width--de7e6a6114.md)
  - : `1em` or less.

#### Complex constraints

The following constraints are more complex than simple value constraints:

- Block direction padding
  - : If the [block-size](https://developer.mozilla.org/en-US/docs/Web/CSS/block-size) is set to `auto`, the [padding-block-start](../web-css/Web-CSS-Reference-Properties-padding-block-start--e69f15182f.md) and [padding-block-end](../web-css/Web-CSS-Reference-Properties-padding-block-end--2e70bc85dc.md) (and equivalent physical properties for the current [writing mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) are constrained to a maximum of `1em` and must be equal.
- Inline direction padding
  - : If the [inline-size](https://developer.mozilla.org/en-US/docs/Web/CSS/inline-size) is set to `auto`, the [padding-inline-start](../web-css/Web-CSS-Reference-Properties-padding-inline-start--422fd31bc2.md) and [padding-inline-end](../web-css/Web-CSS-Reference-Properties-padding-inline-end--aab9eb0d11.md) (and equivalent physical properties for the current [writing mode](../web-css/Web-CSS-Reference-Properties-writing-mode--35c2634f7d.md)) are constrained to a maximum of `5em` and must be equal.

#### Properties that can be set normally

The following CSS properties can be used normally:

- [font-kerning](../web-css/Web-CSS-Reference-Properties-font-kerning--2f4da9f56b.md)
- [font-optical-sizing](../web-css/Web-CSS-Reference-Properties-font-optical-sizing--1cbad0d1e0.md)
- [font-stretch](https://developer.mozilla.org/en-US/docs/Web/CSS/font-stretch)
- [font-synthesis-weight](../web-css/Web-CSS-Reference-Properties-font-synthesis-weight--89614d2240.md)
- [font-synthesis-style](../web-css/Web-CSS-Reference-Properties-font-synthesis-style--cde0fa9ed9.md)
- [font-synthesis-small-caps](../web-css/Web-CSS-Reference-Properties-font-synthesis-small-caps--08d7b10de9.md)
- [font-feature-settings](https://developer.mozilla.org/en-US/docs/Web/CSS/font-feature-settings)
- [forced-color-adjust](../web-css/Web-CSS-Reference-Properties-forced-color-adjust--33cbdf1f52.md)
- [text-rendering](../web-css/Web-CSS-Reference-Properties-text-rendering--4298df587c.md)
- [align-self](../web-css/Web-CSS-Reference-Properties-align-self--da11feb303.md)
- [anchor-name](../web-css/Web-CSS-Reference-Properties-anchor-name--195dfaa3b3.md)
- [aspect-ratio](https://developer.mozilla.org/en-US/docs/Web/CSS/aspect-ratio)
- [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md), [border-top](../web-css/Web-CSS-Reference-Properties-border-top--07fd6388c7.md), [border-right](../web-css/Web-CSS-Reference-Properties-border-right--4eb87e0ae5.md), [border-bottom](../web-css/Web-CSS-Reference-Properties-border-bottom--8b6f848171.md), and [border-left](../web-css/Web-CSS-Reference-Properties-border-left--440e8723b7.md)
- [clear](../web-css/Web-CSS-Reference-Properties-clear--b7cab5a4e5.md)
- [color-scheme](../web-css/Web-CSS-Reference-Properties-color-scheme--e71f03bce6.md)
- [contain-intrinsic-width](../web-css/Web-CSS-Reference-Properties-contain-intrinsic-width--519cad7734.md)
- [contain-intrinsic-height](../web-css/Web-CSS-Reference-Properties-contain-intrinsic-height--b254e13f49.md)
- [container-name](../web-css/Web-CSS-Reference-Properties-container-name--54c0932826.md)
- [container-type](../web-css/Web-CSS-Reference-Properties-container-type--5900aa71a5.md)
- [counter-reset](../web-css/Web-CSS-Reference-Properties-counter-reset--a1ba1b5579.md), [counter-increment](../web-css/Web-CSS-Reference-Properties-counter-increment--ae5a86248d.md), and [counter-set](../web-css/Web-CSS-Reference-Properties-counter-set--4ef812e0c6.md)
- [flex](../web-css/Web-CSS-Reference-Properties-flex--8a44a2eb92.md), [flex-grow](../web-css/Web-CSS-Reference-Properties-flex-grow--8353ee1147.md), [flex-shrink](../web-css/Web-CSS-Reference-Properties-flex-shrink--b0bb516728.md), and [flex-basis](../web-css/Web-CSS-Reference-Properties-flex-basis--597d00d7f1.md)
- [float](../web-css/Web-CSS-Reference-Properties-float--aff2662e61.md)
- [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md)
- [isolation](https://developer.mozilla.org/en-US/docs/Web/CSS/isolation)
- [justify-self](../web-css/Web-CSS-Reference-Properties-justify-self--7e5fa3a1f8.md)
- [left](../web-css/Web-CSS-Reference-Properties-left--07d3f9e195.md)
- [order](../web-css/Web-CSS-Reference-Properties-order--b618d756a5.md)
- [orphans](../web-css/Web-CSS-Reference-Properties-orphans--9f31580182.md)
- [outline](../web-css/Web-CSS-Reference-Properties-outline--293c0829fe.md), [outline-color](../web-css/Web-CSS-Reference-Properties-outline-color--133091f0ae.md), and [outline-style](../web-css/Web-CSS-Reference-Properties-outline-style--90654d8de8.md)
- [overflow-anchor](../web-css/Web-CSS-Reference-Properties-overflow-anchor--c8d366d171.md)
- [overscroll-behavior](../web-css/Web-CSS-Reference-Properties-overscroll-behavior--6effef8e21.md), [overscroll-behavior-inline](../web-css/Web-CSS-Reference-Properties-overscroll-behavior-inline--edfaa1671d.md), [overscroll-behavior-block](../web-css/Web-CSS-Reference-Properties-overscroll-behavior-block--467b8a7ea5.md), [overscroll-behavior-x](../web-css/Web-CSS-Reference-Properties-overscroll-behavior-x--59d7c6ae4d.md), and [overscroll-behavior-y](../web-css/Web-CSS-Reference-Properties-overscroll-behavior-y--aa214eaa14.md)
- [page](../web-css/Web-CSS-Reference-Properties-page--db248446ad.md)
- [position](../web-css/Web-CSS-Reference-Properties-position--eb23718820.md)
- [position-anchor](../web-css/Web-CSS-Reference-Properties-position-anchor--89b7aaeb70.md)
- [right](../web-css/Web-CSS-Reference-Properties-right--3a0610df33.md)
- [scroll-margin](../web-css/Web-CSS-Reference-Properties-scroll-margin--946a7da856.md), [scroll-margin-top](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-top), [scroll-margin-right](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-right), [scroll-margin-bottom](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-bottom), and [scroll-margin-left](https://developer.mozilla.org/en-US/docs/Web/CSS/scroll-margin-left)
- [scroll-padding](../web-css/Web-CSS-Reference-Properties-scroll-padding--a01b1a3548.md), [scroll-padding-top](../web-css/Web-CSS-Reference-Properties-scroll-padding-top--997867229a.md), [scroll-padding-right](../web-css/Web-CSS-Reference-Properties-scroll-padding-right--716046db93.md), [scroll-padding-bottom](../web-css/Web-CSS-Reference-Properties-scroll-padding-bottom--4ff8695291.md), [scroll-padding-left](../web-css/Web-CSS-Reference-Properties-scroll-padding-left--6f64763002.md), [scroll-padding-inline-start](../web-css/Web-CSS-Reference-Properties-scroll-padding-inline-start--471831398e.md), [scroll-padding-block-start](../web-css/Web-CSS-Reference-Properties-scroll-padding-block-start--2cba535a59.md), [scroll-padding-block-start](../web-css/Web-CSS-Reference-Properties-scroll-padding-block-start--2cba535a59.md), [scroll-padding-inline-end](../web-css/Web-CSS-Reference-Properties-scroll-padding-inline-end--16f9a9766d.md), and [scroll-padding-block-end](../web-css/Web-CSS-Reference-Properties-scroll-padding-block-end--b9f54f955d.md)
- [text-spacing-trim](../web-css/Web-CSS-Reference-Properties-text-spacing-trim--8181f538f8.md)
- [text-transform](../web-css/Web-CSS-Reference-Properties-text-transform--7f83027f0e.md)
- [top](../web-css/Web-CSS-Reference-Properties-top--7c0d87a01f.md)
- [visibility](../web-css/Web-CSS-Reference-Properties-visibility--1a31c14c53.md)
- [x](../web-css/Web-CSS-Reference-Properties-x--6a1601bb89.md)
- [y](../web-css/Web-CSS-Reference-Properties-y--9453ddcb17.md)
- [ruby-position](../web-css/Web-CSS-Reference-Properties-ruby-position--161278f66a.md)
- [user-select](../web-css/Web-CSS-Reference-Properties-user-select--7bc5a7e0da.md)
- [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md)
- [will-change](../web-css/Web-CSS-Reference-Properties-will-change--12f5db4229.md)
- [z-index](../web-css/Web-CSS-Reference-Properties-z-index--251e9b18fb.md)

## Accessibility

The `<geolocation>` element has an accessible name written in the [language it is set to](#setting_the_button_language). It also has a [`role`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md) of [`button`](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) so that it is recognized as a button by screen readers.

In addition, the `<geolocation>` element has a default [`tabindex`](Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md) value of `0`, so it behaves like a real `<button>` with respect to keyboard focus.

Finally, refer back to the [Accessibility restrictions](#accessibility_restrictions) section for information on styling constraints applied to the `<geolocation>` element to enforce fundamental accessibility requirements.

## Examples

### Basic usage example

This example uses the `<geolocation>` element to retrieve your current location, which is printed out below the button in a [p](Web-HTML-Reference-Elements-p--efd25df974.md) element. The example also uses a regular `<button>` fallback to retrieve the location data in non-supporting browsers.

#### HTML

We include a `<geolocation>` element with a `<button>` fallback nested inside it, which will be rendered in browsers that do not support `<geolocation>`. We also include a `<p>` to output location data and errors into.

```html
<geolocation>
  <button id="fallback">Use location</button>
</geolocation>
<p id="output"></p>
```

#### JavaScript

In our script, we start off by grabbing a reference to the output `<p>` element. We then detect whether the `<geolocation>` element is supported by testing `typeof HTMLGeolocationElement === "function"`:

- If it is supported, we first grab a reference to the `<geolocation>` element and then add a [location](../web-api/Web-API-HTMLGeolocationElement-location_event--639b8e36ea.md) event listener.
  When the button is pressed and the data is retrieved, the listener prints the (lat, long) coordinates to the output `<p>` (retrieved via the [position](../web-api/Web-API-HTMLGeolocationElement-position--f01fdd175d.md) property), or an error message if the data retrieval was unsuccessful (retrieved via the [error](https://developer.mozilla.org/en-US/docs/Web/API/HTMLGeolocationElement/error) property).
- If it isn't supported, we grab a reference to the fallback `<button>` element and retrieve and print the same data, except that this time we are using a `click` event listener on the button, and a [Geolocation.getCurrentPosition()](../web-api/Web-API-Geolocation-getCurrentPosition--47edbb1983.md) call to retrieve the data.

```js
const outputElem = document.querySelector("#output");

if (typeof HTMLGeolocationElement === "function") {
  const geo = document.querySelector("geolocation");
  geo.addEventListener("location", () => {
    if (geo.position) {
      outputElem.textContent += `(${geo.position.coords.latitude},${geo.position.coords.longitude}), `;
    } else if (geo.error) {
      outputElem.textContent += `${geo.error.message}, `;
    }
  });
} else {
  const fallback = document.querySelector("#fallback");
  fallback.addEventListener("click", () => {
    navigator.geolocation.getCurrentPosition(
      (position) => {
        outputElem.textContent += `(${position.coords.latitude}, ${position.coords.longitude}), `;
      },
      (error) => {
        outputElem.textContent += `${error.message}, `;
      },
    );
  });
}
```

#### Result

See this code [running live](https://mdn.github.io/dom-examples/geolocation-element/basic-example/) ([source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/basic-example)). You can also find a version of this example that includes the `watch` attribute on the `<geolocation>` element and therefore fetches location data each time the user's device position changes (see it [running live](https://mdn.github.io/dom-examples/geolocation-element/basic-watch-example/), and the [source code](https://github.com/mdn/dom-examples/tree/main/geolocation-element/basic-watch-example)).

Try viewing the demos in a supported browser and an unsupported browser if possible, and note the difference in permissions dialog flow when you choose to allow or deny permission to use `geolocation`.

For a walkthrough of a more complete example that uses location data to create a map of your local area, see the [HTMLGeolocationElement](../web-api/Web-API-HTMLGeolocationElement--a16687beef.md) reference page.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Content categories</a
        >
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >Flow content</a
        >,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md"
          >phrasing content</a
        >, interactive content, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>Any suitable transparent fallback content.</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>None, both the starting and ending tag are mandatory.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>Any element that accepts phrasing content.</td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role"
          >No corresponding role</a
        >
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"><code>button</code></a>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLGeolocationElement](../web-api/Web-API-HTMLGeolocationElement--a16687beef.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/geolocation)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/geolocation)

## See also

- [HTMLGeolocationElement](../web-api/Web-API-HTMLGeolocationElement--a16687beef.md)
- The [geolocation](../web-http/Web-HTTP-Reference-Headers-Permissions-Policy-geolocation--a05f6705c3.md) [Permissions Policy](../web-http/Web-HTTP-Guides-Permissions_Policy--0160633b3a.md)
- [Geolocation API](../web-api/Web-API-Geolocation_API--901036a048.md)
- [Permissions API](../web-api/Web-API-Permissions_API--f6a5cf408a.md)
- [Introducing the `<geolocation>` HTML element](https://developer.chrome.com/blog/geolocation-html-element) on developer.chrome.com (2026)
