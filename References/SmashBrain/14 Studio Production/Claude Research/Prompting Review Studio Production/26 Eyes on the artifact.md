---
title: "Eyes on the artifact"
tags: [research, claude-campaign, track-f, visual-qa, verification]
date: 2026-10-25
---
# Eyes on the artifact

Related: [Track F index](INDEX.md) · [Hallucination control and evidence states](05%20Hallucination%20control%20and%20evidence%20states.md) · [Verification-first prompting](12%20Verification-first%20prompting.md) · [Import and orientation sanity checks](32%20Import%20and%20orientation%20sanity%20checks.md)

## Purpose

To make sure acceptance is based on looking at the actual delivered thing in its real destination, not at a proxy: the source file, a script result, a note, or an earlier stage.

## Mechanism

Each pipeline stage can change what the player sees:
- Blender to FBX: axes, scale, normals.
- FBX to Studio: the importer's 180° yaw, backface culling.
- Studio Edit to Play: scripts dress or undress the character, LOD or RenderFidelity, lighting.
- Play to multi-client: replication, ownership.

A check at one stage does not prove the next. The operating contract calls technical correctness, visual quality, player understanding and operational readiness *independent gates*.

"Eyes on the artifact" means: the reviewing look happens on the **final-stage artifact** (or the furthest stage reachable), by someone who opens it, not by someone who reads a report about it.

## Application to SMASH

- **Furthest-stage rule.** For skins, the shop preview and Play dressing path. For UI, the live screen in Play, forced into each state. For VFX, Play from the gameplay camera.
- **Coordinator opens images.** The coordinator must open the helper's capture files before relaying "done". On 2026-10-25 the shop VIP and Mega Pack cards "weren't captured", which was correctly reported as not covered.
- **Blocked viewport means unverified.** When Studio does not render (the owner playing), the status is "installed, not visually verified", with an Open issues line. This was done correctly for the YAW fix.
- **Proxy red flags:** "parses", "QAUlt passed", "0 joint pops", "file exported". Each is a useful functional check and none is a visual acceptance.

## Failure checklist

- [ ] My acceptance image comes from Blender when the destination is Studio.
- [ ] I relayed a helper's claim without opening its files.
- [ ] I counted a numeric gate as visual approval.
- [ ] The UI state the owner complained about was never captured.

## Sources

- [vault] Studio operating contract, "Produce and inspect the actual experience". Read in full.
- [official] Claude Code best practices ("show evidence rather than asserting success"), https://code.claude.com/docs/en/best-practices. Read.
- [vault] Timeline 2026-10-25 (UI327 coverage note, YAW unverified note). Read.

## Evidence limits

This is a principle with no measured outcome. It is consistent with the vault's own rules.

## Next exercise

For the YAW=180 Skins327 fix still marked unverified, capture the OG Cap shield from the front in Play and close the open issue, or record the defect.
