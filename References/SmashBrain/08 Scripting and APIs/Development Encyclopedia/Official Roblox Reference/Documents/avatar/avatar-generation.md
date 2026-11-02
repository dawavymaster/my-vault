---
title: Photo-to-avatar generation — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: avatar/avatar-generation.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/avatar-generation.md
license: CC-BY-4.0 prose; MIT code samples
---

# Photo-to-avatar generation

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/avatar/avatar-generation.md) · [Attribution and licenses](../../Attribution%20and%20licenses.md)

The Photo-to-avatar feature is currently in alpha. For the latest information, see the [DevForum announcement](https://devforum.roblox.com/t/early-preview-alpha-release-of-photo-to-avatar-apis/3931624).





The following guide applies to creators who are familiar with scripting and Roblox Studio and intend to develop games that allow user-generated avatar items.



You can create a game that allows players to generate a fully functional avatar character using a photo and a text prompt.

This process involves the following steps:

1. Request an avatar generation session.
2. Prompt the user to take a selfie and generate a 2D preview image of the avatar.
3. Generate the full avatar character using [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md).

## Request an avatar generation session

To start a photo-to-avatar generation, call [AvatarCreationService:RequestAvatarGenerationSessionAsync()](../reference/engine/classes/AvatarCreationService.md) from the server to request a session for the player. A session provides a [Player](../reference/engine/classes/Player.md) with a certain number of avatar previews and avatar generations.

As it may take some time for a session to become available, [AvatarCreationService:RequestAvatarGenerationSessionAsync()](../reference/engine/classes/AvatarCreationService.md) returns a [RBXScriptConnection](../reference/engine/datatypes/RBXScriptConnection.md) and a waitTime in seconds. The waitTime can be used to provide the [Player](../reference/engine/classes/Player.md) with information on how long it will take them to be able to start their generations.

Once a session is ready, the callback is invoked with a `Dictionary` of information about the session. The `Dictionary` includes:

- `SessionId` — Passed as an argument when calling [AvatarCreationService:GenerateAvatar2DPreviewAsync](../reference/engine/classes/AvatarCreationService.md) and [AvatarCreationService:GenerateAvatarAsync](../reference/engine/classes/AvatarCreationService.md).
- `Allowed2DGenerations` — The number of 2D preview generations allowed in a session.
- `Allowed3DGenerations` — The number of avatar generations allowed in a session.
- `SessionTime` — The maximum time for a session in seconds.

## Prompt selfie and generate 2D preview

After a session is started, prompt the user to take a selfie and get the fileId `string` by calling the [AvatarCreationService:PromptSelectAvatarGenerationImageAsync](../reference/engine/classes/AvatarCreationService.md) method on the Server. This fileId will be passed to the [AvatarCreationService:GenerateAvatar2DPreviewAsync](../reference/engine/classes/AvatarCreationService.md) method.

To create a 2D preview image of the avatar call the following methods:

1. [AvatarCreationService:GenerateAvatar2DPreviewAsync](../reference/engine/classes/AvatarCreationService.md) on the server.
2. [AvatarCreationService:LoadAvatar2DPreviewAsync](../reference/engine/classes/AvatarCreationService.md) on the client.

The [AvatarCreationService:GenerateAvatar2DPreviewAsync](../reference/engine/classes/AvatarCreationService.md) takes the SessionId, fileId and an optional text prompt as input to generate a 2D avatar preview. This method returns a previewId.

This previewId should be sent to the client and can then be used to retrieve the preview as an [EditableImage](../reference/engine/classes/EditableImage.md).

If the user is not satisfied with the generated preview, this workflow can be repeated.

## Generate the avatar

Once the user is satisfied with the preview, you can generate the complete 3D avatar character.

To generate an avatar character:

1. Call [AvatarCreationService:GenerateAvatarAsync](../reference/engine/classes/AvatarCreationService.md) on the Server with a `Dictionary` containing the SessionId and PreviewId.
   1. This method call returns a `string` generationId.
2. Retrieve the generated avatar data as a [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) using the [AvatarCreationService:LoadGeneratedAvatarAsync](../reference/engine/classes/AvatarCreationService.md) method on both the game server and the client.
3. Use the `Players.CreateHumanoidModelFromDescription` method to create an avatar model from the [HumanoidDescription](../reference/engine/classes/HumanoidDescription.md) to display to the [Player](../reference/engine/classes/Player.md).

Mesh and texture assets are provided as [EditableMesh](../reference/engine/classes/EditableMesh.md) and [EditableImage](../reference/engine/classes/EditableImage.md) objects, respectively, to allow continued editing of the generated avatar. Edits should be made on both the game server and the client copy to keep them in sync for publish.

## Publish the avatar

If the user is satisfied with the resulting avatar it can be published using the [AvatarCreationService:PromptCreateAvatarAsync](../reference/engine/classes/AvatarCreationService.md) method.

For more information, see [in-game creation](in-experience-creation.md).

Related: [Subject index](../../Indexes/avatar.md) · [Reference home](../../INDEX.md)
