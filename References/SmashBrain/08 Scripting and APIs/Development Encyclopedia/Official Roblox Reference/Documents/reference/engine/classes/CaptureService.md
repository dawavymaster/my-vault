---
title: CaptureService — Roblox reference
tags:
- roblox-reference
- imported-source
- engine-class
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: reference/engine/classes/CaptureService.yaml
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml
license: CC-BY-4.0 prose; MIT code samples
---

# CaptureService

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/reference/engine/classes/CaptureService.yaml) · [Attribution and licenses](../../../../Attribution%20and%20licenses.md)

A service which provides control over screenshot and video capture features.


`CaptureService` is a client-side service that allows developers to control
how the screenshot and video capture feature integrates with their
experiences. It can be used to include preset moments where a capture is
automatically taken for a user, and that user can then save, share, or delete
the capture.


**Inherits:** [Instance](Instance.md)

**Tags:** ["NotCreatable", "Service"]

**Memory Category:** Instances

## Methods

### CaptureService:CaptureScreenshot

Takes a screenshot and provides a temporary `contentId` to identify it.


This method captures a screenshot for the user but does not immediately
save it to their **Captures** gallery within the experience's main menu.
Instead, a temporary `contentId` is created to identify the new capture.

Note that any screenshots taken by this method will not be accessible via
[ReadCapturesFromGalleryAsync()](CaptureService.md)
or be uploadable via
[UploadCaptureAsync()](CaptureService.md).

The `onCaptureReady` callback can be used to prompt the user to save or
share the screenshot:


**Code Samples:** ["CaptureService-CaptureScreenshot"]

**Parameters**

- onCaptureReady (`Function`): A callback function that is called with the `contentId` of the new
capture once it is ready.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:CheckUploadCaptureStatusAsync

Polls the status of an in-progress capture upload started by
[StartUploadCaptureAsync()](CaptureService.md).


Client-side function that checks the status of a capture upload started
with
[StartUploadCaptureAsync()](CaptureService.md),
using the returned `token`. Returns a tuple of the current
[UploadCaptureResult](../enums/UploadCaptureResult.md) and, once the upload finishes successfully, the
asset ID of the uploaded capture.

Poll until a terminal state. While processing, the result is
[UploadCaptureResult.UploadPending](../enums/UploadCaptureResult.md) and the asset ID is `0`.
[UploadCaptureResult.Success](../enums/UploadCaptureResult.md) includes the final asset ID;
[UploadCaptureResult.CaptureModerated](../enums/UploadCaptureResult.md) means moderation rejected the
capture; [UploadCaptureResult.UploadFailed](../enums/UploadCaptureResult.md) means the upload did not
complete.


**Parameters**

- token (`string`): The token returned by
[StartUploadCaptureAsync()](CaptureService.md)
that identifies the in-progress upload.


**Returns**

- result (`Tuple`): Tuple of (result: [UploadCaptureResult](../enums/UploadCaptureResult.md), assetId: `number`)


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:PromptCaptureGalleryPermissionAsync

Prompts the user for permission to access their local capture gallery.


This client-side function prompts a user for permission to access their
local captures. Once they have accepted or rejected the prompt, it returns
a boolean representing their choice. This function is a necessary
prerequisite to `ReadCapturesFromGalleryAsync` and `UploadCaptureAsync`,
as both of these require gallery permissions to work.


**Code Samples:** ["PromptCaptureGalleryPermissionAsync-example"]

**Parameters**

- captureGalleryPermission (`CaptureGalleryPermission`): An [CaptureGalleryPermission](../enums/CaptureGalleryPermission.md) representing the type of access for
which the user will be prompted.


**Returns**

- result (`boolean`): A boolean representing whether or not the user has allowed access to
their captures.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:PromptSaveCapturesToGallery

Prompts the user to save specified captures to their gallery.


This method prompts the user to save the captures identified by the
provided `contentIds` or [Capture](Capture.md) objects to their **Captures**
gallery within the experience's main menu.


**Parameters**

- captures (`Array`): An array of content IDs and/or [Capture](Capture.md) objects.


- resultCallback (`Function`): A callback function that will be invoked with a dictionary mapping
each `contentId` and/or [Capture](Capture.md) object to a boolean indicating
if the user accepted saving that capture.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:PromptShareCapture

Prompts the user to share a specified capture.


This method prompts the user to share the capture identified by the
provided `contentId` or [Capture](Capture.md) object using the native share
sheet on their device.

The capture is shared along with an invite link to the experience when
supported. Not all devices support including both a screenshot or video
and an invite link.

