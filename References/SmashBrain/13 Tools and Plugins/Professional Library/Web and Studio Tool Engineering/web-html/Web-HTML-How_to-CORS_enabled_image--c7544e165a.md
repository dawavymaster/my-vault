---
title: MDN — Use cross-origin images in a canvas
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/CORS_enabled_image
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 714c07ea3892404af8b70d4955aa17c3721ed86bc0cd6df1d4ae909fd194663c
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 861
---

# MDN — Use cross-origin images in a canvas

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [CORS](../glossary/Glossary-CORS--da176def7b.md) · [CanvasRenderingContext2D](../web-api/Web-API-CanvasRenderingContext2D--5eedd329b2.md) · [CanvasRenderingContext2D: drawImage() method](../web-api/Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md) · [CanvasRenderingContext2D: getImageData() method](../web-api/Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) · [HTMLCanvasElement](../web-api/Web-API-HTMLCanvasElement--11b3b2db7c.md) · [HTMLCanvasElement: captureStream() method](../web-api/Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/HTML/How_to/CORS_enabled_image) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/cors_enabled_image/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/html/how_to/cors_enabled_image/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

HTML provides a [`crossorigin`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute for images that, in combination with an appropriate [CORS](../glossary/Glossary-CORS--da176def7b.md) header, allows images defined by the [img](Web-HTML-Reference-Elements-img--54b84efd38.md) element that are loaded from foreign origins to be used in a [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) as if they had been loaded from the current origin.

See [CORS settings attributes](Web-HTML-Reference-Attributes-crossorigin--d9a62f6d84.md) for details on how the `crossorigin` attribute is used.

## Security and tainted canvases

Because the pixels in a canvas's bitmap can come from a variety of sources, including images or videos retrieved from other hosts, it's inevitable that security problems may arise.

As soon as you draw into a canvas any data that was loaded from another origin without CORS approval, the canvas becomes **tainted**. A tainted canvas is one which is no longer considered secure, and any attempts to retrieve image data back from the canvas will cause an exception to be thrown.

If the source of the foreign content is an HTML [img](Web-HTML-Reference-Elements-img--54b84efd38.md) or SVG [svg](../web-svg/Web-SVG-Reference-Element-svg--60b6fdde87.md) element, attempting to retrieve the contents of the canvas isn't allowed.

If the foreign content comes from an image obtained from either as [HTMLCanvasElement](../web-api/Web-API-HTMLCanvasElement--11b3b2db7c.md) or [ImageBitMap](https://developer.mozilla.org/en-US/docs/Web/API/ImageBitMap), and the image source doesn't meet the same origin rules, attempts to read the canvas's contents are blocked.

Calling any of the following on a tainted canvas will result in an error:

- Calling [getImageData()](../web-api/Web-API-CanvasRenderingContext2D-getImageData--6ab62626d7.md) on the canvas's context
- Calling [toBlob()](../web-api/Web-API-HTMLCanvasElement-toBlob--b34e86e722.md), [toDataURL()](../web-api/Web-API-HTMLCanvasElement-toDataURL--a29d57fd15.md) or [captureStream()](../web-api/Web-API-HTMLCanvasElement-captureStream--59bbd1eb27.md) on the [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element itself

Attempting any of these when the canvas is tainted will cause a `SecurityError` to be thrown. This protects users from having private data exposed by using images to pull information from remote websites without permission.

## Storing an image from a foreign origin

In this example, we wish to permit images from a foreign origin to be retrieved and saved to local storage. Implementing this requires configuring the server as well as writing code for the website itself.

### Web server configuration

The first thing we need is a server that's configured to host images with the [Access-Control-Allow-Origin](../web-http/Web-HTTP-Reference-Headers-Access-Control-Allow-Origin--35bf33a11b.md) header configured to permit cross-origin access to image files.

Let's assume we're serving our site using [Apache](https://httpd.apache.org/). Consider the HTML5 Boilerplate [Apache server configuration file for CORS images](https://github.com/h5bp/server-configs-apache/blob/main/h5bp/cross-origin/images.conf), shown below:

```apacheconf
<IfModule mod_setenvif.c>
  <IfModule mod_headers.c>
    <FilesMatch "\.(avifs?|bmp|cur|gif|ico|jpe?g|jxl|a?png|svgz?|webp)$">
      SetEnvIf Origin ":" IS_CORS
      Header set Access-Control-Allow-Origin "*" env=IS_CORS
    </FilesMatch>
  </IfModule>
</IfModule>
```

In short, this configures the server to allow graphic files (those with the extensions ".bmp", ".cur", ".gif", ".ico", ".jpg", ".jpeg", ".png", ".svg", ".svgz", and ".webp") to be accessed cross-origin from anywhere on the internet.

### Implementing the save feature

Now that the server has been configured to allow retrieval of the images cross-origin, we can write the code that allows the user to save them to [local storage](../web-api/Web-API-Web_Storage_API--76be8558d5.md), just as if they were being served from the same domain the code is running on.

The key is to use the [`crossorigin`](Web-HTML-Reference-Elements-img--54b84efd38.md) attribute by setting [crossOrigin](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/crossOrigin) on the [HTMLImageElement](../web-api/Web-API-HTMLImageElement--8230010f7f.md) into which the image will be loaded. This tells the browser to request cross-origin access when downloading the image data.

#### Starting the download

The code that starts the download (say, when the user clicks a "Download" button), looks like this:

```js
function startDownload() {
  let imageURL = "https://mdn.github.io/shared-assets/images/examples/mdn.svg";
  let imageDescription = "Logo of a dinosaur in front of a map";

  downloadedImg = new Image();
  downloadedImg.crossOrigin = "anonymous";
  downloadedImg.addEventListener("load", imageReceived);
  downloadedImg.alt = imageDescription;
  downloadedImg.src = imageURL;
}
```

We're using a hard-coded URL (`imageURL`) and associated descriptive text (`imageDescription`) here, but that could easily come from anywhere. To begin downloading the image, we create a new [HTMLImageElement](../web-api/Web-API-HTMLImageElement--8230010f7f.md) object by using the [Image()](../web-api/Web-API-HTMLImageElement-Image--199e740a34.md) constructor. The image is then configured to allow cross-origin downloading by setting its `crossOrigin` attribute to `"anonymous"` (that is, allow non-authenticated downloading of the image cross-origin). An event listener is added for the [load](../web-api/Web-API-Window-load_event--2e859ee927.md) event being fired on the image element, which means the image data has been received. Alternative text is added to the image; while `<canvas>` does not support the `alt` attribute, the value can be used to set an `aria-label` or the canvas's inner content.

Finally, the image's [src](https://developer.mozilla.org/en-US/docs/Web/API/HTMLImageElement/src) attribute is set to the URL of the image to download; this triggers the download to begin.

#### Receiving and saving the image

The code that handles the newly-downloaded image is found in the `imageReceived()` method:

```js
function imageReceived() {
  const canvas = document.createElement("canvas");
  const context = canvas.getContext("2d");

  canvas.width = downloadedImg.width;
  canvas.height = downloadedImg.height;
  canvas.innerText = downloadedImg.alt;

  context.drawImage(downloadedImg, 0, 0);
  imageBox.appendChild(canvas);

  try {
    localStorage.setItem("saved-image-example", canvas.toDataURL("image/png"));
  } catch (err) {
    console.error(`Error: ${err}`);
  }
}
```

`imageReceived()` is called to handle the `"load"` event on the `HTMLImageElement` that receives the downloaded image. This event is triggered once the downloaded data is all available. It begins by creating a new [canvas](Web-HTML-Reference-Elements-canvas--3d38fc63ee.md) element that we'll use to convert the image into a data URL, and by getting access to the canvas's 2D drawing context ([CanvasRenderingContext2D](../web-api/Web-API-CanvasRenderingContext2D--5eedd329b2.md)) in the variable `context`.

The canvas's size is adjusted to match the received image, the inner text is set to the image description, then the image is drawn into the canvas using [drawImage()](../web-api/Web-API-CanvasRenderingContext2D-drawImage--54270fe965.md). The canvas is then inserted into the document so the image is visible.

Now it's time to actually save the image locally. To do this, we use the Web Storage API's local storage mechanism, which is accessed through the [localStorage](../web-api/Web-API-Window-localStorage--1597ace4bb.md) global. The canvas method [toDataURL()](../web-api/Web-API-HTMLCanvasElement-toDataURL--a29d57fd15.md) is used to convert the image into a data:// URL representing a PNG image, which is then saved into local storage using [setItem()](../web-api/Web-API-Storage-setItem--5cd779fde2.md).

## See also

- [Using Cross-domain images in WebGL and Chrome 13](https://blog.chromium.org/2011/07/using-cross-domain-images-in-webgl-and.html)
- [HTML Specification - the `crossorigin` attribute](https://html.spec.whatwg.org/multipage/embedded-content.html#attr-img-crossorigin)
- [Web Storage API](../web-api/Web-API-Web_Storage_API--76be8558d5.md)
