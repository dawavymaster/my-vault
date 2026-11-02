---
title: 'MDN — HIDDevice: collections property'
date: '2026-10-24'
tags:
- research
- studio-knowledge
- mdn
type: imported-reference
source_url: https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/collections
source_revision: c6a89971a820ca6b76479a7ffc1b32c09aae2415
source_sha256: 835ec516c2525cc9284b47d7ab62b9f6a0ea07df77ccd04c7b47b27a1dd6e254
review_status: automatically-converted; not individually manually studied
implementation_status: examples not executed
license: CC-BY-SA-2.5 prose; code terms depend on original date
platform: Web APIs and studio tooling; not Roblox APIs
source_prose_words: 252
upstream_status:
- experimental
---

# MDN — HIDDevice: collections property

Related: [Topic index](INDEX.md) · [Scope and conversion guide](../READ%20ME.md) · [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md)

> **Evidence:** licensed primary reference, automatically converted from a pinned source. Not a manual study or a tested SMASH implementation. Web-specific syntax must not be pasted into Luau.

## Attribution and scope

Original authors: **MDN contributors**. [Canonical page](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/collections) · [Pinned source](https://github.com/mdn/content/blob/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hiddevice/collections/index.md) · [Contributor history](https://github.com/mdn/content/commits/c6a89971a820ca6b76479a7ffc1b32c09aae2415/files/en-us/web/api/hiddevice/collections/index.md).

Prose and this converted prose derivative: [CC BY-SA 2.5](https://creativecommons.org/licenses/by-sa/2.5/). Code examples have date-dependent CC0 or MIT terms; [complete upstream license](../Records/MDN-LICENSE.txt). Changes: local navigation, provenance metadata, template fallbacks and linked rather than copied media. Dynamic compatibility tables and executable samples are not bundled.

- page-type: `web-api-instance-property`
- browser-compat: `api.HIDDevice.collections`

## Reference text

*[secure context required]*[MDN SeeCompatTable](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/collections)*[worker availability: see upstream page]*

The **`collections`** read-only property of the [HIDDevice](Web-API-HIDDevice--2bc0ddad4c.md) interface returns an array of report formats

## Value

An array of report formats. Each entry contains the following:

- `usagePage`
  - : An integer representing the usage page component of the HID usage associated with this collection. The usage for a top level collection is used to identify the device type.

    Standard HID usage values can be found in the [HID Usage Tables](https://usb.org/document-library/hid-usage-tables-17) document

- `usage`
  - : An integer representing the usage ID component of the HID usage associated with this collection.
- `type`
  - : An 8-bit value representing the collection type, which describes a different relationship between the grouped items. One of:
    - `0x00`
      - : Physical (group of axes)
    - `0x01`
      - : Application (mouse, keyboard)
    - `0x02`
      - : Logical (interrelated data)
    - `0x03`
      - : Report
    - `0x04`
      - : Named array
    - `0x05`
      - : Usage switch
    - `0x06`
      - : Usage modified
    - `0x07` to `0x7F`
      - : Reserved for future use
    - `0x80` to `0xFF`
      - : Vendor-defined

    More information on these types can be found in the [Device Class Definition](https://www.usb.org/document-library/device-class-definition-hid-111) document.

- `children`
  - : An array of sub-collections which takes the same format as a top-level collection.
- `inputReports`
  - : An array of `inputReport` items which represent individual input reports described in this collection.
- `outputReports`
  - : An array of `outputReport` items which represent individual output reports described in this collection.
- `featureReports`
  - : An array of `featureReport` items which represent individual feature reports described in this collection.

## Examples

The following example demonstrates how to access the various elements once the `collections` property has been returned. You can see more examples, and live demos in the article [Connecting to uncommon HID devices](https://developer.chrome.com/docs/capabilities/hid).

```js
for (const collection of device.collections) {
  // A HID collection includes usage, usage page, reports, and subcollections.
  console.log(`Usage: ${collection.usage}`);
  console.log(`Usage page: ${collection.usagePage}`);

  for (const inputReport of collection.inputReports) {
    console.log(`Input report: ${inputReport.reportId}`);
    // Loop through inputReport.items
  }

  for (const outputReport of collection.outputReports) {
    console.log(`Output report: ${outputReport.reportId}`);
    // Loop through outputReport.items
  }

  for (const featureReport of collection.featureReports) {
    console.log(`Feature report: ${featureReport.reportId}`);
    // Loop through featureReport.items
  }

  // Loop through subcollections with collection.children
}
```

## Specifications

[Specification links — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/collections)

## Browser compatibility

[Browser compatibility table — open upstream](https://developer.mozilla.org/en-US/docs/Web/API/HIDDevice/collections)
