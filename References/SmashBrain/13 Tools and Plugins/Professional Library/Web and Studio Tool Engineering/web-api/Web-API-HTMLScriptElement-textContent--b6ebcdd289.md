---
title: 'MDN — HTMLScriptElement: textContent property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/textContent
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 914726cfee347618ce5d23d8efe39e4446f00225111687b3bbbb943647f096e9
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 656
---

# MDN — HTMLScriptElement: textContent property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) · [HTMLScriptElement: innerText property](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md) · [HTMLScriptElement: src property](Web-API-HTMLScriptElement-src--99b43d4259.md) · [HTMLScriptElement: text property](Web-API-HTMLScriptElement-text--4af21fa022.md) · [Node: textContent property](Web-API-Node-textContent--bc984df7ef.md) · [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/textContent) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/textcontent/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlscriptelement/textcontent/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HTMLScriptElement.textContent`

## Reference text

> [!WARNING]
> This property represents the text content of a script element, which may be executable depending on the script type.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks.
>
> You can mitigate this risk by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md).
> See [Security considerations](#security_considerations) for more information.

The **`textContent`** property of the [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface represents the inline text content of the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.
It behaves in the same way as the [text](Web-API-HTMLScriptElement-text--4af21fa022.md) and [innerText](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md) properties.

## Value

Getting the property returns a string containing the script's text.

Setting the property accepts either a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) object or a string.

### Exceptions

- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The **`textContent`** property of the [HTMLScriptElement](Web-API-HTMLScriptElement--17974507d7.md) interface represents the text content inside the [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element.

For an executable script (that is, a script whose [type](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/type) indicates that it is a module or classic script), this text is inline executable code.
For other types it might represent an import map, speculation rules, or some other kind of data block.

Note that if the [src](Web-API-HTMLScriptElement-src--99b43d4259.md) property is set the content of the `textContent` property is ignored.

The `textContent` property is also defined on [Node](Web-API-Node-textContent--bc984df7ef.md) and can hence be used with other nodes (and elements).
When used with other elements it does not expect or enforce the assignment of a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript).

### Security considerations

The `textContent` property — and identical `text` and `innerText` properties — are a possible vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, where potentially unsafe strings provided by a user are executed.
For example, the following example assumes the `scriptElement` is an executable `<script>` element, and that `untrustedCode` was provided by a user:

```js
const untrustedCode = "alert('Potentially evil code!');";
scriptElement.textContent = untrustedCode; // shows the alert
```

You can mitigate these issues by always assigning [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) or reject the text before it is injected.

The behavior of the transformation function will depend on the specific use case that requires a user-provided script.
If possible you should lock the allowed scripts to exactly the code that you trust to run.
If that is not possible, you might allow or block the use of certain functions within the provided string.

## Examples

### Using TrustedScript

To mitigate the risk of XSS, we should always assign `TrustedScript` instances to the `textContent` property.

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we create a [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) that defines a [createScript()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createScript) method for transforming input strings into [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) instances.
For the purpose of this example we'll allow just exactly the script that we need.

```js
const policy = trustedTypes.createPolicy("inline-script-policy", {
  createScript(input) {
    // Here specify what scripts are safe to allow
    if (input === "const num = 10;\nconsole.log(num)") {
      return input; // allow this exact script
    }
    throw new TypeError(`Untrusted script blocked: ${input}`);
  },
});
```

Next we'll create the script element to which we will assign the value and get a handle to the element.

```html
<script id="el"></script>
```

```js
// Get the script element we're injecting the code into
const el = document.getElementById("el");
```

Then we use the `policy` object to create a `trustedScript` object from the potentially unsafe input string, and assign the result to the element:

```js
// The potentially malicious string
const untrustedScriptOne = "const num = 10;\nconsole.log(num)";

// Create a TrustedScript instance using the policy
const trustedScript = policy.createScript(untrustedScriptOne);

// Inject the TrustedScript (which contains a trusted string)
el.textContent = trustedScript;
```

### Comparing `textContent`, `text` and `innerText`

This example demonstrates that assigning a script to each of the text properties, such as `textContent`, results in the same value being read from all of the text properties.

Note that in this case we're not using the policy to create trusted scripts (for brevity we'll assume that the provided strings are trusted).

```js
// Set the textContent property
el.textContent = "console.log(10);";

console.log(`textContent: ${el.textContent}`);
// "textContent: console.log(10);"

console.log(`text: ${el.text}`);
// "text: console.log(10);"

console.log(`innerText: ${el.innerText}`);
// "innerText: console.log(10);"

// Set the text property
el.text = "const num = 10;\nconsole.log(num)";

console.log(`textContent: ${el.textContent}`);
// textContent: const num = 10; console.log(num)"

console.log(`text: ${el.text}`);
// "text: const num = 10; console.log(num)"

console.log(`innerText: ${el.innerText}`);
// "innerText: const num = 10; console.log(num)"

// Set the innerText property
el.innerText = "const num = 10;alert('Help')";

console.log(`textContent: ${el.textContent}`);
// textContent: const num = 10;alert('Help')"

console.log(`text: ${el.text}`);
// "text: const num = 10;alert('Help')"

console.log(`innerText: ${el.innerText}`);
// "innerText: const num = 10;alert('Help')"
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/textContent)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLScriptElement/textContent)

## See also

- [text](Web-API-HTMLScriptElement-text--4af21fa022.md)
- [innerText](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md)
