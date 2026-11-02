---
title: MDN — Using the HTML Sanitizer API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API/Using_the_HTML_Sanitizer_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b43a1caa9d69dda58260d1aac4148368e8fffe17219c7ce111d11eadc4d0a126
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2179
---

# MDN — Using the HTML Sanitizer API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API/Using_the_HTML_Sanitizer_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_sanitizer_api/using_the_html_sanitizer_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_sanitizer_api/using_the_html_sanitizer_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

[MDN DefaultAPISidebar — HTML Sanitizer API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API/Using_the_HTML_Sanitizer_API)

The [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) provides methods that allow developers to safely inject untrusted HTML into an [Element](Web-API-Element--269bf6482f.md), a [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), or a [Document](Web-API-Document--50ea3a2869.md).
The API also gives developers the flexibility to further restrict or expand what HTML entities are allowed if needed.

## Safe sanitization by default

The most common use case for the API is to safely inject a user-provided string into an [Element](Web-API-Element--269bf6482f.md).
Unless the string to be injected _needs_ to contain unsafe HTML entities, you can use [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) as a drop in replacement for [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).

For example, the following code will remove all XSS-unsafe elements and attributes in the input string (in this case the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element), along with any elements that aren't permitted as children of the target element by the HTML specification:

```js
const untrustedString = "abc <script>alert(1)<" + "/script> def";
const someElement = document.getElementById("target");

// someElement.innerHTML = untrustedString;
someElement.setHTML(untrustedString);

console.log(someElement.innerHTML); // abc def
```

The other XSS-safe methods, [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md) and [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md), are used in the same way.

## Using a sanitizer configuration

All of the sanitization methods can be passed a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), which defines what elements, attributes and comments are either allowed, or should be removed, when inserting strings of HTML.

The [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) is essentially a wrapper around a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), performing some optimizations and normalizations that make it easier and safer to use, share and modify,

### Using safe methods with a sanitizer

