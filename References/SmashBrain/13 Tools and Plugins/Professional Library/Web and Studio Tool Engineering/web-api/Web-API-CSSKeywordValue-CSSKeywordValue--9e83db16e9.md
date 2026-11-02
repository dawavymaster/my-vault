---
title: 'MDN — CSSKeywordValue: CSSKeywordValue() constructor'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/CSSKeywordValue
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 8d9e94b8e374d6273e0a0e40c37c18dbbbd7b25478a1fb1a3466b4c2140f6abd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 265
---

# MDN — CSSKeywordValue: CSSKeywordValue() constructor

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) · [`<hr>` HTML thematic break (horizontal rule) element](../web-html/Web-HTML-Reference-Elements-hr--77f78e7360.md) · [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) · [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/CSSKeywordValue) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeywordvalue/csskeywordvalue/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/csskeywordvalue/csskeywordvalue/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-constructor`
- browser-compat: `api.CSSKeywordValue.CSSKeywordValue`

## Reference text

*[worker availability: see upstream page]*

The **`CSSKeywordValue()`** constructor creates a new [CSSKeywordValue](Web-API-CSSKeywordValue--bfc7ba42ad.md) object which represents a CSS keyword or other identifier.

## Syntax

```js-nolint
new CSSKeywordValue(value)
```

### Parameters

- `value`
  - : A [String](../web-javascript/Web-JavaScript-Reference-Global_Objects-String--f51671f85b.md) that will be used to set [CSSKeywordValue.value](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/value).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the `value` parameter is not specified, or if it is an empty string.

## Examples

### Basic usage

This example sets the CSS [display](https://developer.mozilla.org/en-US/docs/Web/CSS/display) property to `initial`, constructing a `CSSKeywordValue` for the keyword.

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

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/CSSKeywordValue)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/CSSKeywordValue)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/CSSKeywordValue/CSSKeywordValue)
