---
title: MDN — MathMLAnchorElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 817e0f8cf02505fb0127232b0c90aaabe277cfba6fba968f0d8f856fc89d679e
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 550
upstream_status:
- experimental
---

# MDN — MathMLAnchorElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [MathMLAnchorElement: href property](Web-API-MathMLAnchorElement-href--b77e976a32.md) · [MathMLAnchorElement: hreflang property](Web-API-MathMLAnchorElement-hreflang--1c88f31e7e.md) · [MathMLAnchorElement: origin property](Web-API-MathMLAnchorElement-origin--48b8772734.md) · [MathMLAnchorElement: search property](Web-API-MathMLAnchorElement-search--4dde3ec53d.md) · [MathMLElement](Web-API-MathMLElement--ec053b97fe.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/mathmlanchorelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.MathMLAnchorElement`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement)

The **`MathMLAnchorElement`** interface represents MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) (hyperlink) elements and provides properties for getting and setting various features of such elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement)

## Instance properties

_Inherits properties from its parent, [MathMLElement](Web-API-MathMLElement--ec053b97fe.md)._

- [MathMLAnchorElement.download](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/download) *[experimental]* [Upstream template: non-standard_inline]
  - : A string indicating that the linked resource is intended to be downloaded rather than displayed in the browser.
- [MathMLAnchorElement.hash](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hash) *[experimental]*
  - : A string representing the fragment identifier, including the leading hash mark (`#`), if any, in the referenced URL.
