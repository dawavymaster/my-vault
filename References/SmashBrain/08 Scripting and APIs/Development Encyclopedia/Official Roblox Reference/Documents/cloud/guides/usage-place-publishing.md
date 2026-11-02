---
title: Usage guide for place publishing — Roblox reference
tags:
- roblox-reference
- imported-source
- creator-guide
date: '2026-10-17'
status: imported-official-documentation
reviewed: false
implementation: false
upstream_commit: 70a0110fee0c0900103e545fcaee69a8bd2a942f
upstream_path: cloud/guides/usage-place-publishing.md
source: https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/usage-place-publishing.md
license: CC-BY-4.0 prose; MIT code samples
---

# Usage guide for place publishing

> Official Roblox source snapshot — imported, not individually reviewed or runtime tested.
> Attribution: Roblox and creator-docs contributors. Prose CC BY 4.0; sample code MIT. Adapted to Obsidian: YAML rendered, links rewritten, presentation components simplified; media stays upstream. Consult the pinned original for full formatting and update the snapshot before relying on changed platform behavior.

[Pinned original](https://github.com/Roblox/creator-docs/blob/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/cloud/guides/usage-place-publishing.md) · [Attribution and licenses](../../../Attribution%20and%20licenses.md)

The [place publishing API](https://create.roblox.com/docs/reference/cloud/universes-api/v1.json) offers similar functionality to [publishing to Roblox](../../production/publishing/publish-games-and-places.md) in Studio, with extra permission control and automation in continuous release workflow. You can use this API to update existing places of a game to a new version, making it useful for automating your publishing workflow. For example, you can call this API from a GitHub action and have it automatically push a binary place file to Roblox after successful integration testing.

## Limitations

- This API only supports HTTPS requests.
- The place publishing API doesn't update certain instance types. If your game contains [EditableImage](../../reference/engine/classes/EditableImage.md), [EditableMesh](../../reference/engine/classes/EditableMesh.md), [PartOperation](../../reference/engine/classes/PartOperation.md), [SurfaceAppearance](../../reference/engine/classes/SurfaceAppearance.md), or [BaseWrap](../../reference/engine/classes/BaseWrap.md) instances, publish from Studio after modifying them.

## Places on Roblox

Games on Roblox can have multiple places, with one **starting place** as the user entry point of your game and optional other places that you can [teleport users between](../../projects/teleport.md). You can use the API to publish either the starting place or other places of your game with version control.

Before you can update an existing place of a game, you need the place's **Place ID** and the game's **Universe ID**. The **Place ID** identifies the place and the **Universe ID** identifies the game. Each is unique even if your game has only one place.

## Publish a place

To publish an existing place of a game with [Place Publishing API](https://create.roblox.com/docs/reference/cloud/universes-api/v1.json):

1. [Create an API key](../auth/api-keys.md#create-api-keys) on the **Creator Dashboard**. Make sure you perform the following settings:

   1. Add **universe-places** to **Access Permissions**.
   1. Add **Write** operation to your selected game.

1. Get the **Universe ID** of the game in which you want to publish the place.

   1. Navigate to the [Creator Dashboard](https://create.roblox.com/dashboard/creations).
   1. Find the game with the place that you want to update.
   1. Hover over the game's thumbnail, click the **&ctdot;** button, and select **Copy Universe ID**.

      [Upstream media](https://raw.githubusercontent.com/Roblox/creator-docs/70a0110fee0c0900103e545fcaee69a8bd2a942f/content/en-us/assets/creator-dashboard/Options-Button-Experience-Public.png)

1. Get the **Place ID** of the place that you want to update.

   1. Stay on the [Creations](https://create.roblox.com/dashboard/creations) page on **Creator Dashboard** and click the thumbnail of the target game.
   1. On the left navigation menu, click the **Places** tab.
   1. Find the place that you want to update and click its thumbnail.
   1. The **Place ID** is in the redirected URL. For example, in the URL `https://create.roblox.com/dashboard/creations/experiences/0000000/places/111111/configure`, the **Place ID** is `111111`.

1. Add the API Key in the **x-api-key** header of a `POST` request to the API. The following two example requests reference a Roblox XML place file (`.rbxlx`) and a binary place file (`.rbxl`).

   ```bash title="XML Place File Request"
   $ curl --verbose --location POST 'https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions?versionType=Published' \
   --header 'x-api-key: <your-api-key>' \
   --header 'Content-Type: application/xml' \
   --data-binary @/home/placefiles/place1.rbxlx
   ```

   ```bash title="Binary Place File Request"
   $ curl --verbose --location POST 'https://apis.roblox.com/universes/v1/{universeId}/places/{placeId}/versions?versionType=Published' \
   --header 'x-api-key: <your-api-key>' \
   --header 'Content-Type: application/octet-stream' \
   --data-binary @/home/placefiles/place1.rbxl
   ```

   To run the commands, replace `{universeId}` and `{placeId}` with the actual **Universe ID** and **Place ID** of the game and place that you want to publish.

1. If you send your request correctly, you receive a success response body with the place version number in the following format:

   ```json title="Example Response Body"
   { "versionNumber": 7 }
   ```

1. <Chip label="OPTIONAL" size="small" variant="outlined" /> Verify the upload in Studio or on [Creator Dashboard](https://create.roblox.com/dashboard/creations).

Related: [Subject index](../../../Indexes/cloud.md) · [Reference home](../../../INDEX.md)
