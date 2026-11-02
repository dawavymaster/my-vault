> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Engine API Diff September 2026

> [!info] API diff, not a design guide
> Checked 2026-10-22 against the public 2026 engine diff. [Roblox API reference, 2026](https://robloxapi.github.io/ref/updates/2026.html). Confirm each one in Studio before you build on it. This page records that the member was added or its security changed. It does not document behavior.

From the 2026-09-26 diff (version 0.740.19):

- `EditableImage:DrawImageProjected` and `SampleImageProjected` take a `projectionSource` object. They no longer require an `EditableMesh` as the first argument.
- `InputAction.DisplayName` was added. See [[InputAction Types]].
- `Lighting.LightingStyle` and `Lighting.PrioritizeLightingQuality` became writable from normal scripts (`WriteSecurity` None).
- `MarketplaceService:RefreshBulkPurchase`, `PromptBulkPurchaseRefreshed`, and `RefreshBulkPurchaseRequested` were added.
- `MomentsService:FetchPostAsync` was added.
- `TeleportOptions.ReservedServerId` and `TeleportOptions.VipServerId` were added.
- `TeleportService:TeleportSwitchServer` and `TeleportMethod.TeleportSwitchServer` were added.
- `Workspace.StreamingEnabledStorage` was added.
- `PartOperation.RenderFidelity` and `SmoothingAngle` became writable (`WriteSecurity` None, previously plugin-only).
- `TriangleMeshPart.CollisionFidelity` and `FluidFidelity` became writable the same way.
- `LocalizationService:GetTranslatorForPlayer` was renamed in the preferred descriptor to `GetTranslatorForPlayerAsync` and marked deprecated.
- `WrapTextureTransfer:PrepareProjectionMeshDataAsync` was added.
- `PerformanceControlService:SetUserActivity` was added.
- `AssetQualityService:FetchAssetQualitySummaryFromJobIdV2Async` was added.
- `AudioTextToSpeech.AutoLocalize` was added.
- `CaptureService:StartVideoCaptureForMCPAsync` and `StopVideoCaptureForMCP` were added.
- `Plugin:GetPreinitPayload` was added, and `Plugin:FinishFullLoading` gained a payload argument.
- `SnippetService` was removed.
- `AdPlacement` existed on the 2026-09-14 diff, with `ActivationInstance`, `AdFormat`, `PlacementId`, `RewardId`, `RewardImageContent`, `RewardName`, and `Visible`.

`WorldRoot.PhysicsStepTime` was marked read-only in that same 2026-09-26 diff.

## Links
[[Current Engine]] · [[Lighting Technologies]] · TeleportService · [[Reserved Servers]] · LocalizationService · [[MeshParts]]
