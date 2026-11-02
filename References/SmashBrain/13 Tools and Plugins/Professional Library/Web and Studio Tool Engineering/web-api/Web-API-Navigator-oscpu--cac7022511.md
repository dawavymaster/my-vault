---
title: 'MDN — Navigator: oscpu property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/Navigator/oscpu
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 6c3c72b76b0d69331cc08c9fe020bb1d765c1335b133c5f1b9d7789a2b4338ec
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 177
---

# MDN — Navigator: oscpu property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/oscpu) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/oscpu/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/navigator/oscpu/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.Navigator.oscpu`

## Reference text

The **`Navigator.oscpu`** property returns a string that identifies the current operating system.

## Value

A string providing a string which identifies the operating system on which the browser is running.

| Operating system              | `oscpuInfo` string format                         |
| ----------------------------- | ------------------------------------------------- |
| OS/2                          | `OS/2 Warp x (either 3, 4 or 4.5)`                |
| Windows CE                    | `WindowsCE x.y`                                   |
| Windows 64-bit (64-bit build) | `Windows NT x.y; Win64; x64`                      |
| Windows 64-bit (32-bit build) | `Windows NT x.y; WOW64`                           |
| Windows 32-bit                | `Windows NT x.y`                                  |
| Mac OS X (PPC build)          | `PowerPC Mac OS X version x.y`                    |
| Mac OS X (i386/x64 build)     | `Intel Mac OS X` or `macOS version x.y`           |
| Linux 64-bit (32-bit build)   | Output of `uname -s` followed by `i686 on x86_64` |
| Linux                         | Output of `uname -sm`                             |

In this table `x.y` refers to the version of the operating system

## Examples

```js
function osInfo() {
  alert(navigator.oscpu);
}

osInfo(); // alerts "Windows NT 6.0" for example
```

## Usage notes

Unless your code is privileged (chrome or at least has the UniversalBrowserRead privilege), it may get the value of the `general.oscpu.override` preference instead of the true platform.

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/oscpu)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/oscpu)
