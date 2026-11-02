> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Simulator HUD Layout

Simulators share a near-standard HUD layout that players already know, so following it cuts onboarding friction.

- **Left edge, mid-height:** a vertical column of big menu buttons - Shop, Pets, Rebirth, Teleport/Worlds, Codes, Settings (UIListLayout).
- **Top or top-left:** currency counters (coins, gems, rebirth tokens) with icons and "+" buttons that open the shop ([[Developer Products]]).
- **Top centre:** event timers, boosts, quest tracker or a progress bar to the next goal.
- **Right side:** free rewards (gift timers, [[Daily Login Rewards]], spin wheel), limited-time offer, VIP / [[Game Passes]] promo.
- **Bottom right, above jump:** context actions (sell, auto-click, hatch) in the [[Thumb Zones]].
- **Bottom centre:** pet equip bar or ability hotbar; toasts slide up from here or from the right ([[UI Notifications and Toasts]]).
- **Gotchas:**
  - Red notification dots and "!" badges on buttons drive clicks but lose meaning if always on.
  - Keep the centre clear; the world is the game.
  - Everything inside the safe area ([[GuiInset and Safe Areas]]); test on the smallest phone.

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Simulator Genre]] · [[Mobile UI Design]] · [[Thumb Zones]] · [[UI Menus and Windows Pattern]] · [[Rebirth Systems]] · Monetization
