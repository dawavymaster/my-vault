> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

# Touch Target Size

Touch targets are the tappable area of a button; on phones they should be at least about 44 px (Apple's 44 pt guideline, Google's 48 dp) so fingers hit them reliably.

- **Rule:** the hit area can be bigger than the visible icon. Put a transparent TextButton or ImageButton larger than the icon behind it.
- **Spacing:** leave about 8 px or more between adjacent targets to avoid mis-taps, especially in toolbars.
- **Enforce it:** add a [[UISizeConstraint]] with `MinSize = Vector2.new(48, 48)` to small buttons so Scale sizing never shrinks them below tappable.
- **Priority buttons** (shop, rebirth, hatch) should be larger than the minimum; size signals importance.
- **Gotchas:**
  - Close buttons ("X") are the classic too-small target; players who cannot close a window quit.
  - Buttons right at the screen edge are harder to tap on curved phones; keep them inside the safe area ([[GuiInset and Safe Areas]]).
  - Gamepad players do not tap at all; targets also need to be selectable ([[Gamepad UI Navigation]]).

## Links
[[UI and Interface]] · [[Roblox Wiki]] · [[Mobile UI Design]] · [[Thumb Zones]] · [[UISizeConstraint]] · [[UI Accessibility]] · [[Gamepad UI Navigation]]
