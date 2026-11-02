---
title: MDN — Associate files with your PWA
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Associate_files_with_your_PWA
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 079cace6a9d2fcccc29e920c4352a5404b13a018ca81faec91d41685aecd69de
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 645
---

# MDN — Associate files with your PWA

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [FileSystemHandle](../web-api/Web-API-FileSystemHandle--ee6f5c7480.md) · [File API](../web-api/Web-API-File_API--615531f1f5.md) · [File System API](../web-api/Web-API-File_System_API--ad68eb0532.md) · [Window](../web-api/Web-API-Window--0813be973f.md) · [`<img>` HTML image embed element](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) · [Web application manifest](Web-Progressive_web_apps-Manifest--65949041a0.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Associate_files_with_your_PWA) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/associate_files_with_your_pwa/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/how_to/associate_files_with_your_pwa/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `how-to`

## Reference text

On a device, files are usually associated with apps, so when the user opens the file, the operating system launches the appropriate app and passes the file to it. For example, HTML files are often opened in a web browser, text files in a text editor, and videos in a video player.

Progressive Web Apps can participate in this feature, so when the user clicks on files of specific types, the PWA may be launched to handle it.

There are two parts to adding support for file handling:

- Declare support for certain file types using the [`file_handlers`](Web-Progressive_web_apps-Manifest-Reference-file_handlers--ceac346943.md) web app manifest member.
- Handling files using the [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue) interface.

> [!NOTE]
> At present this feature is only available on Chromium-based browsers, and only on desktop operating systems.

## Declaring support for file types

To declare support for particular file types, include the [`file_handlers`](Web-Progressive_web_apps-Manifest-Reference-file_handlers--ceac346943.md) member in your [manifest file](Web-Progressive_web_apps-Manifest--65949041a0.md).

The `file_handlers` member is an array of file handler objects. Each file handler object has two mandatory properties, `action` and `accept`.

- The `accept` property contains [MIME types](https://developer.mozilla.org/en-US/docs/Glossary/MIME_Type) and associated file extensions for files that the handler knows how to handle.
- The `action` property is a URL to which the PWA will navigate when the user opens the file. This page must be in the PWA's scope.

The manifest file below includes a `file_handlers` member with a single handler, which can handle [JPEG](https://developer.mozilla.org/en-US/docs/Glossary/JPEG) and [PNG](https://developer.mozilla.org/en-US/docs/Glossary/PNG) files, and will navigate to the PWA's root page when the user clicks one of these files.

```json
{
  "name": "File handling demo",
  "icons": [
    {
      "src": "icons/lightbulb.png",
      "sizes": "512x512",
      "type": "image/png"
    }
  ],
  "start_url": "/",
  "display": "standalone",
  "file_handlers": [
    {
      "action": "/",
      "accept": {
        "image/jpeg": [".jpg", ".jpeg"],
        "image/png": [".png"]
      }
    }
  ]
}
```

With this manifest, once the PWA is installed, it may be opened when the user opens files of these types.

More than one app can usually open files of any given type, so the operating system usually provides a feature enabling the user to choose which app to use to open a file, and to set a default handler. For example, on macOS, the user can right-click a file, select "Get Info", and configure the default handler in the resulting dialog:

[Source image: Selecting the default handler on macOS](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Associate_files_with_your_PWA/macos-get-info-dialog.png)

## Asking permission

The first time the browser is about to launch your PWA to handle one or more files that the user opened, it will ask the user to confirm that they want to use your PWA to open it. For example, the Chrome dialog looks like this:

[Source image: Chrome warning dialog for launching PWA to handle a file](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/How_to/Associate_files_with_your_PWA/macos-chrome-launch-warning.png)

## Handling the files

When the browser launches your PWA and navigates to the page you specified in the `action` property of the `file_handlers` manifest member, you'll need to run some code to handle the file. This code will run in the page that was specified in the `action` property.

The key interface here is [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue), which is available as a property of the global [Window](../web-api/Web-API-Window--0813be973f.md) object.

The `LaunchQueue` interface has a single method, [setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer), which takes as an argument a callback function which will be called when the browser has launched the PWA with one or more files to handle.

The callback is passed a [LaunchParams](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams) object, which includes a [files](https://developer.mozilla.org/en-US/docs/Web/API/LaunchParams/files) property containing an array of [FileSystemHandle](../web-api/Web-API-FileSystemHandle--ee6f5c7480.md) objects, each of which represents one of the files that the user opened.

For example, the code below reads the files and assigns their contents to [img](../web-html/Web-HTML-Reference-Elements-img--54b84efd38.md) elements, which it adds to the page:

```js
const imageContainer = document.querySelector("#container");

if ("launchQueue" in window) {
  launchQueue.setConsumer(async (launchParams) => {
    for (const file of launchParams.files) {
      const img = document.createElement("img");
      img.src = URL.createObjectURL(await file.getFile());
      imageContainer.appendChild(img);
    }
  });
}
```

Note that the code checks that `launchQueue` exists before using it, to ensure the app behaves gracefully in browsers that don't support the API.

## See also

- [`file_handlers`](Web-Progressive_web_apps-Manifest-Reference-file_handlers--ceac346943.md) manifest member
- [LaunchQueue](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue) interface
- [File System API](../web-api/Web-API-File_System_API--ad68eb0532.md)
- [File API](../web-api/Web-API-File_API--615531f1f5.md)
- [Let installed web applications be file handlers](https://developer.chrome.com/docs/capabilities/web-apis/file-handling) on developer.chrome.com (2022)
- [Handle files in Progressive Web Apps](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/handle-files) on learn.microsoft.com (2023)
