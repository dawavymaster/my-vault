---
title: "Repeated ability lifecycle - separate useful caches from leaks"
tags: [research, roblox, engineering, tools, integration, workflow]
date: 2026-10-24
evidence_status: primary-source-reviewed-proposed-pilot
implementation_tested: false
---

# Repeated ability lifecycle - separate useful caches from leaks

**Type:** Original integration and optimization workflow. **Disposition:** Proposed; not executed.

## The failure scenario
A match begins smoothly, but repeated hero swaps and ultimates increase memory and eventually make every spawn slower. The scene looks normal after each effect ends, so a screenshot does not expose the retained resources. This workflow combines resource ownership evidence with repeated player journeys. It is original production guidance; no memory experiment was run during this research pass.

The inspected Scene Analysis documentation gives several relevant views and an API route. Use those views to locate categories and owners, not to declare that every retained instance is a defect. A deliberate pool, animation cache or shared sound bank may be useful. The question is whether it stays bounded and serves the current design.

## Design the observation window
Define one lifecycle: spawn a hero, activate the ability, allow normal completion, switch hero, then return to a stable lobby state. Record the script revision, hero sequence, asset set, duration and client/server side. Compare identical windows after a warmup, after one batch and after a second batch. Also observe an idle run of similar length so unrelated background growth is not blamed on the ability.

Do not force a cleanup method solely to make a graph look small. Observe the actual shipping lifetime policy. If garbage collection is relevant, record enough time and repeated checkpoints to avoid mistaking a delayed collection for an unbounded leak. Document any diagnostic intervention separately from normal play.

## Trace ownership
Start with the category that grows, then inspect the owning scripts and their references. For an effect, list active connections, delayed callbacks, pooled objects and cancellation tokens. For animation, identify loaded tracks, source Animation objects and any controller cache. For audio, record instances and the shared asset references. The exact resource category matters because deleting visible parts may leave the actual owner alive.

An offline Lune report could summarize authored asset IDs or cleanup declarations, but it cannot measure engine memory. Keep such a report labeled static inspection. Runtime counts must come from the actual target session, and all reports should be tied to the same source revision.

## Adversarial cases
Test normal completion, cancellation before impact, target removal, attacker death, respawn during a delayed event and overlapping activations from different actors. Verify that cleanup is idempotent: a second cleanup should not throw or destroy a newer activation's resources. A callback from an old generation must not attach its effect to a replacement character with a similar name.

Check capacity explicitly for pooled work. If the pool allows twenty instances, observe behavior when demand exceeds twenty and when demand falls again. A fixed cap that drops the attack's essential readability without a fallback is not an acceptable optimization. A capacity that grows indefinitely is not meaningfully bounded.

## Acceptance and rollback
Accept when repeated batches plateau at a justified retained set, player-visible effects complete correctly and no cleanup path damages another activation. Measure spawn and frame behavior again to ensure the memory fix did not create repeated expensive reconstruction. Keep the old lifecycle implementation for a narrow rollback and record the owning references that changed.

The evidence packet should include checkpoints, owners, resource categories, exact hero sequence, relevant raw output and motion observations. “No leaks” is too broad unless the tested scope is stated. Say which lifecycle and failure paths were exercised and which remain untested.

## Claude prompt
“Investigate the repeated-use growth with stable lifecycle checkpoints. Identify the owner, distinguish caches from abandoned work, exercise cancellation and respawn, and retain the same visible ability. Do not claim engine memory results from an offline model-file inspection.”

## Source, maintenance and cost receipt

- [Roblox primary documentation](https://create.roblox.com/docs/performance-optimization/scene-analysis); checked 2026-10-24. Creator-docs path history 142fcd904f85402757066a1f15ff474e9880d3bb, 2026-07-13; live page checked 2026-10-24.
- [Roblox primary documentation](https://create.roblox.com/docs/performance-optimization/microprofiler); checked 2026-10-24. Creator-docs path history f7a0847f3ce85cc95c97e00e63066e2b185deae1, 2026-10-22; live page checked 2026-10-24.
- [lune-org/lune pinned README](https://github.com/lune-org/lune/blob/0ea48037a3aa4396ffb372c58ee7b80cea39779c/README.md); revision `0ea48037a3aa4396ffb372c58ee7b80cea39779c`, 2026-10-21T13:11:19Z; archived: false; repository-reported license: **MPL-2.0**. Default-branch activity is not a release-compatibility test.

This is a proposed workflow; no tools were installed, commands executed against the game, CI configured or content published.

Apart from explicitly labeled coordinator inventory, evidence is document/repository review, not installed-version verification, package execution, live-game testing or proof that a running Claude session loaded these notes. Source metadata is dated; verify it again before adoption.

Related: [Scene Analysis - resource ownership and repeated-use growth](../Candidates/03%20Scene%20Analysis%20-%20resource%20ownership%20and%20repeated-use%20growth.md) · [MicroProfiler - frame spikes before optimization](../Candidates/02%20MicroProfiler%20-%20frame%20spikes%20before%20optimization.md) · [Lune - offline authoring automation with honest engine limits](../Candidates/10%20Lune%20-%20offline%20authoring%20automation%20with%20honest%20engine%20limits.md) · [Frame-time investigation across combat horror FPS and realistic scenes](W02%20Frame-time%20investigation%20across%20combat%20horror%20FPS%20and%20realistic%20scenes.md) · [Research index](../INDEX.md)
