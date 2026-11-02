---
title: 'MDN — Element: setAttribute() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttribute
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: e04a93e8b97283e35c47b4c942f4267cad48251ac8faa00169f60f540e2d6f83
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1190
---

# MDN — Element: setAttribute() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Attr](Web-API-Attr--cccf5b5864.md) · [Attr: localName property](Web-API-Attr-localName--6fdd4bb29d.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: getAttribute() method](Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: toggleAttribute() method](Web-API-Element-toggleAttribute--94266d15b0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttribute) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattribute/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/setattribute/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.setAttribute`

## Reference text

> [!WARNING]
> This method can take attribute values that are parsed as HTML, a script, or as a script URL, depending on the attribute.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the value originally came from an attacker.
>
> You can mitigate this risk by always passing the appropriate trusted type object ([TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md), [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript), or [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL)) instead of strings for those attributes that require them, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`setAttribute()`** method of the [Element](Web-API-Element--269bf6482f.md) interface sets the value of an attribute on the specified element.
If the attribute already exists, the value is updated; otherwise a new attribute is added with the specified name and value.

If you need to work with the [Attr](Web-API-Attr--cccf5b5864.md) node (such as cloning from another element) before adding it, you can use the [setAttributeNode()](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttributeNode) method instead.

## Syntax

```js-nolint
setAttribute(qualifiedName, value)
```

### Parameters

