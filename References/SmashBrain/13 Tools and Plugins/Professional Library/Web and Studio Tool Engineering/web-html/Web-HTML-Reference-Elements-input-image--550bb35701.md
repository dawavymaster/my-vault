---
title: MDN — `<input type="image">` HTML attribute value
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 4fc7b3cef82c514a087b0401342e9c3680d67b2fa30f66dcf799fd2ac519c2db
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 2549
---

# MDN — `<input type="image">` HTML attribute value

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) · [FormData](../web-api/Web-API-FormData--8065b9d797.md) · [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) · [ARIA: button role](../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md) · [`object-fit` CSS property](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) · [`object-position` CSS property](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-attribute-value`
- browser-compat: `html.elements.input.type_image`

## Reference text

[input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of type **`image`** are used to create graphical submit buttons, i.e., submit buttons that take the form of an image rather than text.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;image&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

```html interactive-example
<p>Sign in to your account:</p>

<div>
  <label for="userId">User ID</label>
  <input type="text" id="userId" name="userId" />
</div>

<input
  type="image"
  id="image"
  alt="Login"
  src="/shared-assets/images/examples/login-button.png" />
```

```css interactive-example
label {
  font-size: 0.8rem;
}

label,
input[type="image"] {
  margin-top: 1rem;
}

input[type="image"] {
  width: 80px;
}
```

## Value

`<input type="image">` elements do not accept `value` attributes. The path to the image to be displayed is specified in the `src` attribute.

## Additional attributes

In addition to the attributes shared by all [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements, `image` button inputs support the following attributes.

### alt

The `alt` attribute provides an alternate string to use as the button's label if the image cannot be shown (due to error, a [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) that cannot or is configured not to show images, or if the user is using a screen reading device). If provided, it must be a non-empty string appropriate as a label for the button.

For example, if you have a graphical button that shows an image with an icon and/or image text "Login Now", you should also set the `alt` attribute to something like `Login Now`.

> [!NOTE]
> While the `alt` attribute is technically optional, you should always include one to maximize the usability of your content.

Functionally, the `alt` attribute of the `<input type="image">` element works just like the [`alt`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute on [img](Web-HTML-Reference-Elements-img--54b84efd38.md) elements.

### formaction

A string indicating the URL to which to submit the data. This takes precedence over the [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element that owns the [input](Web-HTML-Reference-Elements-input--468e218f3a.md).

This attribute is also available on [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formenctype

A string that identifies the encoding method to use when submitting the form data to the server. There are three permitted values:

- `application/x-www-form-urlencoded`
  - : This, the default value, sends the form data as a string after [percent-encoding](../glossary/Glossary-Percent-encoding--d7022a533d.md) the text using an algorithm such as [encodeURI()](../web-javascript/Web-JavaScript-Reference-Global_Objects-encodeURI--6ce8295967.md).
- `multipart/form-data`
  - : Uses the [FormData](../web-api/Web-API-FormData--8065b9d797.md) API to manage the data, allowing for files to be submitted to the server. You _must_ use this encoding type if your form includes any [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements of [`type`](Web-HTML-Reference-Elements-input--468e218f3a.md) `file` ([`<input type="file">`](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md)).
- `text/plain`
  - : Plain text; mostly useful only for debugging, so you can easily see the data that's to be submitted.

If specified, the value of the `formenctype` attribute overrides the owning form's [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute.

This attribute is also available on [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formmethod

A string indicating the HTTP method to use when submitting the form's data; this value overrides any [`method`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute given on the owning form. Permitted values are:

- `get`
  - : A URL is constructed by starting with the URL given by the `formaction` or [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute, appending a question mark ("?") character, then appending the form's data, encoded as described by `formenctype` or the form's [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute. This URL is then sent to the server using an HTTP [get](../web-http/Web-HTTP-Reference-Methods-GET--ad23c6f3bd.md) request. This method works well for forms that contain only [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII) characters and have no side effects. This is the default value.
- `post`
  - : The form's data is included in the body of the request that is sent to the URL given by the `formaction` or [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute using an HTTP [post](../web-http/Web-HTTP-Reference-Methods-POST--c4c52dff3d.md) request. This method supports complex data and file attachments.
- `dialog`
  - : This method is used to indicate that the button closes the dialog with which the input is associated, and does not transmit the form data at all.

This attribute is also available on [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formnovalidate

A Boolean attribute which, if present, specifies that the form should not be validated before submission to the server. This overrides the value of the [`novalidate`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the element's owning form.

This attribute is also available on [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### formtarget

A string which specifies a name or keyword that indicates where to display the response received after submitting the form. The string must be the name of a **browsing context** (that is, a tab, window, or [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md). A value specified here overrides any target given by the [`target`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute on the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) that owns this input.

In addition to the actual names of tabs, windows, or inline frames, there are a few special keywords that can be used:

- `_self`
  - : Loads the response into the same browsing context as the one that contains the form. This will replace the current document with the received data. This is the default value used if none is specified.
- `_blank`
  - : Loads the response into a new, unnamed, browsing context. This is typically a new tab in the same window as the current document, but may differ depending on the configuration of the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent).
- `_parent`
  - : Loads the response into the parent browsing context of the current one. If there is no parent context, this behaves the same as `_self`.
- `_top`
  - : Loads the response into the top-level browsing context; this is the browsing context that is the topmost ancestor of the current context. If the current context is the topmost context, this behaves the same as `_self`.

This attribute is also available on [`<input type="submit">`](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) and [button](Web-HTML-Reference-Elements-button--7f37a65258.md) elements.

### height

A number specifying the height, in CSS pixels, at which to draw the image specified by the `src` attribute.

### src

A string specifying the URL of the image file to display to represent the graphical submit button. When the user interacts with the image, the input is handled like any other button input.

### width

A number indicating the width at which to draw the image, in CSS pixels.

## Obsolete attributes

The following attribute was defined by HTML 4 for `image` inputs, but was not implemented by all browsers and has since been deprecated.

### usemap

If `usemap` is specified, it must be the name of an image map element, [map](Web-HTML-Reference-Elements-map--a82af7414c.md), that defines an image map to use with the image. This usage is obsolete; you should switch to using the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element when you want to use image maps.

## Using image inputs

The `<input type="image">` element is a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements) (an element whose content isn't generated or directly managed by the CSS layer), behaving in much the same way as a regular [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element, but with the capabilities of a [submit button](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md).

### Essential image input features

Let's look at a basic example that includes all the essential features you'd need to use (These work exactly the same as they do on the `<img>` element.):

```html
<input
  id="image"
  type="image"
  width="100"
  height="30"
  alt="Login"
  src="https://mdn.github.io/shared-assets/images/examples/login-button.png" />
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

- The [`src`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute is used to specify the path to the image you want to display in the button.
- The [`alt`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute provides alt text for the image, so screen reader users can get a better idea of what the button is used for. It will also display if the image can't be shown for any reason (for example if the path is misspelled). If possible, use text which matches the label you'd use if you were using a standard submit button.
- The [`width`](Web-HTML-Reference-Elements-input--468e218f3a.md) and [`height`](Web-HTML-Reference-Elements-input--468e218f3a.md) attributes are used to specify the width and height the image should be shown at, in pixels. The button is the same size as the image; if you need the button's hit area to be bigger than the image, you will need to use CSS (e.g., [padding](../web-css/Web-CSS-Reference-Properties-padding--304cfc6ba6.md)). Also, if you specify only one dimension, the other is automatically adjusted so that the image maintains its original [aspect ratio](https://developer.mozilla.org/en-US/docs/Glossary/aspect%20ratio).

### Overriding default form behaviors

`<input type="image">` elements — like regular [submit buttons](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) — can accept a number of attributes that override the default form behavior:

- `formaction`
  - : The URI of a program that processes the information submitted by the input element; overrides the [`action`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the element's form owner.
- `formenctype`
  - : Specifies the type of content that is used to submit the form to the server. Possible values are:
    - `application/x-www-form-urlencoded`: The default value if the attribute is not specified.
    - `text/plain`.

    If this attribute is specified, it overrides the [`enctype`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the element's form owner.

- `formmethod`
  - : Specifies the HTTP method that the browser uses to submit the form. Possible values are:
    - `post`: The data from the form is included in the body of the form and is sent to the server.
    - `get`: The data from the form is appended to the **`form`** attribute URI, with a '?' as a separator, and the resulting URI is sent to the server. Use this method when the form has no side effects and contains only ASCII characters.

    If specified, this attribute overrides the [`method`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the element's form owner.

- `formnovalidate`
  - : A Boolean attribute specifying that the form is not to be validated when it is submitted. If this attribute is specified, it overrides the [`novalidate`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the element's form owner.
- `formtarget`
  - : A name or keyword indicating where to display the response that is received after submitting the form. This is a name of, or keyword for, a _browsing context_ (for example, tab, window, or inline frame). If this attribute is specified, it overrides the [`target`](Web-HTML-Reference-Elements-form--e617bd7006.md) attribute of the element's form owner. The following keywords have special meanings:
    - `_self`: Load the response into the same browsing context as the current one. This value is the default if the attribute is not specified.
    - `_blank`: Load the response into a new unnamed browsing context.
    - `_parent`: Load the response into the parent browsing context of the current one. If there is no parent, this option behaves the same way as `_self`.
    - `_top`: Load the response into the top-level browsing context (that is, the browsing context that is an ancestor of the current one, and has no parent). If there is no parent, this option behaves the same as `_self`.

### Using the x and y data points

When you submit a form using a button created with `<input type="image">`, two extra data points are submitted to the server automatically by the browser — `x` and `y`. You can see this in action in our [X Y coordinates example](https://mdn.github.io/learning-area/html/forms/image-type-xy-coords/).

When you click on the image to submit the form, you'll see the data appended to the URL as parameters, such as `?x=52&y=55`. If the image input has a [`name`](Web-HTML-Reference-Elements-input--468e218f3a.md) attribute, then the specified name is prefixed to each coordinate entry's name with a dot separator. For example, if the `name` were `position`, then the returned coordinates would be formatted in the URL as `?position.x=52&position.y=55`.

These are the X and Y coordinates of the image that the mouse clicked on to submit the form, where (0,0) is the top-left of the image and the default in case submission happens without a click on the image. These can be used when the position the image was clicked on is significant, for example you might have a map that when clicked, sends the coordinates that were clicked to the server. The server-side code then works out what location was clicked on, and returns information about places nearby.

In our above example, we could write server-side code that works out what color was clicked on by the coordinates submitted, and keeps a tally of the favorite colors people voted for.

### Adjusting the image's position and scaling algorithm

You can use the [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) property to adjust the positioning of the image within the `<input>` element's frame, and the [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) property to control how the image's size is adjusted to fit within the frame. This allows you to specify a frame for the image using the `width` and `height` attributes to set aside space in the layout, then adjust where within that space the image is located and how (or if) it is scaled to occupy that space.

## Examples

### A login form

The following example shows the same button as before, but included in the context of a typical login form.

#### HTML

```html
<form>
  <p>Login to your account</p>
  <div>
    <label for="userId">User ID</label>
    <input type="text" id="userId" name="userId" />
  </div>
  <div>
    <label for="pwd">Password</label>
    <input type="password" id="pwd" name="pwd" />
  </div>
  <div>
    <input
      id="image"
      type="image"
      src="https://mdn.github.io/shared-assets/images/examples/login-button.png"
      alt="Login"
      width="100" />
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

#### CSS

And now some CSS to make the basic elements sit more neatly:

```css
div {
  margin-bottom: 10px;
}

label {
  display: inline-block;
  width: 70px;
  text-align: right;
  padding-right: 10px;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

### Adjusting the image position and scaling

In this example, we adapt the previous example to set aside more space for the image and then adjust the actual image's size and positioning using [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) and [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md).

#### HTML

```html
<form>
  <p>Login to your account</p>
  <div>
    <label for="userId">User ID</label>
    <input type="text" id="userId" name="userId" />
  </div>
  <div>
    <label for="pwd">Password</label>
    <input type="password" id="pwd" name="pwd" />
  </div>
  <div>
    <input
      id="image"
      type="image"
      src="https://mdn.github.io/shared-assets/images/examples/login-button.png"
      alt="Login"
      width="100" />
  </div>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

#### CSS

```css
div {
  margin-bottom: 10px;
}

label {
  display: inline-block;
  width: 70px;
  text-align: right;
  padding-right: 10px;
}

#image {
  object-position: right top;
  object-fit: contain;
  background-color: #dddddd;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

Here, `object-position` is configured to draw the image in the top-right corner of the element, while `object-fit` is set to `contain`, which indicates that the image should be drawn at the largest size that will fit within the element's box without altering its aspect ratio. Note the visible gray background of the element still visible in the area not covered by the image.

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <td><strong><a href="#value">Value</a></strong></td>
      <td>None — the <code>value</code> attribute should not be specified.</td>
    </tr>
    <tr>
      <td><strong>Events</strong></td>
      <td>None.</td>
    </tr>
    <tr>
      <td><strong>Supported common attributes</strong></td>
      <td>
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>alt</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>src</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>width</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>height</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>formaction</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>formenctype</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>formmethod</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>formnovalidate</code></a>,
        <a href="Web-HTML-Reference-Elements-input--468e218f3a.md"><code>formtarget</code></a>
      </td>
    </tr>
    <tr>
      <td><strong>IDL attributes</strong></td>
      <td>None.</td>
    </tr>
    <tr>
      <td><strong>DOM interface</strong></td>
      <td><p>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</p></td>
    </tr>
    <tr>
      <td><strong>Implicit ARIA Role</strong></td>
      <td><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"><code>button</code></a></td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input/image)

## See also

- [input](Web-HTML-Reference-Elements-input--468e218f3a.md) and the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface which implements it.
- The HTML [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element
- Positioning and sizing the image within the `<input>` element's frame: [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) and [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md)
