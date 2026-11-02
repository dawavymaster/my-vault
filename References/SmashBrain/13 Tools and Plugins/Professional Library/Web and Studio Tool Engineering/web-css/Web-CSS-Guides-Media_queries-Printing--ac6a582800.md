---
title: MDN — Printing
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Printing
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: b06ab7f5475ea3b430e621187db8fd17dd4c7b7f3b7ed3d3c458505c85287cac
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 432
---

# MDN — Printing

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLIFrameElement](../web-api/Web-API-HTMLIFrameElement--cd95a900af.md) · [Specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) · [Using media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md) · [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) · [`@media` CSS at-rule](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) · [`@page` CSS at-rule](Web-CSS-Reference-At-rules--page--b685b777e3.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Media_queries/Printing) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/printing/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/guides/media_queries/printing/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `guide`

## Reference text

There may be times in which your website or application would like to improve the user's experience when printing content. There are several possible scenarios:

- You wish to adjust layout to take advantage of the size and shape of the paper.
- You wish to use different styles to enhance the appearance of your content on paper.
- You wish to use higher resolution images for a better result.
- You want to adjust the user experience of printing, such as presenting a specially-formatted version of your content before printing begins.

There may be other cases in which you want to manage the printing process, but these are some of the most common scenarios. This article provides tips and techniques for helping your web content print better.

## Using a print style sheet

Add the following to your [head](../web-html/Web-HTML-Reference-Elements-head--336bfe1d0c.md) tag.

```html
<link href="/path/to/print.css" media="print" rel="stylesheet" />
```

## Using media queries and @page to control printed content

You can use the CSS [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) at-rule to set different styles for your webpage when it is printed on paper or as a PDF versus when it is displayed on the screen. The `print` [media type](Web-CSS-Reference-At-rules--media--680d5f3b8d.md) sets the styles for printed media; these styles will only be used for printed content.

Add this at the end of your stylesheet. Note that [specificity](Web-CSS-Guides-Cascade-Specificity--2b981d7af4.md) and precedence rules still apply:

```css
@media print {
  /* All your print styles go here */
  #header,
  #footer,
  #nav {
    display: none !important;
  }
}
```

You can also use the [@page](Web-CSS-Reference-At-rules--page--b685b777e3.md) at-rule to modify different aspects of printed pages including the page's dimensions, orientation, and margins. The `@page` at-rule can be used to target all pages in a print-out or just a specific subset of pages

## Detecting print requests

Browsers send [beforeprint](https://developer.mozilla.org/en-US/docs/Web/API/Window/beforeprint_event) and [afterprint](https://developer.mozilla.org/en-US/docs/Web/API/Window/afterprint_event) events to determine when printing may have occurred. You can use this to adjust the user interface presented during printing (for example displaying or hiding user interface elements during the print process).

## Examples

Here are some common examples.

### Automatically close the window when finished

The following example will close the window after the user has printed its contents:

```js
window.addEventListener("afterprint", () => self.close);
```

### Print an external page without opening it

If you want to be able to print an external page without opening it, you can utilize a hidden [iframe](../web-html/Web-HTML-Reference-Elements-iframe--10294105bd.md) (see: [HTMLIFrameElement](../web-api/Web-API-HTMLIFrameElement--cd95a900af.md)), automatically removing it after the user prints its contents. The following is a possible example which will print a file named `externalPage.html`:

#### HTML

```html
<button id="print_external">Print external page!</button>
```

#### JavaScript

```js
function setPrint() {
  const closePrint = () => {
    document.body.removeChild(this);
  };
  this.contentWindow.onbeforeunload = closePrint;
  this.contentWindow.onafterprint = closePrint;
  this.contentWindow.print();
}

document.getElementById("print_external").addEventListener("click", () => {
  const hideFrame = document.createElement("iframe");
  hideFrame.onload = setPrint;
  hideFrame.style.display = "none"; // hide iframe
  hideFrame.src = "external-page.html";
  document.body.appendChild(hideFrame);
});
```

## See also

- [`window.print`](https://developer.mozilla.org/en-US/docs/Web/API/Window/print)
- [beforeprint](https://developer.mozilla.org/en-US/docs/Web/API/window/beforeprint_event) event
- [afterprint](https://developer.mozilla.org/en-US/docs/Web/API/window/afterprint_event) event
- [Media queries](Web-CSS-Guides-Media_queries-Using--e3b7e64ac8.md)
- [@media](Web-CSS-Reference-At-rules--media--680d5f3b8d.md)
- [CSS paged media](Web-CSS-Guides-Paged_media--7933629505.md) module
