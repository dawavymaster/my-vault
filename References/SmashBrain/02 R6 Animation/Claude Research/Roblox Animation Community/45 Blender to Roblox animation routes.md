---
title: "Blender to Roblox animation routes"
tags: [research, animation, roblox, blender, export, track-h, claude-campaign]
date: 2026-10-25
---

# Blender to Roblox animation routes

**Purpose:** map the community's Blender ↔ Roblox animation routes and their known failure modes, as a complement to the vault's [Blender exchange note](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Blender%20exchange%20and%20source%20limits.md) and [C45](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/45%20Roblox%20Blender%20plugin%20and%20community%20R6%20rigs%20-%20and%20the%20Blender%205%20API%20break.md).

## Routes (own words, leads unless marked)

| Route | How | Known issues |
|---|---|---|
| Den_S rig exporter/animation importer (2017, 732k views, 5k likes) | Studio plugin exports the rig as OBJ; Blender add-on rebuilds an armature; animation exported back as data the plugin imports | Motor6Ds must be direct children of Part0; humanoid appearance not imported (import an OBJ and link meshes); outdated add-on versions throw `partnames[-index]` errors; skinned meshes not supported (use FBX import) |
| CAUTlONED Blender plugin | Widely referenced in 2024 threads (3193170) | Animate at 30, scale keys ×2, export at 60 |
| Native FBX/glTF import (Clip Editor 2026) | Import animation through Studio | See C18 for 2026 import options |
| Eclipse ↔ Blender companion (riftkuro/eclipse-blender, README v1.5.15) | "Blender companion for Eclipse Animator"; store page lists Blender → Eclipse and Eclipse → Blender animation export and armature import | Vault studies found the companion take is not a glTF export and found sub-frame and timebase issues ([EP35](../../../10%20Optimization%20and%20QA/Studio%20Mastery/Engineering%20and%20Performance/EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md)) |
| Full IK/FK rig pipeline (2025, 4042154) | Blender rig with IK/FK switching and snapping, proxy and offset bones over the plugin's weight bones | Advanced; rig must still export to the same Motor6D names |
| R6 IK rig with onion skin (2026, 4410810, 18k views) | Free R6 Blender rig: leg IK toggle, hand targets, reference spheres, camera follow object, onion-skin add-on | Community file (download only with permission) |
| Mixamo route | Romixamo plugin (3655115), DevForum Mixamo tutorials | Mixamo is humanoid R15-like; R6 conversion loses most nuance |

Recurring fault: **IK animations that look right in Blender or the editor but wrong in game** (1528099). The poster's fix was adding a Bone under the root part and parenting other bones to it before re-exporting; baking IK alone didn't help. Treat as a lead; root-level joint layout matters.

A 2024 tutorial (Q0JeNJn7WOo, 129k views) teaches two-rig animation in Blender with a shared R6 IK rig; description only.

## Application to Smash Universe

- Owner choice (2026-10-17): Eclipse for animation; Blender for modelling and justified interchange. Use these routes only when Eclipse can't do a shot, and test with a [destination witness](../../../13%20Tools%20and%20Plugins/Plugin%20Training/Blender%20exchange%20and%20source%20limits.md).
- Never download community .blend or plugin files without owner permission (safety rules).

## Failure checklist

- [ ] Animation judged in Blender only.
- [ ] Rig hierarchy differs from SMASH R6 joint names.
- [ ] 30 fps Blender export used for fast strikes.
- [ ] Untrusted add-on or rig file installed.
- [ ] IK not baked, or root layout changed between export and playback.

## Sources and what was read

- DevForum resource (lead): https://devforum.roblox.com/t/34729. First post read.
- DevForum (leads): https://devforum.roblox.com/t/3193170, https://devforum.roblox.com/t/1528099, https://devforum.roblox.com/t/4042154, https://devforum.roblox.com/t/4410810. Read.
- GitHub README: https://raw.githubusercontent.com/riftkuro/eclipse-blender/main/README.md. Read (one line plus version). The GitHub API was rate-limited, so the repo tree was not listed.
- Roblox economy listing for Eclipse Animator (asset 86116556258301). Description read.
- YouTube description: https://www.youtube.com/watch?v=Q0JeNJn7WOo. Read.

## Evidence limits

No route was run in this track.

## Next exercise

Pick one SMASH strike and run it through Eclipse → Blender companion → back, sampling contact frames at each stage.

Related: [Track H index](INDEX.md) · [Authoring FPS](11%20Authoring%20FPS%2030%20versus%2060%20and%20key%20density.md) · [Eclipse feature map](47%20Eclipse%20feature%20map%20from%20the%20official%20tutorial.md) · [C43 Blender retargeting](../../../13%20Tools%20and%20Plugins/Claude%20Research/Tools%20Plugins%20Integrations/43%20Blender%20retargeting%20-%20Retarget%20extension%20Expy%20Kit%20Rokoko%20add-on%20Auto-Rig%20Pro.md)
