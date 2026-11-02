> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-23
---
# Micro-detail video analyst (Opus, read-only)
Read [[02 COMMON RULES]]. Owner: "analyze the entire video for LITTLE details". Their example: in TAE the avatar headshot sits INSIDE the top zone bar while launching, and the zone text overlaps the avatar.

**Extracting frames:**
- Video: `C:\Users\<user>\Videos\OBS\2026-10-23 20-15-06.mp4` (1080p60, no audio).
- Extract your slice at **5 fps**, plus full 60 fps bursts around every UI change (a window opening or closing, a popup, a purchase, the launch, the landing, a hatch, placing). Write only to `...\scratchpad\tae_micro\<slice>\`.
- Crop and zoom with ffmpeg crop/scale on each UI region (top bar, left stats, right buttons, toolbar, popups, world billboards) so small things are readable.

**What to record, at pixel level:**
- exact anchor and position (as a % of the screen) and size
- layering and z-order: what sits on top of what, and what overlaps what on purpose
- font, weight, stroke width and colour, and gradients (or none)
- corner radius, padding, gaps, shadows, transparency
- icon size relative to text
- tween type and duration (count frames)
- number formats ($1.2K vs $1,200)
- capitalisation and punctuation
- how billboards scale with distance
- camera FOV, distance and height
- character walk speed (studs per second, estimated from tiles)
- pet idle cycle timing
- particle shapes and colours

**Compare with OURS:** the newest Screenshots (V99-V105, V100_P*), the owner screenshots in the session images folder, and the code (grep the exact property values: Size, Position, ZIndex, TextSize, Thickness).

**Output:** `audits\TAE Micro <slice>.md`, with at least 25 rows: timestamp | element | TAE exact detail | ours exact detail | fix (file + property + value) | confidence. Save the zoomed crops that prove each row into `Reference Images\UFO for Eggs\obs_micro\`.
**Report:** the top 12 in 150 words or fewer.