- [MathMLAnchorElement.host](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/host) *[experimental]*
  - : A string representing the hostname and port (if it's not the default port) in the referenced URL.
- [MathMLAnchorElement.hostname](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/hostname) *[experimental]*
  - : A string representing the hostname in the referenced URL.
- [MathMLAnchorElement.href](Web-API-MathMLAnchorElement-href--b77e976a32.md) *[experimental]*
  - : A string that is the result of parsing the element's [`href`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) attribute relative to the document, containing a valid URL of a linked resource.
- [MathMLAnchorElement.hreflang](Web-API-MathMLAnchorElement-hreflang--1c88f31e7e.md) *[experimental]*
  - : A string that reflects the element's [`hreflang`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) attribute, indicating the language of the linked resource.
- [MathMLAnchorElement.origin](Web-API-MathMLAnchorElement-origin--48b8772734.md) *[read-only]* *[experimental]*
  - : Returns a string containing the origin of the URL, that is its scheme, its domain and its port.
- [MathMLAnchorElement.password](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/password) *[experimental]*
  - : A string containing the password specified before the domain name.
- [MathMLAnchorElement.pathname](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/pathname) *[experimental]*
  - : A string containing an initial `/` followed by the path of the URL, not including the query string or fragment.
- [MathMLAnchorElement.ping](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/ping) *[experimental]* [Upstream template: non-standard_inline]
  - : A space-separated list of URLs. When the link is followed, the browser will send [POST](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) requests with the body `PING` to the URLs.
- [MathMLAnchorElement.port](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/port) *[experimental]*
  - : A string representing the port component, if any, of the referenced URL.
- [MathMLAnchorElement.protocol](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/protocol) *[experimental]*
  - : A string representing the protocol component, including trailing colon (`:`), of the referenced URL.
- [MathMLAnchorElement.referrerPolicy](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/referrerPolicy) *[experimental]* [Upstream template: non-standard_inline]
  - : A string defining how much of the [referrer](../web-http/Web-HTTP-Reference-Headers-Referer--03accde115.md) to send when following the link, and under what circumstances.
- [MathMLAnchorElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/rel) *[experimental]* [Upstream template: non-standard_inline]
  - : A space-separated list of link types indicating the relationship between the resource represented by the link and the current document.
- [MathMLAnchorElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/relList) *[read-only]* *[experimental]* [Upstream template: non-standard_inline]
  - : A live [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) object containing the set of link types indicating the relationship between the resource represented by the link and the current document.
- [MathMLAnchorElement.search](Web-API-MathMLAnchorElement-search--4dde3ec53d.md) *[experimental]*
  - : A string representing the search element, including leading question mark (`?`), if any, of the referenced URL.
- [MathMLAnchorElement.target](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/target) *[experimental]*
  - : A string that reflects the element's [`target`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) attribute, indicating where to display the linked resource.
- [MathMLAnchorElement.type](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/type) *[experimental]*
  - : A string that reflects the element's [`type`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) attribute, indicating the MIME type of the linked resource.
- [MathMLAnchorElement.username](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement/username) *[experimental]*
  - : A string containing the username specified before the domain name.

## Examples

### Basic usage

This example marks up the [Gamma function](https://en.wikipedia.org/wiki/Gamma_function) in MathML. It demonstrates how to access MathML `<a>` properties in JavaScript via the `MathMLAnchorElement` interface.

#### MathML

The example includes several `<a>` elements. The first one is an `example.com` link that includes several link and URL features that we can target with JavaScript. We also include a [ul](../web-html/Web-HTML-Reference-Elements-ul--e22f246f51.md) element to output property values to.

```html live-sample___mathmlanchorelement
<math display="block" xmlns="http://www.w3.org/1998/Math/MathML"
  ><semantics
    ><mrow
      ><a
        href="https://uname:pwd@example.com:8000/subsection?q=123#fragment"
        target="_blank"
        hreflang="en"
        type="text/html"
        ><mrow
          ><mi mathvariant="normal">Γ</mi><mo stretchy="false">(</mo><mi>t</mi
          ><mo stretchy="false">)</mo></mrow
        ></a
      ><mo>=</mo
      ><a href="https://en.wikipedia.org/wiki/Gamma_function#Main_definition"
        ><mrow
          ><msubsup
            ><mo>∫</mo><mn>0</mn><mrow><mo>+</mo><mn>∞</mn></mrow></msubsup
          ><msup
            ><mi>x</mi><mrow><mi>t</mi><mo>−</mo><mn>1</mn></mrow></msup
          ><msup
            ><mi>e</mi><mrow><mo>−</mo><mi>x</mi></mrow></msup
          ><mi>d</mi><mi>x</mi></mrow
        ></a
      ><mo>=</mo
      ><a
        href="https://en.wikipedia.org/wiki/Gamma_function#Euler's_definition_as_an_infinite_product"
        ><mrow
          ><mfrac><mn>1</mn><mi>t</mi></mfrac
          ><munderover
            ><mo>∏</mo><mrow><mi>n</mi><mo>=</mo><mn>1</mn></mrow
            ><mn>∞</mn></munderover
          ><mfrac
            ><msup
              ><mrow
                ><mo>(</mo
                ><mrow
                  ><mn>1</mn><mo>+</mo><mfrac><mn>1</mn><mi>n</mi></mfrac></mrow
                ><mo>)</mo></mrow
              ><mi>t</mi></msup
            ><mrow
              ><mn>1</mn><mo>+</mo><mfrac><mi>t</mi><mi>n</mi></mfrac></mrow
            ></mfrac
          ></mrow
        ></a
      ><a href="https://en.wikipedia.org/wiki/Asymptotic_analysis#Definition"
        ><mo>∼</mo></a
      ><a href="https://en.wikipedia.org/wiki/Gamma_function#Stirling's_formula"
        ><mrow
          ><msqrt
            ><mfrac
              ><mrow><mn>2</mn><mi>π</mi></mrow
              ><mi>t</mi></mfrac
            ></msqrt
          ><msup
            ><mrow
              ><mo>(</mo><mfrac><mi>t</mi><mi>e</mi></mfrac
              ><mo>)</mo></mrow
            ><mi>t</mi></msup
          ></mrow
        ></a
      ></mrow
    ></semantics
  ></math
>

<ul></ul>
```

```css hidden live-sample___mathmlanchorelement
math {
  font-size: 4vw;
}
```

#### JavaScript

We get references to the first MathML `<a>` element in the document and the `<ul>` element.

```js live-sample___mathmlanchorelement
const mathAnchor = document.querySelector("math a");
const list = document.querySelector("ul");
```

Next, we define a function that takes a string value representing a property of the `MathMLAnchorElement` object and appends an [li](../web-html/Web-HTML-Reference-Elements-li--0c366cd0ed.md) to the `list` containing the property name and property value:

```js live-sample___mathmlanchorelement
function outputValue(value) {
  const listItem = document.createElement("li");
  listItem.textContent = `${value}: ${mathAnchor[value]}`;
  list.appendChild(listItem);
}
```

Finally, we call the function several times to output names and values of properties defined directly on the interface to the list:

```js live-sample___mathmlanchorelement
outputValue("href");
outputValue("target");
outputValue("origin");
outputValue("protocol");
outputValue("username");
outputValue("password");
outputValue("host");
outputValue("hostname");
outputValue("port");
outputValue("pathname");
outputValue("search");
outputValue("hash");
outputValue("hreflang");
outputValue("type");
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement)

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/MathMLAnchorElement)

## See also

- The MathML [`<a>`](../web-mathml/Web-MathML-Reference-Element-a--8b98c6a3fd.md) element
