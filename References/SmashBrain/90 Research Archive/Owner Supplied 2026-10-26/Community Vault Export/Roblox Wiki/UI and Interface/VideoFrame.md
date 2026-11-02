> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VideoFrame

> [!warning] Upload is still a Studio beta
> Playback rules checked 2026-10-22. [Video frames](https://create.roblox.com/docs/ui/video-frames). Uploading requires File > Beta Features > Video Uploads, and a 13+ ID-verified account. Do not plan a live pipeline on the beta uploader until that checkbox is gone.

A `VideoFrame` plays only when it is parented to a `ScreenGui`, `SurfaceGui`, or `BillboardGui`. At most **two** videos play at once.

Upload limits from the guide: you must own the rights, it must follow Community Standards, 5 minutes or less, `.mp4` or `.mov`, resolution at most 4096×2160, file under 3.75 GB. Alpha is ignored. Each upload costs 2,000 Robux, and the cap is 20 uploads a day. Asset privacy on the video id is separate from the image/decal/mesh setting. See [[Image Decal and Mesh Privacy]].

Set `Video` to the asset id, then `Looped` and `Playing`. `IsLoaded` is false until `Loaded` fires. Inserting from the Asset Manager creates the VideoFrame for you.

Two looping billboards in one place already use the whole budget. A third screen stays silent.

`VideoPlayer` and `VideoDisplay` are a separate wired pair. This note is only the `VideoFrame` class. See [[VideoPlayer and VideoDisplay]].

## Links
[[ScreenGuis]] · SurfaceGui · BillboardGui · [[VideoPlayer and VideoDisplay]] · [[Image Decal and Mesh Privacy]] · [[UI and Interface]]
