"""Write original session005 studies and local guide; no engine or network access."""
from pathlib import Path
from urllib.parse import quote
import json
ROOT=Path(__file__).resolve().parent.parent
studies=[
('EP35 The Eclipse companion take is not a glTF export', ['EP29 Matched roundtrips can conceal encoded time errors','EP36 Adaptive samples and surviving curve metadata','EP40 Cooperative bake budgets and failure cleanup'], r'''
## Exact source and executed route

The creator’s release tag v1.5.16 resolves to commit 7a55be9f5cd29d6279c1fd65e05ae5777ee18c41. This is the same commit used by the earlier directed-production investigation; the tag is not evidence of a new implementation. Its README still labels the companion 1.5.15. The current session read selected producer, authored-curve and interpolation bodies, then executed selected functions in a separate background Blender 4.4.3 process. No addon registration, connection server, credential, Studio session or Eclipse destination was used.

The [producer source](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) creates a custom take containing sampled frames and curve records. Its sampling time conversion uses effective Blender rate, fps divided by fps_base. This differs from the installed glTF route examined in session004. A glTF finding must therefore not be pasted onto the companion as if both were one exporter.

The isolated witness produced real in-memory take dictionaries from actual Blender curves and evaluated cameras. It did not send them anywhere. Its sixteen assertions include expected detection of sampling and cache limitations, plus positive controls and cleanup checks. The report is a producer-stage result, not an installed-plugin compatibility certificate.

## Original pipeline decision

Give every handoff a route name and a destination claim. A modeling mesh exported through GLB, an armature description exported as JSON, a paired animation take, and a camera packet can have different rules even when they begin in Blender. Knowing that a file or payload exists is insufficient; the reader must know what consumes it and what behavior is expected there.

For an R6 cutscene, separate the character’s fixed physical structure from authoring controls, evaluated transforms, timing and runtime gameplay authority. A helper or parent can be useful in the editor without becoming a runtime joint. Do not invent knees for the rigid R6 body, replace approved locomotion, or route unrelated props through an animation synchronizer merely because the tool can serialize some transforms.

When comparing routes, retain the same diagnostic intent but adapt the measurement boundary. The glTF witness decodes binary seconds and reimports its own file. The companion witness inspects authored positions, sample frames and raw curve metadata. A later Eclipse-side test must inspect how that actual destination consumes those fields. The two tests are complementary, but neither substitutes for the missing destination operation.

## A useful acceptance packet

Record the source build, companion commit, selected object, explicit pairing, units, source rate/base and destination file rate. Then identify the deliverable: evaluated camera motion, a bone track, curve handles, an armature hierarchy or a mesh. Require a short representative witness before a long cinematic. Include the exact failure feature that matters, such as a held foot, rapid torso turn, parented camera or off-grid accent.

Preserve a positive control and a deliberately difficult case. In this session a midpoint pulse was detected by refinement, whereas an off-grid pulse was absent from sampled transforms. Both came from genuine Blender curves. The latter payload still contained its raw fractional key, so the destination could potentially recover information that the sampled stream omitted. Reporting only one field would overstate the result.

Keep transport and authoring evidence separate. A successful connection would prove reachability, not animation fidelity. A correct take dictionary proves neither that it was delivered nor that the recipient played it correctly. Conversely, an unavailable destination does not make source-function experiments worthless; it limits the claims they can support. Document that limit beside the result.

## Failure signatures and next checks

Stop treating repeated scale or ninety-degree adjustments as evidence of a solved exchange. They may compensate for the wrong route or frame convention. First identify the first boundary where evaluated motion diverges. Preserve the original source and compare a disposable candidate with declared times and coordinates. Do not change a production rig to satisfy an unexplained importer assumption.

The next meaningful integration step is a destination witness using the installed Eclipse interface and a duplicate project. It should verify the same samples, curve consumption, origin, FOV and final saved animation. That operation was not performed here. No live-game changes are needed to understand the current producer findings.

## Claude task prompt

Name the actual exchange route before using its documentation or prior evidence. Reuse the source-function findings only for the tested stage. Prepare a short, purposeful calibration take with current rigid R6 constraints, then require destination evidence before claiming interchange success. Preserve BZ1 Movement Pack 322, flying locomotion and current gameplay exceptions; do not confuse a technical exporter test with approval of animation quality.
'''),
('EP36 Adaptive samples and surviving curve metadata', ['EP31 Integer frame agreement misses subframe accents','EP35 The Eclipse companion take is not a glTF export','EP37 Driver motion needs an explicit sampling domain'], r'''
## Two executed pulses with different outcomes

The isolated source-function witness created a camera translation pulse on real Blender FCurves. One version reaches one unit at source frame 24.125 and returns at 24.25. The producer’s sampled take reaches the full one-unit peak. A second version peaks at 24.0625 and returns at 24.125. Its sampled take has a maximum X of zero, even though the authored source contains the one-unit peak.

These are deliberately tiny diagnostic events. They are not recommended artistic timings. They test whether a sampling strategy can miss a narrow change whose neighboring samples agree. Both scenes use a 30-rate integer-base timebase and the same broader range, so the comparison does not depend on the fractional-rate glTF issue from the previous session.

The [producer](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) rounds authored times into take positions. The [interpolation module](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py) supplies quarter-frame samples and midpoint refinement. The source facts explain which boundary was investigated; the actual generated dictionaries provide the observed outcomes.

## Why the result is not a destination-loss claim

The off-grid take retained the original fractional key at 24.0625 in its raw curve records. Its sampled transforms missed the peak, but another part of the payload preserved relevant authored information. The installed Eclipse consumer was not operated or inspected in this session. Therefore the result does not prove that Eclipse loses the pulse.

This distinction is a practical engineering lesson. A payload can contain both a sampled fallback and a richer representation. Examining only the sampled stream can produce a false negative for the complete route. Examining only the raw keys can produce a false positive if the recipient ignores them or cannot reproduce their evaluation context. Acceptance requires knowing which representation actually controls destination playback.

## Original adaptation for animation production

Define the feature that must survive before choosing sampling density. For a punch this might be the last anticipatory hold, the direction change into contact or a sharp recoil. For a camera it might be a whip, a settle or the start of a readable hold. The goal is not to preserve every accidental wobble; it is to preserve deliberate motion and expose unwanted changes without smoothing away the performance.

A midpoint test can miss a feature located away from the midpoint. That is true even when the local error estimator is very accurate at the point it examines. Use authored knots and declared event landmarks as independent witnesses. For driven or constrained motion, include additional evidence because the visible feature may not coincide with a directly authored key on the output object.

Do not solve this by blindly maximizing keys. More samples can increase payload size, editor work and transfer cost. First establish whether the destination uses exact curve records, sampled transforms or both. If a specific authored knot is omitted from the fallback representation, a bounded union of important times is a more explainable experiment than an indiscriminate density increase. Any correction needs a fresh source/destination comparison.

## Failure signatures and acceptance checks

Compare four things separately: source-authored times, producer sampling positions, evaluated samples and richer curve metadata. In the negative case, the authored list contains both 24.0625 and 24.125, the rounded positions collapse them, the sampled X remains zero and the raw curve list retains them. That four-part record makes the limitation concrete without overstating the final effect.

The positive midpoint control matters because it demonstrates that refinement actually ran and detected a feature under different placement. A checker that merely reports every export as suspicious would be less useful. The current tests distinguish a captured peak, a missed sampled peak and retained metadata.

For eventual artistic acceptance, inspect normal-speed destination motion and the known failure interval. No such playback was reviewed here. The tiny pulses are numerical witnesses; they cannot establish fluidity, quality or whether an intentional anime accent is readable to a player.

## Claude task prompt

When a sampled export seems to flatten an accent, inspect all representations in the take before declaring information lost. Record authored knots, sampling times, evaluated values and curve records. Include a difficult off-center event and a captured positive control. Require installed-destination playback to establish which representation wins. Preserve the intended action and avoid replacing a transfer diagnosis with arbitrary smoothing or key inflation.
'''),
('EP37 Driver motion needs an explicit sampling domain', ['EP30 Baked constraint motion is not an editable rig transfer','EP36 Adaptive samples and surviving curve metadata','EP39 Cache signatures need dependency-specific negative controls'], r'''
## A moving source produced a one-frame take

The witness created a disposable camera whose X location is driven by a simple expression using Blender’s frame value. At frame 10, evaluated X was approximately 0.8414709568 units. The scene range was 11–71. There were no authored location keyframes. The inspected authored-frame function returned an empty list, and the producer generated only frame zero with no curve records for the camera.

This is an actual source-function result in Blender 4.4.3 using the pinned companion implementation. It is not a hypothetical claim that drivers might be difficult. It also is not a claim about every installed-plugin workflow: a different authoring route, explicit bake or destination behavior was not exercised.

The [authored-time implementation](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/authored.py) discovers times from action curves and dependencies. The [sampling helper](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/interpolation.py) returns a frame-zero sample when its position list is empty. Those narrow source anchors explain why an explicit temporal domain is needed for this witness.

## Original production reasoning

Visible motion and authored key times are different concepts. A procedural driver, simulation, parent or constraint can move an output without creating keys on it. A tool that starts from authored knots may need a separate sampling range for such motion. The scene’s playback range is not automatically that range unless the route explicitly uses it.

Before exporting a procedural shot, state where time comes from. Is the motion defined by a driver expression, a control object’s keys, a simulation cache, an NLA strip or a baked action? Identify the evaluated output and the time interval that must be delivered. A camera can look animated in Blender while the exporter sees no relevant authored positions. Repeatedly pressing export will not add the missing domain.

For SMASH, use a dedicated output object in a disposable copy when evaluating a procedural camera or prop. Keep authoring controls separate from the delivery object. If a bake is needed, document the interval, timebase, sampling policy and preserved world transform. This is a proposed route, not a bake performed on the user’s scene. Eclipse remains the selected primary animation editor.

## A bounded repair experiment

Start with the smallest feature that proves the requirement: a known camera movement over a declared interval, or one constrained prop that must follow a hand. Compare the evaluated source at several times before making any change. Then test an explicit bake or a route that accepts a temporal interval. Verify that it contains interior movement and the expected duration, rather than just the first and last poses.

Keep the procedural original. A bake can preserve sampled output while discarding useful editability. If the artist changes the procedural setup later, the bake must be regenerated and its identity updated. Otherwise a stale delivery copy can look valid because its keys still exist, even though they no longer represent the current source.

Do not add arbitrary dummy keys to production solely to influence an exporter without verifying their effect. Such keys may alter interpolation, ranges or active-action behavior. A diagnostic copy can investigate that approach, but the final method should be explicit and reviewable. The goal is a truthful sampling contract, not a hidden workaround that the next session cannot understand.

## Acceptance and failure signatures

Require evidence that the output actually moves and that the delivery covers the intended interval. A nonempty file or take is insufficient: this negative case has a valid frame-zero sample and still omits the requested motion domain. Conversely, zero discovered authored keys does not mean the scene is static.

Check source evaluation, selected interval, number and placement of output samples, and available curve metadata. If the interval or representation is missing, report an incomplete export before reviewing animation aesthetics. This prevents an agent from blaming the animator for a static destination that never received the motion.

The current witness does not cover arbitrary driver dependencies, simulation caches or live constraints. It shows one expression-driven camera and the exact producer-stage result. Production extension requires the actual source mechanism and the real destination, with current rigid R6 and movement rules preserved.

## Claude task prompt

Before exporting procedural motion, prove that it moves in evaluated source space and identify its authored-time source. Declare the intended interval independently of discovered keys. If the take contains only a fallback sample, stop claiming animation delivery and test an explicit bake on a duplicate. Retain the procedural source and state which editability is lost. Never change approved character locomotion or gameplay timing to compensate for an unverified export domain.
'''),
('EP38 NLA time maps must be checked in scene time', ['EP32 Clip origins and declared time mappings','EP37 Driver motion needs an explicit sampling domain','EP35 The Eclipse companion take is not a glTF export'], r'''
## A concrete Blender NLA witness

The session created a real Blender action with keys at frames 1, 4 and 11. It placed that action in an NLA strip starting at scene frame 100, with action range 1–11, scale 2, repeat 2 and reverse enabled. The active action was cleared so the test used the strip rather than an accidental simultaneous active action. The companion’s authored-frame discovery returned 100, 114, 120, 134 and 140, exactly matching the independently stated expected schedule.

This is a positive source-function result, not a full destination animation test. It establishes that this particular reversed, repeated, scaled strip produces the expected discovered scene-time keys. It does not prove blending, influence curves, animated strip time, multiple tracks or arbitrary NLA combinations.

The relevant [authored-frame body](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/authored.py) maps action-key times through strip range, reverse, repetition and scale. The actual Blender strip properties and discovered list are retained in the witness receipt. The expected schedule was not inferred by finding a fit to exported geometry.

## Original explanation of the schedule

The action lasts ten frames from its first to last key. At scale two, each repetition occupies twenty scene frames. Reversal places the action’s last key at the start of each repetition. The middle key at action frame four lies seven action frames from the reversed start, so it appears fourteen scene frames after the strip starts. The next repetition repeats that relationship. The boundary at 120 is shared, so the discovered set contains it once.

This arithmetic is simple enough to check independently and rich enough to expose a common handoff mistake: treating action-local frame four as scene frame four. A timeline screenshot can make the mistake easy to miss when different editors display different ranges or offsets. Write down both domains before comparing motion.

## Adaptation for directed cutscenes

A cinematic may reuse an action for several beats, retime a reaction, reverse a preparatory motion or layer a camera pass. Reuse can save authoring work, but every strip changes the interpretation of time. Keep an event ledger in scene seconds or another declared final domain, then relate it to each action and strip. Do not move contact sounds or effects by guesswork when the strip’s scale changes.

For combat, preserve authoritative timing. A reversed or repeated presentation action does not authorize repeated damage. If an action contains a visual contact marker, define which occurrence is relevant to the approved ability. Repetition should not silently duplicate gameplay effects. The current source-function witness only discovers animation times; it does not execute markers or gameplay events.

Separate temporal discovery from evaluated blending. Even when all discovered times are correct, a blend can change the visible pose between them. The expected 100–140 schedule is therefore a useful prerequisite, not a complete quality verdict. A later destination comparison must evaluate the actual output at those times and inside the relevant intervals.

## Failure signatures and practical checks

Look for action-local keys appearing near the origin when the strip is far later in the scene, missing repeated occurrences, duplicated boundary events and reverse mappings applied twice. Also check whether an active action contributes unintentionally alongside the NLA strip. In this fixture the active action was deliberately cleared; that setup detail belongs in the receipt because it changes the interpretation.

For a production experiment, begin with one strip and a visible asymmetric motion. Verify start, an interior key, the repeated boundary and the end. Only then add influence, another track or a procedural parent. Changing all of them at once makes a mismatch difficult to attribute and encourages broad destructive fixes.

Keep scale, repeat count and reverse state explicit in saved evidence. A future session should not need to reconstruct them from a screenshot. When a tool provides both raw action curves and strip timing metadata, confirm how the destination combines them instead of assuming the raw key labels are already scene times.

## Claude task prompt

For NLA-based motion, produce an independent scene-time event map before export. Include strip start, action range, scale, repeat and reverse, and state whether the active action contributes. Verify a simple positive control before adding blends. Keep presentation repetition separate from authoritative gameplay events, and require evaluated destination motion before declaring the cutscene’s timing correct.
'''),
('EP39 Cache signatures need dependency-specific negative controls', ['EP10 First playable readiness beyond preload completion','EP25 Pool caps and memory evidence without false leaks','EP35 The Eclipse companion take is not a glTF export'], r'''
## Actual signature omission and positive control

The source-function witness created an animated camera and computed the companion’s digest. It then changed the camera’s static lens value. Evaluated vertical FOV changed from approximately 22.89519338 to 15.37689612 degrees, but the digest stayed identical. A separate positive control changed output width and caused the digest to change.

The [digest body](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) fingerprints selected animation and scene settings. This is not a cryptographic collision demonstration. The measured difference was outside the fields represented by that signature. A stronger hash algorithm would not fix an omitted dependency.

The experiment did not run live synchronization, poll transport or a manual export. Those paths may evaluate or send fresh state separately. Therefore the result does not prove that every lens edit is stale in the installed plugin. It proves that this particular digest is insufficient as a universal identity for evaluated camera output.

## Original optimization lesson

Caching is useful only when its invalidation contract matches its purpose. A key designed to detect curve edits can be appropriate for that narrow task and inappropriate for deciding whether a final rendered camera is unchanged. Give each signature a name that states what it covers. Avoid calling a selective curve fingerprint a complete asset identity.

For an ability authoring tool, list the dependencies of the result being cached. A sampled body pose may depend on an action, parent transform, constraint target and rig definition. A camera image additionally depends on projection, output aspect and other settings. A VFX preview may depend on source textures, emitter parameters, attachments and phase. Hashing only one convenient file or object does not automatically cover those dependencies.

Use negative controls that change one meaningful input while keeping the others fixed. If the output changes and the signature does not, either expand the signature or document a separate invalidation path. Use a positive control to show that the detector is active. This session’s lens and output-width pair does exactly that without requiring a full live editor integration.

## Balancing cost and correctness

Do not respond by hashing an entire game or traversing every object on each frame. That can make an optimization more expensive than the work it avoids. Separate cheap continuous checks from explicit expensive validation at export or commit boundaries. A live preview may tolerate a narrow signal if a manual final export performs a complete reevaluation. That contract must be tested rather than assumed.

Version the signature schema. If the dependency set changes, old cache entries must not masquerade as new ones merely because the same hash field exists. Record which source settings and asset identities produced a cached take. A content hash proves identity of the bytes hashed; it does not prove that the selected bytes describe the entire required state.

Keep correctness and performance measurements separate. This experiment detects an omission. It does not measure the cost of a broader digest or show that a proposed replacement is faster. Benchmark a bounded candidate under representative editing operations after its correctness cases are defined. Preserve the artist’s motion and visual intent while testing the cache behavior.

## Failure signatures and acceptance

Watch for previews that update only after an unrelated edit, exports whose metadata claims freshness despite a changed evaluated result, and invalidation routines that depend on undocumented manual steps. Each can have several causes. A controlled dependency test is more useful than repeatedly restarting the editor and assuming the issue disappeared.

Acceptance needs a dependency matrix: meaningful changes that must invalidate, irrelevant changes that should not, and explicit refresh operations that bypass the cache. Include static lens, animated lens, output aspect, parent changes and curve edits only when they affect the specific cached product. Do not claim the current witness exercised all these cases; only static lens and output width were measured.

## Claude task prompt

Before optimizing authoring with a cache or digest, state the exact product and dependency contract. Build one output-changing negative control and one detected positive control. Explain omissions as dependency coverage, not hash weakness. Verify any alternate refresh path before claiming stale output is impossible. Keep performance claims separate from correctness results and preserve current source art while testing invalidation.
'''),
('EP40 Cooperative bake budgets and failure cleanup', ['EP21 Frame statistics that cannot hide the contact hitch','EP17 Effect completion is not successful completion','EP39 Cache signatures need dependency-specific negative controls'], r'''
## Source budget versus observed execution

The pinned companion’s [bake step](https://github.com/riftkuro/eclipse-blender/blob/7a55be9f5cd29d6279c1fd65e05ae5777ee18c41/engine.py) checks a nominal 0.012-second elapsed threshold during work. It also restores the prior playhead in a finally block. These are cooperative checks, not a preemptive scheduler or a guarantee that every invocation completes within twelve milliseconds.

The isolated Blender process reports its monotonic clock as GetTickCount64 with 0.015625-second resolution. Its performance counter uses QueryPerformanceCounter with reported resolution 1e-7 seconds. The second witness measures elapsed step time with the performance counter while leaving the upstream scheduling clock unchanged. This separates the measurement instrument from the clock that drives the producer’s own threshold checks.

For the small off-grid case, measured steps were approximately 0.01487 and 0.0006474 seconds. These are observations from a tiny synthetic scene on this host, not a benchmark of installed Eclipse, a frame-rate guarantee or evidence of production speedup. The first witness’s coarse measurements included zero-duration entries; the retained revision explains why they must not be interpreted as zero work.

## Original engineering interpretation

A cooperative loop can yield only when it reaches a check. One expensive dependency evaluation can exceed the intended budget before control returns. Work performed after the last check can also extend the invocation. The inspected function prepares curve records after sampling/refinement; that final stage deserves separate measurement in a real slow-take investigation. This session did not reproduce a large-take freeze or establish its cost.

Choose an observable response goal before tuning the loop. For an editor, the artist may need cancellation, playhead restoration and visible progress while a take is prepared. A smaller time slice is not automatically better if it causes excessive overhead, and a larger slice is not acceptable merely because average throughput improves. Measure responsiveness and completed work separately.

Instrument phases with an adequately resolved monotonic timer. Report the timer implementation and resolution, stage boundaries and scene identity. If a timer cannot distinguish the budget interval, do not publish fine-grained conclusions from it. The counter’s nominal resolution still is not proof of measurement accuracy or freedom from operating-system scheduling noise.

## Actual cleanup controls

The witness also exercised two lifecycle failures. A queued job whose session identity was superseded was discarded without creating a take or moving the playhead. An injected sampling exception propagated, cleared the pending job and restored the playhead. All four associated assertions passed. The injection occurs only inside the disposable harness; no installed source was patched.

These checks matter because optimization work often introduces partial state. A failed bake can leave an artist at the wrong frame, leave a stale result marked ready, or allow an older job to overwrite a newer request. Passing one successful bake does not exercise those cases. A completion message must distinguish a finished valid take from cancellation or failure.

## Production experiment and acceptance

When investigating a slow authoring operation, hold scene content and source revision fixed. Measure initial discovery, sampling, refinement, curve preparation and serialization separately. Use a small control, a representative take and one bounded stress case. Preserve important motion features so a faster candidate cannot pass simply by dropping difficult content.

Record maximum step duration and distribution as well as total completion time. Verify cancellation and exception cleanup after any scheduling change. Confirm that progress reflects completed work rather than merely queued items. Source limits on frame count or track products are admission guards; they do not prove bounded memory or CPU cost for every scene dependency.

The current findings support a targeted investigation, not an automatic rewrite. Changing the scheduler, timer or producer limits requires a separate reviewed candidate and comparable evidence. No tool was installed or modified in the user’s active environment.

## Claude task prompt

Treat a declared bake time slice as a hypothesis to measure. Use an independent high-resolution monotonic timer, record its properties, and separate the producer’s work phases. Preserve motion fidelity while comparing responsiveness and throughput. Exercise superseded requests and injected failures, verifying playhead restoration and absence of stale completion. Do not turn a tiny synthetic timing result into a production performance claim.
''')]
for title,related,body in studies:
    text=f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [smashbrain, engineering, eclipse, blender, optimization]\nreview_state: original-study-with-isolated-source-function-execution\n---\n\n# {title}\n\n'+body.strip()+'\n\n'
    text+='Evidence: [Companion witness guide](Tools/Eclipse%20producer%20witness%20guide.md), [executed receipt](Tools/BridgeEvidence/session005-v2/results.json), [source ledger](Records/session005-sources.json).\n\n'
    text+='Related: '+', '.join(f'[{t}]({quote(t+".md")})' for t in related)+', [Batch index](INDEX.md).\n'
    (ROOT/(title+'.md')).write_text(text,encoding='utf-8')
