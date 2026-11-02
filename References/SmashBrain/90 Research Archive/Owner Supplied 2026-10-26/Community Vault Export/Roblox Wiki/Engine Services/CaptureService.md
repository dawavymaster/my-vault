> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# CaptureService

> [!success] Checked 2026-10-22
> [CaptureService](https://create.roblox.com/docs/reference/engine/classes/CaptureService) and [UICaptureMode](https://create.roblox.com/docs/reference/engine/enums/UICaptureMode).

This service is client-only. `TakeScreenshotCaptureAsync` starts a screenshot and calls you back with the result. `UICaptureMode.None` is the default and leaves UI out. `All` includes CoreGui and PlayerGui.

`CaptureScreenshot` makes a temporary content id. The page says that shot is not returned by `ReadCapturesFromGalleryAsync` and cannot be uploaded with `UploadCaptureAsync`. Saving it with `PromptSaveCapturesToGallery` still does not make `ReadCapturesFromGalleryAsync` return it.

Reading or uploading the gallery requires `PromptCaptureGalleryPermissionAsync` first. `ReadCapturesFromGalleryAsync` defaults to this experience. Pass true to include every eligible experience. Results are newest first.

`UploadCaptureAsync` waits until the asset exists, and a pending call is lost if the player leaves. `StartUploadCaptureAsync` returns a token immediately. Poll it with `CheckUploadCaptureStatusAsync`. `UploadPending` means the asset id is still 0. `CaptureModerated` means moderation rejected it.

`PromptShareCapture` opens the device share sheet and can attach an invite. `launchData` is on that invite. A device that cannot share is prompted to download instead.

The built-in camera button is [[ScreenshotHud]]. The captures button in the Roblox menu is `CoreGuiType.Captures`.

## Links
[[ScreenshotHud]] · [[CoreGui and SetCoreGuiEnabled]] · [[Engine Services]]
