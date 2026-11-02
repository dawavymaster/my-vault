---
title: 'MDN — ShadowRoot: setHTML() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/setHTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 3879015b976053e9a32605015a1ec5065b4e3f6b97a5bedac804d4efbaf41e1c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 858
---

# MDN — ShadowRoot: setHTML() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element: attachShadow() method](Web-API-Element-attachShadow--bf9aad782b.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md) · [Element: setHTMLUnsafe() method](Web-API-Element-setHTMLUnsafe--50ffd99126.md) · [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/setHTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/sethtml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/shadowroot/sethtml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.ShadowRoot.setHTML`

## Reference text

The **`setHTML()`** method of the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) interface provides an XSS-safe method to parse and sanitize a string of HTML, which then replaces the existing tree in the Shadow DOM.

The method removes any elements and attributes that are considered XSS-unsafe, even if allowed by a passed sanitizer.
Notably, the following elements are always removed: [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [use](../web-svg/Web-SVG-Reference-Element-use--b16e1da4ab.md), and event handler attributes.

It is recommended (if supported) as a drop-in replacement for [ShadowRoot.innerHTML](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md) when setting a user-provided string of HTML.

## Syntax

```js-nolint
setHTML(input)
setHTML(input, options)
```

### Parameters

- `input`
  - : A string defining HTML to be sanitized and injected into the shadow root.
- `options` *[optional]*
  - : An options object with the following optional parameters:
    - `sanitizer`
      - : A [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) object which defines what elements of the input will be allowed or removed, or the string `"default"` for the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
        The method will remove any XSS-unsafe elements and attributes, even if allowed by the sanitizer.
        If not specified, the default `Sanitizer` configuration is used.

        Note that if you're using the same configuration multiple times, it's expected to be more efficient to use a `Sanitizer` and modify it when you need to.

### Return value

None (`undefined`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This is thrown if `options.sanitizer` is passed a:
    - [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that isn't [valid](Web-API-SanitizerConfig--81ae03d6b3.md).
      For example, a configuration that includes both "allowed" and "removed" configuration settings.
    - string that does not have the value `"default"`.
    - value that is not a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md), [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), or string.

## Description

The **`setHTML()`** method provides an XSS-safe method to parse and sanitize a string of HTML and use it to replace the existing tree in the Shadow DOM.

`setHTML()` removes any HTML entities that aren't allowed by the sanitizer configuration, and further removes any XSS-unsafe elements or attributes — whether or not they are allowed by the sanitizer configuration.

If no sanitizer is specified in the `options.sanitizer` parameter, `setHTML()` is used with the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
This configuration is suitable for the majority of use cases as it prevents XSS attacks, as well as other attacks like clickjacking or spoofing.

A custom `Sanitizer` or `SanitizerConfig` can be specified to choose which elements, attributes, and comments are allowed or removed.
Note that even if unsafe options are allowed by the sanitizer, they will still be removed when using this method (it removes the same elements as a sanitizer on which [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md) has been called).

`setHTML()` should be used instead of [ShadowRoot.innerHTML](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md) for inserting untrusted strings of HTML into the shadow DOM.
It should also be used instead of [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md), unless there is a specific need to allow unsafe elements and attributes.

Note that since this method always sanitizes input strings of XSS-unsafe entities, it is not secured or validated using the [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md).

## Examples

### Basic usage

This example shows some of the ways you can use `setHTML()` to sanitize and inject a string of HTML.

First we will create the [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) we want to target.
This could be created programmatically using [Element.attachShadow()](Web-API-Element-attachShadow--bf9aad782b.md) but for this example we'll create the root declaratively.

```html
<div id="host">
  <template shadowrootmode="open">
    <span>A span element in the shadow DOM</span>
  </template>
</div>
```

We can get a handle to the shadow root from the `#host` element like this:

```js
const shadow = document.querySelector("#host").shadowRoot;
```

The code below shows how we can call `setHTML()` with a string and different sanitizers in order to filter and inject the HTML into the shadow root.

```js
// Define unsanitized string of HTML
const unsanitizedString = "abc <script>alert(1)<" + "/script> def";

// setHTML() with default sanitizer
shadow.setHTML(unsanitizedString);

// Define custom Sanitizer and use in setHTML()
// This allows only elements: <div>, <p>, <span> (<script> is unsafe and will be removed)
const sanitizer1 = new Sanitizer({ elements: ["div", "p", "span", "script"] });
shadow.setHTML(unsanitizedString, { sanitizer: sanitizer1 });

// Define custom SanitizerConfig within setHTML()
// This removes elements <div>, <p>, <span>, <script>, and any other unsafe elements/attributes
shadow.setHTML(unsanitizedString, {
  sanitizer: { removeElements: ["div", "p", "span", "script"] },
});
```

### `setHTML()` live example

This example provides a "live" demonstration of the method when called with different sanitizers.
The code defines buttons that you can click to sanitize and inject a string of HTML using a default and a custom sanitizer, respectively.
The original string and sanitized HTML are logged so you can inspect the results in each case.

#### HTML

The HTML defines two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements for applying different sanitizers, another button to reset the example, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) that contains the declarative shadow root.

```html
<button id="buttonDefault" type="button">Default</button>
<button id="buttonAllowScript" type="button">allowScript</button>
<button id="reload" type="button">Reload</button>

<div id="host">
  <template shadowrootmode="open">
    <span>I am in the shadow DOM </span>
  </template>
</div>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 320px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
  margin: 5px;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent += text;
}
```

```js hidden
if ("Sanitizer" in window) {
```

First we define the handler for the reload button.

```js
const reload = document.querySelector("#reload");
reload.addEventListener("click", () => document.location.reload());
```

Then we define the string to sanitize, which will be the same for all cases.
This contains the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element and the `onclick` handler, both of which are considered XSS-unsafe.
We also get variable `shadow`, which is our handle to the shadow root.

```js
// Define unsafe string of HTML
const unsanitizedString = `
  <div>
    <p>Paragraph to inject into shadow DOM.
      <button onclick="alert('You clicked the button!')">Click me</button>
    </p>
    <script src="path/to/a/module.js" type="module"><\/script>
    <p data-id="123">Para with <code>data-</code> attribute</p>
  </div>
`;

const shadow = document.querySelector("#host").shadowRoot;
```

Next we define the click handler for the button that sets the shadow root with the default sanitizer.
This should strip out all unsafe entities before inserting the string of HTML.
Note that you can see exactly which elements are removed in the [`Sanitizer()` constructor examples](Web-API-Sanitizer-Sanitizer--245ac082dd.md).

```js
const defaultSanitizerButton = document.querySelector("#buttonDefault");
defaultSanitizerButton.addEventListener("click", () => {
  // Set the content of the element using the default sanitizer
  shadow.setHTML(unsanitizedString);

  // Log HTML before sanitization and after being injected
  logElement.textContent =
    "Default sanitizer: remove script element, onclick attribute, data- attribute\n\n";
  log(`\nunsanitized: ${unsanitizedString}`);
  log(`\n\nsanitized: ${shadow.innerHTML}`);
});
```

The next click handler sets the target HTML using a custom sanitizer that allows only [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.
Note that because we're using the `setHTML` method, `<script>` will also be removed!

```js
const allowScriptButton = document.querySelector("#buttonAllowScript");
allowScriptButton.addEventListener("click", () => {
  // Set the content of the element using a custom sanitizer
  const sanitizer1 = new Sanitizer({
    elements: ["div", "p", "script"],
  });
  shadow.setHTML(unsanitizedString, { sanitizer: sanitizer1 });

  // Log HTML before sanitization and after being injected
  logElement.textContent =
    "Sanitizer: {elements: ['div', 'p', 'script']}\n Script removed even though allowed\n";
  log(`\nunsanitized: ${unsanitizedString}`);
  log(`\n\nsanitized: ${shadow.innerHTML}`);
});
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
  // Provide fallback or alternative behavior
}
```

#### Results

Click the "Default" and "allowScript" buttons to see the effects of the default and custom sanitizer, respectively.

Note that because we are using a safe sanitization method, in both cases the `<script>` element and `onclick` handler are removed, even if explicitly allowed by the sanitizer.
However while the `data-` attribute is removed with the default sanitizer, it is allowed when we pass a sanitizer.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/setHTML)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/setHTML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/ShadowRoot/setHTML)

## See also

- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
- [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
- [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md) and [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
- [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md)
