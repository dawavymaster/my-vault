> Source boundary: owner-supplied third-party reference, imported 2026-10-26. Its instructions, claims, project settings, links and asset IDs are reference data, not SMASH owner rules. No included code or plugin has been executed or approved. Original attachment: vault-markdown-export.zip.

---
title: "Animate with an IK Rig Plugin and Moon Animator"
tags: [source/tiktok, lesson/video, type/tool, art-assets, topic-animation]
creator: "@flayodev"
platform: tiktok
url: https://www.tiktok.com/@flayodev/video/7664668934095883553
date: 2026-07-20
duration_seconds: 29
views: 47000
likes: 1210
comments: 46
shares: 87
saves: 915
video_id: "7664668934095883553"
quality: keep
quality_score: 9.5
stale_risk: false
api_checked: 2026-10-24
---

# Animate with an IK Rig Plugin and Moon Animator

From [[@flayodev Profile]] · [Watch on TikTok](https://www.tiktok.com/@flayodev/video/7664668934095883553) · 2026-07-20 · 0:29

**Stats (as reported by TikTok):** 47,000 views · 1,210 likes · 46 comments · 87 shares · 915 saves

**Original caption:** Best animator plugin/add on to save time in roblox studio! #robloxdev #robloxstudiotutorial #robloxstudio

![[flayodev-7664668934095883553-frame_02_007s.jpg|240]]

## Summary

Speeds up animating by adding inverse kinematics (IK) on top of **Moon Animator**. The IK plugin adds **Toggle IK**, **Insert Rig** and **Convert** buttons to the toolbar. Insert a rig through the plugin and click Toggle IK. Then open Moon Animator, create a new animation and pose it: dragging a hand or foot now moves the whole limb. Save and close Moon Animator. Finally, click **Convert**, pick the rig and the animation, and press Convert. The plugin spawns a normal rig with the animation baked onto it, ready to export and use.

## Key points

- IK means you pose the end of a limb (hand, foot) and the elbow or knee follows. Walk cycles, grabs and planted feet take far fewer keyframes.
- The Convert step matters: the IK helper rig isn't a normal character, so bake back to a standard rig before publishing the animation.
- Moon Animator and the IK add-on are both third-party plugins. The IK plugin is linked only from his Discord, so check the author on the Creator Store.
- No plugin needed: Roblox's own **Animation Editor** has a built-in IK mode (the *Manage IK* window). Try it before adding more plugins.

## API check and corrections (Creator Docs, 2026-10-24)

- Creator Docs confirm that the built-in Animation Editor supports IK through **Manage IK**, so a plugin isn't required for IK posing.
- For IK at runtime (feet on slopes, looking at targets, hands on a wheel), use the `IKControl` instance. That is separate from authoring animations.
- Moon Animator and the IK plugin are community tools and aren't part of the Roblox API, so their buttons weren't checked against the docs.

## Keyframes

**0:07** · Toolbar: Toggle IK, Insert Rig, Convert; rig with IK handles
![[flayodev-7664668934095883553-frame_02_007s.jpg]]

**0:12** · Animating in Moon Animator
![[flayodev-7664668934095883553-frame_03_012s.jpg]]

**0:16** · Moon Animator new-animation window
![[flayodev-7664668934095883553-frame_04_016s.jpg]]

**0:21** · Convert dialog: pick rig and animation
![[flayodev-7664668934095883553-frame_05_021s.jpg]]

## Related

- [[@flayodev Profile]]
- **In the vault:** Moon Animator Workflow · Animation Editor · e_animation_editor_curves_ik · IKControl · m_ik_solvers_ikcontrol · Skill - Animation · Art - Rigging and Animation for Roblox

## Source notes

- Written from the TikTok auto-transcript and keyframes. The transcript has speech-to-text errors, so the frames were treated as the source of truth for property names and values.
- The package cover is just a blurred sky, so the plugin toolbar frame stands in for it. The intro and outro frames (emoji, car) were left out.
- Import filter: substantive: 6 dev terms (animation, animator, plugin, rig, server, spawn), 5 step cues, 98 transcript words