guide='''---
title: "Eclipse producer source-function witness guide"
date: 2026-10-25
tags: [smashbrain, eclipse, engineering, diagnostic]
review_state: executed-isolated-source-functions
---

# Eclipse producer source-function witness guide

The [original harness](eclipse_sampling_witness.py) selects reviewed function definitions from four creator-source snapshots using Python AST. It executes them only in a separate background Blender4.4.3 factory scene. Original package initialization, registration and transport modules are not executed; no connection server or credentials are used. The fake session string belongs only to the in-memory fixture.

Source tag v1.5.16 resolves to commit `7a55be9f5cd29d6279c1fd65e05ae5777ee18c41`, the same implementation already recorded in the earlier directed-production work. The new contribution is producer-stage execution, not a claimed version upgrade. [Snapshot provenance](BridgeEvidence/session005-source/provenance.json) records the fetched file identities. The LICENSE lookup at this tag returned404; no redistribution license is asserted and these research snapshots are not an installation package.

## Actual cases

- A midpoint pulse is detected by adaptive refinement; its sampled peak is1unit.
- An off-grid pulse is missed by sampled transforms but its raw fractional key remains in curve metadata. The destination consumer was not tested.
- A moving driver-only camera has no discovered authored frames and produces only frame0 despite the scene range11–71.
- A reversed, repeated, scaled NLA strip yields discovered scene times100,114,120,134,140.
- A static lens change alters FOV without changing the digest; an output-width positive control changes it.
- Superseded-session and injected-exception cases clear pending work and preserve the prior playhead.

The [v2 receipt](BridgeEvidence/session005-v2/results.json) contains16passing diagnostic assertions, actual clock properties and source hashes. Some passing assertions deliberately detect limitations; they do not approve a production export. The [retained v1 receipt](BridgeEvidence/session005-v1/results.json) and [its exact harness](BridgeEvidence/session005-v1/witness-source.py) have12passing assertions but use the coarse scheduling clock for elapsed measurements. Version2 measures step duration with perf_counter and adds lifecycle cases; upstream functions remain unchanged.

The [off-grid take](BridgeEvidence/session005-v2/off-grid-take.json) is an actual custom producer dictionary generated from the fixture. It was not sent to Eclipse or imported into Studio. It contains samples and curve metadata; inspect both before claiming information loss.

## Reproduction

Use the verified Blender4.4 binary with `--background --factory-startup --disable-autoexec --python-exit-code 1 --python` and the absolute harness path. The current harness refuses an existing versioned output folder. Preserve prior evidence and review a new output version before rerunning. Do not load this through the interactive Blender connector or register the addon.

The AST loader defines selected functions in a controlled package namespace. Defining a function does not mean every function body was exercised. The receipt lists loaded definitions; the named cases and assertions describe actual calls. Some unused helper definitions have relative imports, but their routes were not invoked.

No production rig, modeled body, artistic animation, rendered preview, audio, GPU capture or installed Eclipse interaction occurred. Preserve current rigid R6, no invented knees, BZ1/flying locomotion and scoped gameplay rules when extending the witness.

Related: [Route distinction](../EP35%20The%20Eclipse%20companion%20take%20is%20not%20a%20glTF%20export.md), [Curve metadata](../EP36%20Adaptive%20samples%20and%20surviving%20curve%20metadata.md), [Cache controls](../EP39%20Cache%20signatures%20need%20dependency-specific%20negative%20controls.md), [Budget and cleanup](../EP40%20Cooperative%20bake%20budgets%20and%20failure%20cleanup.md), [Batch index](../INDEX.md).
'''
(ROOT/'Tools'/'Eclipse producer witness guide.md').write_text(guide,encoding='utf-8')
print(json.dumps({'new_studies':len(studies),'titles':[s[0] for s in studies]}))
