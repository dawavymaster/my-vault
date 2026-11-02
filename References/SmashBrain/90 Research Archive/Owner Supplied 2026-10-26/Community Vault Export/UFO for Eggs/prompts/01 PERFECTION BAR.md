> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
type: checklist
updated: 2026-10-22
---
# Perfection bar: "front page ready" means every box is VERIFIED in Studio

## First 5 minutes (fresh profile, stopwatch)
- [ ] The first Launch needs zero walking, and the player is in the air within 15 s of joining
- [ ] One pointer at a time, and each tutorial line is 4 words or fewer and matches its button
- [ ] The first escape always succeeds when the player holds W; the guardian is visible before any catch
- [ ] First hatch within 60 s, first upgrade within 2 min, a new goal at least every 5 min for the first hour
- [ ] The HUD reveals in small steps; no wall of buttons

## Look (vs Throw an Egg frames)
- [ ] One wall red, one ground lime, owner studs on every part, every zone's outskirts in its own palette
- [ ] Spawn first view: nothing cut off, nothing random (flags, arches), signs readable, nothing stretched
- [ ] The hub keeps the old layout (owner liked it); 6 plots, symmetric, not cramped
- [ ] Guardians are giant zone pets with unique limb animation, centred in the cinematic camera, which never clips scenery
- [ ] The UFO shows the beam only (no under-glow); no text over anyone's head except names
- [ ] Nothing looks bland or AI-made: intentional set pieces, no tiny scattered props

## UI (all 7 devices: iPhone SE, 480x320, iPhone 14, 16 Pro Max, iPad, 1080p, 4K)
- [ ] 0 HIGH from roblox-ui-checker; tap targets at least 44 px; labels at least 14 px; nothing under the jump button or thumbstick
- [ ] One badge style (tight pill, glyph centred); black inner edges; no stray lines or scroll dots
- [ ] Every menu opens, scrolls, closes and fills its space; text is short and sweet
- [ ] Every gamepass and product card has an icon; same-size buy buttons
- [ ] Top-bar tooltips on PC

## Juice
- [ ] Every action has a sound plus a pop; claims fly coins to the counter; numbers count up
- [ ] Purchases get confetti; rare pulls get extra; can't-afford shakes
- [ ] Low FX and phones skip particles

## Systems
- [ ] Selftest PASS (count rising), check.ps1 PASS, map checker 0 HIGH
- [ ] 2-client test: spawns, plots, other UFOs, gifts, Friend Boost, guardian targets the right player
- [ ] Receipts idempotent, the limited stock fails closed, PolicyService gates paid random items, odds shown
- [ ] Phone perf: no per-frame allocations in the HUD, a State push at 4 Hz or less, part budget held
- [ ] Analytics: funnel, economy and progression events firing

## Launch (owner's word only)
- [ ] Creator Hub ids filled (Weekly Skin, Pass Bundle) by the owner
- [ ] OwnerReference deleted (owner OK), UfoFreshTest OFF, save, publish, version history checked
- [ ] Trailer captured per `Trailer Plan.md`; the owner uploads it
