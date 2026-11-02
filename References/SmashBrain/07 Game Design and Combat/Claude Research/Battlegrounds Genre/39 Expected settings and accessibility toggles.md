---
title: "Expected settings and accessibility toggles"
tags: [research, battlegrounds, genre, settings, accessibility, comfort, deep-dive]
date: 2026-10-25
---
# Expected settings and accessibility toggles

**Purpose.** List the settings genre players expect, especially for a game built on flashes, shakes and destruction. Read this before shipping a settings menu or adding intense effects.

## What the leaders offer (community wikis and patch logs)
| Setting | JJS | HBG | TSB |
|---|---|---|---|
| Screen shake on/off | yes | "less screenshake" (v1.3) | not documented |
| Flashing lights / impact frames off | yes ("removes screen flashes and impact frames") | screen no longer flashes when escaping combos (v1.3) | not documented |
| Blood on/off | yes (some moves recolour instead) | "no blood" option (v2.8) | press notes "mild violence and gory animations" |
| Low graphics | performance via VFX limits | "low GFX" (v2.8) | not documented |
| Damage counter | yes (combo total plus per-hit) | not documented | not documented |
| Auto use (press key = cast) vs aim-then-click | yes | "auto use" (v1.3) | not documented |
| Auto run | yes | not documented | double-tap W |
| Keybinds | yes | not documented | not documented |
| Sensitivity, UI scale, menu scale, toolbar offset | yes | not documented | not documented |
| Audio sliders per category (effects, music, background music, voice, taunts, custom sounds) | yes, 0-2.0 each | not documented | not documented |
| Hide kills on leaderboard | yes | not documented | not documented |
| Time-of-day cycle | not documented | "time cycle" (v3.0) | day-night setting (KJ update) |
| Fun toggles | headcam, "jolly" snow | not documented | not documented |

## Why this matters, in my words
The genre's look (white impact frames, camera shake, flashing awakenings) is exactly what triggers motion sickness and photosensitivity problems, and what slows low-end phones. Leaders added toggles early (HBG within its first weeks) rather than toning down the style for everyone. That keeps the intense default for players who want it.

## Application to Smash Universe
Owner rules already say: no blinding white, no heavy bloom, nothing that blocks the screen. That makes SMASH safer by default.
- **Proposals:** add (1) screen shake slider, (2) "reduce flashes" (removes impact frames and full-screen flashes in cinematics), (3) "reduce effects" (debris and particle caps), (4) separate audio sliders for voice lines, music and effects (voice lines already have rules about nearby players), (5) damage numbers on/off.
- Cinematic ultimates must respect "reduce flashes" too.

## Failure checklist
- [ ] A full-screen white flash plays with no way to disable it.
- [ ] Settings don't save between sessions (HBG had to fix this in v3.2).
- [ ] Reducing effects also hides gameplay-critical tells.
- [ ] Voice line volume can't be separated from music.

## Sources
- JJS Settings: https://jujutsu-shenanigans.fandom.com/wiki/Settings
- HBG update log (v1.3, v2.8, v3.0, v3.2): https://heroes-battlegrounds.fandom.com/wiki/Update_Log
- TSB KJ update (day-night setting): https://www.sportskeeda.com/roblox-news/the-strongest-battlegrounds-kj-update-patch-notes ; Sportskeeda TSB overview (mild violence): https://www.sportskeeda.com/roblox-news/5-things-know-playing-roblox-the-strongest-battlegrounds
- SMASH: [Owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md), [Hero voice lines](../../../12%20Audio%20and%20Voice/SMASH%20Production/Hero%20voice%20lines.md), [Studio Mastery: accessibility settings as combined states](../../Studio%20Mastery/Player%20Experience%20and%20Production/46%20Test%20accessibility%20settings%20as%20combined%20interaction%20states.md)

## Evidence limits
Lists come from wikis and logs; TSB's settings weren't documented in sources reached.

## Next exercise
Inventory SMASH's current settings menu and mark each row of the table above as present, missing or partial; send the missing list to the UI track.

Related: [Track G index](INDEX.md) · [42 VFX readability](42%20VFX%20and%20camera%20readability%20conventions.md) · [35 Destruction budget](35%20Destruction%20spectacle%20and%20its%20budget.md) · [40 Damage counters](40%20Damage%20counters%20and%20confirmation%20feedback.md)
