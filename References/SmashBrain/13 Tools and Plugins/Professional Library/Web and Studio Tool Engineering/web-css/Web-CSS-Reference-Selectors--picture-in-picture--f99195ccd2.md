---
title: MDN — `:picture-in-picture` CSS pseudo-class
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:picture-in-picture
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 9d56c8d83542b189a523acbf5193fd0b6004dfea630a623c5c0a12fcff5acdb0
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 152
---

# MDN — `:picture-in-picture` CSS pseudo-class

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [Document: exitPictureInPicture() method](../web-api/Web-API-Document-exitPictureInPicture--6639a3fa28.md) · [Document: pictureInPictureElement property](../web-api/Web-API-Document-pictureInPictureElement--fc138334cf.md) · [HTMLVideoElement: requestPictureInPicture() method](../web-api/Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md) · [Picture-in-Picture API](../web-api/Web-API-Picture-in-Picture_API--962b0300bc.md) · [CSS: Cascading Style Sheets](Web-CSS--2f6ea8623d.md) · [Pseudo-classes](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:picture-in-picture) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_picture-in-picture/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/css/reference/selectors/_colon_picture-in-picture/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `css-pseudo-class`
- browser-compat: `css.selectors.picture-in-picture`

## Reference text

The **`:picture-in-picture`** [CSS](Web-CSS--2f6ea8623d.md) [pseudo-class](Web-CSS-Reference-Selectors-Pseudo-classes--ab576c8b21.md) matches the element which is currently in picture-in-picture mode.

## Syntax

```css
:picture-in-picture {
  /* ... */
}
```

## Usage notes

The `:picture-in-picture` pseudo-class lets you configure your stylesheets to automatically adjust the size, style, or layout of content when a video switches back and forth between picture-in-picture and traditional presentation modes.

## Examples

In this example, a video has a box shadow when it is displayed in the floating window.

### HTML

The page's HTML looks like this:

```html
<h1>MDN Web Docs Demo: :picture-in-picture pseudo-class</h1>

<p>
  This demo uses the <code>:picture-in-picture</code> pseudo-class to
  automatically change the style of a video entirely using CSS.
</p>

<video id="pip-video"></video>
```

The [video](../web-html/Web-HTML-Reference-Elements-video--d2898f71cf.md) with the ID `"pip-video"` will change between having a red box shadow or not, depending on whether or not it is displayed in the picture-in-picture floating window.

### CSS

The magic happens in the CSS.

```css
:picture-in-picture {
  box-shadow: 0 0 0 5px red;
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:picture-in-picture)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/CSS/Reference/Selectors/:picture-in-picture)

## See also

- [Picture-in-picture API](../web-api/Web-API-Picture-in-Picture_API--962b0300bc.md)
- [HTMLVideoElement.requestPictureInPicture()](../web-api/Web-API-HTMLVideoElement-requestPictureInPicture--d0856d6b85.md)
- [HTMLVideoElement.disablePictureInPicture](https://developer.mozilla.org/en-US/docs/Web/API/HTMLVideoElement/disablePictureInPicture)
- [Document.pictureInPictureEnabled](https://developer.mozilla.org/en-US/docs/Web/API/Document/pictureInPictureEnabled)
- [Document.exitPictureInPicture()](../web-api/Web-API-Document-exitPictureInPicture--6639a3fa28.md)
- [Document.pictureInPictureElement](../web-api/Web-API-Document-pictureInPictureElement--fc138334cf.md)
