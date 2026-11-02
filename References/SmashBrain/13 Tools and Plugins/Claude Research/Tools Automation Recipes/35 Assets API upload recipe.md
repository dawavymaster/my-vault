---
title: "Assets API upload recipe"
tags: [tools, open-cloud, assets, upload, recipe, campaign-2026-10-25, wave-2]
date: 2026-10-25
---

# Assets API upload recipe

## Purpose
Upload SMASH images (clothing templates, UI art, flipbooks), audio and models from a script, with the asset id and moderation state returned as data. Then installers can be filled with ids without anyone clicking through the Creator Dashboard. This only runs when the owner has approved the upload and provided a key.

## Mechanism
- **Create:** `POST https://apis.roblox.com/assets/v1/assets`, multipart form with:
  - `request`: JSON with `assetType`, `displayName`, `description`, and `creationContext.creator.userId` (or `groupId`);
  - `fileContent`: the file with its MIME type.
- **Response:** `{"path": "operations/<id>"}`. Poll `GET /assets/v1/operations/<id>` until `done: true`. Then `response.assetId` and `response.moderationResult.moderationState` (for example `MODERATION_STATE_APPROVED`) arrive.
- **Update:** `PATCH /assets/v1/assets/{id}` updates content for **FBX models only** (a new version). Metadata is updated with `updateMask=description,displayName`.
- **Supported uploads, one asset per call, 20 MB:**
  - **Decal/Image:** png, jpeg, bmp or tga under 8000×8000. Not updatable.
  - **Audio:** mp3, ogg, wav or flac, up to 7 minutes. 100 per month when ID-verified, 10 otherwise.
  - **Model:** fbx, gltf, glb, rbxm or rbxmx, uploaded as a **package**.
  - **Animation:** rbxm or rbxmx made in Studio.
  - **Video:** mp4 or mov.
- **Scopes:** `asset:read` and `asset:write`. BETA, 120 per minute.
- **Use in game:** `rbxassetid://<assetId>`.

## Recipe (Python stdlib, multipart by hand)
```python
import json, os, uuid, urllib.request
def upload_image(path, name, user_id, key=os.environ.get("ROBLOX_OC_KEY")):
    boundary = uuid.uuid4().hex
    req_json = json.dumps({"assetType": "Image", "displayName": name, "description": "SMASH",
                           "creationContext": {"creator": {"userId": str(user_id)}}})
    data = open(path, "rb").read()
    body = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"request\"\r\n\r\n{req_json}\r\n"
            f"--{boundary}\r\nContent-Disposition: form-data; name=\"fileContent\"; filename=\"{os.path.basename(path)}\"\r\n"
            f"Content-Type: image/png\r\n\r\n").encode() + data + f"\r\n--{boundary}--\r\n".encode()
    r = urllib.request.Request("https://apis.roblox.com/assets/v1/assets", data=body, method="POST",
        headers={"x-api-key": key, "Content-Type": f"multipart/form-data; boundary={boundary}"})
    return json.loads(urllib.request.urlopen(r, timeout=120).read())["path"]  # then poll operations/<id>
```
Poll with `poll()` from [38](38%20Rate%20limits%20and%20long-running%20operation%20polling.md), using `done=lambda o: o.get("done")`.

## Image versus Decal for SMASH
The 327s installer asks for "IMAGE asset ids (not Decal ids)" for shirt and pants textures. Upload clothing textures as `assetType: "Image"` so the returned id is the image id the installer expects. A Decal upload creates a decal wrapper whose id differs from its underlying image.

## Applying it to SMASH
- **Moderation first.** The vault's text-moderation rule caused a ToS warning before. No links, hashtags, phone numbers, dating, diet or self-harm words in **any** texture. Run the art past the [Figma moderation note](../../../11%20UI%20and%20UX/Production%20Guides/Figma%20textures%20and%20moderation.md) before uploading. The API returns a moderation state, so record it. Pending isn't approved.
- **Batch uploads** keep an id ledger (`image_ids.json`, as in `Blender/Skins327/`) mapping file to asset id, state and date. Installers read the ledger, not chat.
- **Audio** has monthly caps. Coordinate with the audio track before bulk SFX uploads.
- **Studio MCP alternative:** `upload_image` uploads from HTTP URLs, and `store_image` loads local files for generation tools. The Open Cloud route is better when ids must be recorded in files.

## Failure checklist
- Uploading as Decal when the code expects image ids.
- Treating `done: true` with a non-approved state as success.
- Text in a texture that breaks moderation rules.
- An upload under the wrong creator (user versus group).
- A key in the script.
- Re-uploading the same art repeatedly instead of reusing ledger ids.

## Sources
- [Usage guide for assets](https://create.roblox.com/docs/cloud/guides/usage-assets): raw read in full 2026-10-25. Covers supported types and limits, the create, update and metadata examples, operation polling and the sample response with moderationResult.
- OpenAPI: scopes and limits.
- `install_327s.luau` (local): the IMAGE-not-Decal comment.
- Studio MCP `upload_image` and `store_image` descriptions.

## Evidence limits
The multipart builder hasn't been run against Roblox. Multipart framing is easy to get wrong, so test it once on a harmless placeholder image with the owner present.

## Next exercise
Upload one plain grey 64×64 PNG as `Image` to the owner's account (with approval). Record the operation timeline and the moderation state in the ledger.

Related: [Track P index](INDEX.md) · [32 endpoints](32%20Open%20Cloud%20endpoint%20and%20scope%20table.md) · [54 Figma export](54%20Figma%20to%20Roblox%20export%20pipeline.md) · [C14 audio rules](../Tools%20Plugins%20Integrations/14%20Roblox%20audio%20upload%20rules%20and%20licensed%20music.md)
