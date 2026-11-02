"""Write the session004 original evidence studies; no external application access."""
from pathlib import Path
from urllib.parse import quote
import json

ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'Tools'/'BlenderEvidence'/'session004-v3'

studies=[
('EP29 Matched roundtrips can conceal encoded time errors', ['EP27 Animation phase timing when playback speed changes','EP32 Clip origins and declared time mappings'], r'''
## Evidence and the exact boundary tested

The disposable fixture executed Blender 4.4.3, build 802179c51ccc, with its installed Khronos glTF Blender I/O 4.4.56. It exported a transform hierarchy to GLB, reset a separate background scene, and reimported the file into the same Blender build. This is actual application execution, but it is neither an Eclipse import nor a Roblox animation test. The source covers frames 11 through 71. At a rate of 30 and a base of 1.001, Blender stores the base as 1.0010000467300415.

The [Blender time helper at the observed build](https://github.com/blender/blender/blob/802179c51ccc/scripts/modules/bpy/utils/__init__.py) divides rate by base when converting frames to seconds. The [glTF animation specification](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) defines sampler input as time in seconds. Installed exporter and importer bodies, identified by local hashes in the receipt, instead multiply rate by base along the route exercised here. These are narrow source observations, not an assertion about every glTF implementation or later Blender release.

The native helper returned 2.002 seconds for the 60-frame interval. The exported binary sampler ended at 1.9980019330978394 seconds: a difference of -0.003998066902160424 seconds. Nevertheless, reimported geometry at declared integer-frame correspondences matched within approximately 0.000001019 scene units. Export and import can agree with one another while disagreeing with an independent time convention. That is the important failure case.

## Original production decision

For a cinematic, keep three separate answers: which source frame is intended, which second is encoded in the delivery file, and which destination time is evaluated. A same-tool roundtrip answers only part of the problem. An impact sound, ability marker or another application can use seconds rather than the exporterâ€™s inverse frame mapping. A pose that looks correct at an editor frame can therefore remain late or early relative to independent media.

Do not respond by globally changing the game frame rate, adding an arbitrary offset, or patching installed files. First capture the exact export route, rate, base, origin and units. Evaluate known endpoints and an interior landmark with an independent seconds calculation. If the route is defective for the chosen timebase, a deliberately retimed duplicate at an integer rate is a possible experiment. It is not permission to retime approved animations or assume that every exporter accepts the same workaround.

Use duration tolerances motivated by the shot. A short decorative tail and an audio-synchronized contact need different scrutiny. This study intentionally exposes a small discrepancy because the diagnostic should detect the convention mismatch before a long shot amplifies it. The fixture does not establish a perceptual threshold, prove audio drift, or measure a real 40-second cinematic. Scaling the two-second discrepancy to a production shot is a hypothesis until that shot is exported and inspected.

## Failure signatures and acceptance

A suspicious signature is excellent frame-index agreement combined with a different encoded duration. Another is an exported file whose first and last poses match while a separately timed contact cue slips. Neither justifies blaming the animatorâ€™s pose quality. Preserve the original performance and inspect the time contract first.

Acceptance needs two independently reported comparisons. The first uses declared frame correspondence to evaluate geometric transfer. The second compares actual encoded sampler seconds with intended scene seconds, including interior event times. A report that combines these into one green score hides the distinction. In this fixture the fractional-rate geometry comparison passes and the seconds comparison deliberately exposes a mismatch. The diagnostic suiteâ€™s success means that it detected both outcomes; it does not mean that the fractional export is approved.

Also retain the native helperâ€™s precision boundary: it returns a timedelta and rounds to its supported resolution. The receipt contains actual stored rate/base and binary float times so another reader can distinguish this resolution from the roughly four-millisecond discrepancy. Use the measured values, not a rounded screenshot label.

## Claude task prompt

Before calling an animation transfer correct, declare source rate/base, clip origin, destination rate and event-time convention. Read the installed exporterâ€™s actual code when available. On an isolated copy, compare world-space geometry and independently decoded delivery timestamps. Report disagreement even when reimport looks correct. Preserve approved BZ1 and flying locomotion, rigid R6 proportions and current combat timing. Propose the smallest route-specific correction with a new evidence capture; do not alter the live game or installed exporter during diagnosis.
'''),
('EP30 Baked constraint motion is not an editable rig transfer', ['EP29 Matched roundtrips can conceal encoded time errors','EP33 Evidence receipts and limits for destination animation'], r'''
## What the background fixture actually proved

A moving parent and a world-space Copy Location constraint were evaluated in a disposable Blender scene. The constrained blockâ€™s raw parent-and-basis location differed from its evaluated location by 10.930691719957416 scene units at the selected check frame. The exported scene used sampling and baking options, and the reimported geometry matched declared integer-frame samples within approximately 0.000001019 units. The destination contained zero Blender constraints.

The installed glTF operator describes baking for object constraints and drivers and scene-mode animation as a baked scene. Those selected property descriptions were read in the installed addon, whose file hash and version are recorded in the [execution receipt](Tools/BlenderEvidence/session004-v3/results.json). This establishes the routeâ€™s exposed options. Actual execution supplies the stronger result: the evaluated location transferred at measured samples even though the editable constraint did not survive.

The fixture is a hierarchy of rigid meshes and empties. It is not a production R6 armature, an IK solver comparison, or a complete character rig. Its deliberately large raw/evaluated mismatch makes it useful for detecting an exporter that mistakenly reads authored local channels instead of the final evaluated transform. It does not establish that every constraint type bakes correctly.

## Original adaptation for a combat production pipeline

Separate an authoring rig contract from a delivery motion contract. An animator may use a target, constraint, driver or helper to hold a hand near a prop. A runtime can require only resulting joint transforms. Losing the helper can be acceptable for delivery and unacceptable for an editable source handoff. Asking only whether the file imported cannot distinguish these outcomes.

Before export, label which relationships must remain editable and which are intentionally flattened. A sword grip might be a runtime attachment, while a cinematic hand placement might be baked. A camera aim target may be an authoring convenience, while the destination camera is expected to consume evaluated world transforms. These choices must be explicit. Otherwise a later artist may move a prop and assume the baked hand will still follow it.

For SMASH, use the approved rigid blocky body and preserve its established locomotion. A diagnostic block hierarchy is a minimal witness, not a replacement character skeleton. A later R6-specific fixture should introduce the actual joint names, pivots and local conventions one at a time. First prove the evaluated parent chain. Then introduce the relevant armature or Motor6D mapping. Do not combine a new rig, new exporter, altered scale and changed animation in a single unexplained comparison.

## Practical comparison method

Capture raw channels and evaluated geometry as separate records at a known frame. Include parent motion and a nonidentity root so missing parent transforms cannot hide behind an origin-centered test. Export with an explicit selection and settings receipt. Start the destination from a clean disposable scene, import only the produced file, and compare declared samples without aligning the result to minimize error.

The fixture compares evaluated mesh vertices in world space. It therefore tests the visible consequence of the constraint and parent chain. It does not compare an exported objectâ€™s local coordinates with a source world coordinate, which would create a false failure. Conversely, looking only at local coordinates could miss a wrong root transform. Coordinate labels belong beside every captured quantity.

After import, inventory the representation as well as its motion. Zero constraints is a factual result here, not a generic failure. The handoff should say that editable constraint semantics were flattened. If editing the destination is part of the requirement, retain the original blend and a documented authoring route. A baked destination alone is insufficient evidence of an editable handoff.

## Failure signatures and acceptance

Fail a delivery comparison when evaluated world geometry diverges beyond the declared tolerance at relevant samples. Fail an editable-rig handoff when required relationships are absent, even if one preview looks identical. Flag a missing target, renamed object, unexpected scale or changed root as a distinct structural issue instead of silently substituting a nearby object.

The present result approves neither a combat animation nor a rig. It confirms one constrained objectâ€™s sampled motion through one installed route. Meaningful next tests include changing the parent, moving the target between samples, and evaluating a real approved pivot arrangement. They require new receipts; this study does not claim them completed.

## Claude task prompt

Describe the requested deliverable as editable source, baked motion, or both. Build a disposable witness with the actual kind of parent and constraint involved. Compare authored and evaluated quantities before export, then measured destination geometry after import. Report which helper relationships were flattened. Preserve the original source and do not call a successful bake a successful transfer of the authoring rig.
'''),
('EP31 Integer frame agreement misses subframe accents', ['EP20 Key density requires motion error evidence','EP26 R6 support contact in the moving surface frame','EP33 Evidence receipts and limits for destination animation'], r'''
## The executed negative control

The source fixture includes a magenta block whose local position returns to the same value at frames 24 and 25 but moves one unit at frame 24.5. Export sampling was explicitly one frame. All tested integer-frame geometry agreed after roundtrip to approximately 0.000001019 scene units. At the half-frame sample, the maximum discrepancy was 1.0000006264562602 units. The short excursion was absent from the delivery representation even though ordinary integer-frame tests passed.

This is direct source/destination evidence, not a claim that a production animator should create half-frame pulses. The deliberately constructed event is a negative control: it tests whether the validation method can notice motion that falls between its usual samples. The installed exporter exposes an integer sampling step, while the [glTF sampler specification](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) describes time samples and interpolation. The missing excursion was measured from the produced file, not inferred solely from an option label.

A second case multiplied the source timeline and frame rate by four. The intended two-second duration stayed unchanged, but original quarter-frame moments became integer samples in the 120-rate source. All declared quarter samples then matched within approximately 0.000001019 units. This is a bounded control showing that denser sampling preserved these particular witnesses. It is not a recommendation to export every animation at 120 FPS.

## An additional failed assumption retained

The first completed diagnostic run expected all nonpulse geometry to remain within 0.0001 units even between integer samples. That expectation failed: the largest nonpulse discrepancy was approximately 0.0182316 units. The failed result and script are retained in the v2 folder. The revised v3 assertion reports that the dense control substantially reduces this observed discrepancy; it does not pretend that the original route preserved every subframe.

Installed importer code creates component curves and maps LINEAR input to Blenderâ€™s LINEAR interpolation. This is a plausible part of an interpolation explanation, but the current fixture did not isolate every interpolation operation sufficiently to assign exclusive causality. The honest conclusion is measured subframe disagreement, plus a successful denser-sample control. Do not turn a likely explanation into a verified root cause.

## Original production reasoning

Strong anime-style action contains brief changes in direction, pose emphasis and spacing. A fast accent can be intentional. Automatically smoothing every discontinuity can destroy that intent; validating only large key poses can miss transfer damage. The solution is to define which motion features must survive and sample around them, rather than choosing a universal key density.

For an R6 punch, nominate anticipation exit, contact approach, contact, recoil and support transitions. Include a few interior samples in rapid intervals and examine a continuous preview at intended speed. For a camera, nominate overshoot, settle, a deliberate whip and the final hold. A torso that passes endpoint checks can still take a different path between them. A camera can arrive at the correct framing after revealing an unintended region during the transition.

Keep the source performance unchanged while testing export changes. If a denser bake fixes transfer, compare its size, editability and destination behavior before adopting it. An enormous bake can burden later editing without improving visible quality. Conversely, a smaller file is not a quality win when it loses the only readable contact accent. The relevant decision is a tradeoff measured against the authored motion contract.

## Acceptance and review limits

Acceptance should include both expected passes and expected failures. The integer-only check is intentionally insufficient here; the subframe pulse must fail the baseline transfer comparison. The dense control must preserve the declared samples and intended duration. No check claims that unsampled times are correct. The evidence consists of ten declared sample times per case, not every possible instant.

Three actual stills were visually inspected: baseline source half-frame, baseline destination half-frame and dense destination half-frame. The magenta block changes screen position in the baseline destination and returns to its source position in the dense control. These are diagnostic previews, not cinematic art approval. No continuous video, sound, Eclipse playback or Roblox runtime was reviewed.

## Claude task prompt

Choose motion witnesses from the animationâ€™s intended accents before optimizing keys or exporting. Include an interior-motion negative control that endpoint checks would miss. Preserve the source, measure the destination at declared times, and inspect a continuous preview when available. If denser sampling helps, report exactly which errors it reduced and which times remain untested. Never replace evidence of timing fidelity with a claim that more keys automatically mean better animation.
'''),
('EP32 Clip origins and declared time mappings', ['EP18 Camera world transforms and parent motion','EP27 Animation phase timing when playback speed changes','EP29 Matched roundtrips can conceal encoded time errors'], r'''
## A nonzero source origin was intentional

The background Blender fixture begins at source frame 11 and ends at 71. Export settings explicitly enable sliding animation to zero. Actual GLB time accessors begin at 0 seconds. For the 30-rate integer-base case, the final sampler time is 2 seconds. The destination comparison uses the declared mapping destination frame equals source frame minus 11. It does not search for an offset that makes the pictures agree.

The dense control multiplies source labels and rate by four: frame 44 corresponds to the same intended start, frame 284 to the same end. Its declared destination mapping subtracts 44. This preserves the physical duration while giving the exporter more integer sampling positions. The labels 11 and 44 are source timeline coordinates, not seconds and not engine animation identifiers.

The [glTF specificationâ€™s animation sampler section](https://github.com/KhronosGroup/glTF/blob/main/specification/2.0/Specification.adoc) defines time relative to the beginning of the animation. The installed operatorâ€™s slide option was read alongside frame range and sampling controls. The fileâ€™s actual minimum and maximum time values were decoded from binary accessors. This combination is stronger than assuming an exporterâ€™s first visible frame always means the same thing in every application.

## Original shot and ability adaptation

Write the origin as part of the animation handoff. A director may reserve frames before the action for staging, then export only a range. An animator may start at frame one; a destination can represent the same clip at time zero. Neither numbering convention is inherently wrong. The failure occurs when a camera, body action, effect and sound each use a different unstated origin.

For a shot containing a punch, make a small event table: source contact label, elapsed seconds from the selected clip origin, intended destination position and the evidence that identifies contact. Keep the event identity stable even if the source range moves. A label such as contact is meaningful; a bare value such as frame 27 is incomplete without its timebase and origin.

For gameplay, this table is a presentation handoff, not a replacement for authoritative combat timing. Do not move server damage because an export range changed. The gameâ€™s actual ability controller determines legal timing; the animation is aligned to that contract through a reviewed route. Preserve current M1 recovery and approved scoped exceptions. A visual adjustment must not quietly introduce new stun, knockdown or movement authority.

## Why best-fit alignment is a dangerous default

A validator that slides one result until its error is smallest can hide the very origin defect it was supposed to reveal. Such alignment can be useful as a secondary diagnostic: it suggests a possible offset. It cannot serve as the primary acceptance mapping unless that offset is part of the declared contract. Report both the unadjusted error and any diagnostic best-fit result with different labels.

The same warning applies to scale and root orientation. If the validator rotates, translates and rescales the destination to match automatically, an incorrect delivery root can disappear from the score. In this fixture the source has a nonidentity root and moving parent chain. The comparison uses world-space evaluated geometry after a declared export/import route, without a fitted spatial transform. That makes the root part of the tested contract.

## Practical failure cases and checks

Check the first sample, a clearly identifiable interior event and the final sample. A clip can contain leading hold frames and therefore appear correct at its endpoints while the action starts late. An importer may restore a stashed action, apply an NLA offset or use a different range. Inventory the active destination representation instead of relying on a timeline screenshot alone.

The present fixture exported one merged scene animation per file and imported it into a fresh scene. It did not test multiple takes, NLA strip blending, embedded event markers, root-motion extraction or Eclipse timelines. Those are separate routes with separate mapping needs. A successful single-clip test should not be promoted to an exporter-wide guarantee.

Acceptance requires explicit origins, independently decoded delivery times and a known destination evaluation mapping. When a mismatch occurs, preserve the source and record which boundary changed. Adjust one boundary at a time, rerun the same witness, and keep the failed receipt. This prevents an apparently successful retime from hiding a second compensating error.

## Claude task prompt

Before exporting a body action, effect or camera, state the selected source range, rate/base and origin. Identify contact and other critical events in elapsed seconds as well as source labels. Compare destination motion using the declared mapping before attempting any best-fit alignment. Preserve server timing and approved movement. If an offset is discovered, report it as evidence and justify the correction rather than silently shifting the result until it looks close.
'''),
('EP33 Evidence receipts and limits for destination animation', ['EP30 Baked constraint motion is not an editable rig transfer','EP31 Integer frame agreement misses subframe accents','EP11 Diagnostic traces with honest coverage'], r'''
## Executed evidence has a deliberately narrow claim

The session produced three source blend files, three GLB deliveries and three destination blend files in a disposable background Blender process. Each case includes a source and destination half-frame render and a JSON comparison. The accepted diagnostic run is v3; its twelve assertions include detection of known failures, not twelve approvals of animation quality. The earlier v2 result remains available with eleven of twelve expectations satisfied and the unexpected nonpulse subframe discrepancy exposed.

The [execution receipt](Tools/BlenderEvidence/session004-v3/results.json) records Blender 4.4.3, build 802179c51ccc, the exact executable, fixture hash, relevant installed source hashes, observed times and assertion details. Exported GLBs identify Khronos glTF Blender I/O 4.4.56 and have individual content hashes. This is evidence about a specific run. It cannot certify installed Eclipse behavior because Eclipse was never operated.

## Original comparison design

The fixture compares world-space evaluated vertex sets per named mesh using a symmetric nearest-point distance. This tolerates duplicated vertices introduced by representation changes while still exposing movement of the rigid geometry. A missing named mesh fails correspondence instead of being replaced by an arbitrary nearby object. The method is appropriate for these small rigid blocks and intentionally avoids pretending that source and destination vertex indices must remain identical.

That metric has important limits. It does not prove topology, UVs, materials, normals, skin weights, deformation quality or matching vertex identity. Symmetric shapes can also hide a rotation when their geometry occupies the same positions. A cube alone cannot establish an orientation convention for every axis. The animated hierarchy, asymmetric arrangement and off-center controls improve this fixture, but they do not eliminate every ambiguity. A later orientation-specific fixture should use an unmistakably asymmetric landmark and a separate basis-vector check.

The tolerance is expressed in scene units because this fixture did not establish a Roblox studs conversion. Calling the result a submillimeter error would invent a physical unit contract. A production handoff must document scale and then choose a tolerance relevant to the rig, camera and contact. A large distant effect and a close hand-to-prop interaction need different evidence even when both use rigid parts.

## Retaining failures is part of the method

The initial v1 attempt stopped after saving a source file during render setup. Its console exception was not retained, so the exact cause is not asserted. It has no completed comparison receipt and is not counted as a successful run. The setup was repaired by creating an evidence world only in the disposable scene. The v2 run then completed all cases but rejected the assumption that every nonpulse subframe would match tightly. Its script and results are retained so the change in expectations is inspectable.

The v3 revision does not lower the error tolerance until the baseline passes. It replaces an unsupported prediction with a specific contrast: baseline nonpulse subframe disagreement is present, while the denser control reduces it by more than one thousand times. The baseline remains visibly and numerically imperfect. This distinction matters when an agent writes tests after seeing a result: the revised assertion must describe an honest diagnostic outcome, not disguise a failed delivery as correct.

## Review and production gates

Three stills were actually viewed. They show the baseline magenta pulse displaced from its source position and the dense control matching the intended sampled position. The renders are Workbench diagnostics with a fixed orthographic evidence camera. They are not final lighting, an anime combat showcase or a useful aesthetic target. No continuous viewing, audio review, GPU benchmark or multiplayer check occurred.

A production acceptance packet should add the evidence missing for its claim. Artistic motion needs intended-speed playback, readable silhouette, support behavior and direction. Runtime transfer needs the real destination importer and rig conventions. Performance needs device captures and comparable scenarios. Network fidelity needs attacker and observer evidence. Keeping these gates separate lets a good mathematical test remain useful without being oversold.

For SMASH, preserve BZ1 Movement Pack 322, flying locomotion, Theme089/Inked Steel and rigid R6. The small witness is a diagnostic tool for transfer errors; it is not permission to replace an approved animation or remodel a body. E-RIDE is outside this campaign.

## Claude task prompt

Attach a receipt to every animation-transfer claim: exact source and delivery identities, application/build, exporter settings, time and coordinate contracts, evaluated samples, failed controls and review modes. Distinguish diagnostic success from asset approval. Keep failed artifacts when they explain a corrected assumption. State what was actually rendered, watched and tested, and route unverified artistic or runtime questions to the next bounded evidence task instead of claiming universal compatibility.
''')]

