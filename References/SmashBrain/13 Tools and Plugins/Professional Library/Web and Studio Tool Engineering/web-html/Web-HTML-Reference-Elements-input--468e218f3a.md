---
title: MDN — `<input>` HTML input element
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 734085ce69aa6d532b4157f7e74f62163f61158ab4195e41b4308bf941987e59
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 11300
---

# MDN — `<input>` HTML input element

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [Enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) · [RGB](../glossary/Glossary-RGB--2c5cf715e5.md) · [UTF-16](../glossary/Glossary-UTF-16--3319fd0697.md) · [Attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md) · [Advanced form styling](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/elements/input/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `html-element`
- browser-compat: `html.elements.input`

## Reference text

The **`<input>`** [HTML](Web-HTML--861c0fcac6.md) element is used to create interactive controls for web-based forms in order to accept data from the user; a wide variety of types of input data and control widgets are available, depending on the device and [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent). The `<input>` element is one of the most powerful and complex in all of HTML due to the sheer number of combinations of input types and attributes.

[MDN InteractiveExample — HTML Demo: &lt;input type=&quot;text&quot;&gt;](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

```html interactive-example
<label for="name">Name (4 to 8 characters):</label>

<input
  type="text"
  id="name"
  name="name"
  required
  minlength="4"
  maxlength="8"
  size="10" />
```

```css interactive-example
label {
  display: block;
  font:
    1rem "Fira Sans",
    sans-serif;
}

input,
label {
  margin: 0.4rem 0;
}
```

## \<input> types

How an `<input>` works varies considerably depending on the value of its [`type`](#type) attribute, hence the different types are covered in their own separate reference pages. If this attribute is not specified, the default type adopted is `text`.

The available types are as follows:

<table class="no-markdown">
  <colgroup>
    <col />
    <col style="width: 50%" />
    <col />
  </colgroup>
  <thead>
    <tr>
      <th>Type</th>
      <th>Description</th>
      <th>Basic Examples</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[button](Web-HTML-Reference-Elements-input-button--2ecae0da2a.md)</td>
      <td>
        A push button with no default behavior displaying the value of the <a href="#value"><code>value</code></a> attribute, empty by default.
      </td>
      <td id="examplebutton">
        <pre class="brush: html hidden">
&#x3C;input type="button" name="button" value="Button" /></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[checkbox](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md)</td>
      <td>A checkbox allowing single values to be selected/deselected.</td>
      <td id="examplecheckbox">
        <pre class="brush: html hidden">
&#x3C;input type="checkbox" name="checkbox"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[color](Web-HTML-Reference-Elements-input-color--1d5881e49e.md)</td>
      <td>
        A control for specifying a color; opening a color picker when active in supporting browsers.
      </td>
      <td id="examplecolor">
        <pre class="brush: html hidden">
&#x3C;input type="color" name="color"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[date](Web-HTML-Reference-Elements-input-date--7151c95cc1.md)</td>
      <td>
        A control for entering a date (year, month, and day, with no time).
        Opens a date picker or numeric wheels for year, month, day when active
        in supporting browsers.
      </td>
      <td id="exampledate">
        <pre class="brush: html hidden">
&#x3C;input type="date" name="date"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>
        [datetime-local](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md)
      </td>
      <td>
        A control for entering a date and time, with no time zone. Opens a date
        picker or numeric wheels for date- and time-components when active in supporting browsers.
      </td>
      <td id="exampledtl">
        <pre class="brush: html hidden">
&#x3C;input type="datetime-local" name="datetime-local"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md)</td>
      <td>
        A field for editing an email address. Looks like a
        <code>text</code> input, but has validation parameters and relevant
        keyboard in supporting browsers and devices with dynamic keyboards.
      </td>
      <td id="exampleemail">
        <pre class="brush: html hidden">
&#x3C;input type="email" name="email"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md)</td>
      <td>
        A control that lets the user select a file.
        Use the <a href="#accept"><code>accept</code></a> attribute to define the types of files that the control can select.
      </td>
      <td id="examplefile">
        <pre class="brush: html hidden">
&#x3C;input type="file" accept="image/*, text/*" name="file"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[hidden](Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md)</td>
      <td>
        A control that is not displayed but whose value is submitted to the
        server. There is an example in the next column, but it's hidden!
      </td>
      <td id="examplehidden">
        <pre class="brush: html hidden">
&#x3C;input id="userId" name="userId" type="hidden" value="abc123" /></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[image](Web-HTML-Reference-Elements-input-image--550bb35701.md)</td>
      <td>
        A graphical <code>submit</code> button. Displays an image defined by the <code>src</code> attribute.
        The <a href="#alt"><code>alt</code></a> attribute displays if the image <a href="#src"><code>src</code></a> is missing.
      </td>
      <td id="exampleimage">
        <pre class="brush: html hidden">
&#x3C;input type="image" name="image" src="" alt="image input"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[month](Web-HTML-Reference-Elements-input-month--aac761fc8f.md)</td>
      <td>A control for entering a month and year, with no time zone.</td>
      <td id="examplemonth">
        <pre class="brush: html hidden">
&#x3C;input type="month" name="month"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[number](Web-HTML-Reference-Elements-input-number--8d2a0c8992.md)</td>
      <td>
        A control for entering a number. Displays a spinner and adds default
        validation. Displays a numeric keypad in some devices
        with dynamic keypads.
      </td>
      <td id="examplenumber">
        <pre class="brush: html hidden">
&#x3C;input type="number" name="number"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[password](Web-HTML-Reference-Elements-input-password--27217395f4.md)</td>
      <td>
        A single-line text field whose value is obscured.
        Will alert user if site is not secure.
      </td>
      <td id="examplepassword">
        <pre class="brush: html hidden">
&#x3C;input type="password" name="password"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[radio](Web-HTML-Reference-Elements-input-radio--0b301d254c.md)</td>
      <td>
        A radio button, allowing a single value to be selected out of multiple choices with the same <a href="#name"><code>name</code></a> value.
      </td>
      <td id="exampleradio">
        <pre class="brush: html hidden">
&#x3C;input type="radio" name="radio"/></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[range](Web-HTML-Reference-Elements-input-range--60f4d792b3.md)</td>
      <td>
        A control for entering a number whose exact value is not important.
        Displays as a range widget defaulting to the middle value.
        Used in conjunction <a href="#min"><code>min</code></a> and <a href="#max"><code>max</code></a> to define the range of acceptable values.
      </td>
      <td id="examplerange">
        <pre class="brush: html hidden">
&#x3C;input type="range" name="range" min="0" max="25"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[reset](Web-HTML-Reference-Elements-input-reset--ab9a7ebcf3.md)</td>
      <td>
        A button that resets the contents of the form to default values. Not recommended.
      </td>
      <td id="examplereset">
        <pre class="brush: html hidden">
&#x3C;input type="reset" name="reset"/></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[search](Web-HTML-Reference-Elements-input-search--99eaf97e4b.md)</td>
      <td>
        A single-line text field for entering search strings. Line-breaks are
        automatically removed from the input value. May include a delete icon in
        supporting browsers that can be used to clear the field. Displays a
        search icon instead of enter key on some devices with dynamic keypads.
      </td>
      <td id="examplesearch">
        <pre class="brush: html hidden">
&#x3C;input type="search" name="search"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md)</td>
      <td>A button that submits the form.</td>
      <td id="examplesubmit">
        <pre class="brush: html hidden">
&#x3C;input type="submit" name="submit"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[tel](Web-HTML-Reference-Elements-input-tel--6ea42513f0.md)</td>
      <td>
        A control for entering a telephone number. Displays a telephone keypad
        in some devices with dynamic keypads.
      </td>
      <td id="exampletel">
        <pre class="brush: html hidden">
&#x3C;input type="tel" name="tel"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[text](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md)</td>
      <td>
        The default value. A single-line text field. Line-breaks are
        automatically removed from the input value.
      </td>
      <td id="exampletext">
        <pre class="brush: html hidden">
&#x3C;input type="text" name="text"/></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[time](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md)</td>
      <td>A control for entering a time value with no time zone.</td>
      <td id="exampletime">
        <pre class="brush: html hidden">
&#x3C;input type="time" name="time"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[url](Web-HTML-Reference-Elements-input-url--05e02f204a.md)</td>
      <td>
        A field for entering a URL. Looks like a <code>text</code> input, but
        has validation parameters and relevant keyboard in supporting browsers
        and devices with dynamic keyboards.
      </td>
      <td id="exampleurl">
        <pre class="brush: html hidden">
&#x3C;input type="url" name="url"/></pre
        >
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <td>[week](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md)</td>
      <td>
        A control for entering a date consisting of a week-year number and a week number with no time zone.
      </td>
      <td id="exampleweek">
        <pre class="brush: html hidden">
&#x3C;input type="week" name="week"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
    <tr>
      <th colspan="3">Obsolete values</th>
    </tr>
    <tr>
      <td><code>datetime</code> *[deprecated]*</td>
      <td>
        A control for entering a date and time (hour, minute, second, and fraction of a second) based on UTC time zone.
      </td>
      <td id="exampledatetime">
        <pre class="brush: html hidden">
&#x3C;input type="datetime" name="datetime"/></pre>
        [Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)
      </td>
    </tr>
  </tbody>
</table>

## Attributes

The `<input>` element is so powerful because of its attributes; the [`type`](#type) attribute, described with examples above, being the most important. Since every `<input>` element, regardless of type, is based on the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface, they technically share the exact same set of attributes. However, in reality, most attributes have an effect on only a specific subset of input types. In addition, the way some attributes impact an input depends on the input type, impacting different input types in different ways.

This section provides a table listing all the attributes with a brief description. This table is followed by a list describing each attribute in greater detail, along with which input types they are associated with. Those that are common to most or all input types are defined in greater detail below. Attributes that are unique to particular input types—or attributes which are common to all input types but have special behaviors when used on a given input type—are instead documented on those types' pages.

Attributes for the `<input>` element include the [global HTML attributes](Web-HTML-Reference-Global_attributes--780384c16d.md) and additionally:

| Attribute                                     | Type(s)                                                                 | Description                                                                                           |
| --------------------------------------------- | ----------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| [`accept`](#accept)                           | `file`                                                                  | Hint for expected file type in file upload controls                                                   |
| [`alpha`](#alpha)                             | `color`                                                                 | Opacity of the color                                                                                  |
| [`alt`](#alt)                                 | `image`                                                                 | alt attribute for the image type. Required for accessibility                                          |
| [`autocapitalize`](#autocapitalize)           | all except `url`, `email`, and `password`                               | Controls automatic capitalization in inputted text.                                                   |
| [`autocomplete`](#autocomplete)               | all except `checkbox`, `radio`, and buttons                             | Hint for form autofill feature                                                                        |
| [`capture`](#capture)                         | `file`                                                                  | Media capture input method in file upload controls                                                    |
| [`checked`](#checked)                         | `checkbox`, `radio`                                                     | Whether the command or control is checked                                                             |
| [`colorspace`](#colorspace)                   | `color`                                                                 | The [color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) that should be used for selecting the color value |
| [`dirname`](#dirname)                         | `hidden`, `text`, `search`, `url`, `tel`, `email`                       | Name of form field to use for sending the element's directionality in form submission                 |
| [`disabled`](#disabled)                       | all                                                                     | Whether the form control is disabled                                                                  |
| [`form`](#form)                               | all                                                                     | Associates the control with a form element                                                            |
| [`formaction`](#formaction)                   | `image`, `submit`                                                       | URL to use for form submission                                                                        |
| [`formenctype`](#formenctype)                 | `image`, `submit`                                                       | Form data set encoding type to use for form submission                                                |
| [`formmethod`](#formmethod)                   | `image`, `submit`                                                       | HTTP method to use for form submission                                                                |
| [`formnovalidate`](#formnovalidate)           | `image`, `submit`                                                       | Bypass form control validation for form submission                                                    |
| [`formtarget`](#formtarget)                   | `image`, `submit`                                                       | Browsing context for form submission                                                                  |
| [`height`](#height)                           | `image`                                                                 | Same as height attribute for [img](Web-HTML-Reference-Elements-img--54b84efd38.md); vertical dimension                               |
| [`list`](#list)                               | all except `hidden`, `password`, `checkbox`, `radio`, and buttons       | Value of the id attribute of the [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) of autocomplete options                  |
| [`max`](#max)                                 | `date`, `month`, `week`, `time`, `datetime-local`, `number`, `range`    | Maximum value                                                                                         |
| [`maxlength`](#maxlength)                     | `text`, `search`, `url`, `tel`, `email`, `password`                     | Maximum length (number of characters) of `value`                                                      |
| [`min`](#min)                                 | `date`, `month`, `week`, `time`, `datetime-local`, `number`, `range`    | Minimum value                                                                                         |
| [`minlength`](#minlength)                     | `text`, `search`, `url`, `tel`, `email`, `password`                     | Minimum length (number of characters) of `value`                                                      |
| [`multiple`](#multiple)                       | `email`, `file`                                                         | Boolean. Whether to allow multiple values                                                             |
| [`name`](#name)                               | all                                                                     | Name of the form control. Submitted with the form as part of a name/value pair                        |
| [`pattern`](#pattern)                         | `text`, `search`, `url`, `tel`, `email`, `password`                     | Pattern the `value` must match to be valid                                                            |
| [`placeholder`](#placeholder)                 | `text`, `search`, `url`, `tel`, `email`, `password`, `number`           | Text that appears in the form control when it has no value set                                        |
| [`popovertarget`](#popovertarget)             | `button`                                                                | Designates an `<input type="button">` as a control for a popover element                              |
| [`popovertargetaction`](#popovertargetaction) | `button`                                                                | Specifies the action that a popover control should perform                                            |
| [`readonly`](#readonly)                       | all except `hidden`, `range`, `color`, `checkbox`, `radio`, and buttons | Boolean. The value is not editable                                                                    |
| [`required`](#required)                       | all except `hidden`, `range`, `color`, and buttons                      | Boolean. A value is required or must be checked for the form to be submittable                        |
| [`size`](#size)                               | `text`, `search`, `url`, `tel`, `email`, `password`                     | Size of the control                                                                                   |
| [`src`](#src)                                 | `image`                                                                 | Same as `src` attribute for [img](Web-HTML-Reference-Elements-img--54b84efd38.md); address of image resource                         |
| [`step`](#step)                               | `date`, `month`, `week`, `time`, `datetime-local`, `number`, `range`    | Incremental values that are valid                                                                     |
| [`switch`](#switch)                           | `checkbox`                                                              | Whether the checkbox input should be rendered as a switch                                             |
| [`type`](#type)                               | all                                                                     | Type of form control                                                                                  |
| [`value`](#value)                             | all except `image`                                                      | The value of the control. When specified in the HTML, corresponds to the initial value                |
| [`width`](#width)                             | `image`                                                                 | Same as `width` attribute for [img](Web-HTML-Reference-Elements-img--54b84efd38.md)                                                  |

A few additional non-standard attributes are listed following the descriptions of the standard attributes.

### Individual attributes

- [`accept`](Web-HTML-Reference-Attributes-accept--d543d233cf.md)
  - : Valid for the `file` input type only, the `accept` attribute defines which file types are selectable in a `file` upload control. See the [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input type.

- `alpha` *[experimental]*
  - : Valid for the `color` input type only, the `alpha` attribute provides the end user with the ability to set the opacity of the color being selected.

- `alt`
  - : Valid for the `image` button only, the `alt` attribute provides alternative text for the image, displaying the value of the attribute if the image [`src`](#src) is missing or otherwise fails to load. See the [image](Web-HTML-Reference-Elements-input-image--550bb35701.md) input type.

- `autocapitalize`
  - : Controls whether inputted text is automatically capitalized and, if so, in what manner. See the [`autocapitalize`](Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md) global attribute page for more information.

- [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md)
  - : (**Not** a Boolean attribute!) The [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) attribute takes as its value a space-separated string that describes what, if any, type of autocomplete functionality the input should provide. A typical implementation of autocomplete recalls previous values entered in the same input field, but more complex forms of autocomplete can exist. For instance, a browser could integrate with a device's contacts list to autocomplete `email` addresses in an email input field. See [`autocomplete`](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) for permitted values.

    The `autocomplete` attribute is valid on `hidden`, `text`, `search`, `url`, `tel`, `email`, `date`, `month`, `week`, `time`, `datetime-local`, `number`, `range`, `color`, and `password`. This attribute has no effect on input types that do not return numeric or text data, being valid for all input types except `checkbox`, `radio`, `file`, or any of the button types.

    See the [`autocomplete` attribute](Web-HTML-Reference-Attributes-autocomplete--34152da029.md) for additional information, including information on password security and how `autocomplete` is slightly different for `hidden` than for other input types.

- `autofocus`
  - : A Boolean attribute which, if present, indicates that the input should automatically have focus when the page has finished loading (or when the [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md) containing the element has been displayed).

    > [!NOTE]
    > An element with the `autofocus` attribute may gain focus before the [DOMContentLoaded](../web-api/Web-API-Document-DOMContentLoaded_event--fa78a994e5.md) event is fired.

    No more than one element in the document may have the `autofocus` attribute. If put on more than one element, the first one with the attribute receives focus.

    The `autofocus` attribute cannot be used on inputs of type `hidden`, since hidden inputs cannot be focused.

    > [!WARNING]
    > Automatically focusing a form control can confuse visually-impaired people using screen-reading technology and people with cognitive impairments. When `autofocus` is assigned, screen-readers "teleport" their user to the form control without warning them beforehand.

    Use careful consideration for accessibility when applying the `autofocus` attribute. Automatically focusing on a control can cause the page to scroll on load. The focus can also cause dynamic keyboards to display on some touch devices. While a screen reader will announce the label of the form control receiving focus, the screen reader will not announce anything before the label, and the sighted user on a small device will equally miss the context created by the preceding content.

- [`capture`](Web-HTML-Reference-Attributes-capture--eabe25cb5d.md)
  - : Introduced in the HTML Media Capture specification and valid for the `file` input type only, the `capture` attribute defines which media—microphone, video, or camera—should be used to capture a new file for upload with `file` upload control in supporting scenarios. See the [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input type.
- `checked`
  - : Valid for both `radio` and `checkbox` types, `checked` is a Boolean attribute. If present on a `radio` type, it indicates that the radio button is the currently selected one in the group of same-named radio buttons. If present on a `checkbox` type, it indicates that the checkbox is checked by default (when the page loads). It does _not_ indicate whether this checkbox is currently checked: if the checkbox's state is changed, this content attribute does not reflect the change. (Only the [`HTMLInputElement`'s `checked` IDL attribute](../web-api/Web-API-HTMLInputElement--598ee3757d.md) is updated.)

    > [!NOTE]
    > Unlike other input controls, a checkboxes and radio buttons value are only included in the submitted data if they are currently `checked`. If they are, the name and the value(s) of the checked controls are submitted.
    >
    > For example, if a checkbox whose `name` is `fruit` has a `value` of `cherry`, and the checkbox is checked, the form data submitted will include `fruit=cherry`. If the checkbox isn't active, it isn't listed in the form data at all. The default `value` for checkboxes and radio buttons is `on`.

- `colorspace` *[experimental]*
  - : Valid for the `color` input type only, the `colorspace` attribute specifies the [color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) that is used by the `type="color"` input. Possible [enumerated](../glossary/Glossary-Enumerated--ef6dcec200.md) values are:
    - `"limited-srgb"`: The color is in the [sRGB](../glossary/Glossary-RGB--2c5cf715e5.md) color space. This includes [rgb()](../web-css/Web-CSS-Reference-Values-color_value-rgb--decfe8417b.md), [hsl()](../web-css/Web-CSS-Reference-Values-color_value-hsl--83fe495589.md), [hwb()](../web-css/Web-CSS-Reference-Values-color_value-hwb--244577e662.md), and [hex-color](../web-css/Web-CSS-Reference-Values-hex-color--920ca3fa55.md) values. The color value is limited to 8-bits per `r`, `g`, and `b` component. This is the default.
    - `"display-p3"`: The [Display P3 color space](../glossary/Glossary-Color_space--ad2bcc55fd.md), e.g., `color(display-p3 1.84 -0.19 0.72 / 0.6)`

- [`dirname`](Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md)
  - : Valid for `hidden`, `text`, `search`, `url`, `tel`, and `email` input types, the `dirname` attribute enables the submission of the directionality of the element. When included, the form control will submit with two name/value pairs: the first being the [`name`](#name) and [`value`](#value), and the second being the value of the `dirname` attribute as the name, with a value of `ltr` or `rtl` as set by the browser.

    ```html
    <form action="page.html" method="post">
      <label>
        Fruit:
        <input type="text" name="fruit" dirname="fruit-dir" value="cherry" />
      </label>
      <input type="submit" />
    </form>
    <!-- page.html?fruit=cherry&fruit-dir=ltr -->
    ```

    When the form above is submitted, the input cause both the `name` / `value` pair of `fruit=cherry` and the `dirname` / direction pair of `fruit-dir=ltr` to be sent.
    For more information, see the [`dirname` attribute](Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md).

- [`disabled`](Web-HTML-Reference-Attributes-disabled--91db9ec82b.md)
  - : A Boolean attribute which, if present, indicates that the user should not be able to interact with the input. Disabled inputs are typically rendered with a dimmer color or using some other form of indication that the field is not available for use.

    Specifically, disabled inputs do not receive the [click](../web-api/Web-API-Element-click_event--d744aafd10.md) event, and disabled inputs are not submitted with the form.

    > [!NOTE]
    > Although not required by the specification, Firefox will by default [persist the dynamic disabled state](https://stackoverflow.com/questions/5985839/bug-with-firefox-disabled-attribute-of-input-not-resetting-when-refreshing) of an `<input>` across page loads. Use the [`autocomplete`](#autocomplete) attribute to control this feature.

- [`form`](Web-HTML-Reference-Attributes-form--7852e01183.md)
  - : A string specifying the [form](Web-HTML-Reference-Elements-form--e617bd7006.md) element with which the input is associated (that is, its **form owner**). This string's value, if present, must match the [`id`](#id) of a `<form>` element in the same document. If this attribute isn't specified, the `<input>` element is associated with the nearest containing form, if any.

    The `form` attribute lets you place an input anywhere in the document but have it included with a form elsewhere in the document.

    > [!NOTE]
    > An input can only be associated with one form.

- `formaction`
  - : Valid for the `image` and `submit` input types only. See the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) input type for more information.
- `formenctype`
  - : Valid for the `image` and `submit` input types only. See the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) input type for more information.
- `formmethod`
  - : Valid for the `image` and `submit` input types only. See the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) input type for more information.
- `formnovalidate`
  - : Valid for the `image` and `submit` input types only. See the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) input type for more information.
- `formtarget`
  - : Valid for the `image` and `submit` input types only. See the [submit](Web-HTML-Reference-Elements-input-submit--4379eb3f87.md) input type for more information.
- `height`
  - : Valid for the `image` input button only, the `height` is the height of the image file to display to represent the graphical submit button. See the [image](Web-HTML-Reference-Elements-input-image--550bb35701.md) input type.
- `id`
  - : Global attribute valid for all elements, including all the input types, it defines a unique identifier (ID) which must be unique in the whole document. Its purpose is to identify the element when linking. The value is used as the value of the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md)'s `for` attribute to link the label with the form control. See [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md).
- `inputmode`
  - : Global value valid for all elements, it provides a hint to browsers as to the type of virtual keyboard configuration to use when editing this element or its contents. Values include `none`, `text`, `tel`, `url`, `email`, `numeric`, `decimal`, and `search`.
- `list`
  - : The value given to the `list` attribute should be the [id](https://developer.mozilla.org/en-US/docs/Web/API/Element/id) of a [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element located in the same document. The `<datalist>` provides a list of predefined values to suggest to the user for this input. Any values in the list that are not compatible with the [`type`](#type) are not included in the suggested options. The values provided are suggestions, not requirements: users can select from this predefined list or provide a different value.

    It is valid on `text`, `search`, `url`, `tel`, `email`, `date`, `month`, `week`, `time`, `datetime-local`, `number`, `range`, and `color`.

    Per the specifications, the `list` attribute is not supported by the `hidden`, `password`, `checkbox`, `radio`, `file`, or any of the button types.

    Depending on the browser, the user may see a custom color palette suggested, tic marks along a range, or even an input that opens like a [select](Web-HTML-Reference-Elements-select--5496a62684.md) but allows for non-listed values. Check out the [browser compatibility table](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) for the other input types.

    See the [datalist](Web-HTML-Reference-Elements-datalist--1a5abb7417.md) element.

- [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)
  - : Valid for `date`, `month`, `week`, `time`, `datetime-local`, `number`, and `range`, it defines the greatest value in the range of permitted values. If the [`value`](#value) entered into the element exceeds this, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If the value of the `max` attribute isn't a number, then the element has no maximum value.

    There is a special case: if the data type is periodic (such as for dates or times), the value of `max` may be lower than the value of `min`, which indicates that the range may wrap around; for example, this allows you to specify a time range from 10 PM to 4 AM.

- [`maxlength`](Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md)
  - : Valid for `text`, `search`, `url`, `tel`, `email`, and `password`, it defines the maximum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the field. This must be an integer value of 0 or higher. If no `maxlength` is specified, or an invalid value is specified, the field has no maximum length. This value must also be greater than or equal to the value of `minlength`.

    The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text entered into the field is greater than `maxlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long. By default, browsers prevent users from entering more characters than allowed by the `maxlength` attribute. Constraint validation is only applied when the value is changed by the user. See [Client-side validation](#client-side_validation) for more information.

- [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md)
  - : Valid for `date`, `month`, `week`, `time`, `datetime-local`, `number`, and `range`, it defines the most negative value in the range of permitted values. If the [`value`](#value) entered into the element is less than this, the element fails [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). If the value of the `min` attribute isn't a number, then the element has no minimum value.

    This value must be less than or equal to the value of the `max` attribute. If the `min` attribute is present but is not specified or is invalid, no `min` value is applied. If the `min` attribute is valid and a non-empty value is less than the minimum allowed by the `min` attribute, constraint validation will prevent form submission. See [Client-side validation](#client-side_validation) for more information.

    There is a special case: if the data type is periodic (such as for dates or times), the value of `max` may be lower than the value of `min`, which indicates that the range may wrap around; for example, this allows you to specify a time range from 10 PM to 4 AM.

- [`minlength`](Web-HTML-Reference-Attributes-minlength--2526621378.md)
  - : Valid for `text`, `search`, `url`, `tel`, `email`, and `password`, it defines the minimum string length (measured in [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md)) that the user can enter into the entry field. This must be a non-negative integer value smaller than or equal to the value specified by `maxlength`. If no `minlength` is specified, or an invalid value is specified, the input has no minimum length.

    The input will fail [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md) if the length of the text entered into the field is fewer than `minlength` [UTF-16 code units](../glossary/Glossary-UTF-16--3319fd0697.md) long, preventing form submission. Constraint validation is only applied when the value is changed by the user. See [Client-side validation](#client-side_validation) for more information.

- [`multiple`](Web-HTML-Reference-Attributes-multiple--a55acaabc7.md)
  - : The Boolean `multiple` attribute, if set, means the user can enter comma separated email addresses in the email widget or can choose more than one file with the `file` input. See the [email](Web-HTML-Reference-Elements-input-email--fecb80ac4a.md) and [file](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md) input type.

- `name`
  - : A string specifying a name for the input control. This name is submitted along with the control's value when the form data is submitted.

    Consider the `name` a required attribute (even though it's not). If an input has no `name` specified, or `name` is empty, the input's value is not submitted with the form! (Disabled controls, unchecked radio buttons, unchecked checkboxes, and reset buttons are also not sent.)

    There are two special cases:
    1. `_charset_` : If used as the name of an `<input>` element of type [hidden](Web-HTML-Reference-Elements-input-hidden--c1a2e13ecb.md), the input's `value` is automatically set by the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) to the character encoding being used to submit the form.
    2. `isindex`: For historical reasons, the name [`isindex`](https://html.spec.whatwg.org/multipage/form-control-infrastructure.html#attr-fe-name) is not allowed.

    The [`name`](#name) attribute creates a unique behavior for radio buttons.

    Only one radio button in a same-named group of radio buttons can be checked at a time. Selecting any radio button in that group automatically deselects any currently-selected radio button in the same group. The value of that one checked radio button is sent along with the name if the form is submitted,

    When tabbing into a series of same-named group of radio buttons, if one is checked, that one will receive focus. If they aren't grouped together in source order, if one of the group is checked, tabbing into the group starts when the first one in the group is encountered, skipping all those that aren't checked. In other words, if one is checked, tabbing skips the unchecked radio buttons in the group. If none are checked, the radio button group receives focus when the first button in the same name group is reached.

    Once one of the radio buttons in a group has focus, using the arrow keys will navigate through all the radio buttons of the same name, even if the radio buttons are not grouped together in the source order.

    When an input element is given a `name`, that name becomes a property of the owning form element's [HTMLFormElement.elements](../web-api/Web-API-HTMLFormElement-elements--332b002d7b.md) property. If you have an input whose `name` is set to `guest` and another whose `name` is `hat-size`, the following code can be used:

    ```js
    let form = document.querySelector("form");

    let guestName = form.elements.guest;
    let hatSize = form.elements["hat-size"];
    ```

    When this code has run, `guestName` will be the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) for the `guest` field, and `hatSize` the object for the `hat-size` field.

    > [!WARNING]
    > Avoid giving form elements a `name` that corresponds to a built-in property of the form, since you would then override the predefined property or method with this reference to the corresponding input.

- [`pattern`](Web-HTML-Reference-Attributes-pattern--3d919a1cda.md)
  - : Valid for `text`, `search`, `url`, `tel`, `email`, and `password`, the `pattern` attribute is used to compile a regular expression that the input's [`value`](#value) must match in order for the value to pass [constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md). It must be a valid JavaScript regular expression, as used by the [RegExp](../web-javascript/Web-JavaScript-Reference-Global_Objects-RegExp--f37acdd183.md) type, and as documented in our [guide on regular expressions](../web-javascript/Web-JavaScript-Guide-Regular_expressions--5e871e81c9.md). No forward slashes should be specified around the pattern text. When compiling the regular expression:
    1. the pattern will be implicitly wrapped with `^(?:` and `)$`, such that the match is required against the _entire_ input value, i.e., `^(?:<pattern>)$`.
    2. the `'v'` flag is specified so that the pattern is treated as a sequence of Unicode code points, instead of as [ASCII](https://developer.mozilla.org/en-US/docs/Glossary/ASCII).

    If the `pattern` attribute is present but is not specified or is invalid, no regular expression is applied and this attribute is ignored completely. If the pattern attribute is valid and a non-empty value does not match the pattern, constraint validation will prevent form submission. If the [`multiple`](Web-HTML-Reference-Attributes-multiple--a55acaabc7.md) is present, the compiled regular expression is matched against each comma separated value.

    > [!NOTE]
    > If using the `pattern` attribute, inform the user about the expected format by including explanatory text nearby. You can also include a [`title`](#title) attribute to explain what the requirements are to match the pattern; most browsers will display this title as a tooltip. The visible explanation is required for accessibility. The tooltip is an enhancement.

    See [Client-side validation](#client-side_validation) for more information.

- [`placeholder`](Web-HTML-Reference-Attributes-placeholder--bb64f5569b.md)
  - : Valid for `text`, `search`, `url`, `tel`, `email`, `password`, and `number`, the `placeholder` attribute provides a brief hint to the user as to what kind of information is expected in the field. It should be a word or short phrase that provides a hint as to the expected type of data, rather than an explanation or prompt. The text _must not_ include carriage returns or line feeds. So for example if a field is expected to capture a user's first name, and its label is "First Name", a suitable placeholder might be "e.g., Mustafa".

    > [!NOTE]
    > The `placeholder` attribute is not as semantically useful as other ways to explain your form, and can cause unexpected technical issues with your content. See [Labels](#labels) for more information.

- `popovertarget`
  - : Turns an `<input type="button">` element into a popover control button; takes the ID of the popover element to control as its value. See the [Popover API](https://developer.mozilla.org/en-US/docs/Web/API/Popover%20API) landing page for more details. Establishing a relationship between a popover and its invoker button using the `popovertarget` attribute has two additional useful effects:
    - The browser creates an implicit [`aria-details`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-details--57f78f3e94.md) and [`aria-expanded`](../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes-aria-expanded--f570bf8730.md) relationship between popover and invoker, and places the popover in a logical position in the keyboard focus navigation order when shown. This makes the popover more accessible to keyboard and assistive technology (AT) users (see also [Popover accessibility features](../web-api/Web-API-Popover_API-Using--289f850fee.md)).
    - The browser creates an implicit anchor reference between the two, making it very convenient to position popovers relative to their controls using [CSS anchor positioning](../web-css/Web-CSS-Guides-Anchor_positioning--91b2a2291b.md). See [Popover anchor positioning](../web-api/Web-API-Popover_API-Using--289f850fee.md) for more details.

- `popovertargetaction`
  - : Specifies the action to be performed on a popover element being controlled by a control `<input type="button">`. Possible values are:
    - `"hide"`
      - : The button will hide a shown popover. If you try to hide an already hidden popover, no action will be taken.
    - `"show"`
      - : The button will show a hidden popover. If you try to show an already showing popover, no action will be taken.
    - `"toggle"`
      - : The button will toggle a popover between showing and hidden. If the popover is hidden, it will be shown; if the popover is showing, it will be hidden. If `popovertargetaction` is omitted, `"toggle"` is the default action that will be performed by the control button.

- [`readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md)
  - : A Boolean attribute which, if present, indicates that the user should not be able to edit the value of the input. The `readonly` attribute is supported by the `text`, `search`, `url`, `tel`, `email`, `date`, `month`, `week`, `time`, `datetime-local`, `number`, and `password` input types.

    See the [HTML attribute: `readonly`](Web-HTML-Reference-Attributes-readonly--0590d48c6e.md) for more information.

- [`required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md)
  - : `required` is a Boolean attribute which, if present, indicates that the user must specify a value for the input before the owning form can be submitted. The `required` attribute is supported by `text`, `search`, `url`, `tel`, `email`, `date`, `month`, `week`, `time`, `datetime-local`, `number`, `password`, `checkbox`, `radio`, and `file` inputs.

    See [Client-side validation](#client-side_validation) and the [HTML attribute: `required`](Web-HTML-Reference-Attributes-required--f011ed4fd1.md) for more information.

- [`size`](Web-HTML-Reference-Attributes-size--bbfb12b4a4.md)
  - : Valid for `email`, `password`, `tel`, `url`, and `text`, the `size` attribute specifies how much of the input is shown. Basically creates same result as setting CSS [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) property with a few specialties. The actual unit of the value depends on the input type. For `password` and `text`, it is a number of characters (or `em` units) with a default value of `20`, and for others, it is pixels (or `px` units). CSS `width` takes precedence over the `size` attribute.

- `src`
  - : Valid for the `image` input button only, the `src` is string specifying the URL of the image file to display to represent the graphical submit button. See the [image](Web-HTML-Reference-Elements-input-image--550bb35701.md) input type.

- [`step`](Web-HTML-Reference-Attributes-step--2df54bf0ca.md)
  - : Valid for `date`, `month`, `week`, `time`, `datetime-local`, `number`, and `range`, the [`step`](Web-HTML-Reference-Attributes-step--2df54bf0ca.md) attribute is a number that specifies the granularity that the value must adhere to. Only values which are a whole number of steps from the step base are valid. The step base is [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) if specified, [`value`](#value) otherwise, or `0` if neither is provided (except for `week`, which has a default step base of −259,200,000, representing the start of week `1970-W01`).

    If not explicitly included:
    - `step` defaults to 1 for `number` and `range`.
    - Each date/time input type has a default `step` value appropriate for the type; see the individual input pages: [`date`](Web-HTML-Reference-Elements-input-date--7151c95cc1.md), [`datetime-local`](Web-HTML-Reference-Elements-input-datetime-local--f36cc14d83.md), [`month`](Web-HTML-Reference-Elements-input-month--aac761fc8f.md), [`time`](Web-HTML-Reference-Elements-input-time--377fc4fbeb.md), and [`week`](Web-HTML-Reference-Elements-input-week--0fe8b03d83.md).

    The value must be a positive number—integer or float—or the special value `any`, which means no stepping is implied, and any value is allowed (barring other constraints, such as [`min`](Web-HTML-Reference-Attributes-min--120cfcf429.md) and [`max`](Web-HTML-Reference-Attributes-max--2f82ad3f6b.md)).

    For example, if you have `<input type="number" min="10" step="2">`, then any even integer, `10` or greater, is valid. If omitted, `<input type="number">`, any integer is valid, but floats (like `4.2`) are not valid, because `step` defaults to `1`. For `4.2` to be valid, `step` would have had to be set to `any`, 0.1, 0.2, or the `min` value would have had to be a number ending in `.2`, such as `<input type="number" min="-5.2">`.

    > [!NOTE]
    > When the data entered by the user doesn't adhere to the stepping configuration, the value is considered invalid in constraint validation and will match the `:invalid` pseudoclass.

    See [Client-side validation](#client-side_validation) for more information.

- [`switch`](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) *[experimental]* [Upstream template: non-standard_inline]
  - : Valid for `checkbox` input only, `switch` is a Boolean attribute that indicates whether the checkbox input should be rendered as a switch.

    > [!NOTE]
    > This attribute is still experimental and has limited browser support. The attribute is ignored on unsupported browsers.

- `tabindex`
  - : Global attribute valid for all elements, including all the input types, an integer attribute indicating if the element can take input focus (is focusable), if it should participate to sequential keyboard navigation. As all input types except for input of type hidden are focusable, this attribute should not be used on form controls, because doing so would require the management of the focus order for all elements within the document with the risk of harming usability and accessibility if done incorrectly.

- `title`
  - : Global attribute valid for all elements, including all input types, containing a text representing advisory information related to the element it belongs to. Such information can typically, but not necessarily, be presented to the user as a tooltip. The title should NOT be used as the primary explanation of the purpose of the form control. Instead, use the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element with a `for` attribute set to the form control's [`id`](#id) attribute. See [Labels](#labels) below.

- `type`
  - : A string specifying the type of control to render. For example, to create a checkbox, a value of `checkbox` is used. If omitted (or an unknown value is specified), the input type `text` is used, creating a plaintext input field.

    Permitted values are listed in [Input types](#input_types) above.

- `value`
  - : The input control's value. When specified in the HTML, this is the initial value, and from then on it can be altered or retrieved at any time using JavaScript to access the respective [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) object's `value` property. The `value` attribute is always optional, though should be considered mandatory for `checkbox`, `radio`, and `hidden`.

- `webkitdirectory`
  - : The Boolean `webkitdirectory` attribute, if present, indicates that only directories should be available to be selected by the user in the file picker interface. See [HTMLInputElement.webkitdirectory](../web-api/Web-API-HTMLInputElement-webkitdirectory--04d8841550.md) for additional details and examples.

    > [!NOTE]
    > `webkitdirectory` is defined in the [File and Directory Entries API](../web-api/Web-API-File_and_Directory_Entries_API--41e40f50c8.md). It's named `webkitdirectory` because of its origins as a Chrome-specific API. It is now available in all browsers.

- `width`
  - : Valid for the `image` input button only, the `width` is the width of the image file to display to represent the graphical submit button. See the [image](Web-HTML-Reference-Elements-input-image--550bb35701.md) input type.

### Non-standard attributes

The following non-standard attributes are also available on some browsers. As a general rule, you should avoid using them unless it can't be helped.

<table class="no-markdown">
  <thead>
    <tr>
      <th scope="col">Attribute</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="#incremental"><code>incremental</code></a></td>
      <td>
        Whether or not to send repeated [search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/search_event) events to allow updating live search results while the user is still editing the value of the field.
        <strong>WebKit and Blink only (Safari, Chrome, Opera, etc.).</strong>
      </td>
    </tr>
    <tr>
      <td><code>mozactionhint</code> *[deprecated]*</td>
      <td>
        <p>A string indicating the type of action that will be taken when the user
        presses the <kbd>Enter</kbd> or <kbd>Return</kbd> key while editing the
        field; this is used to determine an appropriate label for that key on a
        virtual keyboard. <strong>Since this attribute is deprecated, use <a href="Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md"><code>enterkeyhint</code></a> instead.</strong></p>
      </td>
    </tr>
    <tr>
      <td><a href="#orient"><code>orient</code></a></td>
      <td>
        Sets the orientation of the range slider. <strong>Firefox only</strong>.
      </td>
    </tr>
    <tr>
      <td><a href="#results"><code>results</code></a></td>
      <td>
        The maximum number of items that should be displayed in the drop-down list of previous search queries. <strong>Safari only.</strong>
      </td>
    </tr>
  </tbody>
</table>

- `incremental` [Upstream template: non-standard_inline]
  - : The Boolean attribute `incremental` is a WebKit and Blink extension (so supported by Safari, Opera, Chrome, etc.) which, if present, tells the [user agent](https://developer.mozilla.org/en-US/docs/Glossary/user%20agent) to process the input as a live search. As the user edits the value of the field, the user agent sends [search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/search_event) events to the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) object representing the search box. This allows your code to update the search results in real time as the user edits the search.

    If `incremental` is not specified, the [search](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/search_event) event is only sent when the user explicitly initiates a search (such as by pressing the <kbd>Enter</kbd> or <kbd>Return</kbd> key while editing the field).

    The `search` event is rate-limited so that it is not sent more frequently than an implementation-defined interval.

- `orient` [Upstream template: non-standard_inline]
  - : Similar to the -moz-orient non-standard CSS property impacting the [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) and [meter](Web-HTML-Reference-Elements-meter--b17168a103.md) elements, the `orient` attribute defines the orientation of the range slider. Values include `horizontal`, meaning the range is rendered horizontally, and `vertical`, where the range is rendered vertically. See [Creating vertical form controls](../web-css/Web-CSS-Guides-Writing_modes-Vertical_controls--33440b42da.md) for a modern approach to creating vertical form controls.

- `results` [Upstream template: non-standard_inline]
  - : The `results` attribute—supported only by Safari—is a numeric value that lets you override the maximum number of entries to be displayed in the `<input>` element's natively-provided drop-down menu of previous search queries.

    The value must be a non-negative decimal number. If not provided, or an invalid value is given, the browser's default maximum number of entries is used.

## Methods

The following methods are provided by the [HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md) interface which represents `<input>` elements in the DOM. Also available are those methods specified by the parent interfaces, [HTMLElement](../web-api/Web-API-HTMLElement--e83df8ee38.md), [Element](../web-api/Web-API-Element--269bf6482f.md), [Node](../web-api/Web-API-Node--b814dc1657.md), and [EventTarget](../web-api/Web-API-EventTarget--2559768534.md).

- [checkValidity()](../web-api/Web-API-HTMLInputElement-checkValidity--2cc7ce0b6f.md)
  - : Returns `true` if the element's value passes validity checks; otherwise, returns `false` and fires an [invalid](../web-api/Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element.
- [reportValidity()](../web-api/Web-API-HTMLInputElement-reportValidity--b7ea88b271.md)
  - : Returns `true` if the element's value passes validity checks; otherwise, returns `false`, fires an [invalid](../web-api/Web-API-HTMLInputElement-invalid_event--fb00159f38.md) event at the element, and (if the event isn't canceled) reports the problem to the user.
- [select()](https://developer.mozilla.org/en-US/docs/Web/API/HTMLInputElement/select)
  - : Selects the entire content of the `<input>` element, if the element's content is selectable. For elements with no selectable text content (such as a visual color picker or calendar date input), this method does nothing.
- [setCustomValidity()](../web-api/Web-API-HTMLInputElement-setCustomValidity--6af747ecae.md)
  - : Sets a custom message to display if the input element's value isn't valid.
- [setRangeText()](../web-api/Web-API-HTMLInputElement-setRangeText--e88af7a9b3.md)
  - : Sets the contents of the specified range of characters in the input element to a given string. A `selectMode` parameter is available to allow controlling how the existing content is affected.
- [setSelectionRange()](../web-api/Web-API-HTMLInputElement-setSelectionRange--22ef13943d.md)
  - : Selects the specified range of characters within a textual input element. Does nothing for inputs which aren't presented as text input fields.
- [showPicker()](../web-api/Web-API-HTMLInputElement-showPicker--c00152fc72.md)
  - : Displays the browser picker for the input element that would normally be displayed when the element is selected, but triggered from a button press or other user interaction.
- [stepDown()](../web-api/Web-API-HTMLInputElement-stepDown--ea0c0dd800.md)
  - : Decrements the value of a numeric input by one, by default, or by the specified number of units.
- [stepUp()](../web-api/Web-API-HTMLInputElement-stepUp--3982e8899b.md)
  - : Increments the value of a numeric input by one or by the specified number of units.

## CSS

Inputs, being replaced elements, have a few features not applicable to non form elements. There are CSS selectors that can specifically target form controls based on their UI features, also known as UI pseudo-classes. The input element can also be targeted by type with attribute selectors. There are some properties that are especially useful as well.

### UI pseudo-classes

<table class="no-markdown">
  <caption>
    Pseudo-classes relevant to the
    <code>&#x3C;input></code>
    element:
  </caption>
  <thead>
    <tr>
      <th>Pseudo-class</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>[:enabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:enabled)</td>
      <td>
        Any currently enabled element that can be activated (selected, clicked
        on, typed into, etc.) or accept focus and also has a disabled state, in
        which it can't be activated or accept focus.
      </td>
    </tr>
    <tr>
      <td>[:disabled](https://developer.mozilla.org/en-US/docs/Web/CSS/:disabled)</td>
      <td>
        Any currently disabled element that has an enabled state, meaning it
        otherwise could be activated (selected, clicked on, typed into, etc.) or
        accept focus were it not disabled.
      </td>
    </tr>
    <tr>
      <td>[:read-only](../web-css/Web-CSS-Reference-Selectors--read-only--5adfe63738.md)</td>
      <td>Element not editable by the user</td>
    </tr>
    <tr>
      <td>[:read-write](../web-css/Web-CSS-Reference-Selectors--read-write--29cfbadbdf.md)</td>
      <td>Element that is editable by the user.</td>
    </tr>
    <tr>
      <td>[:placeholder-shown](https://developer.mozilla.org/en-US/docs/Web/CSS/:placeholder-shown)</td>
      <td>
        Element that is currently displaying <a href="#placeholder"><code>placeholder</code> text</a>,
        including <code>&#x3C;input></code> and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements with the <a href="#placeholder"><code>placeholder</code></a> attribute present that has, as yet, no value.
      </td>
    </tr>
    <tr>
      <td>[:default](../web-css/Web-CSS-Reference-Selectors--default--5ee23548c1.md)</td>
      <td>
        Form elements that are the default in a group of related elements.
        Matches [checkbox](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) and
        [radio](Web-HTML-Reference-Elements-input-radio--0b301d254c.md) input types that
        were checked on page load or render.
      </td>
    </tr>
    <tr>
      <td>[:checked](../web-css/Web-CSS-Reference-Selectors--checked--8db3775ace.md)</td>
      <td>
        Matches [checkbox](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) and
        [radio](Web-HTML-Reference-Elements-input-radio--0b301d254c.md) input types that
        are currently checked (and the [option](Web-HTML-Reference-Elements-option--fc17878b99.md) in a
        [select](Web-HTML-Reference-Elements-select--5496a62684.md) that is currently selected).
      </td>
    </tr>
    <tr>
      <td>[:indeterminate](../web-css/Web-CSS-Reference-Selectors--indeterminate--1a79eeb29a.md)</td>
      <td>
        [checkbox](Web-HTML-Reference-Elements-input-checkbox--64e2970395.md) elements
        whose indeterminate property is set to true by JavaScript,
        [radio](Web-HTML-Reference-Elements-input-radio--0b301d254c.md) elements, when all
        radio buttons with the same name value in the form are unchecked, and
        [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md) elements in an indeterminate state
      </td>
    </tr>
    <tr>
      <td>[:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md)</td>
      <td>
        Form controls that can have constraint validation applied and are
        currently valid.
      </td>
    </tr>
    <tr>
      <td>[:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md)</td>
      <td>
        Form controls that have constraint validation applied and are currently
        not valid. Matches a form control whose value doesn't match the
        constraints set on it by its attributes, such as
        <a href="#required"><code>required</code></a>,
        <a href="#pattern"><code>pattern</code></a>,
        <a href="#step"><code>step</code></a> and <a href="#max"><code>max</code></a>.
      </td>
    </tr>
    <tr>
      <td>[:in-range](../web-css/Web-CSS-Reference-Selectors--in-range--a130b18a9d.md)</td>
      <td>
        A non-empty input whose current value is within the range limits
        specified by the <a href="#min"><code>min</code></a> and <a href="#max"><code>max</code></a> attributes and the <a href="#step"><code>step</code></a>.
      </td>
    </tr>
    <tr>
      <td>[:out-of-range](https://developer.mozilla.org/en-US/docs/Web/CSS/:out-of-range)</td>
      <td>
        A non-empty input whose current value is NOT within the range limits
        specified by the <a href="#min"><code>min</code></a>
        and <a href="#max"><code>max</code></a> attributes or
        does not adhere to the <a href="#step"><code>step</code></a> constraint.
      </td>
    </tr>
    <tr>
      <td>[:required](../web-css/Web-CSS-Reference-Selectors--required--e7e4df0149.md)</td>
      <td>
        <code>&#x3C;input></code>, [select](Web-HTML-Reference-Elements-select--5496a62684.md), or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element that has the <a href="#required"><code>required</code></a> attribute set on it.
        Only matches elements that can be required.
        The attribute included on a non-requirable element will not make for a match.
      </td>
    </tr>
    <tr>
      <td>[:optional](../web-css/Web-CSS-Reference-Selectors--optional--ff5fa96fbc.md)</td>
      <td>
        <code>&#x3C;input></code>, [select](Web-HTML-Reference-Elements-select--5496a62684.md), or
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) element that does NOT have the <a href="#required"><code>required</code></a> attribute set on it.
        Does not match elements that can't be required.
      </td>
    </tr>
    <tr>
      <td>[:blank](https://developer.mozilla.org/en-US/docs/Web/CSS/:blank)</td>
      <td>
        <code>&#x3C;input></code> and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements that currently have no value.
      </td>
    </tr>
    <tr>
      <td>[:user-invalid](https://developer.mozilla.org/en-US/docs/Web/CSS/:user-invalid)</td>
      <td>
        Similar to <code>:invalid</code>, but is activated on blur. Matches
        invalid input but only after the user interaction, such as by focusing
        on the control, leaving the control, or attempting to submit the form
        containing the invalid control.
      </td>
    </tr>
    <tr>
      <td>[:open](../web-css/Web-CSS-Reference-Selectors--open--2f985f79c4.md)</td>
      <td>
        <code>&lt;input&gt;</code> elements that display a picker for the user to choose a value from (for example <a href="Web-HTML-Reference-Elements-input-color--1d5881e49e.md"><code>&lt;input type="color"&gt;</code></a>) — but only when the element is in the open state, that is, when the picker is displayed.
      </td>
    </tr>
  </tbody>
</table>

#### Pseudo-classes example

We can style a checkbox label based on whether the checkbox is checked or not. In this example, we are styling the [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) and [font-weight](https://developer.mozilla.org/en-US/docs/Web/CSS/font-weight) of the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) that comes immediately after a checked input. We haven't applied any styles if the `input` is not checked.

```html hidden
<input id="checkboxInput" type="checkbox" />
<label for="checkboxInput">Toggle the checkbox on and off</label>
```

```css
input:checked + label {
  color: red;
  font-weight: bold;
}
```

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

### Attribute selectors

It is possible to target different types of form controls based on their [`type`](#type) using [attribute selectors](../learn_web_development/Learn_web_development-Core-Styling_basics-Attribute_selectors--58386821bc.md). CSS attribute selectors match elements based on either just the presence of an attribute or the value of a given attribute.

```css
/* matches a password input */
input[type="password"] {
}

/* matches a form control whose valid values are limited to a range of values */
input[min][max] {
}

/* matches a form control with a pattern attribute */
input[pattern] {
}
```

### ::placeholder

By default, the appearance of placeholder text is a translucent or light gray. The [::placeholder](../web-css/Web-CSS-Reference-Selectors--placeholder--604f737db2.md) pseudo-element is the input's [`placeholder` text](#placeholder). It can be styled with a limited subset of CSS properties.

```css
::placeholder {
  color: blue;
}
```

Only the subset of CSS properties that apply to the [::first-line](../web-css/Web-CSS-Reference-Selectors--first-line--ac44483be4.md) pseudo-element can be used in a rule using `::placeholder` in its selector.

### caret-color

A property specific to text entry-related elements is the CSS [caret-color](../web-css/Web-CSS-Reference-Properties-caret-color--ec352452fe.md) property, which lets you set the color used to draw the text input caret:

#### HTML

```html
<label for="textInput">Note the red caret:</label>
<input id="textInput" class="custom" size="32" />
```

#### CSS

```css
input.custom {
  caret-color: red;
  font:
    16px "Helvetica",
    "Arial",
    sans-serif;
}
```

#### Result

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

### field-sizing

The [field-sizing](../web-css/Web-CSS-Reference-Properties-field-sizing--21437a07df.md) property enables you to control the sizing behavior of form inputs (i.e., they are given a default preferred size by default.) This property enables you to override the default behavior, allowing form controls to adjust in size to fit their contents.

This property is typically used to create form fields that shrinkwrap their content and grow as more text is entered. This works with input types that accept direct text input (for example, [`text`](Web-HTML-Reference-Elements-input-text--c1b113d6dd.md) and [`url`](Web-HTML-Reference-Elements-input-url--05e02f204a.md)), input type [`file`](Web-HTML-Reference-Elements-input-file--04f6cdd7d6.md), and [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md) elements.

### object-position and object-fit

In certain cases (typically involving non-textual inputs and specialized interfaces), the `<input>` element is a [replaced element](https://developer.mozilla.org/en-US/docs/Glossary/replaced%20elements). When it is, the position and size of the element's size and positioning within its frame can be adjusted using the CSS [object-position](../web-css/Web-CSS-Reference-Properties-object-position--befd35a627.md) and [object-fit](../web-css/Web-CSS-Reference-Properties-object-fit--6391e771d4.md) properties.

### Styling

For more information about adding color to elements in HTML, see:

- [Applying color to HTML elements using CSS](../web-css/Web-CSS-Guides-Colors-Applying_color--16154875a8.md).

Also see:

- [Styling HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
- [Advanced styling for HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Advanced_form_styling--9a06c8b0e3.md) and

## Additional features

### Labels

Labels are needed to associate assistive text with an `<input>`. The [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element provides explanatory information about a form field that is _always_ appropriate (aside from any layout concerns you have). It's never a bad idea to use a `<label>` to explain what should be entered into an `<input>` or [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md).

#### Associated labels

The semantic pairing of `<input>` and `<label>` elements is useful for assistive technologies such as screen readers. By pairing them using the `<label>`'s [`for`](Web-HTML-Reference-Elements-label--70bed8b2b6.md) attribute, you bond the label to the input in a way that lets screen readers describe inputs to users more precisely.

It does not suffice to have plain text adjacent to the `<input>` element. Rather, usability and accessibility requires the inclusion of either implicit or explicit [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md):

```html
<!-- inaccessible -->
<p>Enter your name: <input id="name" type="text" size="30" /></p>

<!-- implicit label -->
<p>
  <label>Enter your name: <input id="name" type="text" size="30" /></label>
</p>

<!-- explicit label -->
<p>
  <label for="name">Enter your name: </label>
  <input id="name" type="text" size="30" />
</p>
```

The first example is inaccessible: no relationship exists between the prompt and the `<input>` element.

In addition to an accessible name, the label provides a larger 'hit' area for mouse and touch screen users to click on or touch. By pairing a `<label>` with an `<input>`, clicking on either one will focus the `<input>`. If you use plain text to "label" your input, this won't happen. Having the prompt part of the activation area for the input is helpful for people with motor control conditions.

As web developers, it's important that we never assume that people will know all the things that we know. The diversity of people using the web—and by extension your website—practically guarantees that some of your site's visitors will have some variation in thought processes and/or circumstances that leads them to interpret your forms very differently from you without clear and properly-presented labels.

#### Placeholders are not accessible

The [`placeholder`](#placeholder) attribute lets you specify text that appears within the `<input>` element's content area itself when it is empty. The placeholder should never be required to understand your forms. It is not a label, and should not be used as a substitute, because it isn't. The placeholder is used to provide a hint as to what an inputted value should look like, not an explanation or prompt.

Not only is the placeholder not accessible to screen readers, but once the user enters any text into the form control, or if the form control already has a value, the placeholder disappears. Browsers with automatic page translation features may skip over attributes when translating, meaning the `placeholder` may not get translated.

> [!NOTE]
> Don't use the [`placeholder`](#placeholder) attribute if you can avoid it. If you need to label an `<input>` element, use the [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md) element.

### Client-side validation

> [!WARNING]
> Client-side validation is useful, but it does _not_ guarantee that the server will receive valid data. If the data must be in a specific format, _always_ verify it also on the server-side, and return a [`400` HTTP response](../web-http/Web-HTTP-Reference-Status-400--950499ac5d.md) if the format is invalid.

In addition to using CSS to style inputs based on the [:valid](../web-css/Web-CSS-Reference-Selectors--valid--fad9a971d3.md) or [:invalid](../web-css/Web-CSS-Reference-Selectors--invalid--297d200ea7.md) UI states based on the current state of each input, as noted in the [UI pseudo-classes](#ui_pseudo-classes) section above, the browser provides for client-side validation on (attempted) form submission. On form submission, if there is a form control that fails constraint validation, supporting browsers will display an error message on the first invalid form control; displaying a default message based on the error type, or a message set by you.

Some input types and other attributes place limits on what values are valid for a given input. For example, `<input type="number" min="2" max="10" step="2">` means only the number 2, 4, 6, 8, or 10 are valid. Several errors could occur, including a `rangeUnderflow` error if the value is less than 2, `rangeOverflow` if greater than 10, `stepMismatch` if the value is a number between 2 and 10, but not an even integer (does not match the requirements of the `step` attribute), or `typeMismatch` if the value is not a number.

For the input types whose domain of possible values is periodic (that is, at the highest possible value, the values wrap back around to the beginning rather than ending), it's possible for the values of the [`max`](#max) and [`min`](#min) properties to be reversed, which indicates that the range of permitted values starts at `min`, wraps around to the lowest possible value, then continues on until `max` is reached. This is particularly useful for dates and times, such as when you want to allow the range to be from 8 PM to 8 AM:

```html
<input type="time" min="20:00" max="08:00" name="overnight" />
```

Specific attributes and their values can lead to a specific error [ValidityState](../web-api/Web-API-ValidityState--8e18cc259e.md):

<table class="no-markdown">
  <caption>
    Validity object errors depend on the <code>&lt;input&gt;</code>
    attributes and their values:
  </caption>
  <thead>
    <tr>
      <th scope="col">Attribute</th>
      <th scope="col">Relevant property</th>
      <th scope="col">Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><a href="#max"><code>max</code></a></td>
      <td>[validityState.rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md)</td>
      <td>
        Occurs when the value is greater than the maximum value as defined by
        the <code>max</code> attribute
      </td>
    </tr>
    <tr>
      <td><a href="#maxlength"><code>maxlength</code></a></td>
      <td>[validityState.tooLong](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md)</td>
      <td>
        Occurs when the number of characters is greater than the number allowed by the <code>maxlength</code> property
      </td>
    </tr>
    <tr>
      <td><a href="#min"><code>min</code></a></td>
      <td>[validityState.rangeUnderflow](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md)</td>
      <td>
        Occurs when the value is less than the minimum value as defined by the <code>min</code> attribute
      </td>
    </tr>
    <tr>
      <td><a href="#minlength"><code>minlength</code></a></td>
      <td>[validityState.tooShort](../web-api/Web-API-ValidityState-tooShort--e32da61840.md)</td>
      <td>
        Occurs when the number of characters is less than the number required by the <code>minlength</code> property
      </td>
    </tr>
    <tr>
      <td><a href="#pattern"><code>pattern</code></a></td>
      <td>[validityState.patternMismatch](../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md)</td>
      <td>
        Occurs when a pattern attribute is included with a valid regular expression and the <code>value</code> does not match it.
      </td>
    </tr>
    <tr>
      <td><a href="#required"><code>required</code></a></td>
      <td>[validityState.valueMissing](../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md)</td>
      <td>
        Occurs when the <code>required</code> attribute is present but the value is <code>null</code> or radio or checkbox is not checked.
      </td>
    </tr>
    <tr>
      <td><a href="#step"><code>step</code></a></td>
      <td>[validityState.stepMismatch](../web-api/Web-API-ValidityState-stepMismatch--1258246799.md)</td>
      <td>
        The value doesn't match the step increment. Increment default is <code>1</code>, so only integers are valid on <code>type="number"</code>
        is step is not included. <code>step="any"</code> will never throw this error.
      </td>
    </tr>
    <tr>
      <td><a href="#type"><code>type</code></a></td>
      <td>[validityState.typeMismatch](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md)</td>
      <td>
        Occurs when the value is not of the correct type, for example an email does not contain an <code>@</code> or a url doesn't contain a protocol.
      </td>
    </tr>
  </tbody>
</table>

If a form control doesn't have the `required` attribute, no value, or an empty string, is not invalid. Even if the above attributes are present, with the exception of `required`, an empty string will not lead to an error.

We can set limits on what values we accept, and supporting browsers will natively validate these form values and alert the user if there is a mistake when the form is submitted.

In addition to the errors described in the table above, the `validityState` interface contains the `badInput`, `valid`, and `customError` boolean readonly properties. The validity object includes:

- [validityState.valueMissing](../web-api/Web-API-ValidityState-valueMissing--3b9c8bfbd9.md)
- [validityState.typeMismatch](../web-api/Web-API-ValidityState-typeMismatch--837df3063e.md)
- [validityState.patternMismatch](../web-api/Web-API-ValidityState-patternMismatch--a9bb9e3ff6.md)
- [validityState.tooLong](../web-api/Web-API-ValidityState-tooLong--0a966e0bda.md)
- [validityState.tooShort](../web-api/Web-API-ValidityState-tooShort--e32da61840.md)
- [validityState.rangeUnderflow](../web-api/Web-API-ValidityState-rangeUnderflow--bd20a08f38.md)
- [validityState.rangeOverflow](../web-api/Web-API-ValidityState-rangeOverflow--63f4356292.md)
- [validityState.stepMismatch](../web-api/Web-API-ValidityState-stepMismatch--1258246799.md)
- [validityState.badInput](../web-api/Web-API-ValidityState-badInput--2e4769532d.md)
- [validityState.valid](../web-api/Web-API-ValidityState--8e18cc259e.md)
- [validityState.customError](../web-api/Web-API-ValidityState--8e18cc259e.md)

For each of these Boolean properties, a value of `true` indicates that the specified reason validation may have failed is true, with the exception of the `valid` property, which is `true` if the element's value obeys all constraints.

If there is an error, supporting browsers will both alert the user and prevent the form from being submitted. A word of caution: if a custom error is set to a truthy value (anything other than the empty string or `null`), the form will be prevented from being submitted. If there is no custom error message, and none of the other properties return true, `valid` will be true, and the form can be submitted.

```js
function validate(input) {
  let validityState = input.validity;
  if (validityState.valueMissing) {
    input.setCustomValidity("A value is required");
  } else if (validityState.rangeUnderflow) {
    input.setCustomValidity("Your value is too low");
  } else if (validityState.rangeOverflow) {
    input.setCustomValidity("Your value is too high");
  } else {
    input.setCustomValidity("");
  }
}
```

The last line, setting the custom validity message to the empty string is vital. If the user makes an error, and the validity is set, it will fail to submit, even if all the values are valid, until the message is `null`.

#### Custom validation error example

If you want to present a custom error message when a field fails to validate, you need to use the [Constraint Validation API](../learn_web_development/Learn_web_development-Extensions-Forms-Form_validation--fa86718ae3.md) available on `<input>` (and related) elements. Take the following form:

```html
<form>
  <label for="name">Enter username (upper and lowercase letters): </label>
  <input type="text" name="name" id="name" required pattern="[A-Za-z]+" />
  <button>Submit</button>
</form>
```

```js hidden
document.querySelector("form").addEventListener("submit", (event) => {
  event.preventDefault();
});
```

The basic HTML form validation features will cause this to produce a default error message if you try to submit the form with either no valid filled in, or a value that does not match the `pattern`.

If you wanted to instead display custom error messages, you could use JavaScript like the following:

```js
const nameInput = document.querySelector("input");

nameInput.addEventListener("input", () => {
  nameInput.setCustomValidity("");
  nameInput.checkValidity();
});

nameInput.addEventListener("invalid", () => {
  if (nameInput.value === "") {
    nameInput.setCustomValidity("Enter your username!");
  } else {
    nameInput.setCustomValidity(
      "Usernames can only contain upper and lowercase letters. Try again!",
    );
  }
});
```

The example renders like so:

[Interactive live sample — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

In brief:

- We check the valid state of the input element every time its value is changed by running the `checkValidity()` method via the `input` event handler.
- If the value is invalid, an `invalid` event is raised, and the `invalid` event handler function is run. Inside this function we work out whether the value is invalid because it is empty, or because it doesn't match the pattern, using an `if ()` block, and set a custom validity error message.
- As a result, if the input value is invalid when the submit button is pressed, one of the custom error messages will be shown.
- If it is valid, it will submit as you'd expect. For this to happen, the custom validity has to be canceled, by invoking `setCustomValidity()` with an empty string value. We therefore do this every time the `input` event is raised. If you don't do this, and a custom validity was previously set, the input will register as invalid, even if it currently contains a valid value on submission.

> [!NOTE]
> Always validate input constraints both client side and server side. Constraint validation doesn't remove the need for validation on the _server side_. Invalid values can still be sent by older browsers or by bad actors.

> [!NOTE]
> Firefox supported a proprietary error attribute — `x-moz-errormessage` — for many versions, which allowed you set custom error messages in a similar way. This has been removed as of version 66 (see [Firefox bug 1513890](https://bugzil.la/1513890)).

### Localization

The allowed inputs for certain `<input>` types depend on the locale. In some locales, 1,000.00 is a valid number, while in other locales the valid way to enter this number is 1.000,00.

Firefox uses the following heuristics to determine the locale to validate the user's input (at least for `type="number"`):

- Try the language specified by a `lang`/`xml:lang` attribute on the element or any of its parents.
- Try the language specified by any `Content-Language` HTTP header. Or,
- If none specified, use the browser's locale.

## Accessibility

### Labels

When including inputs, it is an accessibility requirement to add labels alongside. This is needed so those who use assistive technologies can tell what the input is for. Also, clicking or touching a label gives focus to the label's associated form control. This improves the accessibility and usability for sighted users, increases the area a user can click or touch to activate the form control. This is especially useful (and even needed) for radio buttons and checkboxes, which are tiny. For more information about labels in general see [Labels](#labels).

The following is an example of how to associate the `<label>` with an `<input>` element in the above style. You need to give the `<input>` an `id` attribute. The `<label>` then needs a `for` attribute whose value is the same as the input's `id`.

```html
<label for="peas">Do you like peas?</label>
<input type="checkbox" name="peas" id="peas" />
```

### Size

Interactive elements such as form input should provide an area large enough that it is easy to activate them. This helps a variety of people, including people with motor control issues and people using non-precise forms of input such as a stylus or fingers. A minimum interactive size of 44×44 [CSS pixels](https://w3c.github.io/wcag/guidelines/22/#dfn-css-pixels) is recommended.

- [Understanding Success Criterion 2.5.5: Target Size | W3C Understanding WCAG 2.1](https://www.w3.org/WAI/WCAG21/Understanding/target-size.html)
- [Target Size and 2.5.5 | Adrian Roselli](https://adrianroselli.com/2019/06/target-size-and-2-5-5.html)
- [Quick test: Large touch targets - The A11Y Project](https://www.a11yproject.com/posts/large-touch-targets/)

## Technical summary

<table class="properties">
  <tbody>
    <tr>
      <th scope="row">
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Content categories</a>
      </th>
      <td>
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">Flow content</a>, listed, submittable, resettable, form-associated element,
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>. If the <a href="#type"><code>type</code></a> is not
        <code>hidden</code>, then labelable element, palpable content.
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted content</th>
      <td>None; it is a [void element](https://developer.mozilla.org/en-US/docs/Glossary/void%20element).</td>
    </tr>
    <tr>
      <th scope="row">Tag omission</th>
      <td>Must have a start tag and must not have an end tag.</td>
    </tr>
    <tr>
      <th scope="row">Permitted parents</th>
      <td>
        Any element that accepts
        <a href="Web-HTML-Guides-Content_categories--d5aed06c6f.md">phrasing content</a>.
      </td>
    </tr>
    <tr>
      <th scope="row">Implicit ARIA role</th>
      <td>
        <ul>
          <li>
            <code>type=button</code>:
            <code
              ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md">button</a></code>
          </li>
          <li>
            <code>type=checkbox</code>:
            <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md">checkbox</a></code>
          </li>
          <li>
            <code>type=email</code>
            <ul>
              <li>
                with no <code>list</code> attribute:
                <code
                  ><a
                    href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md">textbox</a></code>
              </li>
              <li>
                with <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
              </li>
            </ul>
          </li>
          <li>
            <code>type=image</code>:
            <code
              ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md">button</a></code>
          </li>
          <li>
            <code>type=number</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md"><code>spinbutton</code></a>
          </li>
          <li><code>type=radio</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a></li>
          <li><code>type=range</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-slider_role--cf5304adf0.md"><code>slider</code></a></li>
          <li>
            <code>type=reset</code>:
            <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md">button</a></code>
          </li>
          <li>
            <code>type=search</code>
            <ul>
              <li>
                with no <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md"><code>searchbox</code></a>
              </li>
              <li>
                with <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
              </li>
            </ul>
          </li>
          <li>
            <code>type=submit</code>:
            <code
              ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md">button</a></code>
          </li>
          <li>
            <code>type=tel</code>
            <ul>
              <li>
                with no <code>list</code> attribute:
                <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md">textbox</a></code>
              </li>
              <li>
                with <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
              </li>
            </ul>
          </li>
          <li>
            <code>type=text</code>
            <ul>
              <li>
                with no <code>list</code> attribute:
                <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md">textbox</a></code>
              </li>
              <li>
                with <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
              </li>
            </ul>
          </li>
          <li>
            <code>type=url</code>
            <ul>
              <li>
                with no <code>list</code> attribute:
                <code
                  ><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-textbox_role--91d5c587d7.md">textbox</a ></code>
              </li>
              <li>
                with <code>list</code> attribute: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>
              </li>
            </ul>
          </li>
          <li>
            <code>type=color|date|datetime-local|file|hidden|month|password|time|week</code>:
            <a href="https://w3c.github.io/html-aria/#dfn-no-corresponding-role">no corresponding role</a>
          </li>
        </ul>
      </td>
    </tr>
    <tr>
      <th scope="row">Permitted ARIA roles</th>
      <td>
        <ul>
          <li>
            <code>type=button</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-checkbox_role--e91c323527.md"><code>checkbox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md"><code>menuitem</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md"><code>switch</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-tab_role--aa70e529d8.md"><code>tab</code></a>
          </li>
          <li>
            <code>type=checkbox</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-button_role--79140df411.md"><code>button</code></a> when used
            with <code>aria-pressed</code>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-option_role--069252ed5b.md"><code>option</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md"><code>switch</code></a>
          </li>
          <li>
            <code>type=image</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-link_role--9278a06e16.md"><code>link</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitem_role--dd4791cedb.md"><code>menuitem</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemcheckbox_role--07e2a85613.md"><code>menuitemcheckbox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-radio_role--8452827f81.md"><code>radio</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-switch_role--8c06bf9bc3.md"><code>switch</code></a>
          </li>
          <li>
            <code>type=radio</code>: <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-menuitemradio_role--40aea6c813.md"><code>menuitemradio</code></a>
          </li>
          <li>
            <code>type=text</code> with no <code>list</code> attribute:
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-combobox_role--41d05d56c1.md"><code>combobox</code></a>, <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-searchbox_role--38a6295c9a.md"><code>searchbox</code></a>,
            <a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles-spinbutton_role--f1e1c4dd5c.md"><code>spinbutton</code></a>
          </li>
          <li>
            <code>type=color|date|datetime-local|email|file|hidden|</code>
              <code>month|number|password|range|reset|search|submit|tel|url|week</code>
            or <code>text</code> with <code>list</code> attribute: no
            <code>role</code> permitted
          </li>
        </ul>
      </td>
    </tr>
    <tr>
      <th scope="row">DOM interface</th>
      <td>[HTMLInputElement](../web-api/Web-API-HTMLInputElement--598ee3757d.md)</td>
    </tr>
  </tbody>
</table>

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/input)

## See also

- CSS [appearance](../web-css/Web-CSS-Reference-Properties-appearance--57c927fd1b.md) property
- [Your first HTML form](../learn_web_development/Learn_web_development-Extensions-Forms-Your_first_form--9e46b7c0ea.md)
- [How to structure an HTML form](../learn_web_development/Learn_web_development-Extensions-Forms-How_to_structure_a_web_for--78bab7b535.md)
- [The native form widgets](../learn_web_development/Learn_web_development-Extensions-Forms-Basic_native_form_controls--7fdd31855d.md)
- [Sending form data](../learn_web_development/Learn_web_development-Extensions-Forms-Sending_and_retrieving_for--f8e2ab5b61.md)
- [Form constraint validation](Web-HTML-Guides-Constraint_validation--b2d8faef64.md)
- [Styling HTML forms](../learn_web_development/Learn_web_development-Extensions-Forms-Styling_web_forms--8ecc4ebd0f.md)
