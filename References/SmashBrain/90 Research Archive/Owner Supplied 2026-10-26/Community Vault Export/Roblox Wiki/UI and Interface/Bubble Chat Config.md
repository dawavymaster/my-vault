> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Bubble Chat Config

> [!success] Checked 2026-10-22
> [BubbleChatConfiguration](https://create.roblox.com/docs/reference/engine/classes/BubbleChatConfiguration).

`BubbleChatConfiguration` customizes text chat bubbles through `TextChatService`. The chat window scale clamp and the missing message cap stay on [[Chat Window]].

`Enabled` decides whether text chat bubbles are on. It defaults to `false`, so bubbles do not start enabled. It loads and it saves.

`MaxDistance` is the maximum distance from the camera at which bubbles are shown. It defaults to `100`. The page does not name the unit. It loads and it saves.

`MinimizeDistance` is the distance from the camera at which stacked bubbles become one bubble with an ellipsis. The page publishes no number and no unit. It loads and it saves.

The page publishes no character limit.

`MaxBubbles` is the maximum number of bubbles shown per user. It defaults to `3`. When the count is higher, the oldest bubble is removed. It loads and it saves.

`VerticalStudsOffset` is extra space between the bubbles and their adornee, in studs. It defaults to `0`. It loads and it saves. `LocalPlayerStudsOffset` is a `Vector3` offset, in studs, when the bubbles are adorned to the local player. That offset is relative to the camera orientation. The page publishes no default. It loads and it saves.

`AdorneeName` is the name of the body part or `Attachment` the bubbles attach to. It defaults to `HumanoidRootPart`. If several instances share that name, the system uses the first one found. It loads and it saves.

`BubbleDuration` is how long a bubble stays before it fades, in seconds. It defaults to `30`. `BubblesSpacing` is the vertical space between stacked bubbles, in pixels. It defaults to `6`. Both load and save.

No two sentences on these properties disagree.

## Links
[[UI and Interface]] · [[TextChatService]] · [[Chat Window]]
