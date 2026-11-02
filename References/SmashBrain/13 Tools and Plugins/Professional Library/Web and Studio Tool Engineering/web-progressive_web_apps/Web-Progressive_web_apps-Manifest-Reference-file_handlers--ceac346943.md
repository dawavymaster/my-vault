---
title: MDN — file_handlers
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/file_handlers
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 877ff6507452ab803d847e2f503eaa59194ae57c387272955ca0ea1c1e96ff3f
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 475
upstream_status:
- experimental
---

# MDN — file_handlers

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HTMLAudioElement: Audio() constructor](../web-api/Web-API-HTMLAudioElement-Audio--80fd293c46.md) · [Service Worker API](../web-api/Web-API-Service_Worker_API--dd1581f80f.md) · [Common media types](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md) · [Progressive web apps](Web-Progressive_web_apps--84dda2bff7.md) · [scope](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) · [start_url](Web-Progressive_web_apps-Manifest-Reference-start_url--447ab9b3cc.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/file_handlers) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/file_handlers/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/progressive_web_apps/manifest/reference/file_handlers/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-manifest-member`
- browser-compat: `manifests.webapp.file_handlers`

## Reference text

[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/file_handlers)

The `file_handlers` member specifies an array of objects representing the types of files an installed [progressive web app (PWA)](Web-Progressive_web_apps--84dda2bff7.md) can handle.

The `file_handlers` member is read by the browser when the PWA is installed and used to associate the application with a given set of file types at the operating system level.

For example, a PWA can be registered to handle files that match the `text/plain` [MIME type](../web-http/Web-HTTP-Guides-MIME_types-Common_types--b7bec2afb7.md). Once this PWA is installed, the operating system is able to use it to handle text files, opening the PWA when the user opens a file of this type. Note that other applications may also be registered as text file handlers, and the way operating systems manage the association between file types and applications, and the way they let users choose an application to handle a given file can vary from one device to another.

> [!NOTE]
> While the `file_handlers` member is used to register a PWA with a given set of file types, this only results in the operating system launching the PWA when a matching file is opened. The PWA then needs to actually handle the file using JavaScript code. See [Handling the files](#handling_the_files) for more information.

## Values

An array of objects. Each object in the array must contain the following values (`action` and `accept` are required):

- `action`
  - : A string containing the URL to navigate to when a file is handled.
    This URL must be within the navigation scope of the PWA, which is the set of URLs that the PWA can navigate to. The navigation scope of a PWA defaults to its [`start_url`](Web-Progressive_web_apps-Manifest-Reference-start_url--447ab9b3cc.md) member, but can also be defined by using the [`scope`](Web-Progressive_web_apps-Manifest-Reference-scope--5d3ead328e.md) member.

- `accept`
  - : An object. For each property in the object:
    - The property key is a MIME type.
    - The property value is an array of strings representing file extensions associated with that MIME type.

## Examples

In this example, a web app manifest declares one file handler that registers the app to handle audio files. Other manifest members such as `name`, or `icons` are not included in this example for brevity:

```json
{
  "file_handlers": [
    {
      "action": "/handle-audio-file",
      "accept": {
        "audio/wav": [".wav"],
        "audio/x-wav": [".wav"],
        "audio/mpeg": [".mp3"],
        "audio/mp4": [".mp4"],
        "audio/aac": [".adts"],
        "audio/ogg": [".ogg"],
        "application/ogg": [".ogg"],
        "audio/webm": [".webm"],
        "audio/flac": [".flac"],
        "audio/mid": [".rmi", ".mid"]
      }
    }
  ]
}
```

### Handling the files

To actually implement file handling in a PWA, web developers also need to use [window.launchQueue](https://developer.mozilla.org/en-US/docs/Web/API/window/launchQueue) to handle the incoming files in their application JavaScript code.

Handling files is done in the application code that runs on the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/main%20thread), not in the application's [service worker](../web-api/Web-API-Service_Worker_API--dd1581f80f.md).

In the following example, [window.launchQueue.setConsumer()](https://developer.mozilla.org/en-US/docs/Web/API/LaunchQueue/setConsumer) is used to specify a callback function that receives incoming audio files and plays the first one using an [Audio](../web-api/Web-API-HTMLAudioElement-Audio--80fd293c46.md) element:

```js
async function playSong(handledFile) {
  const blob = await handledFile.getFile();
  const url = window.URL.createObjectURL(blob);
  const audio = new Audio(url);
  audio.play();
}

if ("launchQueue" in window) {
  window.launchQueue.setConsumer((launchParams) => {
    if (launchParams.files && launchParams.files.length) {
      playSong(launchParams.files[0]);
    }
  });
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/file_handlers)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps/Manifest/Reference/file_handlers)

## See also

- [Handle files in Progressive Web Apps on learn.microsoft.com](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps/how-to/handle-files)
- [Let installed web applications be file handlers on developer.chrome.com](https://developer.chrome.com/docs/capabilities/web-apis/file-handling)