for title,related,body in studies:
    text=f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [smashbrain, engineering, blender, animation, evidence]\nreview_state: original-study-with-isolated-blender-execution\n---\n\n# {title}\n\n'+body.strip()+'\n\n'
    text+='Evidence: [Fixture guide](Tools/Blender%20interchange%20guide.md), [v3 results](Tools/BlenderEvidence/session004-v3/results.json), [source review receipt](Records/session004-sources.json).\n\n'
    text+='Related: '+', '.join(f'[{t}]({quote(t+".md")})' for t in related)+', [Batch index](INDEX.md).\n'
    (ROOT/(title+'.md')).write_text(text,encoding='utf-8')

guide='''---
title: "Disposable Blender interchange witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, blender, diagnostic]
review_state: executed-isolated-background-blender
---

# Disposable Blender interchange witness guide

The original [fixture](blender_interchange_witness.py) ran in a separate background Blender 4.4.3 process using factory startup and disabled automatic script execution. It did not connect to Studio, Eclipse or the interactive Blender document. It creates rigid blocks and helper empties, not a production R6 rig. Files are written only under the supplied new output folder; nonempty folders are rejected.

## Reproduction boundary

Use the verified Blender binary at `C:/Program Files/Blender Foundation/Blender 4.4/blender.exe` with `--background --factory-startup --disable-autoexec --python-exit-code 1 --python`, the fixture path, then `--` and a new absolute output directory. Do not open a production file or run it inside the live Blender connector. The fixture is specific to the installed operator properties and checks version 4.4.3. A different build requires a separate reviewed receipt rather than silently reusing these results.

The source range is 11â€“71. Root position and rotation are nonidentity and animated. A world-space Copy Location constraint separates authored channels from evaluated motion. A pulse occurs at 24.5 between equal integer-frame endpoints. Evaluated world vertices are compared at ten declared source labels: 11, 18, 24, 24.25, 24.5, 24.75, 25, 41, 55 and 71. Destination mapping subtracts the declared origin; no spatial or temporal best-fit alignment is applied.

Three cases use 30/base1, 30/base1.001, and a fourfold timeline at 120/base1. All use scene-mode sampled GLB export, step1, selected objects, baking, Y-up export and sliding to zero. The GLB reader decodes actual float time accessors. It is a bounded fixture reader, not a hardened importer for arbitrary third-party files.

## Results and interpretation

- [v3 execution receipt](BlenderEvidence/session004-v3/results.json): 12 assertions passed, including expected detection of timing and sampling discrepancies. This does not approve the baseline export.
- [Integer-rate comparison](BlenderEvidence/session004-v3/integer-rate-comparison.json): sampled integer geometry error approximately 1.019e-6 units, but half-frame pulse discrepancy approximately 1 unit.
- [Fractional-rate comparison](BlenderEvidence/session004-v3/fractional-rate-comparison.json): geometry still agrees at integer samples while encoded duration is 1.998001933 seconds versus native-helper 2.002 seconds.
- [Dense-timebase comparison](BlenderEvidence/session004-v3/dense-timebase-comparison.json): declared quarter samples agree to approximately 1.019e-6 units with the intended two-second duration.
- [v2 retained failure](BlenderEvidence/session004-v2/results.json) and [its exact script](BlenderEvidence/session004-v2/witness-source.py): the original nonpulse subframe equality expectation failed by approximately 0.01823 units. v3 reports that discrepancy and its reduction instead of changing the baseline tolerance.

The v1 attempt has only an incomplete saved source and no completed report. Its console exception was not retained; v2/v3 explicitly handle an absent world by creating a disposable world. It is not counted as a completed run. Source and destination blend files and six renders are retained for each completed run. Three v3 images were visually inspected, not all images or continuous animation.

## Actual visual review

[Baseline source half-frame](BlenderEvidence/session004-v3/integer-rate-source-half.png), [baseline destination half-frame](BlenderEvidence/session004-v3/integer-rate-destination-half.png), and [dense destination half-frame](BlenderEvidence/session004-v3/dense-timebase-destination-half.png) show the magenta pulseâ€™s position difference and recovery. No artistic approval, audio review, performance benchmark, Eclipse operation or Roblox parity claim follows from these stills.

Related: [Time boundary](../EP29%20Matched%20roundtrips%20can%20conceal%20encoded%20time%20errors.md), [Subframe witness](../EP31%20Integer%20frame%20agreement%20misses%20subframe%20accents.md), [Receipt limits](../EP33%20Evidence%20receipts%20and%20limits%20for%20destination%20animation.md), [Batch index](../INDEX.md).
'''
(ROOT/'Tools'/'Blender interchange guide.md').write_text(guide,encoding='utf-8')
print(json.dumps({'new_studies':len(studies),'titles':[s[0] for s in studies]}))
