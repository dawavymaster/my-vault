---
title: MDN — HTML attribute reference
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: d26c8c6d910a7207fbc9b0f16c7e44a105a3c4cb8a330da7417df3d6d85c77bd
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 5752
---

# MDN — HTML attribute reference

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Color space](../glossary/Glossary-Color_space--ad2bcc55fd.md) · [Hash function](../glossary/Glossary-Hash_function--3dda5cc1df.md) · [DOM events](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) · [Element: click event](../web-api/Web-API-Element-click_event--d744aafd10.md) · [Element: getAttribute() method](../web-api/Web-API-Element-getAttribute--fb77ab1e84.md) · [Element: setAttribute() method](../web-api/Web-API-Element-setAttribute--94bc409c95.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/reference/attributes/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `landing-page`

## Reference text

Elements in HTML have **attributes**; these are additional values that configure the elements or adjust their behavior in various ways to meet the criteria the users want.

## Attribute list

<table class="standard-table">
  <thead>
    <tr>
      <th>Attribute Name</th>
      <th>Elements</th>
      <th>Description</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-accept--d543d233cf.md">accept</a></code>
      </td>
      <td>
        [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>List of types the server accepts, typically a file type.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-form--e617bd7006.md">accept-charset</a></code>
      </td>
      <td>[form](Web-HTML-Reference-Elements-form--e617bd7006.md)</td>
      <td>The character set, which if provided must be <code>"UTF-8"</code>.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-accesskey--d52e2e4dca.md">accesskey</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Keyboard shortcut to activate or add focus to the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-form--e617bd7006.md">action</a></code>
      </td>
      <td>[form](Web-HTML-Reference-Elements-form--e617bd7006.md)</td>
      <td>
        The URI of a program that processes the information submitted via the
        form.
      </td>
    </tr>
    <tr>
      <td>
        <code>align</code> *[deprecated]*
      </td>
      <td>
        [caption](Web-HTML-Reference-Elements-caption--c22ea24ba7.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md),
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md),
        [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md), [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md),
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md),
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md),
        [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md),
        [thead](Web-HTML-Reference-Elements-thead--39c072ad44.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
      </td>
      <td>Specifies the horizontal alignment of the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-iframe--10294105bd.md">allow</a></code>
      </td>
      <td>[iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)</td>
      <td>Specifies a feature-policy for the iframe.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-input-color--1d5881e49e.md">alpha</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td>Allow the user to select a color's opacity on a <code>type="color"</code> input.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/alt">alt</a></code>
      </td>
      <td>
        [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>Alternative text in case an image can't be displayed.</td>
    </tr>
    <tr>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Attributes--4075cc4267.md">aria-*</a></code>
      </td>
      <td>
        All elements
      </td>
      <td>
        Modifies an element's state or properties in the accessibility tree. Applicability depends on the specific <a href="../web-accessibility/Web-Accessibility-ARIA--70c33c22de.md">ARIA</a> attribute.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-link--3d96bb0983.md">as</a></code>
      </td>
      <td>
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
      </td>
      <td>Specifies the type of content being loaded by the link.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-script--95b9671d49.md">async</a></code>
      </td>
      <td>[script](Web-HTML-Reference-Elements-script--95b9671d49.md)</td>
      <td>Executes the script asynchronously.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-autocapitalize--e7be1c530e.md">autocapitalize</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Sets whether input is automatically capitalized when entered by user
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-autocomplete--34152da029.md">autocomplete</a></code>
      </td>
      <td>
        [form](Web-HTML-Reference-Elements-form--e617bd7006.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>
        Indicates whether controls in this form can by default have their values
        automatically completed by the browser.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/autoplay">autoplay</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>The audio or video should play as soon as possible.</td>
    </tr>
    <tr>
      <td><code>background</code></td>
      <td>
        [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [table](Web-HTML-Reference-Elements-table--70dc05a810.md),
        [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md)
      </td>
      <td>
        Specifies the URL of an image file.
        <div class="note notecard">
          <p>
            <strong>Note:</strong> Although browsers and email clients may still
            support this attribute, it is obsolete. Use CSS
            [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md) instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td><code>bgcolor</code></td>
      <td>
        [body](Web-HTML-Reference-Elements-body--4ad1ad4015.md), [col](Web-HTML-Reference-Elements-col--19342324c8.md),
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md),
        [marquee](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/marquee),
        [table](Web-HTML-Reference-Elements-table--70dc05a810.md),
        [tbody](Web-HTML-Reference-Elements-tbody--2055da80f5.md),
        [tfoot](Web-HTML-Reference-Elements-tfoot--8a0d8d2da3.md), [td](Web-HTML-Reference-Elements-td--c2b3782eca.md),
        [th](Web-HTML-Reference-Elements-th--70adc90eee.md), [tr](Web-HTML-Reference-Elements-tr--dc4f21adb3.md)
      </td>
      <td>
        <p>Background color of the element.</p>
        <div class="note notecard">
          <p>
            <strong>Note:</strong> This is a legacy attribute. Please use the
            CSS [background-color](../web-css/Web-CSS-Reference-Properties-background-color--6a508a7d92.md) property instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td><code>border</code></td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [table](Web-HTML-Reference-Elements-table--70dc05a810.md)
      </td>
      <td>
        <p>The border width.</p>
        <div class="note notecard">
          <p>
            <strong>Note:</strong> This is a legacy attribute. Please use the
            CSS [border](../web-css/Web-CSS-Reference-Properties-border--0cf5caaf6b.md) property instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-capture--eabe25cb5d.md">capture</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td>
        From the <a href="https://w3c.github.io/html-media-capture/#the-capture-attribute">Media Capture specification</a>,
        specifies a new file can be captured.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-meta--bd56857722.md">charset</a></code>
      </td>
      <td>
        [meta](Web-HTML-Reference-Elements-meta--bd56857722.md)
      </td>
      <td>Declares the character encoding of the page or script.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-input--468e218f3a.md">checked</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>Indicates whether the element should be checked on page load.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/cite">cite</a></code>
      </td>
      <td>
        [blockquote](Web-HTML-Reference-Elements-blockquote--506412081b.md),
        [del](Web-HTML-Reference-Elements-del--17efd5484a.md), [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md),
        [q](Web-HTML-Reference-Elements-q--7e021ee412.md)
      </td>
      <td>Contains a URI which points to the source of the quote or change.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-class--f803e7f4f8.md">class</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Often used with CSS to style elements with common properties.</td>
    </tr>
    <tr>
      <td><code>color</code></td>
      <td>
        [font](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/font), [hr](Web-HTML-Reference-Elements-hr--77f78e7360.md)
      </td>
      <td>
        <p>
          This attribute sets the text color using either a named color or a
          color specified in the hexadecimal #RRGGBB format.
        </p>
        <div class="note notecard">
          <p>
            <strong>Note:</strong> This is a legacy attribute. Please use the
            CSS [color](https://developer.mozilla.org/en-US/docs/Web/CSS/color) property instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-input-color--1d5881e49e.md">colorspace</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td>Defines the <a href="../glossary/Glossary-Color_space--ad2bcc55fd.md">color space</a> that is used by a <code>type="color"</code> input.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-textarea--b1a9a1c611.md">cols</a></code>
      </td>
      <td>[textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)</td>
      <td>Defines the number of columns in a textarea.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/colspan">colspan</a></code>
      </td>
      <td>
        [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md)
      </td>
      <td>
        The colspan attribute defines the number of columns a cell should span.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/content">content</a></code>
      </td>
      <td>[meta](Web-HTML-Reference-Elements-meta--bd56857722.md)</td>
      <td>
        A value associated with <code>http-equiv</code> or
        <code>name</code> depending on the context.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md">contenteditable</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Indicates whether the element's content is editable.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/controls">controls</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        Indicates whether the browser should show playback controls to the user.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-area--c7ff5b173a.md">coords</a></code>
      </td>
      <td>[area](Web-HTML-Reference-Elements-area--c7ff5b173a.md)</td>
      <td>
        A set of values specifying the coordinates of the hot-spot region.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md">crossorigin</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>How the element handles cross-origin requests</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/API/HTMLIFrameElement/csp">csp</a></code>
        *[experimental]*
      </td>
      <td>[iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)</td>
      <td>
        Specifies the Content Security Policy that an embedded document must
        agree to enforce upon itself.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-object--5b33bf4c84.md">data</a></code>
      </td>
      <td>[object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)</td>
      <td>Specifies the URL of the resource.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-data--7e27deb45f.md">data-*</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Lets you attach custom attributes to an HTML element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/datetime">datetime</a></code>
      </td>
      <td>
        [del](Web-HTML-Reference-Elements-del--17efd5484a.md), [ins](Web-HTML-Reference-Elements-ins--dcd3bab53b.md),
        [time](Web-HTML-Reference-Elements-time--7f69c771f9.md)
      </td>
      <td>Indicates the date and time associated with the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-img--54b84efd38.md">decoding</a></code>
      </td>
      <td>[img](Web-HTML-Reference-Elements-img--54b84efd38.md)</td>
      <td>Indicates the preferred method to decode the image.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-track--87c55428c6.md">default</a></code>
      </td>
      <td>[track](Web-HTML-Reference-Elements-track--87c55428c6.md)</td>
      <td>
        Indicates that the track should be enabled unless the user's preferences
        indicate something different.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-script--95b9671d49.md">defer</a></code>
      </td>
      <td>[script](Web-HTML-Reference-Elements-script--95b9671d49.md)</td>
      <td>
        Indicates that the script should be executed after the page has been
        parsed.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-dir--8cc75033fd.md">dir</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Defines the text direction. Allowed values are ltr (Left-To-Right) or
        rtl (Right-To-Left)
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-dirname--aa7f61f6cd.md">dirname</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-disabled--91db9ec82b.md">disabled</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md),
        [option](Web-HTML-Reference-Elements-option--fc17878b99.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Indicates whether the user can interact with the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/download">download</a></code>
      </td>
      <td>[a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md)</td>
      <td>
        Indicates that the hyperlink is to be used for downloading a resource.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-draggable--3a9c3fe2f7.md">draggable</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Defines whether the element can be dragged.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-form--e617bd7006.md">enctype</a></code>
      </td>
      <td>[form](Web-HTML-Reference-Elements-form--e617bd7006.md)</td>
      <td>
        Defines the content type of the form data when the
        <code>method</code> is POST.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-enterkeyhint--b574e90f7a.md">enterkeyhint</a></code>
      </td>
      <td>
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md),
        <a href="Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md"><code>contenteditable</code></a>
      </td>
      <td>
        The <a href="https://html.spec.whatwg.org/multipage/interaction.html#input-modalities:-the-enterkeyhint-attribute"><code>enterkeyhint</code></a>
        specifies what action label (or icon) to present for the enter key on
        virtual keyboards. The attribute can be used with form controls (such as
        the value of <code>textarea</code> elements), or in elements in an
        editing host (e.g., using <code>contenteditable</code> attribute).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/elementtiming">elementtiming</a></code>
      </td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [image](../web-svg/Web-SVG-Reference-Element-image--eaee3ac2cb.md) elements inside an [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md),
        poster images of [video](Web-HTML-Reference-Elements-video--d2898f71cf.md) elements,
        elements which have a [background-image](../web-css/Web-CSS-Reference-Properties-background-image--c0ca0e4545.md),
        and elements containing text nodes, such as a [p](Web-HTML-Reference-Elements-p--efd25df974.md)
      </td>
      <td>
        Indicates that an element is flagged for tracking by [PerformanceObserver](../web-api/Web-API-PerformanceObserver-PerformanceObserver--35567cabd8.md) objects using the <code>"element"</code> type. For more details, see the [PerformanceElementTiming](../web-api/Web-API-PerformanceElementTiming--5bc5d899e2.md) interface.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-fetchpriority--bb3ed88f8c.md">fetchpriority</a></code>
      </td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md),
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
      </td>
      <td>Signals that fetching a particular image early in the loading process has more or less impact on user experience than a browser can reasonably infer when assigning an internal priority.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/for">for</a></code>
      </td>
      <td>
        [label](Web-HTML-Reference-Elements-label--70bed8b2b6.md),
        [output](Web-HTML-Reference-Elements-output--98bf6df187.md)
      </td>
      <td>Describes elements which belongs to this one.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-form--7852e01183.md">form</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [output](Web-HTML-Reference-Elements-output--98bf6df187.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Indicates the form that is the owner of the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/formaction">formaction</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md)
      </td>
      <td>
        Indicates the action of the element, overriding the action defined in
        the [form](Web-HTML-Reference-Elements-form--e617bd7006.md).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/formenctype">formenctype</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>
        If the button/input is a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) (e.g., <code>type="submit"</code>),
        this attribute sets the encoding type to use during form submission. If
        this attribute is specified, it overrides the
        <code>enctype</code> attribute of the button's
        <a href="Web-HTML-Reference-Elements-form--e617bd7006.md">form</a> owner.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/formmethod">formmethod</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>
        If the button/input is a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) (e.g., <code>type="submit"</code>),
        this attribute sets the submission method to use during form submission
        (<code>GET</code>, <code>POST</code>, etc.). If this attribute is
        specified, it overrides the <code>method</code> attribute of the
        button's <a href="Web-HTML-Reference-Elements-form--e617bd7006.md">form</a> owner.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/formnovalidate">formnovalidate</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>
        If the button/input is a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) (e.g., <code>type="submit"</code>),
        this boolean attribute specifies that the form is not to be validated
        when it is submitted. If this attribute is specified, it overrides the
        <code>novalidate</code> attribute of the button's
        <a href="Web-HTML-Reference-Elements-form--e617bd7006.md">form</a> owner.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/formtarget">formtarget</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md)
      </td>
      <td>
        If the button/input is a [submit button](https://developer.mozilla.org/en-US/docs/Glossary/submit%20button) (e.g., <code>type="submit"</code>),
        this attribute specifies the browsing context (for example, tab, window,
        or inline frame) in which to display the response that is received after
        submitting the form. If this attribute is specified, it overrides the
        <code>target</code> attribute of the button's
        <a href="Web-HTML-Reference-Elements-form--e617bd7006.md">form</a> owner.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/headers">headers</a></code>
      </td>
      <td>
        [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md)
      </td>
      <td>
        IDs of the <code>&#x3C;th></code> elements which applies to this
        element.
      </td>
    </tr>
    <tr>
      <td><code>height</code></td>
      <td>
        [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md),
        [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md),
        [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        <p>
          Specifies the height of elements listed here. For all other elements,
          use the CSS [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) property.
        </p>
        <div class="note notecard">
          <p>
            <strong>Note:</strong> In some instances, such as
            [div](Web-HTML-Reference-Elements-div--54711d13fa.md), this is a legacy attribute, in
            which case the CSS [height](../web-css/Web-CSS-Reference-Properties-height--40f535d07f.md) property should
            be used instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-hidden--c03c0dd4bf.md">hidden</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Prevents rendering of given element, while keeping child elements, e.g.
        script elements, active.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-meter--b17168a103.md">high</a></code>
      </td>
      <td>[meter](Web-HTML-Reference-Elements-meter--b17168a103.md)</td>
      <td>Indicates the lower bound of the upper range.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/href">href</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [base](Web-HTML-Reference-Elements-base--1ad2123a63.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
      </td>
      <td>The URL of a linked resource.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/hreflang">hreflang</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
      </td>
      <td>Specifies the language of the linked resource.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-meta-http-equiv--26638353b8.md">http-equiv</a></code>
      </td>
      <td>[meta](Web-HTML-Reference-Elements-meta--bd56857722.md)</td>
      <td>Defines a pragma directive.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-id--d3003a89cd.md">id</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Often used with CSS to style a specific element. The value of this
        attribute must be unique.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-integrity--5fb68f4b0c.md">integrity</a></code>
      </td>
      <td>
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
      </td>
      <td>
        <p>
          This attribute contains one or more <a href="../glossary/Glossary-Hash_function--3dda5cc1df.md">hashes</a> of the resource, and is used to ensure that the content of the resource is what the developer expects it to be, and has not been replaced with a malicious copy in a <a href="../web-security/Web-Security-Attacks-Supply_chain_attacks--a4d837a183.md">supply chain attack</a>.</p>
          <p>See <a href="../web-security/Web-Security-Defenses-Subresource_Integrity--d5d73e0bd9.md">Subresource Integrity</a>.
        </p>
      </td>
    </tr>
    <tr>
      <td>
        <a href="Web-HTML-Reference-Global_attributes-inputmode--c6cfaeca2b.md"><code>inputmode</code></a>
      </td>
      <td>
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md),
        <a href="Web-HTML-Reference-Global_attributes-contenteditable--8a9e5574e9.md"><code>contenteditable</code></a>
      </td>
      <td>
        Provides a hint as to the type of data that might be entered by the user
        while editing the element or its contents. The attribute can be used
        with form controls (such as the value of
        <code>textarea</code> elements), or in elements in an editing host
        (e.g., using <code>contenteditable</code> attribute).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-img--54b84efd38.md">ismap</a></code>
      </td>
      <td>[img](Web-HTML-Reference-Elements-img--54b84efd38.md)</td>
      <td>Indicates that the image is part of a server-side image map.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-itemprop--d22ddd1dfb.md">itemprop</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-track--87c55428c6.md">kind</a></code>
      </td>
      <td>[track](Web-HTML-Reference-Elements-track--87c55428c6.md)</td>
      <td>Specifies the kind of text track.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/label">label</a></code>
      </td>
      <td>
        [optgroup](Web-HTML-Reference-Elements-optgroup--e7688841d8.md),
        [option](Web-HTML-Reference-Elements-option--fc17878b99.md),
        [track](Web-HTML-Reference-Elements-track--87c55428c6.md)
      </td>
      <td>Specifies a user-readable title of the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-lang--0d2ec34950.md">lang</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Defines the language used in the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-script--95b9671d49.md">language</a></code>
        *[deprecated]*
      </td>
      <td>[script](Web-HTML-Reference-Elements-script--95b9671d49.md)</td>
      <td>Defines the script language used in the element.</td>
    </tr>
    <tr>
      <td><code>loading</code></td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)
      </td>
      <td>
        Indicates if the element should be loaded lazily
        (<code>loading="lazy"</code>) or loaded immediately
        (<code>loading="eager"</code>).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-input--468e218f3a.md">list</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td>Identifies a list of pre-defined options to suggest to the user.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/loop">loop</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [marquee](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/marquee),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        Indicates whether the media should start playing from the start when
        it's finished.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-meter--b17168a103.md">low</a></code>
      </td>
      <td>[meter](Web-HTML-Reference-Elements-meter--b17168a103.md)</td>
      <td>Indicates the upper bound of the lower range.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-max--2f82ad3f6b.md">max</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [meter](Web-HTML-Reference-Elements-meter--b17168a103.md),
        [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md)
      </td>
      <td>Indicates the maximum value allowed.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-maxlength--e0dcd23d93.md">maxlength</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Defines the maximum number of characters allowed in the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-minlength--2526621378.md">minlength</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Defines the minimum number of characters allowed in the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/media">media</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md),
        [style](Web-HTML-Reference-Elements-style--95c6887f65.md)
      </td>
      <td>
        Specifies a hint of the media for which the linked resource was
        designed.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-form--e617bd7006.md">method</a></code>
      </td>
      <td>[form](Web-HTML-Reference-Elements-form--e617bd7006.md)</td>
      <td>
        Defines which <a href="../web-http/Web-HTTP--b32a60486b.md">HTTP</a> method to use when
        submitting the form. Can be <code>GET</code> (default) or
        <code>POST</code>.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-min--120cfcf429.md">min</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [meter](Web-HTML-Reference-Elements-meter--b17168a103.md)
      </td>
      <td>Indicates the minimum value allowed.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-multiple--a55acaabc7.md">multiple</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md)
      </td>
      <td>
        Indicates whether multiple values can be entered in an input of the type
        <code>email</code> or <code>file</code>.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/muted">muted</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        Indicates whether the audio will be initially silenced on page load.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/name">name</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md),
        [fieldset](Web-HTML-Reference-Elements-fieldset--ca0fd56182.md),
        [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [output](Web-HTML-Reference-Elements-output--98bf6df187.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md),
        [map](Web-HTML-Reference-Elements-map--a82af7414c.md), [meta](Web-HTML-Reference-Elements-meta--bd56857722.md),
        [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param)
      </td>
      <td>
        Name of the element. For example used by the server to identify the
        fields in form submits.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-form--e617bd7006.md">novalidate</a></code>
      </td>
      <td>[form](Web-HTML-Reference-Elements-form--e617bd7006.md)</td>
      <td>
        This attribute indicates that the form shouldn't be validated when
        submitted.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/open">open</a></code>
      </td>
      <td>
        [details](Web-HTML-Reference-Elements-details--dfab6d31e7.md),
        [dialog](Web-HTML-Reference-Elements-dialog--decf8a60a2.md)
      </td>
      <td>
        Indicates whether the contents are currently visible (in the case of
        a <code>&#x3C;details></code> element) or whether the dialog is active
        and can be interacted with (in the case of a
        <code>&#x3C;dialog></code> element).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-meter--b17168a103.md">optimum</a></code>
      </td>
      <td>[meter](Web-HTML-Reference-Elements-meter--b17168a103.md)</td>
      <td>Indicates the optimal numeric value.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-pattern--3d919a1cda.md">pattern</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td>
        Defines a regular expression which the element's value will be validated
        against.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-a--07936cb586.md">ping</a></code>
      </td>
      <td>[a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md)</td>
      <td>
        The <code>ping</code> attribute specifies a space-separated list of URLs
        to be notified if a user follows the hyperlink.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-placeholder--bb64f5569b.md">placeholder</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Provides a hint to the user of what can be entered in the field.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-video--d2898f71cf.md">playsinline</a></code>
      </td>
      <td>
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>A Boolean attribute indicating that the video is to be played "inline"; that is, within the element's playback area. Note that the absence of this attribute does not imply that the video will always be played in fullscreen.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-video--d2898f71cf.md">poster</a></code>
      </td>
      <td>[video](Web-HTML-Reference-Elements-video--d2898f71cf.md)</td>
      <td>
        A URL indicating a poster frame to show until the user plays or seeks.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/preload">preload</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        Indicates whether the whole resource, parts of it or nothing should be
        preloaded.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-readonly--0590d48c6e.md">readonly</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Indicates whether the element can be edited.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/referrerpolicy">referrerpolicy</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [script](Web-HTML-Reference-Elements-script--95b9671d49.md)
      </td>
      <td>Specifies which referrer is sent when fetching the resource.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-rel--a25936ab9e.md">rel</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
      </td>
      <td>
        Specifies the relationship of the target object to the link object.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-required--f011ed4fd1.md">required</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md),
        [textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)
      </td>
      <td>Indicates whether this element is required to fill out or not.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-ol--d71f44885f.md">reversed</a></code>
      </td>
      <td>[ol](Web-HTML-Reference-Elements-ol--d71f44885f.md)</td>
      <td>
        Indicates whether the list should be displayed in a descending order
        instead of an ascending order.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="../web-accessibility/Web-Accessibility-ARIA-Reference-Roles--500ba5fb99.md">role</a></code>
      </td>
      <td><a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a></td>
      <td>Defines an explicit role for an element for use by assistive technologies.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-textarea--b1a9a1c611.md">rows</a></code>
      </td>
      <td>[textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)</td>
      <td>Defines the number of rows in a text area.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/rowspan">rowspan</a></code>
      </td>
      <td>
        [td](Web-HTML-Reference-Elements-td--c2b3782eca.md), [th](Web-HTML-Reference-Elements-th--70adc90eee.md)
      </td>
      <td>Defines the number of rows a table cell should span over.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-iframe--10294105bd.md">sandbox</a></code>
      </td>
      <td>[iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)</td>
      <td>
        Stops a document loaded in an iframe from using certain features (such
        as submitting forms or opening new windows).
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-th--70adc90eee.md">scope</a></code>
      </td>
      <td>[th](Web-HTML-Reference-Elements-th--70adc90eee.md)</td>
      <td>
        Defines the cells that the header test (defined in the
        <code>th</code> element) relates to.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-option--fc17878b99.md">selected</a></code>
      </td>
      <td>[option](Web-HTML-Reference-Elements-option--fc17878b99.md)</td>
      <td>Defines a value which will be selected on page load.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/shape">shape</a></code>
      </td>
      <td>[a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md)</td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-size--bbfb12b4a4.md">size</a></code>
      </td>
      <td>
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [select](Web-HTML-Reference-Elements-select--5496a62684.md)
      </td>
      <td>
        Defines the width of the element (in pixels). If the element's
        <code>type</code> attribute is <code>text</code> or
        <code>password</code> then it's the number of characters.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/sizes">sizes</a></code>
      </td>
      <td>
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
      </td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-slot--957543d162.md">slot</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Assigns a slot in a shadow DOM shadow tree to an element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/span">span</a></code>
      </td>
      <td>
        [col](Web-HTML-Reference-Elements-col--19342324c8.md),
        [colgroup](Web-HTML-Reference-Elements-colgroup--62fb7ad25b.md)
      </td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-spellcheck--d42e0e4764.md">spellcheck</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Indicates whether spell checking is allowed for the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/src">src</a></code>
      </td>
      <td>
        [audio](Web-HTML-Reference-Elements-audio--6720109902.md),
        [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md),
        [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md),
        [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md),
        [track](Web-HTML-Reference-Elements-track--87c55428c6.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>The URL of the embeddable content.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-iframe--10294105bd.md">srcdoc</a></code>
      </td>
      <td>[iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md)</td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-track--87c55428c6.md">srclang</a></code>
      </td>
      <td>[track](Web-HTML-Reference-Elements-track--87c55428c6.md)</td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/srcset">srcset</a></code>
      </td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md)
      </td>
      <td>One or more responsive image candidates.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-ol--d71f44885f.md">start</a></code>
      </td>
      <td>[ol](Web-HTML-Reference-Elements-ol--d71f44885f.md)</td>
      <td>Defines the first number if other than 1.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Attributes-step--2df54bf0ca.md">step</a></code>
      </td>
      <td>[input](Web-HTML-Reference-Elements-input--468e218f3a.md)</td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Global_attributes/style">style</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Defines CSS styles which will override styles previously set.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-table--70dc05a810.md">summary</a></code>
        *[deprecated]*
      </td>
      <td>[table](Web-HTML-Reference-Elements-table--70dc05a810.md)</td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-tabindex--fee3aa52d1.md">tabindex</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Overrides the browser's default tab order and follows the one specified
        instead.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/target">target</a></code>
      </td>
      <td>
        [a](Web-HTML-Reference-Elements-a--07936cb586.md), [area](Web-HTML-Reference-Elements-area--c7ff5b173a.md),
        [base](Web-HTML-Reference-Elements-base--1ad2123a63.md), [form](Web-HTML-Reference-Elements-form--e617bd7006.md)
      </td>
      <td>
        Specifies where to open the linked document (in the case of an
        <code>&#x3C;a></code> element) or where to display the response received
        (in the case of a <code>&#x3C;form></code> element)
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-title--47469b3d06.md">title</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>Text to be displayed in a tooltip when hovering over the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Global_attributes-translate--0da16d885a.md">translate</a></code>
      </td>
      <td>
        <a href="Web-HTML-Reference-Global_attributes--780384c16d.md">Global attribute</a>
      </td>
      <td>
        Specify whether an element's attribute values and the values of its
        <code><a href="https://dom.spec.whatwg.org/#text">Text</a></code> node
        children are to be translated when the page is localized, or whether to
        leave them unchanged.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/type">type</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [ol](Web-HTML-Reference-Elements-ol--d71f44885f.md),
        [script](Web-HTML-Reference-Elements-script--95b9671d49.md),
        [source](Web-HTML-Reference-Elements-source--7bd7eb7f37.md),
        [style](Web-HTML-Reference-Elements-style--95c6887f65.md), [menu](Web-HTML-Reference-Elements-menu--5ecc8573d8.md),
        [link](Web-HTML-Reference-Elements-link--3d96bb0983.md)
      </td>
      <td>Defines the type of the element.</td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/usemap">usemap</a></code>
      </td>
      <td>
        [img](Web-HTML-Reference-Elements-img--54b84efd38.md), [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md)
      </td>
      <td></td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/value">value</a></code>
      </td>
      <td>
        [button](Web-HTML-Reference-Elements-button--7f37a65258.md), [data](Web-HTML-Reference-Elements-data--0f3c523159.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md), [li](Web-HTML-Reference-Elements-li--0c366cd0ed.md),
        [meter](Web-HTML-Reference-Elements-meter--b17168a103.md),
        [option](Web-HTML-Reference-Elements-option--fc17878b99.md),
        [progress](Web-HTML-Reference-Elements-progress--49b10a16ad.md),
        [param](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/param)
      </td>
      <td>
        Defines a default value which will be displayed in the element on page
        load.
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Attributes/width">width</a></code>
      </td>
      <td>
        [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md),
        [embed](Web-HTML-Reference-Elements-embed--65e5a5bb9b.md),
        [iframe](Web-HTML-Reference-Elements-iframe--10294105bd.md), [img](Web-HTML-Reference-Elements-img--54b84efd38.md),
        [input](Web-HTML-Reference-Elements-input--468e218f3a.md),
        [object](Web-HTML-Reference-Elements-object--5b33bf4c84.md),
        [video](Web-HTML-Reference-Elements-video--d2898f71cf.md)
      </td>
      <td>
        <p>
          For the elements listed here, this establishes the element's width.
        </p>
        <div class="note notecard">
          <p>
            <strong>Note:</strong> For all other instances, such as
            [div](Web-HTML-Reference-Elements-div--54711d13fa.md), this is a legacy attribute, in
            which case the CSS [width](../web-css/Web-CSS-Reference-Properties-width--b5ceaed3be.md) property should be
            used instead.
          </p>
        </div>
      </td>
    </tr>
    <tr>
      <td>
        <code><a href="Web-HTML-Reference-Elements-textarea--b1a9a1c611.md">wrap</a></code>
      </td>
      <td>[textarea](Web-HTML-Reference-Elements-textarea--b1a9a1c611.md)</td>
      <td>Indicates whether the text should be wrapped.</td>
    </tr>
  </tbody>
</table>

## Content versus IDL attributes

In HTML, most attributes have two faces: the **content attribute** and the **IDL (Interface Definition Language) attribute**.

The content attribute is the attribute as you set it from the content (the HTML code) and you can set it or get it via [element.setAttribute()](../web-api/Web-API-Element-setAttribute--94bc409c95.md) or [element.getAttribute()](../web-api/Web-API-Element-getAttribute--fb77ab1e84.md). The content attribute is always a string even when the expected value should be an integer. For example, to set an [input](Web-HTML-Reference-Elements-input--468e218f3a.md) element's `maxlength` to 42 using the content attribute, you have to call `setAttribute("maxlength", "42")` on that element.

The IDL attribute is also known as a JavaScript property. These are the attributes you can read or set using JavaScript properties like `element.foo`. The IDL attribute is always going to use (but might transform) the underlying content attribute to return a value when you get it and is going to save something in the content attribute when you set it. In other words, the IDL attributes, in essence, reflect the content attributes.

Most of the time, IDL attributes will return their values as they are really used. For example, the default `type` for [input](Web-HTML-Reference-Elements-input--468e218f3a.md) elements is "text", so if you set `input.type="foobar"`, the `<input>` element will be of type text (in the appearance and the behavior) but the "type" content attribute's value will be "foobar". However, the `type` IDL attribute will return the string "text".

IDL attributes are not always strings; for example, `input.maxlength` is a number (a signed long). When using IDL attributes, you read or set values of the desired type, so `input.maxlength` is always going to return a number and when you set `input.maxlength`, it wants a number. If you pass another type, it is automatically converted to a number as specified by the standard JavaScript rules for type conversion.

IDL attributes can [reflect other types](https://html.spec.whatwg.org/multipage/urls-and-fetching.html) such as unsigned long, URLs, booleans, etc. Unfortunately, there are no clear rules and the way IDL attributes behave in conjunction with their corresponding content attributes depends on the attribute. Most of the time, it will follow [the rules laid out in the specification](https://html.spec.whatwg.org/multipage/urls-and-fetching.html), but sometimes it doesn't. HTML specifications try to make this as developer-friendly as possible, but for various reasons (mostly historical), some attributes behave oddly (`select.size`, for example) and you should read the specifications to understand how exactly they behave.

## Boolean Attributes

Some content attributes (e.g., `required`, `readonly`, `disabled`) are called [boolean attributes](https://html.spec.whatwg.org/multipage/common-microsyntaxes.html#boolean-attributes). If a boolean attribute is present, its value is **true**, and if it's absent, its value is **false**.

HTML defines restrictions on the allowed values of boolean attributes: If the attribute is present, its value must either be the empty string (equivalently, the attribute may have an unassigned value), or a value that is an ASCII case-insensitive match for the attribute's canonical name, with no leading or trailing whitespace. The following examples are valid ways to mark up a boolean attribute:

```html-nolint
<div itemscope>This is valid HTML but invalid XML.</div>
<div itemscope=itemscope>This is also valid HTML but invalid XML.</div>
<div itemscope="">This is valid HTML and also valid XML.</div>
<div itemscope="itemscope">
  This is also valid HTML and XML, but perhaps a bit verbose.
</div>
```

To be clear, the values `"true"` and `"false"` are not allowed on boolean attributes. To represent a false value, the attribute has to be omitted altogether. This restriction clears up some common misunderstandings: With `checked="false"` for example, the element's `checked` attribute would be interpreted as **true** because the attribute is present.

## Event handler attributes

> [!WARNING]
> The use of event handler content attributes is discouraged. The mix of HTML and JavaScript often produces unmaintainable code, and the execution of event handler attributes may also be blocked by content security policies.

> [!WARNING]
> While not visible by calling the `Function.prototype.toString()` method on the handler, event handler attributes will implicitly wrap code inside of 2 `with` statements, and may produce unexpected results. For example:
>
> ```html
> <div onclick="console.log(new URL(location))">Bad Example</div>
> ```
>
> Essentially becomes:
>
> ```js example-bad
> function onclick(event) {
>   with (this.ownerDocument) {
>     with (this) {
>       console.log(new URL(location)); // 'URL' now resolves to document.URL instead of window.URL
>       // TypeError: URL is not a constructor
>     }
>   }
> }
> ```

In addition to the attributes listed in the table above, global [event handlers](../web-api/Web-API-Document_Object_Model-Events--0f770d0111.md) — such as [`onclick`](../web-api/Web-API-Element-click_event--d744aafd10.md) — can also be specified as [content attributes](#content_versus_idl_attributes) on all elements.

All event handler attributes accept a string. The string will be used to synthesize a [JavaScript function](../web-javascript/Web-JavaScript-Reference-Functions--89aa07a2e1.md) like `function name(/*args*/) {body}`, where `name` is the attribute's name, and `body` is the attribute's value. The handler receives the same parameters as its JavaScript event handler counterpart — most handlers receive only one `event` parameter, while `onerror` receives five: `event`, `source`, `lineno`, `colno`, `error`. This means you can, in general, use the `event` variable within the attribute.

```html
<div onclick="console.log(event)">Click me!</div>
<!-- The synthesized handler has a name; you can reference itself -->
<div onclick="console.log(onclick)">Click me!</div>
```

## See also

- [HTML elements](Web-HTML-Reference-Elements--6f3a470c29.md)
