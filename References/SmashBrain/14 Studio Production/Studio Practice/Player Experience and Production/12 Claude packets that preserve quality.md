---
title: Claude packets that preserve quality
date: 2026-10-24
tags: [studio-practice, claude, prompting, context, quality, production]
status: researched-proposed-method
implementation: false
---

# Claude packets that preserve quality

Related: [Study index](INDEX.md) · [Reference reviews](11%20Reference%20fidelity%20and%20production%20reviews.md) · [Contact diagnosis](03%20Separate%20contact%20clarity%20from%20correctness.md)

## Primary evidence and its limits

Anthropic's context-engineering article recommends relevant compact context, informative tools, representative examples, retrieval when needed and persistent structured notes for long tasks. It cautions against both vague instructions and brittle oversized prompt logic. This is guidance for organizing agent work, not evidence that adding a vault trains model weights or guarantees studio-level output. [Effective context engineering for AI agents, 2025-09-29](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents). The article text was reviewed; no Claude capability benchmark was run for this note.

## Original task-packet design

A useful packet gives Claude a bounded decision and the evidence needed to make it. Start with the current project rules, the relevant task, the exact artifact revision and a specific failure. Include a small number of observed reference moments or model views, with timestamps or camera conditions. Provide links to deeper material rather than pasting the entire vault or treating gigabytes of downloaded footage as already learned.

State what Claude must inspect before editing. For an animation complaint, require continuous playback of the current clip and the relevant references when tools allow it. For modeling fidelity, require actual source images and neutral views of the current model. If a tool cannot inspect the needed evidence, the agent must name that limit and avoid claiming successful review. A citation to a video is not evidence that its motion was watched.

Describe protected behavior separately from the target defect. Preserve approved locomotion, UI and current gameplay exceptions. A prompt should route to the dated owner preferences rather than reproduce an obsolete stun rule. The packet should make clear whether implementation is authorized; this research note authorizes none.

## Reusable revision prompt

Use the following as an original starting packet, filling the brackets with real evidence:

> Work on [artifact and exact revision] to correct [observable failure]. Read the current SmashBrain rules and the linked task notes, then inspect [reference moments or views] and [baseline capture]. Report which evidence you actually reviewed and which remains unavailable. Separate source observations, diagnoses and proposed changes.
>
> Before editing, identify the smallest likely cause and one plausible competing explanation. State the player-facing or visual invariant that must remain unchanged. Propose the smallest revision that can distinguish those explanations. Preserve [approved behavior and scope]. Do not replace the whole system to fix an isolated failure.
>
> After the revision, show the same views or playback conditions as the baseline. Check [specific acceptance conditions] and [counterexample]. If a condition fails, revise the responsible part and repeat the relevant comparison. Save the changed artifact, evidence and remaining limits. Do not claim full motion review from screenshots, runtime validation from an offline render, or model training from reading notes.

The prompt deliberately demands evidence and a falsifiable revision rather than adjectives such as perfect, cinematic or AAA. Those words can describe an ambition, but they do not tell an agent which foot is sliding or which proportion is wrong.

## Worked example: reducing repeated animation failures

Suppose the failure is an unintended hip reversal just before a kick lands. A packet should include the failing interval, full-speed clip, a slower inspection and the intended contact silhouette. It should not include every animation tutorial in the vault. Ask Claude whether the reversal exists in the authored keys, blending, root motion or runtime correction. If the authored clip is clean but runtime footage twitches, more Blender keys may be irrelevant.

After a proposed fix, compare the same start transition, support foot, contact and recovery. Include a counterexample with movement interrupted or a different approach direction if that can expose the suspected cause. Keep the unchanged clip and record the actual review result. The persistent lesson should be a short diagnostic rule linked to evidence, not another long demand to animate better.

## Measure efficiency honestly

Compare task packets on the same bounded task and acceptance rubric. Record context loaded, tool calls, retries, elapsed work, defects found and accepted output. A shorter answer or fewer tokens is not an efficiency improvement if the user must repair the result. Conversely, repeatedly loading unrelated notes can increase cost without supplying useful evidence.

Use a stopping condition based on the task: the named failure is resolved in the required comparisons and protected behavior remains intact. If evidence remains unavailable, preserve that limitation instead of looping indefinitely or declaring perfection. A future task can resume from the saved revision and issue ledger.

## Failure signatures and acceptance

Fail packets that ask Claude to learn everything before doing a small repair, omit the baseline, or provide only positive examples. Fail reviews that let the author grade its own output without displaying the artifact. A second reviewer is useful only when given evidence and a specific dimension to judge; more agents are not an automatic quality multiplier.

A packet passes when another session can locate the artifact, reproduce the comparison, understand the current rule boundaries and explain the remaining uncertainty. This is a retrieval and evaluation workflow. It improves the opportunity for reliable work; it does not establish permanent expertise, guaranteed low usage or a defect-free game.

## Useful connections

- [Focused retrieval and freshness](../../Studio%20Playbook/Efficient%20Production/01%20Focused%20retrieval%20and%20evidence%20freshness.md)
- [Corrective learning](../../Studio%20Playbook/Efficient%20Production/04%20Corrective%20learning%20without%20prompt%20bloat.md)
- [Current owner preferences](../../../99%20Vault%20Administration/Rules/Owner%20preferences.md)
- [Production fidelity gates](11%20Reference%20fidelity%20and%20production%20reviews.md)
