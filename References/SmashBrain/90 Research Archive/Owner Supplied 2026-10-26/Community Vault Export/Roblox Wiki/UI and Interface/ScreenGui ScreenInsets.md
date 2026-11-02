> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# ScreenGui ScreenInsets

`ScreenGui.ScreenInsets` picks which safe-area rectangle the ScreenGui lays itself out inside, so UI avoids notches, rounded corners and Roblox's own buttons.

- **Enum.ScreenInsets values.** Checked 2026-10-22 on [ScreenInsets](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets).
  - `None` is the full screen. Use it only for non-interactive content. Buttons can sit under a notch or the Roblox controls.
  - `DeviceSafeInsets` avoids hardware cutouts only. It does not reserve space for the top bar.
  - `CoreUISafeInsets` is the default. It adds the core UI inset on top of the device inset, so buttons and status text stay clear of both.
  - `TopbarSafeInsets` is only the unoccupied rectangle inside the top bar, outside `CoreUISafeInsets`. Its position and size change. Read that rectangle from `GuiService.TopbarInset`. See [[GuiService Inset Queries]].
- **How to use:** interactive HUD on `CoreUISafeInsets`. A right-aligned meter can use `DeviceSafeInsets` to sit closer to the top edge, as the HUD meters guide does, if it stays out of the Roblox buttons. Backgrounds on `None`. Custom top-bar content on `TopbarSafeInsets`.
- **Gotchas:**
  - Split one screen into several ScreenGuis if parts need different insets (background vs buttons).
  - Test in the Studio device emulator with notched phones in landscape; the notch side flips with rotation.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[GuiInset and Safe Areas]] · [[GuiService Inset Queries]] · [[IgnoreGuiInset]] · [[Roblox Topbar]] · [[Mobile UI Design]] · [[ScreenGuis]]
