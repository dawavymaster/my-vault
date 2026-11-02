---
title: MDN — HTMLFormElement
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9f505b816a21073e97e04eababe418296e4901fd2b490bdfa68daba1a68eeff6
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 1097
---

# MDN — HTMLFormElement

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) · [Document: forms property](Web-API-Document-forms--e5a5a790e6.md) · [Document: querySelector() method](Web-API-Document-querySelector--9e4e04059a.md) · [HTMLElement](Web-API-HTMLElement--e83df8ee38.md) · [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) · [HTMLFormElement: checkValidity() method](Web-API-HTMLFormElement-checkValidity--acc4cbea13.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/htmlformelement/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-interface`
- browser-compat: `api.HTMLFormElement`

## Reference text

The **`HTMLFormElement`** interface represents a [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) element in the DOM. It allows access to—and, in some cases, modification of—aspects of the form, as well as access to its component elements.

[Inheritance diagram — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement)

## Instance properties

_This interface also inherits properties from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [HTMLFormElement.acceptCharset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/acceptCharset)
  - : A string reflecting the value of the form's [`accept-charset`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute.
- [HTMLFormElement.action](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/action)
  - : A string reflecting the value of the form's [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, containing the URI of a program that processes the information submitted by the form.
- [HTMLFormElement.autocomplete](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/autocomplete)
  - : A string reflecting the value of the form's [`autocomplete`](../web-html/Web-HTML-Reference-Attributes-autocomplete--34152da029.md) HTML attribute, indicating whether the controls in this form can have their values automatically populated by the browser.
- [HTMLFormElement.encoding](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/encoding) or [HTMLFormElement.enctype](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/enctype)
  - : A string reflecting the value of the form's [`enctype`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, indicating the type of content that is used to transmit the form to the server. Only specified values can be set. The two properties are synonyms.
- [HTMLFormElement.elements](Web-API-HTMLFormElement-elements--332b002d7b.md) *[read-only]*
  - : A [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) holding all form controls belonging to this form element.
- [HTMLFormElement.length](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/length) *[read-only]*
  - : A `long` reflecting the number of controls in the form.
- [HTMLFormElement.name](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/name)
  - : A string reflecting the value of the form's [`name`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, containing the name of the form.
- [HTMLFormElement.noValidate](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/noValidate)
  - : A boolean value reflecting the value of the form's [`novalidate`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, indicating whether the form should not be validated.
- [HTMLFormElement.method](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/method)
  - : A string reflecting the value of the form's [`method`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, indicating the HTTP method used to submit the form. Only specified values can be set.
- [HTMLFormElement.rel](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/rel)
  - : A string reflecting the value of the form's [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) HTML attribute, which represents what kinds of links the form creates as a space-separated list of enumerated values.
- [HTMLFormElement.relList](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/relList) *[read-only]*
  - : A [DOMTokenList](Web-API-DOMTokenList--3cf287ea19.md) that reflects the [`rel`](../web-html/Web-HTML-Reference-Attributes-rel--a25936ab9e.md) HTML attribute, as a list of tokens.
- [HTMLFormElement.target](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/target)
  - : A string reflecting the value of the form's [`target`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute, indicating where to display the results received from submitting the form.

Named inputs are added to their owner form instance as properties, and can overwrite native properties if they share the same name (e.g., a form with an input named `action` will have its `action` property return that input instead of the form's [`action`](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md) HTML attribute).

## Instance methods

_This interface also inherits methods from its parent, [HTMLElement](Web-API-HTMLElement--e83df8ee38.md)._

- [checkValidity()](Web-API-HTMLFormElement-checkValidity--acc4cbea13.md)
  - : Returns `true` if the element's child controls are subject to [constraint validation](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md) and satisfy those constraints; returns `false` if some controls do not satisfy their constraints. Fires an event named [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) at any control that does not satisfy its constraints; such controls are considered invalid if the event is not canceled. It is up to the programmer to decide how to respond to `false`.
- [reportValidity()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reportValidity)
  - : Returns `true` if the element's child controls satisfy their [validation constraints](../web-html/Web-HTML-Guides-Constraint_validation--b2d8faef64.md). When `false` is returned, cancelable [invalid](Web-API-HTMLInputElement-invalid_event--fb00159f38.md) events are fired for each invalid child and validation problems are reported to the user.
- [requestSubmit()](Web-API-HTMLFormElement-requestSubmit--721b53c5cf.md)
  - : Requests that the form be submitted using the specified submit button and its corresponding configuration.
- [reset()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset)
  - : Resets the form to its initial state.
- [submit()](Web-API-HTMLFormElement-submit--d8d2b23d62.md)
  - : Submits the form to the server.

## Events

Listen to these events using `addEventListener()`, or by assigning an event listener to the `oneventname` property of this interface.

- [formdata](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/formdata_event)
  - : The `formdata` event fires after the entry list representing the form's data is constructed.
- [reset](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement/reset_event)
  - : The `reset` event fires when a form is reset.
- [submit](Web-API-HTMLFormElement-submit_event--1aa3eeed06.md)
  - : The `submit` event fires when a form is submitted.

## Usage notes

### Obtaining a form element object

To obtain an `HTMLFormElement` object, you can use a [CSS selector](../web-css/Web-CSS-Guides-Selectors--7e03e72fb3.md) with [querySelector()](Web-API-Document-querySelector--9e4e04059a.md), or you can get a list of all of the forms in the document using its [forms](Web-API-Document-forms--e5a5a790e6.md) property.

[Document.forms](Web-API-Document-forms--e5a5a790e6.md) returns an array of `HTMLFormElement` objects listing each of the forms on the page. You can then use any of the following syntaxes to get an individual form:

- `document.forms[index]`
  - : Returns the form at the specified `index` into the array of forms.
- `document.forms[id]`
  - : Returns the form whose ID is `id`.
- `document.forms[name]`
  - : Returns the form whose `name` attribute's value is `name`.

### Accessing the form's elements

You can access the list of the form's data-containing elements by examining the form's [elements](Web-API-HTMLFormElement-elements--332b002d7b.md) property. This returns an [HTMLFormControlsCollection](Web-API-HTMLFormControlsCollection--5bcae25e55.md) listing all of the form's user data entry elements, both those which are descendants of the `<form>` and those which are made members of the form using their `form` attributes.

You can also get the form's element by using its `name` attribute as a key of the `form`, but using `elements` is a better approach—it contains _only_ the form's elements, and it cannot be mixed with other attributes of the `form`.

### Issues with Naming Elements

Some names will interfere with JavaScript access to the form's properties and elements.

For example:

- `<input name="id">` will take precedence over `<form id="…">`. This means that `form.id` will not refer to the form's id, but to the element whose name is `"id"`. This will be the case with any other form properties, such as `<input name="action">` or `<input name="post">`.
- `<input name="elements">` will render the form's `elements` collection inaccessible. The reference `form.elements` will now refer to the individual element.

To avoid such problems with element names:

- _Always_ use the `elements` collection to avoid ambiguity between an element name and a form property.
- _Never_ use `"elements"` as an element name.

If you are not using JavaScript, this will not cause a problem.

### Elements that are considered form controls

The elements included by `HTMLFormElement.elements` and `HTMLFormElement.length` are the following:

- [button](../web-html/Web-HTML-Reference-Elements-button--7f37a65258.md)
- [fieldset](../web-html/Web-HTML-Reference-Elements-fieldset--ca0fd56182.md)
- [input](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) (with the exception that any whose [`type`](../web-html/Web-HTML-Reference-Elements-input--468e218f3a.md) is `"image"` are omitted for historical reasons)
- [object](../web-html/Web-HTML-Reference-Elements-object--5b33bf4c84.md)
- [output](../web-html/Web-HTML-Reference-Elements-output--98bf6df187.md)
- [select](../web-html/Web-HTML-Reference-Elements-select--5496a62684.md)
- [textarea](../web-html/Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)

No other elements are included in the list returned by `elements`, which makes it an excellent way to get at the most important elements when processing forms.

## Examples

Creating a new form element, modifying its attributes, then submitting it:

```js
const f = document.createElement("form"); // Create a form
document.body.appendChild(f); // Add it to the document body
f.action = "/cgi-bin/some.cgi"; // Add action and method attributes
f.method = "POST";
f.submit(); // Call the form's submit() method
```

Extract information from a `<form>` element and set some of its attributes:

```html
<form name="formA" action="/cgi-bin/test" method="post">
  <p>Press "Info" for form details, or "Set" to change those details.</p>
  <p>
    <button type="button" id="info">Info</button>
    <button type="button" id="set-info">Set</button>
    <button type="reset">Reset</button>
  </p>

  <textarea id="form-info" rows="15" cols="20"></textarea>
</form>
```

```js
document.getElementById("info").addEventListener("click", () => {
  // Get a reference to the form via its name
  const f = document.forms["formA"];
  // The form properties we're interested in
  const properties = [
    "elements",
    "length",
    "name",
    "charset",
    "action",
    "acceptCharset",
    "action",
    "enctype",
    "method",
    "target",
  ];
  // Iterate over the properties, turning them into a string that we can display to the user
  const info = properties
    .map((property) => `${property}: ${f[property]}`)
    .join("\n");

  // Set the form's <textarea> to display the form's properties
  document.forms["formA"].elements["form-info"].value = info; // document.forms["formA"]['form-info'].value would also work
});

document.getElementById("set-info").addEventListener("click", (e) => {
  // Get a reference to the form via the event target
  // e.target is the button, and .form is the form it belongs to
  const f = e.target.form;
  // Argument should be a form element reference.
  f.action = "a-different-url.cgi";
  f.name = "a-different-name";
});
```

Submit a `<form>` into a new window:

```html
<form action="test.php" target="_blank">
  <p>
    <label>First name: <input type="text" name="first-name" /></label>
  </p>
  <p>
    <label>Last name: <input type="text" name="last-name" /></label>
  </p>
  <p>
    <label><input type="password" name="pwd" /></label>
  </p>

  <fieldset>
    <legend>Pet preference</legend>

    <p>
      <label><input type="radio" name="pet" value="cat" /> Cat</label>
    </p>
    <p>
      <label><input type="radio" name="pet" value="dog" /> Dog</label>
    </p>
  </fieldset>

  <fieldset>
    <legend>Owned vehicles</legend>

    <p>
      <label
        ><input type="checkbox" name="vehicle" value="Bike" />I have a
        bike</label
      >
    </p>
    <p>
      <label
        ><input type="checkbox" name="vehicle" value="Car" />I have a car</label
      >
    </p>
  </fieldset>

  <p><button>Submit</button></p>
</form>
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HTMLFormElement)

## See also

- The HTML element implementing this interface: [form](../web-html/Web-HTML-Reference-Elements-form--e617bd7006.md).
