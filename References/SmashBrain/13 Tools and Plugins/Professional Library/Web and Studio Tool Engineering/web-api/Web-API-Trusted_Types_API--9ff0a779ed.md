---
title: MDN — Trusted Types API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 602976aad3ded6fb7cca34ad97690026a22813906e2b3c06e2f0fd9566bfc153
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2055
---

# MDN — Trusted Types API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMParser: parseFromString() method](Web-API-DOMParser-parseFromString--824d715fb4.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: insertAdjacentHTML() method](Web-API-Element-insertAdjacentHTML--f4d504e532.md) · [Element: outerHTML property](Web-API-Element-outerHTML--634aa33351.md) · [Element: setAttribute() method](Web-API-Element-setAttribute--94bc409c95.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trusted_types_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/trusted_types_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.trustedTypes`
- spec-urls: `https://w3c.github.io/trusted-types/dist/spec/`

## Reference text

[MDN DefaultAPISidebar — Trusted Types API](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)*[worker availability: see upstream page]*

The **Trusted Types API** gives web developers a way to ensure that input has been passed through a user-specified transformation function before being passed to an API that might execute that input. This can help to protect against client-side [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks. Most commonly the transformation function [sanitizes](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input.

## Concepts and usage

Client-side, or DOM-based, XSS attacks happen when data crafted by an attacker is passed to a browser API that executes that data as code. These APIs are known as [_injection sinks_](#injection_sink_interfaces).

The Trusted Types API distinguishes three sorts of injection sinks:

- **HTML sinks**: APIs that interpret their input as HTML, such as [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) or [document.write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write). These APIs could execute JavaScript if it is embedded in the HTML, for example in [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) tags or event handler attributes.
- **JavaScript sinks**: APIs that interpret their input as JavaScript, such as [eval()](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) or [HTMLScriptElement.text](Web-API-HTMLScriptElement-text--4af21fa022.md).
- **JavaScript URL sinks**: APIs that interpret their input as the URL of a script, such as [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md).

One of the main defenses against DOM-based XSS attacks is to ensure that input is made safe before being passed to an injection sink.

In the Trusted Types API, a developer defines a _policy object_, which contains methods that transform input bound for an injection sink so as to make it safe. The policy can define different methods for the different types of sink:

- For HTML sinks, the transformation function typically [sanitizes](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input, for example by using a library like [DOMPurify](https://github.com/cure53/DOMPurify).
- For JavaScript and JavaScript URL sinks, the policy may turn off the sinks entirely or allow certain predefined inputs (for example, specific URLs).

The Trusted Types API will then ensure that input is passed through the appropriate transformation function before being passed into the sink.

That is, the API enables you to define your policy in one place and then be assured that any data passed to an injection sink has been passed through the policy.

> [!NOTE]
>
> The Trusted Types API does _not_ itself supply a policy or any transformation functions: the developer defines their own policy, which contains the transformations that they wish to apply.

The API has two main parts:

- A JavaScript API enables a developer to sanitize data before passing it to an injection sink.
- Two [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md) directives enforce and control the usage of the JavaScript API.

### The Trusted Types JavaScript API

In the Trusted Types API:

- The `trustedTypes` global property, available in both [Window](https://developer.mozilla.org/en-US/docs/Web/API/Window/trustedTypes) and [Worker](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/trustedTypes) contexts, is used to create [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) objects.
- A [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy) object is used to create trusted type objects: it will do this by passing the data through a transformation function.
- Trusted type objects represent data that has been through the policy, and can therefore be safely passed to an injection sink. There are three sorts of trusted type, corresponding to the different sort of injection sink:
  - [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) is for passing to a sink that will render the data as HTML.
  - [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) is for passing to a sink that will execute the data as JavaScript.
  - [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL) is for passing to a sink that will parse the data as a URL to a script.

With this API, instead of passing a string to an injection sink like `innerHTML`, you use a `TrustedTypePolicy` to create a `TrustedHTML` object from the string, then pass that into the sink, and can be sure that the string has been passed through a transformation function.

For example, this code creates a `TrustedTypePolicy` that can create `TrustedHTML` objects by sanitizing the input strings with the [DOMPurify](https://github.com/cure53/DOMPurify) library:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

Next, you can use this `policy` object to create a `TrustedHTML` object, and pass that object into the injection sink:

```js
const userInput = "<p>I might be XSS</p>";
const element = document.querySelector("#container");

const trustedHTML = policy.createHTML(userInput);
element.innerHTML = trustedHTML;
```

### Using a CSP to enforce trusted types

The API described above enables you to sanitize data, but it doesn't ensure that your code never passes input directly to an injection sink: that is, it doesn't stop you passing a string into `innerHTML`.

In order to enforce that a trusted type must always be passed, you include the [MDN CSP — require-trusted-types-for](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API) directive in your [CSP](../web-http/Web-HTTP-Guides-CSP--5295cefa75.md).
With this directive set, passing strings into injection sinks will result in a `TypeError` exception:

```js example-bad
const userInput = "<p>I might be XSS</p>";
const element = document.querySelector("#container");

element.innerHTML = userInput; // Throws a TypeError
```

Additionally, the [MDN CSP — trusted-types](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API) CSP directive can be used to control which policies your code is allowed to create. When you create a policy using [trustedTypes.createPolicy()](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md), you pass a name for the policy. The `trusted-types` CSP directive lists acceptable policy names, so `createPolicy()` will throw an exception if it is passed a name which was not listed in `trusted-types`. This prevents some code in your web application from creating a policy that you were not expecting.

### The default policy

In the Trusted Types API, you can define a _default policy_. This helps you find any places in your code where you're still passing strings into injection sinks, so you can rewrite the code to create and pass trusted types instead.

If you create a policy named `"default"`, and your CSP enforces the use of trusted types, then any string argument passed into injection sinks will be automatically passed to this policy. For example, suppose we create a policy like this:

```js
trustedTypes.createPolicy("default", {
  createHTML(value) {
    console.log("Please refactor this code");
    return sanitize(value);
  },
});
```

With this policy, if your code assigns a string to `innerHTML`, the browser will call the policy's `createHTML()` method and assign its result to the sink:

```js
const userInput = "<p>I might be XSS</p>";
const element = document.querySelector("#container");

element.innerHTML = userInput;
// Logs "Please refactor this code"
// Assigns the result of sanitize(userInput)
```

If the default policy returned `null` or `undefined`, then the browser will throw a `TypeError` when assigning the result to the sink:

```js
trustedTypes.createPolicy("default", {
  createHTML(value) {
    console.log("Please refactor this code");
    return null;
  },
});

const userInput = "<p>I might be XSS</p>";
const element = document.querySelector("#container");

element.innerHTML = userInput;
// Logs "Please refactor this code"
// Throws a TypeError
```

> [!NOTE]
> It's recommended that you use the default policy only while you are transitioning from legacy code that passes input directly to injection sinks, to code that uses trusted types explicitly.

### Injection sink interfaces

This section provides a list of "direct" injection sink interfaces.

These are the API properties and methods which perform trusted type checks when they are evaluated.
They can be passed trusted types (`TrustedHTML`, `TrustedScript`, or `TrustedScriptURL`) as well as strings, and must be passed trusted types when trusted type enforcement is enabled and no default policy is defined.

#### TrustedHTML

- [Document.execCommand()](https://developer.mozilla.org/en-US/docs/Web/API/Document/execCommand) with a `commandName` of [`"insertHTML"`](https://developer.mozilla.org/en-US/docs/Web/API/Document/execCommand#inserthtml)
- [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
- [Document.write()](https://developer.mozilla.org/en-US/docs/Web/API/Document/write)
- [Document.writeln()](https://developer.mozilla.org/en-US/docs/Web/API/Document/writeln)
- [DOMParser.parseFromString()](Web-API-DOMParser-parseFromString--824d715fb4.md)
- [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md)
- [Element.insertAdjacentHTML](Web-API-Element-insertAdjacentHTML--f4d504e532.md)
- [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md)
- [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
- [HTMLIFrameElement.srcdoc](Web-API-HTMLIFrameElement-srcdoc--ee287cc05a.md)
- [Range.createContextualFragment()](Web-API-Range-createContextualFragment--d282686c9e.md)
- [ShadowRoot.innerHTML](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md)
- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)

#### TrustedScript

- [`AsyncFunction()` constructor](../web-javascript/Web-JavaScript-Reference-Global_Objects-AsyncFunction-AsyncFuncti--75a3a200b8.md)
- [`AsyncGeneratorFunction()` constructor](../web-javascript/Web-JavaScript-Reference-Global_Objects-AsyncGeneratorFunction-As--17a8eb46ed.md)
- [eval()](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md)
- [`Element.setAttribute()`](Web-API-Element-setAttribute--94bc409c95.md) (`value` argument)
- [`Element.setAttributeNS()`](Web-API-Element-setAttributeNS--e37f453f4a.md) (`value` argument)
- [`Function()` constructor](../web-javascript/Web-JavaScript-Reference-Global_Objects-Function-Function--dc5f8ea0ba.md)
- [`GeneratorFunction()` constructor](../web-javascript/Web-JavaScript-Reference-Global_Objects-GeneratorFunction-Generat--ceddd6e361.md)
- [HTMLScriptElement.innerText](Web-API-HTMLScriptElement-innerText--16a9ef99a9.md)
- [HTMLScriptElement.textContent](Web-API-HTMLScriptElement-textContent--b6ebcdd289.md)
- [HTMLScriptElement.text](Web-API-HTMLScriptElement-text--4af21fa022.md)
- [`window.setTimeout()`](Web-API-Window-setTimeout--cb825d9220.md) and [`WorkerGlobalScope.setTimeout()`](Web-API-WorkerGlobalScope-setTimeout--644197f5b3.md) (`code` argument)
- [`window.setInterval()`](Web-API-Window-setInterval--cb337cff91.md) and [`WorkerGlobalScope.setInterval()`](Web-API-WorkerGlobalScope-setInterval--7c97564419.md) (`code` argument)

#### TrustedScriptURL

- [HTMLScriptElement.src](Web-API-HTMLScriptElement-src--99b43d4259.md)
- [ServiceWorkerContainer.register()](Web-API-ServiceWorkerContainer-register--621eccdc62.md)
- [SvgAnimatedString.baseVal](Web-API-SVGAnimatedString-baseVal--7d60577cb0.md)
- [WorkerGlobalScope.importScripts()](Web-API-WorkerGlobalScope-importScripts--a3babe0af0.md)
- `url` argument to [`Worker()` constructor](Web-API-Worker-Worker--4ec6c69720.md)
- `url` argument to [`SharedWorker()` constructor](Web-API-SharedWorker-SharedWorker--4e7c36e918.md)

### Indirect injection sinks

_Indirect injection sinks_ are sinks where untrusted strings are injected into the DOM via an intermediate mechanism that doesn't accept or enforce trusted types.
These differ from the "direct" [Injection sink interfaces](#injection_sink_interfaces) listed in the previous section, which run trusted type checks on injected strings when they are called.

For example, the following code sets script element source indirectly.
First a text node is created using a string provided by a user, and then a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) element is constructed and the text node is appended as a child element.
Next the script element is added to the document as a child of the [body](../web-html/Web-HTML-Reference-Elements-body--4ad1ad4015.md) element — at this point scripts defined in the original string may be executed.

```js
// Create a text node
const untrustedString =
  "console.log('A potentially malicious script from an untrusted source!');";
const textNode = document.createTextNode(untrustedString);

// Create a script element and append the text node
const script = document.createElement("script");
script.appendChild(textNode);

// Add the script into the document, where it can run
document.body.appendChild(script);
```

When the text node is created there is no reason for the browser to assume it is intended to be used as a trusted type source, so trusted types are serialized to string, and are not enforced.

Instead, browsers run the checks when the script element becomes executable — i.e., in this example, when `document.body.appendChild(script)` is called to add the script element to the document.

The browser will first check if the string used as the script content is trusted.
Any operation that allows the text source of a [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) to be modified without explicitly setting a [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript) makes it untrusted.
The [Node.appendChild()](Web-API-Node-appendChild--4f942c0924.md) method used above is just one example (a number of others are listed in the WPT Live tests at <https://wpt.live/trusted-types/script-enforcement-001.html>).

If the string is not trusted and trusted types are enforced, the browser will attempt to obtain a `TrustedScript` from a [default policy](#the_default_policy) to use for source instead.
If a default policy is not defined, or does not return a `TrustedScript`, the operation will throw an exception.

### Trusted Types tinyfill

The _Trusted Types tinyfill_ helps you work with browsers that don't support the Trusted Types API itself.

The tinyfill is just this:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

That is, it provides an implementation of `trustedTypes.createPolicy()` which just returns the [`policyOptions`](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md) object it was passed. The `policyOptions` object defines sanitization functions for data, and these functions are expected to return strings.

With this tinyfill in place, suppose we create a policy:

```js
const policy = trustedTypes.createPolicy("my-policy", {
  createHTML: (input) => DOMPurify.sanitize(input),
});
```

In browsers that support trusted types, this will return a `TrustedTypePolicy`, which will create a `TrustedHTML` object when we call `policy.createHTML()`. The `TrustedHTML` object can then be passed to an injection sink, and we can enforce that the sink received a trusted type, rather than a string.

In browsers that don't support trusted types, this code will return an object with a `createHTML()` function that sanitizes its input and returns it as a string. The sanitized string can then be passed to an injection sink.

```js
const userInput = "I might be XSS";
const element = document.querySelector("#container");

const trustedHTML = policy.createHTML(userInput);
// In supporting browsers, trustedHTML is a TrustedHTML object.
// In non-supporting browsers, trustedHTML is a string.

element.innerHTML = trustedHTML;
// In supporting browsers, this will throw if trustedHTML
// is not a TrustedHTML object.
```

Either way, the injection sink gets sanitized data, and because we could enforce the use of the policy in the supporting browser, we know that this code path goes through the sanitization function in the non-supporting browser, too.

This means that, as long as you have tested your code on a supporting browser with the `require-trusted-types-for` CSP directive, then the tinyfill is enough to give the same protection even in browsers which don't support the Trusted Types API.

This is because the enforcement forces you to refactor your code to ensure that all data is passed through the Trusted Types API (and therefore has been through a sanitization function) before being passed to an injection sink.
If you then run the refactored code in a different browser without enforcement, it will still go through the same code paths, and give you the same protection.

## Interfaces

- [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md)
  - : Represents a string to insert into an injection sink that will render it as HTML.
- [TrustedScript](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScript)
  - : Represents a string to insert into an injection sink that could lead to the script being executed.
- [TrustedScriptURL](https://developer.mozilla.org/en-US/docs/Web/API/TrustedScriptURL)
  - : Represents a string to insert into an injection sink that will parse it as a URL of an external script resource.
- [TrustedTypePolicy](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy)
  - : Defines the functions used to create the above Trusted Type objects.
- [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md)
  - : Creates policies and verifies that Trusted Type object instances were created via one of the policies.

### Extensions to other interfaces

- [Window.trustedTypes](https://developer.mozilla.org/en-US/docs/Web/API/Window/trustedTypes)
  - : Returns the [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) object associated with the global object in the main thread.
    This is the entry point for using the API in the Window thread.
- [WorkerGlobalScope.trustedTypes](https://developer.mozilla.org/en-US/docs/Web/API/WorkerGlobalScope/trustedTypes).
  - : Returns the [TrustedTypePolicyFactory](Web-API-TrustedTypePolicyFactory--67be3cbe1c.md) object associated with the global object in a worker.

### Extensions to HTTP

#### `Content-Security-Policy` directives

- [MDN CSP — require-trusted-types-for](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)
  - : Enforces that Trusted Types are passed to DOM XSS [injection sinks](#concepts_and_usage).
- [MDN CSP — trusted-types](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)
  - : Used to specify an allowlist of Trusted Types policy names.

#### `Content-Security-Policy` keywords

- [`trusted-types-eval`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy--a4b614c317.md)
  - : Allows [`eval()`](../web-javascript/Web-JavaScript-Reference-Global_Objects-eval--2a9d8e933d.md) and similar functions to be used but only when Trusted Types are supported and enforced.

## Examples

In the below example we create a policy that will create [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects using [TrustedTypePolicyFactory.createPolicy()](Web-API-TrustedTypePolicyFactory-createPolicy--8abdbfdc78.md). We can then use [TrustedTypePolicy.createHTML()](https://developer.mozilla.org/en-US/docs/Web/API/TrustedTypePolicy/createHTML) to create a sanitized HTML string to be inserted into the document.

The sanitized value can then be used with [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) to ensure that no new HTML elements can be injected.

```html
<div id="myDiv"></div>
```

```js
const escapeHTMLPolicy = trustedTypes.createPolicy("myEscapePolicy", {
  createHTML: (string) =>
    string
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&apos;"),
});

let el = document.getElementById("myDiv");
const escaped = escapeHTMLPolicy.createHTML("<img src=x onerror=alert(1)>");
console.log(escaped instanceof TrustedHTML); // true
el.innerHTML = escaped;
```

Read more about this example, and discover other ways to sanitize input in the article [Prevent DOM-based cross-site scripting vulnerabilities with Trusted Types](https://web.dev/articles/trusted-types).

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Trusted_Types_API)

## See also

- [Prevent DOM-based cross-site scripting vulnerabilities with Trusted Types](https://web.dev/articles/trusted-types)
