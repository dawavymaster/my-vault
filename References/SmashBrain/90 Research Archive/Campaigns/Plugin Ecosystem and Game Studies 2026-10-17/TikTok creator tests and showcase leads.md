---
title: "TikTok creator tests and showcase leads"
tags: [research, eclipse, vfx-forge, animation]
date: 2026-10-17
status: source-and-sampled-review
implementation: false
---

# TikTok creator tests and showcase leads

Related: [Research collection](INDEX.md) · [Plugin training](../../../13%20Tools%20and%20Plugins/Plugin%20Training/INDEX.md)

## Access and evidence

TikTok search and individual video pages were accessible in the in-app browser. Two searches were inspected: Eclipse Animator and Roblox VFX Forge. This was actual browser research, not a claim based only on search-engine snippets. Individual playback snapshots were inspected for the three entries in the table below; the narrow browser viewport limits fine analysis. Full continuous viewing, audio review and frame-accurate timing were not performed.

| Creator and source | Observed or reported | Evidence boundary |
|---|---|---|
| [unboudedlove / rbxlfile — two gun volley](https://www.tiktok.com/@rbxlfile/video/7696721288324304158) | Caption calls it a first Eclipse animation. The inspected snapshot was a stylized close face/eye shot with green light and dark framing. | This frame does not establish R6 footwork, weapon timing or which renderer produced the final edit. |
| [fleshpotion / treadwithcare — Forge speed run](https://www.tiktok.com/@treadwithcare/video/7576154713834474782) | Caption explicitly names Forge. Snapshots show a Studio scene with dark smoke, bright purple-white circular energy, thin streaks, and a later warmer distant burst. | Creator attribution supports a Forge association; individual layers' instance types and actual creation time are unverified. |
| [IcePlayingRBLX — Eclipse animation test](https://www.tiktok.com/@iceplayingrblx/video/7696728403948637460) | Creator explicitly calls the VFX unfinished. Two inspected frames show a blue block character, a small bright hand/upper-body effect and an Eclipse timeline below the viewport. | A work-in-progress study, not a finished quality benchmark or verified Forge integration. |

The direct downloader failed on two TikTok URLs. The browser's media-download action also failed on the Forge showcase; the loaded video used a blob URL. Those clips were **not archived**. No cookies or credentials were exported and no new downloader dependencies were installed.

## Additional discovered leads

- [crep_vfx — Orb I made for fun](https://www.tiktok.com/@crep_vfx/video/7630571325895036182): one browser snapshot inspected at approximately 8.82 seconds of an 18.06-second clip. A brilliant purple-white circular rim encloses darker purple interior detail; a central white flare and thin vertical/horizontal streaks establish a strong focal point. Tool and instance types remain unknown.
- [MOS — Testing VFX Forge mesh animator](https://www.tiktok.com/@mos2good/video/7651943628507467030): creator names the tool, but mesh authoring conflicts with SMASH's default VFX policy. Study timing only if later reviewed; do not copy its geometry approach.
- [starfall — Amictus Infinitum body aura](https://www.tiktok.com/@starfall.wav/video/7689503598283099422): aesthetic lead discovered, not watched; tool attribution unknown.
- [blovica — Castorice ultimate cutscene VFX](https://www.tiktok.com/@blovica/video/7690294293059161357): cinematic lead discovered, not watched; tool attribution unknown.
- [Tydevx — M1 preview](https://www.tiktok.com/@solodev_t/video/7695863541395442977): caption describes an unfinished preview and lag to fix; its Claude hashtag does not establish an autonomous AI workflow or verified quality.

## Original production takeaway

Tag attribution separately from appearance. A creator named DevForge Studio is not automatically demonstrating the VFX Forge plugin. A video tagged Eclipse can contain external editing. The Roblox game called The Forge is a different subject. Keep these distinctions in retrieval so a future assistant does not turn a keyword match into a technical claim.

For the dark-purple showcase, the useful visible contrast is between the dense dark mass and the thin bright accents. A SMASH adaptation should test whether those accents communicate direction at normal gameplay distance and whether the dark mass hides an opponent. Do not infer that a black smoke volume or a luminous ring is mesh-free from its appearance. Reconstruct the intended visual with approved emitters, beams and trails, then verify it from side and target views.

## Orb adaptation proposal

The orb snapshot suggests a useful contrast exercise: preserve a dark interior so the brighter perimeter and central flare remain distinct. For a SMASH version, test the rim and core separately, then add sparse internal motion. A ring seen from one camera is not proof of a volumetric sphere; examine side views before accepting a reconstruction. Do not copy an unknown mesh approach. Use approved particle/beam layers and keep a clear connection between origin, release direction and any gameplay boundary. This is an original proposal based on one still, not a reverse-engineered recipe or a timing judgment.
