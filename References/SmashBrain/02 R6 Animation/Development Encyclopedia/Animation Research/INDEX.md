---
title: Animation Research - Roblox Development Encyclopedia
date: 2026-10-17
tags: [index, animation, r6, production-research]
status: researched-production-guidance
implementation: false
---

# Animation Research

Twelve new studies connect classic R6 production problems to current engine contracts, Blender authoring, and dated first-party or original-author DevForum evidence. The track contains 10,312 body words under the validation method in [the manifest](manifest.json); each study exceeds 700 words. These are written research and proposed production protocols. No live character, animation, plugin installation, or game system was changed.

## Choose the production question

1. [Audit the actual R6 joint contract before migration](01%20Audit%20the%20actual%20R6%20joint%20contract%20before%20migration.md) — classify actual joint architecture and dependencies before interpreting the R15 upgrade as an R6 repair.
2. [Compose procedural motion without accumulating stale poses](02%20Compose%20procedural%20motion%20without%20accumulating%20stale%20poses.md) — distinguish a fresh authored base from a previously modified or throttled pose.
3. [Prove animation replication with three observers](03%20Prove%20animation%20replication%20with%20three%20observers.md) — separate performer, server, and remote-client evidence.
4. [Design a per-joint blend matrix for combat](04%20Design%20a%20per-joint%20blend%20matrix%20for%20combat.md) — make channel coverage, support, and handover explicit.
5. [Separate Blender control rigs from the exported R6 skeleton](05%20Separate%20Blender%20control%20rigs%20from%20the%20exported%20R6%20skeleton.md) — preserve editable controls while validating the destination skeleton.
6. [Export equipment animation with a stable joint topology](06%20Export%20equipment%20animation%20with%20a%20stable%20joint%20topology.md) — control grip offsets, handoffs, and equipment lifecycle.
7. [Preserve anime timing through curve representation changes](07%20Preserve%20anime%20timing%20through%20curve%20representation%20changes.md) — protect intentional holds and directional releases while detecting accidental reversals.
8. [Retarget the performance without inventing R6 joints](08%20Retarget%20the%20performance%20without%20inventing%20R6%20joints.md) — separate technical compatibility from artistic adaptation.
9. [Evaluate R6 contact reachability before adding IK](09%20Evaluate%20R6%20contact%20reachability%20before%20adding%20IK.md) — test actual rigid-chain contacts and competing support requirements.
10. [Separate editor preview changes from runtime regressions](10%20Separate%20editor%20preview%20changes%20from%20runtime%20regressions.md) — identify the first divergent artifact boundary.
11. [Treat animation assets and track caches as stateful resources](11%20Treat%20animation%20assets%20and%20track%20caches%20as%20stateful%20resources.md) — define readiness, cache identity, respawn handling, and bounded failure.
12. [Test interruptions as animation state transitions](12%20Test%20interruptions%20as%20animation%20state%20transitions.md) — review entry, cancellation, fading, cleanup, and re-entry as real production cases.

## Evidence and practical limits

Thirteen distinct DevForum topics were opened through their public JSON representations and their relevant original-author posts were evaluated. [Source review](Records/Source%20review.md) records dates, retrieval method, and interpretation. Current Roblox documentation was read through official Creator Hub results and the official creator-docs repository. Blender evidence includes official manual text returned by search and versioned developer release notes; direct current English manual retrieval failed.

The distinction between current API documentation and historical announcements matters. The notes flag read-only AnimationConstraint compatibility aliases, R15-specific automatic migration, R6 IK support without invented joints, and the difference between an author’s bug report and reproduced engine behavior. No linked forum video was watched, no stills were inspected, and no timing or performance measurements were invented.

The protocols preserve approved Loco190 locomotion, Theme089/Inked Steel, and G-only opponent control denial. They do not authorize live migration, changing the roster, or publishing an animation. Each study includes a Claude directive, negative prompts, acceptance criteria, and links to focused older knowledge. Global vault indexes are maintained separately by the parent task.

## Related

- [Reference-first creation and visual acceptance](../../../14%20Studio%20Production/Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
- [Earlier R6 mechanics](../../R6%20Production/Mechanics/INDEX.md)
- [Animation and rigging knowledge](../../Development%20Studies/Animation%20and%20rigging/INDEX.md)
- [Source receipts](Records/source-review.json)
- [Validation results](Records/validation.json)
