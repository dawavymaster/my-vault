> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# VideoPlayer and VideoDisplay

> [!warning] Checked 2026-10-22
> [VideoPlayer](https://create.roblox.com/docs/reference/engine/classes/VideoPlayer) and [VideoDisplay](https://create.roblox.com/docs/reference/engine/classes/VideoDisplay). Both class pages tag the classes NotBrowsable. This pair is not [[VideoFrame]].

A `VideoPlayer` plays a video asset. `VideoContent` is the content id. It has one pin, `Output`, and no input pins. Wire that pin to a `VideoDisplay` `Input` to show the picture, or to an audio input to play the track. A `VideoDisplay` has `Input` only.

`Play()` and `Pause()` replicate from the server to the client. The page's server sample says a server play does not guarantee the video is loaded or synced for every client, and that playing on the client is preferred. `LoadAsync` yields and returns an `AssetFetchStatus`. The content normally loads when `Play` is called. `Unload` sets `IsLoaded` false and resets `TimePosition` to 0.

`PlaybackSpeed` ranges from 0 to 1 and also changes the pitch of the audio track. `Volume` ranges from 0 to 3 and is multiplied onto the output stream. `TimeLength` is 0 until the video is loaded. `TimePosition` can move the playhead before or during playback. `Resolution` is the source size and does not save.

`DidEnd` does not fire when playback stops early. Watch `IsPlaying` for that. `DidLoop` does not fire if the loop comes from setting `TimePosition`. `PlayFailed` passes an `AssetFetchStatus`.

In Studio edit mode, `VideoContent` does not load by default, so a wired display shows nothing. `AutoLoadInStudio` and `AutoPlayInStudio` do not save, and their write security is `RobloxScriptSecurity`. Studio autoplay needs autoload on.

`MaximumResolution` is hidden. It defaults to `VideoSampleSize.Full`, which does not limit the decoded resolution. A lower value reduces what the decoder outputs.

A `VideoDisplay` is a GuiObject. `ScaleType` defaults to Stretch. `TileSize` defaults to `UDim2.new(1, 0, 1, 0)` and applies only when `ScaleType` is Tile. If either dimension of `VideoRectSize` is 0, the whole video is shown. White `VideoColor3` means no tint. `VideoTransparency` of 0 is opaque and 1 is invisible. The default resampler smooths a scaled picture. `ResamplerMode.Pixelated` keeps hard pixel edges.

`DidEnd` says it does not fire when `Looped` is true. The property on the same page is `Looping`. `IsPlaying` is described as read-only, and the property dump lists the access as ReadWrite. Both pairs stay.

## Links
[[VideoFrame]] · [[Audio Wire]] · SurfaceGui · [[UI and Interface]]
