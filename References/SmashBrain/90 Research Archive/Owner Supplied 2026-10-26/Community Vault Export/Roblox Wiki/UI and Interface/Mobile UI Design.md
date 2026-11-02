> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Mobile UI Design

Most Roblox players are on phones, so UI must be designed for small, touch-only, often landscape screens first and scaled up to desktop and console second.

- **Principles:**
  - Big buttons: at least about 44-48 px touch targets ([[Touch Target Size]]).
  - Put frequent actions in comfortable [[Thumb Zones]]; leave the bottom-left for the thumbstick and bottom-right for the jump button.
  - Respect the notch and Roblox buttons with [[GuiInset and Safe Areas]].
  - Fewer, bigger elements; hide secondary info behind a menu.
  - Windows should cover most of the screen on phones and have a large close button.
- **Sizing:** Scale + [[UIAspectRatioConstraint]] + [[UISizeConstraint]], or Offset with a root [[UIScale]] ([[UDim2 Scale vs Offset]]).
- **Detect touch:** check `UserInputService.TouchEnabled` / preferred input to enlarge or rearrange controls ([[Detecting Input Device Type]]).
- **Testing:** Studio Device Emulator (phone presets, portrait and landscape), then a real phone via the Roblox app.
- **Gotchas:** text under about 14 px is hard to read on phones; hover effects do not exist on touch, so never hide information behind hover.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Touch Target Size]] · [[Thumb Zones]] · [[GuiInset and Safe Areas]] · [[User Input Service]] · [[Simulator HUD Layout]] · Retention
