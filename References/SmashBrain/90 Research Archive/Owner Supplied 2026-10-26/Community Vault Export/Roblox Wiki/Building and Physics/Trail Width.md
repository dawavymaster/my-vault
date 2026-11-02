> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Trail Width

> [!success] Checked 2026-10-22
> [Trail.WidthScale](https://create.roblox.com/docs/reference/engine/classes/Trail#WidthScale).

`WidthScale` is a `NumberSequence`. It scales the trail's width over its [[Trail Lifetime]]. A script can read and write it. Read and write security are both `None`. It loads and it saves. Thread safety is `ReadSafe`. The page publishes no default.

The page says the sequence values can range between `0` and `1`. Each value is a multiplier on the distance between the trail's attachments. The page's example is attachments 2 studs apart and a value of `0.5`, which makes the width 1 stud and centers the trail between the two attachments. That pair is an example. The page does not call it a default, and it does not publish a stud width of its own. It does not say a value outside `0` to `1` is clamped.

## Links

[[Trail Lifetime]] · [[Trail Face Camera]] · [[NumberSequence]] · [[Trails]] · [[Building and Physics]]