The `launchData` will be available in the `launchData` field for users who
join through the invite link.

For users or devices who are not eligible to use share sheets, this method
prompts them to download the capture instead.


**Code Samples:** ["CaptureService-PromptShareCapture"]

**Parameters**

- captureContent (`Content`): A [Content](../datatypes/Content.md) containing a `contentId` or [Capture](Capture.md)
object.


- launchData (`string`): An optional string to include as launch data in the invite link.


- onAcceptedCallback (`Function`): An optional callback function invoked if the user accepts sharing.


- onDeniedCallback (`Function`): An optional callback function invoked if the user denies sharing.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:ReadCapturesFromGalleryAsync

Returns a paginated list of captures from the user's gallery.


This client-side function returns a paginated list of captures from the
user's gallery as a [CapturesPages](CapturesPages.md) object sorted
reverse-chronologically, which can be used to iterate through the
captures. The results can be filtered by capture type with the
`captureTypeFilters` parameter. If this parameter isn't provided, the
function returns all captures.

If `readFromAllEligibleExperiences` is `true`, captures from all eligible
experiences will be read. If `false`, only those from the current
experience will be read. Additionally, captures taken with
[CaptureScreenshot()](CaptureService.md) and
subsequently saved with
[PromptSaveCapturesToGallery()](CaptureService.md)
will not be returned by this method.


**Code Samples:** ["ReadCapturesFromGalleryAsync-example"]

**Parameters**

- captureTypeFilters (`Array`): An array of [CaptureType](../enums/CaptureType.md).


- readFromAllEligibleExperiences (`boolean`): A boolean; default is `false`.


**Returns**

