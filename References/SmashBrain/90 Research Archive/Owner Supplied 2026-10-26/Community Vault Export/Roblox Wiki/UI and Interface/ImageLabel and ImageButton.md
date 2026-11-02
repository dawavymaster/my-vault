> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ImageLabel and ImageButton

ImageLabel displays an uploaded image; ImageButton is the clickable version. They carry icons, panels, backgrounds and most stylised game UI.

- **Key properties:** `Image` (`rbxassetid://ID`), `ImageColor3` (tint), `ImageTransparency`, `ScaleType`, `SliceCenter`, `ImageRectOffset` / `ImageRectSize` (sprite sheets), `ResampleMode` (`Pixelated` for pixel art).
- **ImageButton extras:** `HoverImage`, `PressedImage`, `Activated` event.
- **Tinting trick:** upload white icons and recolour with `ImageColor3` so one asset serves every rarity colour.
- **Sprite sheets:** pack many icons into one image and select with ImageRectOffset/Size to cut asset loads.
- **Gotchas:**
  - Images load asynchronously; preload key art with `ContentProvider:PreloadAsync` during the loading screen ([[Custom Loading Screens]]).
  - Uploaded images are moderated and are downscaled if larger than about 1024 px on a side.
  - Use [[Image ScaleType and 9-Slice]] for panels so corners do not stretch.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Image ScaleType and 9-Slice]] · [[UI Icon Style Consistency]] · [[TextLabel and TextButton]] · [[Custom Loading Screens]] · Thumbnails and Icons