- `qualifiedName`
  - : A string containing the qualified name of the attribute whose value is to be set.
    The attribute name is automatically converted to all lower-case when `setAttribute()` is called on an HTML element in an HTML document.

    The format of the qualified name is `prefix:localName` or `localName`, where the parts are defined as:
    - `prefix` *[optional]*
      - : A "short alias" for the namespace, as returned by the [prefix](https://developer.mozilla.org/en-US/docs/Web/API/Attr/prefix) property.
    - `localName`
      - : The local name of the attribute, as returned by the [localName](Web-API-Attr-localName--6fdd4bb29d.md) property.

- `value`
  - : A trusted type or string containing the value to assign to the attribute.

    Trusted type instances must be passed for the following attributes when trusted types are enforced:
    - Event handler content attributes, such as `onclick` and `onload`, require a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript).
    - [HTMLIFrameElement.srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) require a [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance.
    - [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md) require a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance.
    - [SVGScriptElement.href](Web-API-SVGScriptElement-href--d4ebeff237.md) require a [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) instance.

    Trusted types are not enforced for other attributes, so a string or any trusted type may be passed.

    A specified non-string value specified is converted automatically into a string.

    Boolean attributes are considered to be `true` if they're present on the element at all.
    You should set `value` to the empty string (`""`) or the attribute's name, with no leading or trailing whitespace.
    See the [example](#examples) below for a practical demonstration.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

- `InvalidCharacterError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if either the [`prefix`](#prefix) or [`localName`](#localname) is not valid:
    - The `prefix` must have at least one character, and cannot contain ASCII whitespace, `NULL`, `/`, or `>` (U+0000, U+002F, or U+003E, respectively).
    - The `localName` must have at least one character, and may not contain ASCII whitespace, `NULL`, `/`, `=` or `>` (U+0000, U+002F, U+003D, or U+003E, respectively).

    > [!NOTE]
    > Earlier versions of the specification were more restrictive, requiring that the `qualifiedName` be a valid [XML name](https://www.w3.org/TR/xml/#dt-name).

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if [`value`](#value) is passed a string instead of a trusted type object (for those attributes that require them) when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

**`setAttribute()`** sets the value of an attribute on the specified element.
If the attribute already exists, the value is updated; otherwise a new attribute is added with the specified name and value.

To set the value of a Boolean attribute, such as `disabled`, you can specify any value.
It doesn't matter what value you use; if the attribute is present, its value is considered to be `true`.
By convention we enable boolean attributes by setting their value to either the name of the attribute or the empty string (`""`).
The absence of a boolean attribute means its value is `false`; you must call [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute) to "undo" the effect of enabling a boolean attribute

To get the current value of an attribute, use [getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md); to remove an attribute, call [removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute).

### Security considerations

[Some attributes](#value) can be used as a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, where potentially unsafe strings provided by a user are injected into the DOM without first being sanitized, or scripts are run that might contain malicious code.

For example, the following code shows how a potentially untrusted string provided by a user would be executed when the button is pressed.

```js
const button = document.querySelector("button");
const potentiallyUnsafeString = "alert(1)";
button.setAttribute("onclick", potentiallyUnsafeString);
```

You might similarly inject untrusted HTML into the DOM by setting the [HTMLIFrameElement.srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) attribute, or by supplying an untrusted URL to the [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md) or [SVGScriptElement.href](Web-API-SVGScriptElement-href--d4ebeff237.md) attributes.

You can mitigate these issues by always assigning the appropriate trusted type object ([TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md), [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript), or [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL)) for each property instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function which might, for example, remove potentially dangerous markup from HTML before it is injected.

## Examples

### Setting safe attributes

This example uses `setAttribute()` to set the `name` and `disabled` attributes on a [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md).
These attributes are both XSS-safe.
Since their values are not executed or parsed as HTML into the DOM, we don't need to pass trusted types.

#### HTML

```html
<div>
  <button id="reset" type="button">Reset</button>
  <button id="toggle_disabled">Toggle</button>
</div>
<button id="hello_button">Some Text</button>
```

```css hidden
button {
  height: 30px;
  width: 100px;
  margin: 1em;
}
```

#### JavaScript

First we get the button element and set its `name` attribute to "helloButton" using `setAttribute()`.
To demonstrate that the attribute name did change, we then get the attribute text and display it on the button.

```js
const helloButton = document.querySelector("#hello_button");
helloButton.setAttribute("name", "helloButton");

// Set button text to name to show the attribute changed
helloButton.innerText = helloButton.getAttribute("name");
```

This code is for the reset button.
It simply reloads the frame.

```js
const reloadButton = document.querySelector("#reset");
reloadButton.addEventListener("click", () => document.location.reload());
```

Next we show how to set and reset a boolean attribute.
When the toggle button is clicked we check if the boolean `disabled` property is defined (this property reflects the `disabled` attribute, and is `true` if the button is disabled and `false` otherwise).
If the button is disabled we call [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute) to remove the attribute, which in turn enables the button.
If the button is enabled, we disable the button by setting the `disabled` attribute to `"disabled"`.

```js
const toggleDisabledButton = document.querySelector("#toggle_disabled");

toggleDisabledButton.addEventListener("click", () => {
  if (helloButton.disabled) {
    // Button is disabled. Enable by removing attribute
    helloButton.removeAttribute("disabled");
  } else {
    // Button enabled. Disable by setting value to anything
    // (normally "" or "disabled")
    helloButton.setAttribute("disabled", "disabled");
  }
});
```

#### Results

The running example is shown below.
You can see that the bottom button text is "helloButton", as we've set the name property and then it used it to set the button text.
You can press the "Toggle" button to disable and enable the "helloButton".

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttribute)

### Setting unsafe attributes

In this example we'll show how you might mitigate the risks of calling `setAttribute()` to set the [srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md) attribute on an [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md).
This attribute sets the source HTML of a frame, and can hence inject potentially untrusted or unsafe code into the DOM.

The approach would be similar for setting [src](Web-API-HTMLScriptElement-src--99b43d4259.md) on HTML script elements, [href](Web-API-SVGScriptElement-href--d4ebeff237.md) on SVG script elements, and the `onXxxx` event handler attributes: the main difference is that you pass them different trusted type objects.

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) for transforming an input string into [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instances.
Commonly, implementations of `createHTML()` use a library such as [DOMPurify](https://github.com/cure53/DOMPurify) to sanitize the input, as shown below:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

Then we use this `policy` object to create a `TrustedHTML` object from the potentially unsafe input string, and assign the result to the element:

```js
// The potentially malicious string
const untrustedString = "<p>I might be XSS</p><img src='x' onerror='alert(1)'>";

// Create a TrustedHTML instance using the policy
const trustedHTML = policy.createHTML(untrustedString);

// Inject the TrustedHTML (which contains a trusted string)
const iframeElement = document.querySelector("#an_iframe");
iframeElement.setAttribute("srcdoc", trustedHTML);
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttribute)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/setAttribute)

## See also

- [Element.hasAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/hasAttribute)
- [Element.getAttribute()](Web-API-Element-getAttribute--fb77ab1e84.md)
- [Element.removeAttribute()](https://developer.mozilla.org/en-US/docs/Web/API/Element/removeAttribute)
- [Element.toggleAttribute()](Web-API-Element-toggleAttribute--94266d15b0.md)
