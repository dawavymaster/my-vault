---
title: 'MDN — Element: setHTMLUnsafe() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTMLUnsafe
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: f128279fa405857aeb659ec53e84df82cabac7403fb24228ce93712ffc7fba1d
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1498
---

# MDN — Element: setHTMLUnsafe() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: setHTML() method](Web-API-Element-setHTML--1c33afa742.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTMLUnsafe) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/sethtmlunsafe/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/sethtmlunsafe/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.setHTMLUnsafe`

## Reference text

> [!WARNING]
> This method parses its input as HTML, writing the result into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can mitigate this risk by always passing `TrustedHTML` objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

> [!NOTE]
> [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) should almost always be used instead of this method — on browsers where it is supported — as it always removes XSS-unsafe HTML entities.

The **`setHTMLUnsafe()`** method of the [Element](Web-API-Element--269bf6482f.md) interface is used to parse HTML input into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), optionally filtering out unwanted elements and attributes, and those that don't belong in the context, and then using it to replace the element's subtree in the DOM.

## Syntax

```js-nolint
setHTMLUnsafe(input)
setHTMLUnsafe(input, options)
```

### Parameters

- `input`
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or string defining HTML to be parsed.
- `options` *[optional]*
  - : An options object with the following optional parameters:
    - `sanitizer` *[optional]*
      - : A [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) object that defines what elements of the input will be allowed or removed.
        This can also be a string with the value `"default"`, which applies a `Sanitizer` with the (XSS-safe) [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).
        If not specified, no sanitizer is used.

        Note that if you're using the same configuration multiple times, it's expected to be more efficient to use a `Sanitizer` and modify it when you need to.

### Return value

None (`undefined`).

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : This is thrown if:
    - `input` is passed a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.
    - `options.sanitizer` is passed a:
      - [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that isn't [valid](Web-API-SanitizerConfig--81ae03d6b3.md).
        For example, a configuration that includes both "allowed" and "removed" configuration settings.
      - string that does not have the value `"default"`.
      - value that is not a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md), [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md), or string.

## Description

The **`setHTMLUnsafe()`** method is used to parse an HTML input into a [DocumentFragment](Web-API-DocumentFragment--bb1a5af191.md), optionally sanitizing it of unwanted elements and attributes, and discarding elements that the HTML specification doesn't allow in the target element (such as [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) inside a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md)).
The `DocumentFragment` is then used to replace the element's subtree in the DOM.

Unlike with [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md), [declarative shadow roots](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) in the input will be parsed into the DOM.
If the string of HTML defines more than one [declarative shadow root](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) in a particular shadow host then only the first [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md) is created — subsequent declarations are parsed as `<template>` elements within that shadow root.

`setHTMLUnsafe()` doesn't perform any sanitization by default.
If no sanitizer is passed as a parameter, all HTML entities in the input will be injected.
It is therefore potentially even less safe that [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md), which disables [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) execution when parsing.

### Security considerations

The suffix "Unsafe" in the method name indicates that it does not enforce removal of all XSS-unsafe HTML entities (unlike [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md)).
While it can do so if used with an appropriate sanitizer, it doesn't have to use an effective sanitizer, or any sanitizer at all!
The method is therefore a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, where potentially unsafe strings provided by a user are injected into the DOM without first being sanitized.

