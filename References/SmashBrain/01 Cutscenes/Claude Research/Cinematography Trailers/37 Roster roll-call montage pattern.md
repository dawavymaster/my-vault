---
title: "Roster roll-call montage pattern"
tags: [research, trailer, montage, roster, measured, claude-campaign, track-j]
date: 2026-10-25
---

# Roster roll-call montage pattern

**Purpose:** a measured pattern for showing many heroes quickly at the end of a trailer, the "roll call", suited to SMASH's 60-hero roster.

## Evidence (Marvel Rivals announcement trailer, vault copy `04 Characters and Pop Culture/Directed Production/Character Direction/Media/DA4iVv4MARE.mp4`)

From 77.3 to 101.3 s there are 29 detected segments with an ASL of **0.83 s**. The inspected sheet ([Media](Media/Marvel%20Rivals%20announcement%20trailer%20shot%20sheet.jpg)) shows:
- **Hero cards:** each hero poses mid-action against a *flat colour field in their signature colour* (Hulk green, Doctor Strange red and orange, Magik orange flame, Namor teal, Groot green, Black Panther purple, Loki green) with **huge hand-lettered name typography** behind or beside them.
- **Silhouette flash transitions:** single 0.07 to 0.13 s frames of a black-and-white silhouette in a dynamic pose (for example 87.70 s and 90.43 s), like an impact frame, separating heroes.
- **Interleaved gameplay inserts:** short in-game clips (82.3 s, 84.5 s, 88.4 s, 91.5 s) between cards, keeping the promise honest.
- Card holds run from about 0.6 to 2 s, getting faster towards the end (95.97 to 98.62 s has segments of 0.05 to 0.6 s), an accelerating rhythm before the finale.

## The pattern
1. **Accelerate:** first cards about 1.5 s, last cards about 0.4 s.
2. **One colour per hero:** an instant identity read even at speed.
3. **Name typography as part of the image:** no separate lower-third.
4. **Silhouette or impact flash between cards** to reset the eye.
5. **Gameplay inserts every 2 to 3 cards** to prove the heroes are playable.
6. **End on an ensemble or logo.**

## Application to Smash Universe
- SMASH already has a hero colour per character (each hero note lists an RGB value, for example Black Panther 156,84,220 and Doctor Strange 255,169,58). Use those as the card backgrounds.
- **Card render recipe (Studio):** a hero double in their signature G-move pose on a flat-colour backdrop part, FOV 35, low 10° angle, and a rim light. The name in the game's display typeface (UI style guide), e.g. "DOCTOR STRANGE", "HULK".
- **Roblox video-thumbnail compliance:** name cards are in-game UI text only if they exist in the game. For the Roblox cut, prefer in-game hero-select screens over invented typography. For YouTube, stylised cards are fine.
- **Accessibility:** silhouette flashes count toward the flash budget (note 21). Keep them short and not strobing.

## Failure checklist
- [ ] All cards the same length (no acceleration).
- [ ] Names unreadable at that speed. First cards need about 1 s or more to read a name.
- [ ] Only cards and no gameplay (it looks like a cinematic-only promise).
- [ ] Unreleased heroes in the roll call.
- [ ] Rapid white flashes between every card.

## Sources
Vault media measured locally (official Marvel Entertainment upload). [Hero notes](../../../04%20Characters%20and%20Pop%20Culture/SMASH%20Roster/INDEX.md) (colours).

## Evidence limits
Sampled frames. Rivals' cards may be pre-rendered art rather than engine renders. We don't know.

## Next exercise
Render 8 SMASH hero cards in a test place and edit a 10-second accelerating roll call. Check name readability at the fastest card.

Related: [Trailer structure](31%20Trailer%20structure%20hook%20promise%20proof%20close.md) · [Ensemble trailer shared situation](../../Studio%20Mastery/Cinematics%20and%20R6%20Combat/64%20An%20ensemble%20trailer%20needs%20a%20shared%20situation%20around%20its%20individual%20moments.md) · [SMASH trailer template](40%20SMASH%20trailer%20template.md) · [INDEX](INDEX.md)
