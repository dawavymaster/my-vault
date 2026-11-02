---
title: UI motion craft
tags: [ui, motion, tween, animation]
date: 2026-10-25
---
# UI motion craft

## Purpose
Timing and easing rules for SMASH menus and HUD so motion feels deliberate, and tell-tale generic motion (bounce on everything) is avoided.

## Mechanism
Community motion guidance (built on Disney's principles) converges on: most UI motion under ~300 ms; small feedback ~100 ms; menus ~200 ms; ease-out for entrances responding to input, ease-in or faster for exits; stagger list items 20-30 ms; scale modals from ~90-95%, not from zero; exits faster than entrances; linear only for progress. Impeccable lists bounce/elastic easing and animating layout properties as anti-patterns. Persona 5 shows motion as part of identity, used for state changes.

## Application to SMASH (TweenService)
| Event | Duration | Easing |
|---|---|---|
| Button press down/up | 0.06 / 0.10 s | Quad Out |
| Tab select (lift 6 px + gold flip) | 0.12 s | Quad Out |
| Panel open | 0.18-0.22 s, from scale 0.94 + fade | Cubic/Quart Out |
| Panel close | 0.12-0.15 s | Quad In |
| List/card stagger | 0.025 s per item, cap 8 items | Quad Out |
| Currency count-up | 0.4-0.8 s | Linear or Quad Out |
| KO starburst | 0.18 s scale-in, hold 0.6 s, fade 0.2 s | Back Out (comic pop only) |
| Damage trail (HP) | delay 0.25 s then 0.35 s | Quad Out |
- Use `UIScale` for scale tweens (it scales strokes and corners too) rather than tweening Size.
- One moving thing at a time draws the eye; idle menus stay still.

## Failure checklist
- [ ] Back/Elastic easing on ordinary panels.
- [ ] Animations over 0.3 s on frequent actions.
- [ ] Exits as slow as entrances.
- [ ] Tweening Size of layout-controlled frames (jitter).
- [ ] Pulsing/looping highlight on non-urgent items.
- [ ] No motion check at normal speed (vault rule: stills can't prove motion).

## Sources
- Playbooks skill page "animation principles: gaming-entertainment" (search summary of timing tables), https://playbooks.com/skills/dylantarre/animation-principles/gaming-entertainment. Community lead.
- Impeccable anti-patterns (bounce/elastic, layout animation), https://mintlify.wiki/pbakaus/impeccable/concepts/anti-patterns. Practitioner.
- Roblox size modifiers (UIScale scales strokes/corners; useful for hover tweens), https://create.roblox.com/docs/ui/size-modifiers. Official.
- Inked Steel KO starburst timing (vault).

## Evidence limits
Timing values are community starting points; validate with normal-speed captures on PC and phone.

## Next exercise
Record a normal-speed capture of a panel open/close at the table's values and compare with the current UI.

Related: [INDEX](INDEX.md) · [Persona 5 lessons](34%20Persona%205%20stylised%20UI%20lessons.md) · [Roblox UI scaling](40%20Roblox%20UI%20scaling%20and%20constraints.md)
