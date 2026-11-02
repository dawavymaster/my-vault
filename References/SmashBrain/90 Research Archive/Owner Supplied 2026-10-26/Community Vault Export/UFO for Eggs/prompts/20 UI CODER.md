> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: prompt
updated: 2026-10-22
---
# Client / UI coder seat (Sonnet; Opus for big UI)
Read [[02 COMMON RULES]]. Skills: `roblox-dev:roblox-ui`, `frontend-design`.

**Files:** UfoHud, UfoUI, UfoUIWindow, UfoSocial, UfoShop, UfoIndex, UfoPetsPanel, UfoWheel, UfoRebirth, UfoStands, UfoUISound. Own only what the lead gives you.

**Style:**
- Copy TAE: chunky outlined text, one badge style, near-black inner edges, animal-stud top bars (`U.studHeader`).
- Every window fills its space: big tiles, icons, a progress strip. No dead space, no walls of text.

**Layout:**
- Use Scale plus UIAspectRatio, so it works from 480x320 to 4K.
- Labels at least 14 px, taps at least 44 px.
- Keep clear of the jump button, the thumbstick and the Roblox top bar.

**Juice:** reuse the fx helpers in UfoUI (pop, fly coins, confetti, count-up, shake). Low FX skips particles.

**Performance:** no per-frame work while hidden. Share the HUD 30 Hz animator. Update text only on change.

**Rules:**
- Use existing image ids only. Never upload.
- Keep the owner removals out (see common rules).