You should mitigate this risk by always passing [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup (such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and event handler attributes), before it is injected.

Using `TrustedHTML` makes it possible to audit and check that sanitization code is effective in just a few places, rather than scattered across all your injection sinks.
You should not have to pass a sanitizer to the method when using `TrustedHTML`.

If for any reason you can't use `TrustedHTML` (or even better, `setHTML()`) then the next safest option is to use `setHTMLUnsafe()` with the [default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).

### When should `setHTMLUnsafe()` be used?

`setHTMLUnsafe()` should almost never be used if [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) is available, because there are very few (if any) cases where user-provided HTML input should need to include XSS-unsafe elements.
Not only is `setHTML()` safe, but it avoids having to consider trusted types.

Using `setHTMLUnsafe()` might be appropriate if:

- You can't use `setHTML()` or trusted types (for whatever reason) and you want to have the safest possible filtering.
  In this case you might use `setHTMLUnsafe()` with the default [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) to filter all XSS-unsafe elements.
- You can't use `setHTML()` and the input might contain declarative shadow roots, so you can't use [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).
- You have an edge case where you have to allow HTML input that includes a known set of unsafe HTML entities.

  You can't use `setHTML()` in this case, because it strips all unsafe entities.
  You could use `setHTMLUnsafe()` without a sanitizer or `innerHTML`, but that would allow all unsafe entities.

  A better option here is to call `setHTMLUnsafe()` with a sanitizer that allows just those dangerous elements and attributes we actually need.
  While this is still unsafe, it is safer than allowing all of them.

For the last point, consider a situation where your code relies on being able to use unsafe `onclick` handlers.
The following code shows the effect of the different methods and sanitizers for this case.

```js
const target = document.querySelector("#target");

const input = "<img src=x onclick=alert('onclick') onerror=alert('onerror')>";

// Safe - removes all XSS-unsafe entities.
target.setHTML(input);

// Removes no event handler attributes
target.setHTMLUnsafe(input);
target.innerHTML = input;

// Safe - removes all XSS-unsafe entities.
const configSafe = new Sanitizer();
target.setHTMLUnsafe(input, { sanitizer: configSafe });

// Removes all XSS-unsafe entities except `onclick`
const configLessSafe = new Sanitizer();
config.allowAttribute("onclick");
target.setHTMLUnsafe(input, { sanitizer: configLessSafe });
```

## Examples

### setHTMLUnsafe() with Trusted Types

To mitigate the risk of XSS, we'll first create a `TrustedHTML` object from the string containing the HTML, and then pass that object to `setHTMLUnsafe()`.
Since trusted types are not yet supported on all browsers, we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) for transforming an input string into [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instances.
Commonly implementations of `createHTML()` use a library such as [DOMPurify](https://github.com/cure53/DOMPurify) to sanitize the input as shown below:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

Then we use this `policy` object to create a `TrustedHTML` object from the potentially unsafe input string:

```js
// The potentially malicious string
const untrustedString = "abc <script>alert(1)<" + "/script> def";
// Create a TrustedHTML instance using the policy
const trustedHTML = policy.createHTML(untrustedString);
```

Now that we have `trustedHTML`, the code below shows how you can use it with `setHTMLUnsafe()`.
The input has been through the transformation function, so we don't pass a sanitizer to the method.

```js
// Get the target Element with id "target"
const target = document.getElementById("target");

// setHTMLUnsafe() with no sanitizer
target.setHTMLUnsafe(trustedHTML);
```

### Using setHTMLUnsafe() without Trusted Types

This example demonstrates the case where we aren't using trusted types, so we'll be passing sanitizer arguments.

The code creates an untrusted string and shows a number of ways a sanitizer can be passed to the method.

```js
// The potentially malicious string
const untrustedString = "abc <script>alert(1)<" + "/script> def";

// Get the target Element with id "target"
const target = document.getElementById("target");

// Define custom Sanitizer and use in setHTMLUnsafe()
// This allows only elements: div, p, button, script
const sanitizer1 = new Sanitizer({
  elements: ["div", "p", "button", "script"],
});
target.setHTMLUnsafe(untrustedString, { sanitizer: sanitizer1 });

// Define custom SanitizerConfig within setHTMLUnsafe()
// Removes the <script> element but allows other potentially unsafe entities.
target.setHTMLUnsafe(untrustedString, {
  sanitizer: { removeElements: ["script"] },
});
```

### `setHTMLUnsafe()` live example

This example provides a "live" demonstration of the method when called with different sanitizers.
The code defines buttons that you can click to inject a string of HTML.
One button injects the HTML without sanitizing it at all, and the second uses a custom sanitizer that allows `<script>` elements but not other unsafe items.
The original string and injected HTML are logged so you can inspect the results in each case.

> [!NOTE]
> Because we want to show how the sanitizer argument is used, the following code injects a string rather than a trusted type.
> You should not do this in production code.

#### HTML

The HTML defines two [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md) elements for calling the method with different sanitizers, another button to reset the example, and a [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) element to inject the string into.

```html
<button id="buttonNoSanitizer" type="button">None</button>
<button id="buttonAllowScript" type="button">allowScript</button>

<button id="reload" type="button">Reload</button>
<div id="target">Original content of target element</div>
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

First we define the string to sanitize, which will be the same for all cases.
This contains the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element and the `onclick` handler, both of which are considered XSS-unsafe.
We also define the handler for the reload button.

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

const reload = document.querySelector("#reload");
reload.addEventListener("click", () => document.location.reload());
```

Next we define the click handler for the button that sets the HTML with no sanitizer.
Generally we would expect the method to drop elements in the string that aren't allowed in the context (such as table-specific elements in a `<div>` element), but otherwise match the input string.
In this case the strings should match.

```js
const buttonNoSanitizer = document.querySelector("#buttonNoSanitizer");
buttonNoSanitizer.addEventListener("click", () => {
  // Set unsafe HTML without specifying a sanitizer
  target.setHTMLUnsafe(unsanitizedString);

  // Log HTML before sanitization and after being injected
  logElement.textContent =
    "No sanitizer: string should be injected without filtering\n\n";
  log(`\nunsanitized: ${unsanitizedString}`);
  log(`\n\nsanitized: ${target.innerHTML}`);
});
```

The next click handler sets the target HTML using a custom sanitizer that allows only [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md), [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), and [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements.
Note that because we're using the `setHTMLUnsafe()` method, `<script>` are not removed!

```js
const allowScriptButton = document.querySelector("#buttonAllowScript");
allowScriptButton.addEventListener("click", () => {
  // Set the content of the element using a custom sanitizer
  const sanitizer1 = new Sanitizer({
    elements: ["div", "p", "script"],
  });
  target.setHTMLUnsafe(unsanitizedString, { sanitizer: sanitizer1 });

  // Log HTML before sanitization and after being injected
  logElement.textContent = "Sanitizer: {elements: ['div', 'p', 'script']}\n";
  log(`\nunsanitized: ${unsanitizedString}`);
  log(`\n\nsanitized: ${target.innerHTML}`);
});
```

```js hidden
} else {
  log("The HTML Sanitizer API is NOT supported in this browser.");
  // Provide fallback or alternative behavior
}
```

#### Results

Click the "None" and "allowScript" buttons to see the effects of no sanitizer and a custom sanitizer, respectively.

When you click the "None" button, you should see that the input and output match, as no sanitizer is applied.
When you click the "allowScript" button the `<script>` element is still present, but the `<button>` element is removed.
With this approach you can create safe HTML, but you aren't forced to.

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTMLUnsafe)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTMLUnsafe)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setHTMLUnsafe)

## See also

- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)
- [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md) and [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
