---
title: 'MDN — Element: insertAdjacentHTML() method'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d64a7b7b241ddbd48d12758a90c778d2b9cc5a536ec9a16e6b959921317d12a3
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 753
---

# MDN — Element: insertAdjacentHTML() method

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMException](Web-API-DOMException--e2b088cb9e.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: insertAdjacentElement() method](Web-API-Element-insertAdjacentElement--778247ff7c.md) · [Element: insertAdjacentText() method](Web-API-Element-insertAdjacentText--500732497b.md) · [HTMLTemplateElement: content property](Web-API-HTMLTemplateElement-content--d461203e1c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/insertadjacenthtml/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/element/insertadjacenthtml/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-method`
- browser-compat: `api.Element.insertAdjacentHTML`

## Reference text

> [!WARNING]
> This method parses its input as HTML or XML, writing the result into the DOM.
> APIs like this are known as [injection sinks](Web-API-Trusted_Types_API--9ff0a779ed.md), and are potentially a vector for [cross-site scripting (XSS)](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) attacks, if the input originally came from an attacker.
>
> You can reduce the risk by assigning [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforcing trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
> This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup, such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and event handler attributes.

The **`insertAdjacentHTML()`** method of the [Element](Web-API-Element--269bf6482f.md) interface parses the specified input as HTML or XML and inserts the resulting nodes into the DOM tree at a specified position.

## Syntax

```js-nolint
insertAdjacentHTML(position, input)
```

### Parameters

- `position`
  - : A string representing the position relative to the element. Must be one of the following strings:
    - `"beforebegin"`
      - : Before the element. Only valid if the element is in the DOM tree and has a parent element.
    - `"afterbegin"`
      - : Just inside the element, before its first child.
    - `"beforeend"`
      - : Just inside the element, after its last child.
    - `"afterend"`
      - : After the element. Only valid if the element is in the DOM tree and has a parent element.
- `input`
  - : A [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) instance or string defining the HTML or XML to be parsed.

### Return value

None ([undefined](../web-javascript/Web-JavaScript-Reference-Global_Objects-undefined--f64f22dd9c.md)).

### Exceptions

This method may raise a [DOMException](Web-API-DOMException--e2b088cb9e.md) of one of the following types:

- `NoModificationAllowedError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if `position` is `"beforebegin"` or `"afterend"` and the element either does not have a parent or its parent is the `Document` object.
- `SyntaxError` [DOMException](Web-API-DOMException--e2b088cb9e.md)
  - : Thrown if:
    - `position` is not one of the four listed values.
    - The input is XML that is not well-formed.
- [TypeError](../web-javascript/Web-JavaScript-Reference-Global_Objects-TypeError--6d994e6ace.md)
  - : Thrown if the property is set to a string when [Trusted Types](Web-API-Trusted_Types_API--9ff0a779ed.md) are [enforced by a CSP](Web-API-Trusted_Types_API--9ff0a779ed.md) and no default policy is defined.

## Description

The `insertAdjacentHTML()` method does not reparse the element it is being used on, and thus it does not corrupt the existing elements inside that element. This avoids the extra step of serialization, making it much faster than direct [innerHTML](Web-API-Element-innerHTML--b180a10802.md) manipulation.

Where `<p>` is the element, we can visualize the possible positions for the inserted content "foo" as follows:

```html
<!-- beforebegin -->
<p>
  <!-- afterbegin -->
  foo
  <!-- beforeend -->
</p>
<!-- afterend -->
```

The method does not include any special handling for [template](../web-html/Web-HTML-Reference-Elements-template--d459404402.md) elements.
In most cases developers should use `insertAdjacentHTML()` on the template's [content](Web-API-HTMLTemplateElement-content--d461203e1c.md) property instead of directly manipulating the child nodes of a template element.

### Security considerations

The method does not perform any sanitization to remove XSS-unsafe elements such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), or event handler content attributes.

When inserting HTML into a page using `insertAdjacentHTML()`, you should pass [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects instead of strings, and [enforce trusted types](Web-API-Trusted_Types_API--9ff0a779ed.md) using the [`require-trusted-types-for`](../web-http/Web-HTTP-Reference-Headers-Content-Security-Policy-require-truste--fc23fc9aef.md) CSP directive.
This ensures that the input is passed through a transformation function, which has the chance to [sanitize](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) the input to remove potentially dangerous markup before it is injected.

The [Element.insertAdjacentText()](Web-API-Element-insertAdjacentText--500732497b.md) method or [Node.textContent](Web-API-Node-textContent--bc984df7ef.md) should be used when you know that the user-provided content should be plain text.
This inserts the input as raw text instead of parsing it as HTML.

## Examples

### Inserting HTML

This example demonstrates the four insertion positions.
All inserted text is bold, while text inserted inside the element is further styled as red monotype (code).

#### HTML

```html
<select id="position">
  <option>beforebegin</option>
  <option>afterbegin</option>
  <option>beforeend</option>
  <option>afterend</option>
</select>

<button id="insert">Insert HTML</button>
<button id="reset">Reset</button>

<p>
  Some text, with a <code id="subject">code-formatted element</code> inside it.
</p>
```

#### CSS

```css
code {
  color: red;
}
```

#### JavaScript

Trusted types are not yet supported on all browsers, so first we define the [trusted types tinyfill](Web-API-Trusted_Types_API--9ff0a779ed.md).
This acts as a transparent replacement for the Trusted Types JavaScript API:

```js
if (typeof trustedTypes === "undefined")
  trustedTypes = { createPolicy: (n, rules) => rules };
```

Next we define a policy named `some-content-policy` to create [TrustedHTML](Web-API-TrustedHTML--01fbf117c1.md) objects from the input (we should also enforce the `some-content-policy` using CSP).
The code implements no-op policy in order to allow this example to work without a third-party dependency.
Your own application code should use a third-party library such as the "DOMPurify" library to return sanitized content from the untrusted input.

```js
const policy = trustedTypes.createPolicy("some-content-policy", {
  createHTML(input) {
    return input; // Do not do this in your own code!
    // Instead do something like:
    // return DOMPurify.sanitize(input);
  },
});

const unsafeText = "<strong>inserted text</strong>";
const trustedHTML = policy.createHTML(unsafeText);
```

The remaining code inserts the trusted HTML at the selected position relative to the element with id `subject`.

```js
const insert = document.querySelector("#insert");
insert.addEventListener("click", () => {
  const subject = document.querySelector("#subject");
  const positionSelect = document.querySelector("#position");
  subject.insertAdjacentHTML(positionSelect.value, trustedHTML);
});

const reset = document.querySelector("#reset");
reset.addEventListener("click", () => {
  document.location.reload();
});
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Element/insertAdjacentHTML)

## See also

- [Element.insertAdjacentElement()](Web-API-Element-insertAdjacentElement--778247ff7c.md)
- [Element.insertAdjacentText()](Web-API-Element-insertAdjacentText--500732497b.md)
- [XMLSerializer](Web-API-XMLSerializer--bed5291999.md): Serialize a DOM tree into an XML string
- [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md)
