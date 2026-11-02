> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Part Transparency

> [!success] Released
> Checked 2026-10-22. [BasePart.Transparency](https://create.roblox.com/docs/reference/engine/classes/BasePart#Transparency) and [BasePart.LocalTransparencyModifier](https://create.roblox.com/docs/reference/engine/classes/BasePart#LocalTransparencyModifier).

`Transparency` is a float from `0` to `1`. `0` is completely visible. `1` is completely invisible and is not rendered. The page does not say a value outside that scale is clamped, and it does not publish a default. The fade sample sets `0` and `0.7`. Those are sample writes. A script can read and write it. It loads and saves. The page does not say whether it replicates.

A fully transparent part is not rendered. A partly transparent part still has a rendering cost. When transparent parts overlap, the page says render order may act unpredictably.

`LocalTransparencyModifier` is a float multiplier on `Transparency`, and the class page marks the property hidden. It is only visible to the local client. It does not replicate from client to server. The page's example is a character's body parts hidden in first person. A script can read and write it. It does not load and does not save. The page does not publish a default or a range for the modifier itself.

The page states the visible result as `1 - ((1 - Transparency) * (1 - LocalTransparencyModifier))`, then clamps that result between `0` and `1`. Its table keeps the server at the `Transparency` value. With `Transparency` at `0.5`, modifiers `0`, `0.25`, `0.5`, `0.75`, and `1` stay `0.5` on the server and read `0.5`, `0.625`, `0.75`, `0.875`, and `1` on the client.

Color stays on [[Part Color]].

## Links
[[Part Color]] · [[Building and Physics]]