The XSS-safe methods always remove any unsafe HTML elements or attributes (as discussed in [Safe sanitization by default](#safe_sanitization_by_default) above).

You can pass a sanitizer as the second argument to the safe methods to allow the same or fewer entities than the default configuration.
For example, if you know that only [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) and [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) elements are expected in the context of `someElement` below, you might create a sanitizer configuration that allows only those elements:

```js
const sanitizerOne = new Sanitizer({ elements: ["p", "a"] });
sanitizerOne.allowAttribute("href");
someElement.setHTML(untrustedString, { sanitizer: sanitizerOne });
```

### Allowing unsafe sanitization

Sometimes you might want to inject input that needs to contain potentially unsafe elements or attributes.
In this case you could use one of the API XSS-unsafe methods: [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md), [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md), and [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md).

To somewhat reduce the risk, you might first construct the default sanitizer, which only allows XSS-safe elements, and then allow just those unsafe entities that are expected in the input.

For example, in the following sanitizer all safe elements are allowed, and we further allow the unsafe `onclick` handler on `button` elements (only).

```js
const untrustedString = '<button onclick="alert(1)">Button text</button>';
const someElement = document.getElementById("target");

const sanitizerOne = new Sanitizer(); // Default sanitizer
sanitizerOne.allowElement({ name: "button", attributes: ["onclick"] });
someElement.setHTMLUnsafe(untrustedString, { sanitizer: sanitizerOne });
```

With this code the `alert(1)` would be allowed, and there is a potential issue that the attribute might be used for malicious purposes.
However we know that all other XSS unsafe HTML entities have been removed, so we only need to worry about this one case, and can put in other mitigations.

The unsafe methods will use any sanitizer configuration you supply (or none), so you need to be careful when using them.
Minimally you should enforce [Trusted Types](Web-API-HTML_Sanitizer_API--2edf651734.md) and pass [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instead of strings into the methods.

## Allow configurations

You can build an ["allow" sanitizer configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) by specifying just the set of HTML elements and attributes you want to allow to be injected when using the sanitizer.
This form of configuration is easy to understand, and is useful if you know exactly what HTML entities are should be permitted in the target context.

For example, the following configuration "allows" the [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) and [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements and attributes `cite` and `onclick`.
It also replaces [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) elements with their contents (this is a form of "allowing", since the element contents are not removed).

```js
const sanitizer = new Sanitizer({
  elements: ["p", "div"],
  attributes: ["cite", "onclick"],
  replaceWithChildrenElements: ["b"],
});
```

### Allowing elements

The allowed elements can be specified using the [`elements`](Web-API-SanitizerConfig--81ae03d6b3.md) property of the [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) instance passed to the `Sanitizer()` constructor (or directly to the sanitization methods).

The simplest way to use the property is to specify an array of element names:

```js
const sanitizer = new Sanitizer({
  elements: ["div", "span"],
});
```

But you can also specify each of the allowed elements using an object that defines its `name` and `namespace`, as shown below (`Sanitizer` will automatically infer a namespace if it is able).

```js
const sanitizer = new Sanitizer({
  elements: [
    {
      name: "div",
      namespace: "http://www.w3.org/1999/xhtml",
    },
    {
      name: "span",
      namespace: "http://www.w3.org/1999/xhtml",
    },
  ],
});
```

You can also add the elements to a `Sanitizer` using [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md).
Here we add the same elements to an empty sanitizer:

```js
const sanitizer = new Sanitizer({});
sanitizer.allowElement("div");
sanitizer.allowElement({
  name: "span",
  namespace: "http://www.w3.org/1999/xhtml",
});
```

### Allowing global attributes

To allow attributes globally, on any element where allowed by the HTML specification, you can use the [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) property of the [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md).

The simplest way to use the `attributes` property is to specify an array of attribute names:

```js
const sanitizer = new Sanitizer({
  attributes: ["cite", "onclick"],
});
```

You can also specify each attribute with the `name` and `namespace` properties, just like elements:

```js
const sanitizer = new Sanitizer({
  attributes: [
    {
      name: "cite",
      namespace: null,
    },
    {
      name: "onclick",
      namespace: null,
    },
  ],
});
```

You can also add each of the allowed attributes to a `Sanitizer` using the [Sanitizer.allowAttribute()](Web-API-Sanitizer-allowAttribute--67c8164209.md) method:

```js
const sanitizer = new Sanitizer({});
sanitizer.allowAttribute("cite");
sanitizer.allowAttribute("onclick");
```

### Allowing/removing attributes on a particular element

You can also allow or remove attributes on a particular element.
Note that this is part of an "allow configuration", because you are in this case still allowing the element to be injected.

To allow an attribute on an element you can specify the element as an object with the `name` and `attributes` properties.
The [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) property contains an array of the allowed attributes on the element.

Below we show a sanitizer where the [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md), and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements are allowed, and the [a](../web-html/Web-HTML-Reference-Elements-a--07936cb586.md) element additionally allows the `href`, `rel`, `hreflang` and `type` attributes.

```js
const sanitizer = new Sanitizer({
  elements: [
    "div",
    { name: "a", attributes: ["href", "rel", "hreflang", "type"] },
    "span",
  ],
});
```

Similarly we can specify the attributes that are not allowed on an element using an element object with the [`removeAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) property.
For example, the following sanitizer would strip the `type` attribute from all `<a>` elements.

```js
const sanitizer = new Sanitizer({
  elements: ["div", { name: "a", removeAttributes: ["type"] }],
});
```

In both cases you can also specify each attribute as an object with `name` and `namespace` properties.
You can also use set the attribute properties using the same element object passed to [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md).

Note that it is impossible to define per-element attribute behavior on a `Sanitizer` with a remove configuration, as the (needed) `elements` array is not present.
Other restrictions on per-element attributes are covered in [Valid configurations](Web-API-SanitizerConfig--81ae03d6b3.md)

### Replacing child elements

You can specify an array of elements to replace with their inner content.
This is most commonly used to strip styles from elements.

For example, the following code uses the [`replaceWithChildrenElements`](Web-API-SanitizerConfig--81ae03d6b3.md) property of the [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) to specify that the [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) element should be replaced:

```js
const replaceBoldSanitizer = new Sanitizer({
  replaceWithChildrenElements: ["b"],
});

targetElement.setHTML("This <b>highlighting</b> isn't needed", {
  sanitizer: replaceBoldSanitizer,
});

// Log the result
console.log(targetElement.innerHTML); // This highlighting isn't needed
```

As with elements and attributes, you can also specify the replacement elements with a namespace, or use the [Sanitizer.replaceElementWithChildren()](Web-API-Sanitizer-replaceElementWithChildren--c62f5d3bb9.md) method:

```js
const sanitizer = new Sanitizer({});
sanitizer.replaceElementWithChildren("b");
sanitizer.replaceElementWithChildren({
  name: "i",
  namespace: "http://www.w3.org/1999/xhtml",
});
```

## Remove configurations

You can build a ["remove" sanitizer configuration](Web-API-HTML_Sanitizer_API--2edf651734.md) by specifying the set of HTML elements and attributes you want to remove from the input when using the sanitizer.
All other elements and attributes are allowed by the configuration, although they may be removed if you use the configuration in a safe sanitization method.

> [!NOTE]
> A sanitizer configuration can include allow lists or remove lists, but not both.

For example, the following configuration removes the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) and [span](../web-html/Web-HTML-Reference-Elements-span--e51ef2d8e2.md) elements and also the `onclick` attribute.

```js
const sanitizer = new Sanitizer({
  removeElements: ["script", "div", "span"],
  removeAttributes: ["onclick"],
});
```

Specifying elements to remove is more useful when you want to tweak an existing configuration.
For example consider the case where we are using the (safe) default sanitizer, but want to also ensure that some other elements are removed.

```js
const sanitizer = new Sanitizer();
sanitizer.removeElement("div");
```

### Removing elements

The [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) property of a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) instance can be used the elements to remove.

The simplest way to use the property is to specify an array of element names:

```js
const sanitizer = new Sanitizer({
  removeElements: ["div", "span"],
});
```

As when [allowing element](#allowing_elements) you can also specify each of the elements to remove using an object that defines its `name` and `namespace`.
You can also configure the removed elements using the using the `Sanitizer` API as shown:

```js
const sanitizer = new Sanitizer({});
sanitizer.removeElement("div");
sanitizer.removeElement({
  name: "span",
  namespace: "http://www.w3.org/1999/xhtml",
});
```

### Removing attributes

The [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) property of the [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) can be used to specify attributes to be globally removed.

The simplest way to use the property is to specify an array of element names:

```js
const sanitizer = new Sanitizer({
  removeAttributes: ["onclick", "lang"],
});
```

You can also specify each of the elements using an object that defines its `name` and `namespace`, and also use [Sanitizer.removeAttribute()](Web-API-Sanitizer-removeAttribute--71a7f7aca6.md) to add an attribute to be removed from all elements.

```js
const sanitizer = new Sanitizer({});
sanitizer.removeAttribute("onclick");
sanitizer.removeAttribute("lang");
```

## Comments and data attributes

The [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) can also be used to specify whether comments will be filtered from injected content, using the [`comments`](Web-API-SanitizerConfig--81ae03d6b3.md) property, and whether `data-` attributes are allowed without having to add them to the `attributes` array using the [`dataAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) boolean property.

To allow comments and all `data-*` attributes you might use a configuration like this:

```js
const sanitizer = new Sanitizer({
  comments: true,
  dataAttributes: true,
});
```

You can similarly set the comments or data-attributes properties on an existing sanitizer using [Sanitizer.setComments()](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setComments) and [Sanitizer.setDataAttributes()](Web-API-Sanitizer-setDataAttributes--73209e66e0.md):

```js
const sanitizer = new Sanitizer({});
sanitizer.setComments(true);
sanitizer.setDataAttributes(true);
```

## Sanitizer vs SanitizerConfig

All the sanitization methods can be passed a sanitizer configuration that is either a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) instance.

The [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) provides a compact method for specifying multiple elements or attributes that should be allowed or removed at the same time.
Some care may be required when modifying this object to ensure that it remains a [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md).

The [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) object is a wrapper around [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that provides additional useful functionality:

- The default constructor creates a configuration that allows all XSS-safe elements and attributes, and which is therefore a good starting point for creating either slightly more or slightly less restrictive sanitizers.
- The `Sanitizer` methods ensure that the underlying `SanitizerConfig` remains a [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md).
  For example, if you call `allowElement()` to allow an element then the element would also be removed from the underlying `replaceWithChildrenElements` array (if present).
  The normalizations make the configuration more efficient.
- The [Sanitizer.removeUnsafe()](Web-API-Sanitizer-removeUnsafe--bea05b9900.md) method can be used to remove all XSS-unsafe entities from an existing configuration.
- You can export the configuration to see exactly what entities are allowed and dropped.

Note that if you can use the safe sanitization methods, then you may not need to define a sanitizer configuration at all.

## Examples

For other examples see the [HTML Sanitizer API](Web-API-HTML_Sanitizer_API--2edf651734.md) and the individual methods of the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface.

### Sanitizer demo

This example shows how you can use the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) methods to update a sanitizer.
The result is a demonstration interface where you can add elements and attributes to the allow and remove lists and see their effects when the sanitizer is used with [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md).

#### HTML

First we define buttons to reset the default sanitizer or an empty sanitizer.

```html
<div class="button-group">
  <button id="defaultSanitizerBtn">Default Sanitizer</button>
  <button id="emptySanitizerBtn">Empty Sanitizer</button>
</div>
```

This is followed by [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md) elements to allow users to choose elements to add to the allow and remove lists for elements and attributes.

```html
<div class="select-group">
  <label for="allowElementSelect">allowElement:</label>
  <select id="allowElementSelect">
    <option value="">--Choose element--</option>
    <option value="h1">h1</option>
    <option value="div">div</option>
    <option value="span">span</option>
    <option value="script">script</option>
    <option value="p">p</option>
    <option value="button">button</option>
    <option value="img">img</option>
  </select>

  <label for="removeElementSelect">removeElement:</label>
  <select id="removeElementSelect">
    <option value="">--Choose element--</option>
    <option value="h1">h1</option>
    <option value="div">div</option>
    <option value="span">span</option>
    <option value="script">script</option>
    <option value="p">p</option>
    <option value="button">button</option>
    <option value="img">img</option>
  </select>
</div>
<div class="select-group">
  <label for="allowAttributeSelect">allowAttribute:</label>
  <select id="allowAttributeSelect">
    <option value="">--Choose attribute--</option>
    <option value="class">class</option>
    <option value="autocapitalize">autocapitalize</option>
    <option value="hidden">hidden</option>
    <option value="lang">lang</option>
    <option value="title">title</option>
    <option value="onclick">onclick</option>
  </select>
  <label for="removeAttributeSelect">removeAttribute:</label>
  <select id="removeAttributeSelect">
    <option value="">--Choose attribute--</option>
    <option value="class">class</option>
    <option value="autocapitalize">autocapitalize</option>
    <option value="hidden">hidden</option>
    <option value="lang">lang</option>
    <option value="title">title</option>
    <option value="onclick">onclick</option>
  </select>
</div>
```

Then we add buttons to toggle comments and data attributes to be allowed/removed.

```html
<div class="button-group">
  <button id="toggleCommentsBtn">Toggle comments</button>
  <button id="toggleDataAttributesBtn">Toggle data-attributes</button>
</div>
```

The remaining elements display the string to be parsed (editable) and the result of those two strings when injected into an element using `setHTML()` and `setHMLUnsafe()`, respectively:

```html
<div>
  <p>Original string (Editable)</p>
  <pre contenteditable id="unmodified"></pre>
  <p>setHTML() (HTML as string)</p>
  <pre id="setHTML"></pre>
  <p>setHTMLUnsafe() (HTML as string)</p>
  <pre id="setHTMLUnsafe"></pre>
</div>
```

```html hidden
<pre id="log"></pre>
```

```css hidden
#log {
  height: 430px;
  overflow: scroll;
  padding: 0.5rem;
  border: 1px solid black;
}
```

#### JavaScript

```js hidden
const logElement = document.querySelector("#log");
function log(text) {
  logElement.textContent = text;
}
```

The code first tests whether the [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) interface is supported.
It then defines a string of "unsafe HTML", which contains a mixture of XSS-safe and XSS-unsafe elements (such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md)).
This is inserted into the first text area as text.
The text area is editable, so users can change the text later if they want.

We then get the elements for the `setHTML` and `setHTMLUnsafe` text areas where we will write the parsed HTML, and create an empty `Sanitizer` configuration.
The `applySanitizer()` method is called with the new sanitizer to log the result of sanitizing the initial string using both a safe and unsafe sanitizer.

```js
if ("Sanitizer" in window) {
  // Define unsafe string of HTML
  const initialHTMLString =
    `<div id="mainDiv"><!-- HTML comment -->
    <p data-test="true">This is a paragraph. <button onclick="alert('You clicked the button!')">Click me</button></p>
    <p>Be <b>bold</b> and brave!</p>
    <script>alert(1)<` + "/script></div>";

  // Set unsafe string as a text node of first element
  const unmodifiedElement = document.querySelector("#unmodified");
  unmodifiedElement.innerText = initialHTMLString;
  unsafeHTMLString = unmodifiedElement.innerText;

  const setHTMLElement = document.querySelector("#setHTML");
  const setHTMLUnsafeElement = document.querySelector("#setHTMLUnsafe");
  // Create and apply default sanitizer when we start
  let sanitizer = new Sanitizer({});
  applySanitizer(sanitizer);
```

The `applySanitizer()` logging method is shown below.
This gets the initial content of the "untrusted string" from the first text area, and parses it using the [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md) methods with the passed `sanitizer` argument into the respective text areas.
In each case the injected HTML is then read from the element with `innerHTML` and written back into the element as `innerText` (so that it is human readable).

The code then logs the current sanitizer configuration, which it obtains with [Sanitizer.get()](Web-API-Sanitizer-get--7efc9d097a.md).

```js
function applySanitizer(sanitizer) {
  // Get string to parse into element
  unsafeHTMLString = unmodifiedElement.innerText;

  // Sanitize string using safe method and then display as text
  setHTMLElement.setHTML(unsafeHTMLString, { sanitizer });
  setHTMLElement.innerText = setHTMLElement.innerHTML;

  // Sanitize string using unsafe method and then display as text
  setHTMLUnsafeElement.setHTMLUnsafe(unsafeHTMLString, { sanitizer });
  setHTMLUnsafeElement.innerText = setHTMLUnsafeElement.innerHTML;

  // Display sanitizer configuration
  const sanitizerConfig = sanitizer.get();
  log(JSON.stringify(sanitizerConfig, null, 2));
}
```

Next we get elements for each of the buttons and selection lists.

```js
const defaultSanitizerBtn = document.querySelector("#defaultSanitizerBtn");
const emptySanitizerBtn = document.querySelector("#emptySanitizerBtn");
const allowElementSelect = document.querySelector("#allowElementSelect");
const removeElementSelect = document.querySelector("#removeElementSelect");
const allowAttributeSelect = document.querySelector("#allowAttributeSelect");
const removeAttributeSelect = document.querySelector("#removeAttributeSelect");

const toggleCommentsBtn = document.querySelector("#toggleCommentsBtn");
const toggleDataAttributesBtn = document.querySelector(
  "#toggleDataAttributesBtn",
);
```

The handlers for the first two button create the default and empty sanitizer respectively.
The `applySanitizer()` method we showed before is used to run the sanitizer and update the logs.

```js
defaultSanitizerBtn.addEventListener("click", () => {
  sanitizer = new Sanitizer();
  applySanitizer(sanitizer);
});

emptySanitizerBtn.addEventListener("click", () => {
  sanitizer = new Sanitizer({});
  applySanitizer(sanitizer);
});
```

The handlers for the selection lists are shown next.
These call the associated sanitizer method on the current sanitizer whenever a new element or attribute is selected.
For example, the listener for the `allowElementSelect` calls [Sanitizer.allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md) to add the selected element to the allowed elements.
In each case, `applySanitizer()` logs the results using the current sanitizer.

```js
allowElementSelect.addEventListener("change", (event) => {
  if (event.target.value !== "") {
    sanitizer.allowElement(event.target.value);
    applySanitizer(sanitizer);
  }
});
removeElementSelect.addEventListener("change", (event) => {
  if (event.target.value !== "") {
    sanitizer.removeElement(event.target.value);
    applySanitizer(sanitizer);
  }
});
allowAttributeSelect.addEventListener("change", (event) => {
  if (event.target.value !== "") {
    sanitizer.allowAttribute(event.target.value);
    applySanitizer(sanitizer);
  }
});
removeAttributeSelect.addEventListener("change", (event) => {
  if (event.target.value !== "") {
    sanitizer.removeAttribute(event.target.value);
    applySanitizer(sanitizer);
  }
});
```

The handlers for the last two buttons are shown below.
These toggle the value of the `dataAttributesActive` and `commentsActive` variables and then use these values in [Sanitizer.setComments()](https://developer.mozilla.org/en-US/docs/Web/API/Sanitizer/setComments) and [Sanitizer.setDataAttributes()](Web-API-Sanitizer-setDataAttributes--73209e66e0.md)
Note that if the comments are initially disabled, the first press of the button may have no effect!

```js
let dataAttributesActive = true;
let commentsActive = true;

toggleCommentsBtn.addEventListener("click", () => {
  commentsActive = !commentsActive;
  sanitizer.setComments(commentsActive);
  applySanitizer(sanitizer);
});

toggleDataAttributesBtn.addEventListener("click", () => {
  dataAttributesActive = !dataAttributesActive;
  sanitizer.setDataAttributes(dataAttributesActive);
  applySanitizer(sanitizer);
});


} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
  // Provide fallback or alternative behavior
}
```

#### Results

The result is shown below.
Select the top buttons to set a new default or empty sanitizer, respectively.
You can then use the selection lists to add some elements and attributes to the respective sanitizer allow and remove lists, and the other buttons to toggle comments on and off.
The current sanitizer configuration is logged.
The text in the top text area is sanitized using the current sanitizer configuration and parsed with `setHTML()` and `setHTMLUnsafe()`.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API/Using_the_HTML_Sanitizer_API)

Note that adding elements and attributes to the allow lists removes them from the remove lists, and vice versa.
Also note that you can allow elements in sanitizer that will be injected with the unsafe methods, but not the safe methods.
