---
title: Non-mesh production completion and validation
tags: [research, audit, vfx, non-mesh]
date: 2026-10-16
---

# Non-mesh production completion and validation

Completed the owner's focused request to research non-mesh VFX. This addition belongs to SmashBrain and SMASH Universe, excludes E-RIDE and makes no live-game changes. The earlier four-hour campaigns were not reopened or credited with additional minutes.

## Actual additions

| Output | Verified amount |
| --- | ---: |
| Substantive production/research notes | 20 |
| Counted body words in those notes | 14,167 |
| Original character-focused design recipes | 6 |
| Engine and lifecycle studies | 7 |
| Detailed sampled visual studies | 5 |
| Claude production brief | 1 |
| Bounded offline experiment study | 1 |
| New Markdown files including indexes, audit and history | 26 |
| Net additional directed note links | 148 |
| New retained videos | 3 |
| New retained video bytes | 34,311,796 (34.31 decimal MB) |
| Existing videos reused | 2 |
| Contact sheets inspected | 7 |
| Distinct requested video seek targets | 103 |

The common word count excludes YAML, headings, HTML comments, Related lines and Markdown link destinations. It includes prompt prose, table text and source labels. Individual helper manifests used different counters; do not sum them as if their methods were identical. The raw whole-vault Markdown word delta also includes indexes, metadata and link paths, so it is not the body-word total above.

## What is now available

The [recipes](Design%20Recipes/INDEX.md) cover Ghost Rider-oriented fire/smoke, Goku-oriented charge/aura, Lantern-oriented directed beams, Thor/Flash lightning, Strange-oriented spatial magic and Deathstroke-oriented blade/contact/dust. These are original proposed visual constructions connected to existing hero knowledge, not changes to the live movesets.

The [engine studies](Engine%20and%20Lifecycle/INDEX.md) explain particle birth versus carrier motion, beam control axes and texture units, trail history, flipbook timing/filtering, event cancellation/replay, device quality tiers and Forge editor/runtime contracts. Forge documentation ambiguities are preserved as version-verification questions rather than declared plugin defects.

The [visual studies](Visual%20Studies/INDEX.md) cover MilkCup-VFX beams, ZeroFX Abyss Blitz, Vxse's phase progression, TrendyV2 Trails & Beams and Dogmath's ParticleEmitter examples. Targeted samples expose phases missed by broader overview sampling. Selected tutorial frames visibly establish native class names. Finished showcase images alone do not establish each layer's renderer.

The [offline experiment](Lab/Logical%20timing%20does%20not%20guarantee%20identical%20rendering.md) retains deliberately failing controls. One-birth-per-update changes density with frame count. Logical scheduling retains sixty planned births but a gap still delivers fifteen together. Ownership/generation checks reject stale callbacks; event IDs suppress duplicates. A geometric history proxy shows the fifty-unit teleport bridge. All eight numerical checks pass; no Roblox renderer, transport or device benchmark is simulated or certified.

The [Claude production brief](Prompts/Claude%20non-mesh%20VFX%20production%20brief.md) requires actual reference receipts, layer/carrier/space/phase decisions, editable AI outputs, camera/background comparisons, cancellation/reuse rules and honest acceptance evidence. It is linked from the VFX workflow, canonical specialist, native Claude VFX agent and vault retrieval indexes. Persisted instructions were updated; an already-running Claude session's reload was not verified.

## Review, deduplication and file validation

Two existing research helpers worked in separate folders and cross-reviewed the completed notes. Neither found a blocker. Two practical improvements were applied: shared cancellation rules linked from all recipes through their index, and a recoverable official API source beside Beam texture citations. See the [review receipt](Records/peer-review.json).

The first audit caught a MilkCup source already stored in the vault. The newly downloaded duplicate was removed, the sample sheet was regenerated from the retained old copy and inspected, and the final count excludes that download. See the [deduplication receipt](Records/deduplication.json). The remaining three new videos have no matching IDs in existing media filenames or source/info metadata. This is an ID-based check, not a full hash comparison against every old video.

All three newly retained video streams decoded through FFmpeg without errors. Their byte sizes and SHA-256 hashes are saved. New-note metadata and local targets were validated. The final vault audit has 0 broken Markdown targets, 0 orphan notes and 1 connected component; the vault contains 1401 Markdown notes after this pass. These counts describe graph reachability, not uniform depth or correctness of every historical note.

Records: [validation and note hashes](Records/validation.json) · [new media manifest](Records/media.json) · [sample receipt](Records/samples.json) · [experiment results](Lab/results.json). Eleven pre-edit instruction/index/helper files were backed up under the working output folder; their locations are recorded in the peer-review receipt's backup manifest path.

## Remaining limits

No continuous playback or audio review was performed. Some sampled timestamps contain intros, fades or interludes; 103 seek targets is not a claim of 103 unique action beats. The recipes have not been implemented or accepted in Roblox. The installed Forge version, actual frame cost, multiplayer behavior and native particle/trail results remain untested. No model-weight training, perfect animation or automatic quality guarantee is claimed.

Preserve approved locomotion, Theme089/Inked Steel and G-only stun/knockdown/control denial. Future implementations must use the existing reference-first acceptance workflow and report actual runtime/visual evidence separately.

Related: [Atlas index](INDEX.md) · [History entry](../../99%20Vault%20Administration/History/2026-10-16%20-%20Non-mesh%20VFX%20production%20research.md) · [VFX specialist](../../14%20Studio%20Production/Agents/VFX%20Production%20Specialist.md)

<!-- nonmesh-expansion-02 -->
## Subsequent expansion

The figures above document the original pass. See the [Expansion 02 cumulative audit](Expansion%2002/Completion%20and%20validation.md) for the owner's subsequent doubling request; the original baseline remains preserved.
<!-- /nonmesh-expansion-02 -->
