---
title: MDN — CSSKeywordValue
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 46a53bcd8cfe35e9ffd49eef47b99b21350acc4999f686cb8d6a814168c17149
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 301
---

# MDN — CSSKeywordValue

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSImageValue](Web-API-CSSImageValue--1c55720565.md) · [CSSKeywordValue: CSSKeywordValue() constructor](Web-API-CSSKeywordValue-CSSKeywordValue--9e83db16e9.md) · [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md) · [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md) · [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md) · [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeywordvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeywordvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.CSSKeywordValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSKeywordValue`** interface of the [CSS Typed Object Model API](Web-API-CSS_Typed_OM_API--1bdf47c04d.md) represents the value of a CSS keyword or other identifier.

The interface instance name is a [stringifier](https://developer.mozilla.org/en-US/docs/Glossary/stringifier), so when used anywhere a string is expected it will return the value of `CSSKeyword.value`.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue)

## Constructor

- [CSSKeywordValue()](Web-API-CSSKeywordValue-CSSKeywordValue--9e83db16e9.md)
  - : Creates a new `CSSKeywordValue` object.

## Instance properties

- [CSSKeywordValue.value](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/value)
  - : A string that represents the value of the `CSSKeywordValue`.

## Instance methods

_Also inherits methods from its parent interface, [CSSStyleValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSStyleValue)._

## Examples

### Basic usage

This example sets the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `initial`, using `CSSKeywordValue` to define the value.

#### HTML

The HTML defines an element on which we'll set the value of the `display` keyword, an [hr](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md) element, a button that will be used to set the value of the `display` keyword, and a "Reset" button to reset the example.

```html
<div id="myElement">
  Check the developer tools to see the log in the console and to inspect this
  div's style attributes.
</div>
<hr />
<button id="set-initial" type="button">Set initial</button>
<button id="reset" type="button">Reset</button>
```

#### CSS

The CSS initially sets the element to `flex`, which forces it to display full-width, and gives it a solid border with padding and margins.

```css
#myElement {
  display: flex;
  border: solid;
  padding: 10px;
  margin: 5px;
}
```

#### JavaScript

The code first gets a handle to the "Set initial" button and adds a listener to handle the click event when it is pressed.

The listener then gets the element's inline styles using [HTMLElement.attributeStyleMap](https://developer.mozilla.org/en-US/docs/Web/API/HTMLElement/attributeStyleMap), and sets the `display` attribute with a newly constructed `CSSKeywordValue`.
It then logs the value of that keyword to the console.

```js
const setInitialButton = document.querySelector("#set-initial");

setInitialButton.addEventListener("click", () => {
  const myElementInlineStyles =
    document.getElementById("myElement").attributeStyleMap;
  myElementInlineStyles.set("display", new CSSKeywordValue("initial"));
  console.log(`display: ${myElementInlineStyles.get("display").value}`);
});
```

Note that we can't log the value of the inline styles before pressing the button, because there aren't any.

```js hidden
const resetButton = document.querySelector("#reset");
resetButton.addEventListener("click", () => {
  window.location.reload(true);
});
```

#### Result

Right click on the element and open the [developer tools inspector](https://firefox-source-docs.mozilla.org/devtools-user/page_inspector/how_to/select_an_element/index.html) to inspect its styles.
You should see that `display: flex` is set on `#myElement`.
Press "Set initial" to make set the inline style of `display` to `"initial"`.
You should see the styles change in the inspector, and the element will also shrink slightly as the `flex` is disabled.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue)

## See also

- [CSSImageValue](Web-API-CSSImageValue--1c55720565.md)
- [CSSNumericValue](Web-API-CSSNumericValue--0ed5d82d1b.md)
- [CSSPositionValue](https://developer.mozilla.org/en-US/docs/Web/API/CSSPositionValue)
- [CSSTransformValue](Web-API-CSSTransformValue--f07d411b16.md)
- [CSSUnparsedValue](Web-API-CSSUnparsedValue--f2fb6a9488.md)