- result (`Tuple`): Tuple of (result: [ReadCapturesFromGalleryResult](../enums/ReadCapturesFromGalleryResult.md), capturesPages:
[CapturesPages](https://create.roblox.com/docs/reference/engine/classes/CapturesPages.md%29)


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:StartUploadCaptureAsync

Begins uploading a capture to the asset system and returns a token used to
poll the upload's status.


Client-side function that begins uploading a [Capture](Capture.md) (for example,
one from
[ReadCapturesFromGalleryAsync()](https://create.roblox.com/docs/reference/engine/classes/CaptureService.md%29)
to the asset system. Unlike
[UploadCaptureAsync()](CaptureService.md), which
blocks until the asset is created, this returns as soon as the upload
starts with a tuple of [UploadCaptureResult](../enums/UploadCaptureResult.md) and a `token` string.
Use this when the user might leave before the upload finishes; a pending
`UploadCaptureAsync` is lost if the player leaves. Pass the token to
[CheckUploadCaptureStatusAsync()](CaptureService.md)
to poll for completion and the resulting asset ID.

The user must grant gallery access through
[PromptCaptureGalleryPermissionAsync()](CaptureService.md);
without it, the result is [UploadCaptureResult.NeedPermission](../enums/UploadCaptureResult.md). The
capture must be eligible and present in the gallery. Uploads are
rate-limited per user and return
[UploadCaptureResult.UploadQuotaReached](../enums/UploadCaptureResult.md) when exceeded.


**Parameters**

- capture (`Capture`): The [Capture](Capture.md) to upload.


**Returns**

- result (`Tuple`): Tuple of (result: [UploadCaptureResult](../enums/UploadCaptureResult.md), token: `string`)


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:StartVideoCaptureAsync

Initiates a video capture recording.


This method initiates a video capture recording. The recording will
continue until the
[StopVideoCapture()](CaptureService.md) method is
called, or when 30 seconds have passed, whichever comes first. During the
video recording, all user voices are muted.

The `onCaptureReady` callback can be used to prompt the user to save or
share the video capture.

The `captureParams` parameter is currently non-operational.


**Code Samples:** ["CaptureService-StartVideoCaptureAsync"]

**Parameters**

- onCaptureReady (`Function`): A callback function that is called on video capture completion with a
[VideoCaptureResult](../enums/VideoCaptureResult.md) and, if successful, a [VideoCapture](VideoCapture.md).


- captureParams (`Dictionary`): A dictionary of optional parameters that modify capture behavior.
Currently non-operational.


**Returns**

- result (`VideoCaptureStartedResult`): A [VideoCaptureStartedResult](../enums/VideoCaptureStartedResult.md) indicating whether the video
recording started successfully.


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:StopVideoCapture

Ends a video capture initiated by
[StartVideoCaptureAsync()](CaptureService.md).


This method ends a video capture that was started by the
[StartVideoCaptureAsync()](CaptureService.md)
method.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:TakeScreenshotCaptureAsync

Initiates a screenshot capture.


This method initiates a screenshot capture. The `onCaptureReady` callback
can be used to prompt the user to save or share the screenshot capture.

Use the [UICaptureMode](../enums/UICaptureMode.md) parameter in `captureParams` to specify
whether UI elements should be in the screenshot. By default, this is set
to [UICaptureMode.None](../enums/UICaptureMode.md).


**Code Samples:** ["CaptureService-TakeScreenshotCaptureAsync"]

**Parameters**

- onCaptureReady (`Function`): A callback function that is called on screenshot capture completion
with a [ScreenshotCaptureResult](../enums/ScreenshotCaptureResult.md) and, if successful, a
[ScreenshotCapture](ScreenshotCapture.md).


- captureParams (`Dictionary`): A dictionary that modifies capture behavior.


**Returns**

- result (`()`): 

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

### CaptureService:UploadCaptureAsync

Uploads a capture to the asset system and returns the result and asset ID.


This client-side function uploads a capture, like one retrieved from
`ReadCapturesFromGalleryAsync`, to the asset system. It returns a tuple of
the result and the asset ID.

Notes:

- This function will only work properly if the Maturity and Compliance
  questionnaire has been filled out for the experience.
- For video capture types, there is an upload limit of 20 videos per day
  per user; when that limit is exceeded, the result is
  [UploadCaptureResult.UploadQuotaReached](../enums/UploadCaptureResult.md), which lets you
  distinguish quota exhaustion from other failures.
- This function can take up to several minutes to finish executing, and
  the user will need to remain in the experience.


**Code Samples:** ["UploadCaptureAsync-example"]

**Parameters**

- capture (`Capture`): The [Capture](Capture.md) to upload.


**Returns**

- result (`Tuple`): Tuple of (result: [UploadCaptureResult](../enums/UploadCaptureResult.md), assetId: `number`)


**Tags:** ["Yields"]

**Security:** None

**Thread Safety:** Unsafe

**Capabilities:** ["Capture"]

## Events

### CaptureService.CaptureBegan

Fires immediately before a capture begins.


This event fires right before a new capture is taken. It can be used to
customize the capture experience, for example by hiding certain GUI
elements.


**Parameters**

- captureType (`CaptureType`): An [CaptureType](../enums/CaptureType.md) indicating whether the capture is a screenshot
or video.


**Security:** None

**Capabilities:** ["Capture"]

### CaptureService.CaptureEnded

Fires after a capture finishes.


This event fires after a new capture completes. It can be used to restore
any changes made when the [CaptureBegan](CaptureService.md)
event fired.


**Parameters**

- captureType (`CaptureType`): An [CaptureType](../enums/CaptureType.md) indicating whether the capture was a screenshot
or video.


**Security:** None

**Capabilities:** ["Capture"]

### CaptureService.CaptureSaved

Fires when a screenshot capture is saved to the user's gallery.


Fires when a screenshot capture is saved to the user's gallery. Provides a
`captureInfo` dictionary with `contentId`, `filePath`, and `type`. Fires
only for screenshot captures, not video captures.

Deprecated; use [UserCaptureSaved](CaptureService.md)
instead, which fires with the saved capture's `contentId` directly.


**Parameters**

- captureInfo (`Dictionary`): A dictionary containing `contentId`, `filePath`, and `type` fields
describing the saved capture.


**Tags:** ["Deprecated"]

**Deprecation Message:** This event has been superseded by the
`Class.CaptureService.UserCaptureSaved|UserCaptureSaved` event.


**Security:** None

**Capabilities:** ["Capture"]

### CaptureService.UserCaptureSaved

Fires when the user saves a capture.


This event fires when the user saves a screenshot using the Roblox
screenshot capture UI. It can be used for analytics or to prompt the user
to share their capture.


**Parameters**

- captureContentId (`ContentId`): The `contentId` identifying the screenshot that the user saved.


**Security:** None

**Capabilities:** ["Capture"]

Related: [Subject index](../../../../Indexes/reference%20-%20engine%20-%20classes.md) · [Reference home](../../../../INDEX.md)

<!-- studio-api-symbol-route -->
[Documented member cards](../../../../../../Capability%20Library/Roblox%20Symbols/Routes/Classes%20A-C.md#captureservice) — 15 documented symbols from the same pinned source, with overloads grouped. Imported reference; examples were not executed.
<!-- /studio-api-symbol-route -->
