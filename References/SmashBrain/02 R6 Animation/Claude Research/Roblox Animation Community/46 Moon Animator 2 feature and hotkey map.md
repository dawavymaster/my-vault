---
title: "Moon Animator 2 feature and hotkey map"
tags: [research, animation, roblox, moon-animator, tools, track-h, claude-campaign]
date: 2026-10-25
---

# Moon Animator 2 feature and hotkey map

**Purpose:** most Roblox animation tutorials (YouTube and DevForum) assume Moon Animator 2. This map lets Claude read those tutorials correctly and translate them into Eclipse, the owner's tool. It is **not** a recommendation to use Moon ([C17](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/17%20Moon%20Animator%202%20-%20comparison%20benchmark%20not%20a%20replacement%20for%20Eclipse.md)).

## Features and controls (from community guides; no official docs found)

| Moon feature | What it does | Source |
|---|---|---|
| Add Item (+) | Add a rig, part or camera track; unlimited tracks | 476330 |
| Animation Settings | Timeline length, looping | 476330 |
| Edit Item / Edit Keyframes (7) | Per-key properties, easing, subtitle text | 476330, 1322282 |
| Insert key | Numpad + or = | 476330 |
| Reset pose | G | 476330 |
| Group/Ungroup keys | Merge keys, used for pauses | 476330 |
| Mirror (Ctrl+R) | Mirror keys left/right; walks, handedness | 476330, Ltd-lpGAB78 |
| Split (M), Stretch (3) | Split and time-stretch keys | Ltd-lpGAB78 |
| Looper | Repeat keys for cycles | 476330 |
| Time Stretch | Speed a whole animation up or down | 476330 |
| Wiggler | Vibrate between two keys on a wave | 476330 |
| CFrame track | Animate part CFrame for films; **not exportable as an animation**, needs scripts | 476330 + replies |
| AttachToPart | Attach the camera to a part (first-person shots) | 476330, 3630207 |
| Camera track and export | Camera keys; export writes per-frame CFrames (60 fps default); a Reference Part makes it relative | 1181691 |
| Subtitles | Camera > Subtitles; constant easing per key | 476330 reply |
| Keyframe markers | Events for GetMarkerReachedSignal; the visible label is cosmetic, set the real name in the side panel | q8tGNMo_jHg, 2948591 |
| Easy Weld | Weld or rig props to a character for animating | 476330, 708728 |
| Character Inserter, File Explorer (.xsixx files) | Insert R6 rigs; manage saves (ServerStorage.MoonAnimator2Saves) | 476330, 3001411 |
| Ctrl+H | Hide UI while framing a camera | 1181691 |
| Many easing styles (Sine, Quad, Quart, Back, etc.) | More than the native editor | 1502126 |

Moon lacks (per the 2026 add-on "CDP", 4541141): native dynamic parenting, motion-path curves and "sticky tape" (hold a part in world space). Community reports also say no IK. Eclipse has dynamic parenting, motion paths and IK ([Eclipse map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md)).

Store listing (per C17, refreshed here): Moon Animator 2, creator xsixx, updated 2026-10-21, on sale. A 2025 commenter complained Moon "is barely explained and has no good tutorials" (3630207).

## Application to Smash Universe

When a tutorial step says "press 7 and set Cubic InOut", translate to "open Eclipse key settings and set an equivalent curve", then run the [direction witness](01%20PoseEasingDirection%20is%20not%20TweenService%20direction.md). Translation table: [48](48%20Translating%20Moon%20tutorials%20into%20Eclipse.md).

## Failure checklist

- [ ] A Moon-only step (CFrame track, Moon camera export) assumed to exist in Eclipse.
- [ ] Moon hotkeys typed into Eclipse.
- [ ] Moon purchase suggested.
- [ ] Cosmetic marker label used as the event name.

## Sources and what was read

- DevForum tutorial (lead): https://devforum.roblox.com/t/476330. Full first post and 9 replies read.
- YouTube descriptions: https://www.youtube.com/watch?v=q8tGNMo_jHg (official basics chapters), https://www.youtube.com/watch?v=Ltd-lpGAB78 (hotkeys). Read; not watched.
- DevForum (leads): 1181691, 1322282, 1502126, 2948591, 3001411, 3630207, 4541141, 708728 (https://devforum.roblox.com/t/ID). Read.
- Roblox economy listing for asset 4725618216. Read.

## Evidence limits

Hotkeys come from community posts and may have changed. A web search found no official Moon documentation.

## Next exercise

None for Moon itself. Use the map when the next Moon tutorial is cited in a task.

Related: [Track H index](INDEX.md) · [Eclipse feature map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md) · [Translating Moon tutorials](48%20Translating%20Moon%20tutorials%20into%20Eclipse.md)
