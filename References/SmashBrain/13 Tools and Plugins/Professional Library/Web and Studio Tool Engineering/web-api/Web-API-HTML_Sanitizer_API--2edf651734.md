---
title: MDN — HTML Sanitizer API
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 85c42ad3c2cd9bc4272a8d43e3b036dea89d9340882b5dc5ec97f8487bc4167f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2884
---

# MDN — HTML Sanitizer API

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document](Web-API-Document--50ea3a2869.md) · [Document: parseHTMLUnsafe() static method](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md) · [Document: parseHTML() static method](Web-API-Document-parseHTML_static--06822ce6e5.md) · [Element](Web-API-Element--269bf6482f.md) · [Element: innerHTML property](Web-API-Element-innerHTML--b180a10802.md) · [Element: outerHTML property](Web-API-Element-outerHTML--634aa33351.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_sanitizer_api/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/html_sanitizer_api/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-overview`
- browser-compat: `api.Sanitizer`

## Reference text

[MDN DefaultAPISidebar — HTML Sanitizer API](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API)

The **HTML Sanitizer API** allows developers to take strings of HTML and filter out unwanted elements, attributes, and other HTML entities when they are inserted into the DOM or a shadow DOM.

## Concepts and usage

Web applications often need to work with untrusted HTML on the client side, for example, as part of a client-side templating solution, when rendering user generated content, or if including data in a frame from another site.

Injecting untrusted HTML can make a site vulnerable to various [types of attacks](../web-security/Web-Security-Attacks--19698f10d2.md).
In particular, [cross-site scripting (XSS) attacks](../web-security/Web-Security-Attacks-XSS--a8a80c2560.md) work by injecting untrusted HTML into the DOM that then executes JavaScript in the context of the current origin — allowing malicious code to run as though it was served from the site's origin.
These attacks can be mitigated by removing unsafe HTML elements and attributes before they are injected into the DOM.

The HTML Sanitizer API provides a number of methods for removing unwanted HTML entities from HTML input before it is injected into the DOM.
These come in XSS-safe versions that enforce removal of all unsafe elements and attributes, and potentially unsafe versions that give developers full control over the HTML entities that are allowed.

### Sanitization methods

The HTML Sanitizer API provides XSS-safe and XSS-unsafe methods for injecting HTML strings into an [Element](Web-API-Element--269bf6482f.md) or a [ShadowRoot](Web-API-ShadowRoot--5907a1a93f.md), and for parsing HTML into a [Document](Web-API-Document--50ea3a2869.md).

- Safe methods
  - : [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md), [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md), and [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md).
- Unsafe methods
  - : [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md), [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md), and [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md).

All the methods take the HTML to be injected and an optional [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) or [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) as arguments.
The sanitizer objects defines the HTML entities that will be filtered out of the input before it is injected.
The [Element](Web-API-Element--269bf6482f.md) methods are context aware, and will additionally drop any elements that the HTML specification does not allow in the target element.

The safe methods always remove XSS-unsafe elements and attributes.
If no sanitizer is passed as a parameter they will use the [default sanitizer configuration](#default_sanitizer_configuration), which removes both XSS-unsafe elements and attributes, such as [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md) elements and `onclick` event handlers, along with others that might be used in other kinds of attacks if provided as user input.
If a custom sanitizer is used with a safe method, it is implicitly updated to remove any elements and attributes that are not XSS-safe (note that the passed sanitizer is not modified, and might still allow unsafe entities if used with an unsafe method).

The safe methods should be used instead of [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md), [Element.outerHTML](Web-API-Element-outerHTML--634aa33351.md), or [ShadowRoot.innerHTML](Web-API-ShadowRoot-innerHTML--3aa0ddb1f7.md), for injecting untrusted HTML content.
For example, in most cases you can use [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) with the default sanitizer as a drop-in replacement for [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).
The same methods can also be used for injecting trusted HTML strings that do not need to contain any XSS-unsafe elements.

The XSS-unsafe methods will use whatever sanitizer configuration is passed as an argument.
If no sanitizer is passed, then all HTML elements and attributes allowed by the context will be injected.
This is similar to using [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md) except that the method will parse shadow roots, drop elements that aren't appropriate in the context, and allow some other input that is not allowed when using the property.

The unsafe methods should only be used with untrusted HTML that needs to contain some XSS-unsafe elements or attributes.
This is still unsafe, but allows you to reduce the risk by restricting unsafe entities to the minimal set.
For example, if you wanted to inject unsafe HTML but for some reason you needed the input to include the `onblur` handler, you could more safely do so by amending the default `Sanitizer` and using an unsafe method as shown:

```js
const sanitizer = new Sanitizer(); // Default sanitizer
sanitizer.allowAttribute("onblur"); // Allow onblur

someElement.setHTMLUnsafe(untrustedString, { sanitizer });
```

### Sanitizer configurations

A sanitizer configuration defines what HTML entities will be allowed, replaced, or removed when the sanitizer is used, including elements, attributes, `data-*` attributes, and comments.

There are two mechanisms for defining a sanitizer configuration, either of which can be passed to all the sanitization methods:

- [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) is a dictionary object that defines arrays for the allowed/disallowed elements and attributes and boolean properties that indicate whether comments and data attributes will be allowed or omitted, and so on.

  Only a subset of possible configuration options may be specified in a particular configuration in order to reduce redundancy and ambiguity.
  The allowed subset is summarized in the [Allow and remove configurations](#allow_and_remove_configurations) section below, and described in detail in [Valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md).

- [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) is essentially a wrapper around a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that provides methods to ergonomically modify the configuration and ensure that it remains valid.

  For example, you can use a method to add an allowed element, and it will also remove the element from the `replaceWithChildrenElements` array (if present).
  The interface also provides methods to return a copy of the underlying [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) and also to update the sanitizer so that it is XSS-safe.
  It may provide normalizations of the sanitizer configuration used to construct it, making it easier to understand and reuse.

While you can use either interface in any of the sanitizing methods, `Sanitizer` is likely to be more efficient to share and reuse than `SanitizerConfig`.

#### Allow and remove configurations

You can build up a configuration in two ways:

- As an _allow configuration_: specifying the set of elements and/or attributes that you will allow in the output.
- As a _remove configuration_: specifying the set that must not be present in the output.

These sets are specified as arrays in the configuration object fields: `elements` and `attributes`, and `removeElements` and `removeAttributes`.
You may not specify both allow and remove arrays for elements or attributes in the same configuration, but other combinations of fields are allowed.
The following table shows the permitted combinations.

| Element arrays                | Attribute arrays                  | Valid? |
| ----------------------------- | --------------------------------- | ------ |
| `elements`                    | -                                 | ✔️     |
| `elements`                    | `attributes`                      | ✔️     |
| `elements`                    | `removeAttributes`                | ✔️     |
| `removeElements`              | -                                 | ✔️     |
| `removeElements`              | `attributes`                      | ✔️     |
| `removeElements`              | `removeAttributes`                | ✔️     |
| -                             | `attributes`                      | ✔️     |
| -                             | `removeAttributes`                | ✔️     |
| `elements` + `removeElements` | (anything)                        | ❌     |
| (anything)                    | `attributes` + `removeAttributes` | ❌     |
| -                             | -                                 | ✔️     |

An allow configuration can optionally specify whether per-element attributes should be allowed and/or removed in its `elements` array.
The allowed configuration for these local attributes depends on whether or not global `attributes` or `removedAttributes` is defined.
The [valid configuration](Web-API-SanitizerConfig--81ae03d6b3.md) section outlines the restrictions.

In general an "allow configuration" is safer for both the elements and attributes, because you list the elements and/or attributes that you want and know are safe, rather than all the items that are dangerous or might potentially be considered dangerous in future.
If you specify an empty configuration object then an empty allow configuration is used.

##### Allow configurations

With "allow configurations" you specify the elements and attributes you wish to _allow_ (or replace with child elements) — all other elements/attributes in the input will be dropped.
This makes it easy to understand what elements will be allowed in the DOM when the HTML is parsed.
They are useful when you know exactly what HTML entities you want to be able to inject in a particular context.

Allow configurations are created by defining a `Sanitizer` that wraps a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that includes the [`elements`](Web-API-SanitizerConfig--81ae03d6b3.md) and/or [`attributes`](Web-API-SanitizerConfig--81ae03d6b3.md) arrays (and not the `removeElements` or `removeAttributes` arrays).

For example, the following configuration is created by passing a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that allows [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md) and [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements, and `cite` and `onclick` attributes on any allowed element.
It will also replace [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md) elements with their child nodes.

```js
const sanitizer = new Sanitizer({
  elements: ["p", "div"],
  replaceWithChildrenElements: ["b"],
  attributes: ["cite", "onclick"],
});
```

The same configuration can also be created using [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) methods.
Note that in the following code the `Sanitizer()` constructor takes an empty object, which results in a `Sanitizer` where the underlying configuration includes both `elements` and `attributes` arrays — in other words, an "allow configuration".

```js
// Create empty sanitizer
const sanitizer = new Sanitizer({});

// Use Sanitizer methods to update the properties.
sanitizer.allowElement("p");
sanitizer.allowElement("div");
sanitizer.replaceElementWithChildren("b");
sanitizer.allowAttribute("cite");
sanitizer.allowAttribute("onclick");
```

##### Remove configurations

In "remove configurations" you specify the HTML elements and attributes that you want to remove: any other elements and attributes are permitted by the sanitizer (but may be blocked if you use a safe sanitizer method, or if the element is not allowed in the context).

Remove configurations are created using a [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) that includes the [`removeElements`](Web-API-SanitizerConfig--81ae03d6b3.md) and/or [`removeAttributes`](Web-API-SanitizerConfig--81ae03d6b3.md) arrays (and not the `elements` or `attributes` arrays).

For example, the following `Sanitizer` configuration would remove the same elements that were allowed in the previous code:

```js
const sanitizer = new Sanitizer({
  removeElements: ["p", "div"],
  removeAttributes: ["cite", "onclick"],
  replaceWithChildrenElements: ["b"],
});
```

The configuration can also be created using [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) methods.
To make this a "remove configuration" we have to declare the `removeElements` or `removeAttributes` array when constructing the object (if only one array is specified the other will be defined as part of normalization).

```js
const sanitizer = new Sanitizer({
  removeElements: [],
});
sanitizer.removeElement("p");
sanitizer.removeElement("div");
sanitizer.replaceElementWithChildren("b");
sanitizer.removeAttribute("cite");
sanitizer.removeAttribute("onclick");
```

#### Adding and removing from `Sanitizer` configurations

[Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) is recommended when you're using a configuration object that you might want to reuse or modify.
Whether the sanitizer has an allow or remove configuration depends on the [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md) passed when the object is created.
For example, if you pass a configuration object that has the `elements` or `attributes` array (or an empty object) the sanitizer will have an allow configuration.

In the examples above we created an allow configuration and then called [allowElement()](Web-API-Sanitizer-allowElement--3e37b9374d.md), [allowAttribute()](Web-API-Sanitizer-allowAttribute--67c8164209.md), and [replaceElementWithChildren()](Web-API-Sanitizer-replaceElementWithChildren--c62f5d3bb9.md) to allow additional elements and attributes, and similarly we created a remove configuration and called [removeElement()](Web-API-Sanitizer-removeElement--29869d2f7a.md) and [removeAttribute()](Web-API-Sanitizer-removeAttribute--71a7f7aca6.md) to specify additional elements to remove.

You can also call the allow methods on a remove configuration, and the remove methods on an allow configuration — but they behave differently.
When you call the allow methods on an allow sanitizer the specified elements and attributes are added to the underlying `elements` and `attributes` array.
However if you call those methods on a remove sanitizer there is no `elements` and `attributes` array; instead the specified element is _removed_ from the corresponding `removeElements` or `removeAttributes` array, if present.
This works because allowing an element in an allow sanitizer is the same as "not removing" an element in a remove sanitizer.

You can call all the `Sanitizer` methods on either an allow or remove sanitizer, and the method will make whatever changes it is able that result in a valid configuration.
For example, if you add an element the method will either add it to `elements` or remove it from `removeElements` if present, depending on the type of sanitizer, and also remove the same element from the [`replaceWithChildrenElements`](Web-API-SanitizerConfig--81ae03d6b3.md) array, if present.

Some operations that are possible for an allow configuration are not possible for a remove configuration.
For example, per-element attributes are defined in the `elements` array, which is not present in a remove sanitizer.

The methods return `true` or `false` to indicate whether or not they modified the underlying configuration.
So if you call `allowElement()` on an allow configuration and the specified element is not present, it will be added to the `elements` array and the method will return `true`.
But if the element is already present then the method would return `false`.
Note that if you call the same method to set a per-element attribute, this will return `false` if called on a remove sanitizer, because the change cannot be made.

### Built-in configurations

#### XSS-safe baseline configuration

The XSS-safe baseline configuration defines the items that must be removed from an input in order to make it XSS-safe:

- [embed](../web-html/Web-HTML-Reference-Elements-embed--65e5a5bb9b.md), [frame](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/frame), [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md), [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md), [script](../web-html/Web-HTML-Reference-Elements-script--95b9671d49.md), and [use](../web-svg/Web-SVG-Reference-Element-use--b16e1da4ab.md).
- All event handler content attributes, such as `onafterprint`, `onbeforeinput`, and so on.

The configuration is automatically applied to [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) and the other [safe sanitization methods](#sanitization_methods), and ensures that XSS-unsafe items are removed from the output even if they are allowed by a passed sanitizer.
You can also call [removeUnsafe](Web-API-Sanitizer-removeUnsafe--bea05b9900.md) on a [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) instance to apply this configuration and make it XSS-safe.

#### Default sanitizer configuration

The default sanitizer configuration is more restrictive than the XSS-safe baseline.
It defines the sanitizer that is used if you call [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md) or the other [safe sanitization methods](#sanitization_methods) without passing a sanitizer object.
It is also the configuration that is returned by the [`Sanitizer()` constructor](Web-API-Sanitizer-Sanitizer--245ac082dd.md) when no configuration is set.

The configuration removes the following sorts of items:

1. Those that are known to be XSS-unsafe (as specified in the [XSS-safe baseline configuration](#xss-safe_baseline_configuration)).
2. Additional items that might be used in clickjacking, spoofing, or other attacks.
3. Comments and `data-*` attributes.

Therefore it provides a sanitizer with a minimal attack surface, which is still suitable for the majority of sanitization use cases.

For a listing of the allowed elements and attributes, see [Default sanitizer configuration](Web-API-HTML_Sanitizer_API-Default_sanitizer_configuration--ee59f70271.md).

### Sanitization and Trusted Types

The [Trusted Types API](Web-API-Trusted_Types_API--9ff0a779ed.md) provides mechanisms to ensure that inputs are passed through a user-specified transformation function before being passed to an API that might execute that input.
This transformation function is most commonly used to sanitize the input but it doesn't have to: the purpose of the API is primarily to make it easy for developers to audit sanitization code, not to define how or if sanitization is done.

The safe HTML sanitization methods don't use trusted types.
Because they always filter all XSS-unsafe entities before input HTML is injected, there is no need to sanitize the input string, or audit the methods.

However the unsafe HTML sanitization methods may inject untrusted HTML, depending on the sanitizer, and so will work with trusted types.
The methods can take either a string or a `TrustedType` as input.
If a sanitizer is also supplied, the transformation function will be run first, and then the sanitizer.

Note that the behavior of the transformation function in this case will depend on the website policy (which might be to reject all use of the unsafe methods).

### Third-party sanitization libraries

Prior to the Sanitizer API, developers typically filtered input strings using third-party libraries such as [DOMPurify](https://github.com/cure53/DOMPurify), perhaps called from transformation functions in trusted types.

These should not be necessary when using the safe HTML sanitization methods as the API is integrated with the browser, and is more aware of the parsing context and what code is allowed to execute than external parser libraries can be.

They may be useful with the unsafe HTML methods and trusted types, depending on website trusted type policies.

## Interfaces

- [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md)
  - : A reusable sanitizer configuration object that defines what elements and attributes should be allowed/removed when sanitizing untrusted strings of HTML.
    This is used in the methods that insert strings of HTML into the DOM or Document.
- [SanitizerConfig](Web-API-SanitizerConfig--81ae03d6b3.md)
  - : A dictionary that defines a sanitizer configuration.
    This can be used in the same places as [Sanitizer](Web-API-Sanitizer--f9a4251cd5.md) but is likely to be less efficient to use and reuse.

## Extensions to other interfaces

### XSS-safe methods

- [Element.setHTML()](Web-API-Element-setHTML--1c33afa742.md)
  - : Parse a string of HTML into a subtree of nodes, dropping any elements that are invalid in the context of the element.
    Then drop any elements and attributes that are not allowed by the sanitizer configuration, and any that are considered XSS-unsafe (even if allowed by the configuration).
    The subtree is then inserted into the DOM as a subtree of the element.
- [ShadowRoot.setHTML()](Web-API-ShadowRoot-setHTML--f0f65b67e5.md)
  - : Parse a string of HTML into a subtree of nodes.
    Then drop any elements and attributes that are not allowed by the sanitizer configuration, and any that are considered XSS-unsafe (even if allowed by the configuration).
    The subtree is then inserted as a subtree of the `ShadowRoot`.
- [Document.parseHTML()](Web-API-Document-parseHTML_static--06822ce6e5.md)
  - : Parse a string of HTML into a subtree of nodes.
    Then drop any elements and attributes that are not allowed by the sanitizer configuration, and any that are considered XSS-unsafe (even if allowed by the configuration).
    The subtree is then set as the root of the [Document](Web-API-Document--50ea3a2869.md).

### XSS-unsafe methods

- [Element.setHTMLUnsafe()](Web-API-Element-setHTMLUnsafe--50ffd99126.md)
  - : Parse a string of HTML into a subtree of nodes, dropping any elements that are invalid in the context of the element.
    Then drop any elements and attributes that are not allowed by the sanitizer: if no sanitizer is specified allow all elements.
    The subtree is then inserted into the DOM as a subtree of the element.
- [ShadowRoot.setHTMLUnsafe()](Web-API-ShadowRoot-setHTMLUnsafe--5a52dfe43c.md)
  - : Parse a string of HTML into a subtree of nodes.
    Then drop any elements and attributes that are not allowed by the sanitizer: if no sanitizer is specified allow all elements.
    The subtree is then inserted into as a subtree of the `ShadowRoot`.
- [Document.parseHTMLUnsafe()](Web-API-Document-parseHTMLUnsafe_static--cd8e2932e8.md)
  - : Parse a string of HTML into a subtree of nodes.
    Then drop any elements and attributes that are not allowed by the sanitizer: if no sanitizer is specified allow all elements.
    The subtree is then set as the root of the [Document](Web-API-Document--50ea3a2869.md).

## Examples

The following examples show how to use the sanitizer API using the _default_ sanitizer.

### Using `Element.setHTML()` with the default sanitizer

In most cases calling `Element.setHTML()` without passing a sanitizer can be used as a drop-in replacement for [Element.innerHTML](Web-API-Element-innerHTML--b180a10802.md).
The code below demonstrates how the method is used to sanitize the HTML input before it is injected into an element with id of `target`.

```js
const untrustedString = "abc <script>alert(1)<" + "/script> def"; // Untrusted HTML (perhaps from user input)
const someTargetElement = document.getElementById("target");

// someElement.innerHTML = untrustedString;
someElement.setHTML(untrustedString);

console.log(target.innerHTML); // abc def
```

The `{{htmlelement("script")}}` element is not allowed by the default sanitizer, or by the `setHTML()` method, so the `alert()` is removed.

Note that using `Element.setHTMLUnsafe()` with the default sanitizer will sanitize the same HTML entities.
The main difference is that if you use this method with Trusted Types it may still be audited:

```js
someElement.setHTMLUnsafe(untrustedString);
```

### Using an allow sanitizer configuration

This code shows how you might use `Element.setHTMLUnsafe()` with an allow sanitizer that allows only [p](../web-html/Web-HTML-Reference-Elements-p--efd25df974.md), [b](../web-html/Web-HTML-Reference-Elements-b--2011e44237.md), and [div](../web-html/Web-HTML-Reference-Elements-div--54711d13fa.md) elements.
All other elements in the input string would be removed.

```js
const sanitizer = new Sanitizer({ elements: ["p", "b", "div"] });
someElement.setHTMLUnsafe(untrustedString, { sanitizer });
```

Note that in this case you should normally use `setHTML()`.
You should only use `Element.setHTMLUnsafe()` if you need to allow XSS-unsafe elements or attributes.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTML_Sanitizer_API)
