"""Author this owned lane's original session006 studies and guide."""
from pathlib import Path
from urllib.parse import quote
import re

ROOT=Path(__file__).resolve().parent.parent
studies={
42:('Lossy cosmetic streams without stale visual resurrection', '''
## The narrow source contract

Roblox describes UnreliableRemoteEvent as unordered, unreliable communication suited to ephemeral or continuously changing data. Lost messages are not resent. Its documented payload ceiling is 1,000 bytes; some types are encoded and compressed, so a hand-count of source values does not establish transmitted size. These facts support a delivery choice, not a promise of lower latency for every scene. [Official class description](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent).

## Original SMASH adaptation

Consider a continuous energy aura whose brightness and aiming direction update while an approved ability is active. Its evolving presentation can tolerate missing intermediate values. Activation permission, hit adjudication, cooldown expenditure, cancellation ownership and any essential opponent telegraph need their own authoritative contract. Putting all of those into one unreliable message is not an optimization: it changes what the game can guarantee.

Use an already authorized activation identifier and generation. An unreliable update may change the current cosmetic sample only when that identifier is still active. It must not create a new activation because its sequence looks newer. Otherwise a delayed update can reopen a finished cutscene, restore an obsolete beam, or make a respawned character display a previous life's effects. This differs from merely comparing sequence numbers within one live stream.

For each active stream, retain the last accepted sequence, the current display sample and the termination state. Reject duplicates and older samples. Reject expired and implausibly future samples using a declared common clock domain. Only then advance the accepted sequence. An expired packet with sequence 100 must not suppress a fresh packet with sequence 9 when 8 was the last useful accepted sample. This is a policy for replaceable presentation, not a general rule for ordered gameplay transactions.

The accompanying Python receiver deliberately receives its generation at construction. A packet cannot change it. Closing the receiver is terminal. A new activation gets a new externally authorized receiver. This bounded model does not solve synchronization, authorization transport, registry cleanup, sequence rollover or client trust. In production, constrain the number of active stream records and remove them under the same activation owner that owns the effect. Do not add a second global registry with indefinite retention.

## Concrete delivery experiment

The executed synthetic sequence delivers samples 8, 6, expired 12, then fresh 9. Accepted presentation moves from value 80 to 90; it never regresses to 60 or jumps to 120. The discarded high sequence does not poison the next useful update. A missing sequence gap is legal. Separate tests prove that a packet from the next generation cannot authorize itself and that close prevents later resurrection.

To extend this into a real pilot, capture server sequence, authoritative generation, send clock, receive clock mapping, decision reason and displayed sample. Add controlled loss and reorder at the test harness, with the true arrival order retained. Compare essential information at the opponent view. A smoother attacker screenshot does not establish that the opponent received a readable charge warning. This session did not connect to a remote, measure serialization or simulate a real network.

## Optimization choices that preserve the scene

Prefer sending a compact state sample at an intentional cadence over sending every authoring key. Keep procedural interpolation local where it preserves the intended effect. Never silently compress away a discontinuity such as a direction reversal or phase transition; designate those as phase information and establish their delivery needs separately. Cap extrapolation duration. If updates stop, fade or hold according to the phase contract rather than inventing an indefinitely growing beam.

If current updates exceed the documented payload limit, first inspect redundant state, strings and unnecessary recipients. Do not split a single required atomic decision into unrelated unreliable fragments and assume they will reunite. Record the measured delivery size through a supported capture or leave it unknown. The offline model's scalar payload has no relationship to Roblox's wire encoding.

## Failure signatures and acceptance

Reject a candidate if old generations affect the new character, a terminated effect restarts, sequence rejection hides valid fresh data, or a clock-domain mismatch makes every packet appear expired. Acceptance requires stable terminal cleanup, bounded stream state, useful presentation under declared loss, and unchanged authoritative outcomes. Keep the same approved nonmesh effect design, locomotion and gameplay rules during the comparison.

## Claude task prompt

Inspect one existing continuously updated cosmetic effect. Identify which messages establish authority and which merely replace presentation. Propose the smallest receiver change that prevents stale updates without changing its authored look. Show a reordered and expired trace, an interrupted activation, a respawn and a next-generation packet. Name the clock mapping and unresolved transport evidence. Do not replace damage, cooldown or hit confirmation with an unreliable message, and do not claim a network speedup from this offline witness.
''',[43,24,17]),
43:('Cost admission before expensive combat work', '''
## Narrow primary evidence

Roblox's security guidance requires server validation of client context, types, structure and values. It explicitly treats NaN and infinity as invalid inputs for sensitive numeric operations. Its rate-limiting section presents a token bucket, explains burst capacity and refill, and calls for cleanup when players leave. Rate limiting complements validation; it does not establish permission. [Securing the client-server boundary](https://create.roblox.com/docs/scripting/security/client-server-boundary).

## Original production problem

A server remote receives an aiming request that may trigger a spatial query, target filtering and cosmetic fan-out. An average request looks inexpensive, but a burst from several players can overlap with other combat work. A limit measured only in messages treats a tiny cosmetic update and a large multi-target query as equal. Conversely, an overaggressive shared bucket may suppress the legitimate player's critical defensive request because their optional aura used the budget first.

Separate three concerns: structural rejection, gameplay permission and workload admission. A short fixed-shape message can pass structural checks while asking for an illegal ability. A legal request can still arrive faster than the server's allowed action rate. An admitted request can still fail range or line-of-sight validation. Each decision needs a distinct reason code. Do not report every rejection as cheating, and do not rely on client-provided cost.

Use a server-owned cost class selected from a bounded action identifier. A multi-target operation might consume more abstract units than a simple state query, but those weights are hypotheses until profiling identifies their actual cost distribution. Bound arrays and strings before traversing them. Reject unknown keys or unexpected nesting where the schema allows that. An application-level limiter cannot undo the transport parsing that already happened; it can prevent further expensive work.

## The executed bounded example

The offline bucket has capacity six and refills two abstract units per second. Two cost-three requests at time zero are accepted. A cost-one request immediately afterward is denied. At half a second, a cost-two request is still denied; at one second, that request can proceed. Denials do not create negative tokens or grant unbounded catch-up credit. A cost larger than total capacity remains impossible even after a long quiet period.

The tests reject a regressed clock and nonpositive or nonfinite costs before modifying budget state. Two independent players have separate buckets, so spending one player's capacity does not accidentally consume the other's. This last check proves isolation in the model, not fairness in a real scheduler. The witness does not implement player lookup, authorization, distributed rate limits, engine remotes or actual CPU measurements.

## Admission and fairness are different decisions

Per-player budgets stop one caller from taking unlimited work, but many legal callers can still saturate the server. A global ceiling can protect the process while unfairly favoring whichever callback arrives first. For a production pilot, distinguish gameplay-critical validation from optional presentation fan-out. Reserve a bounded service share for essential requests or defer optional work under an explicit policy. Do not silently delay a parry until its useful window has passed.

Queueing requires an age limit and cancellation ownership. If the action is no longer legal when its turn arrives, discard it rather than executing an obsolete attack. Return only the feedback needed for a legitimate user to understand the result; avoid flooding every rejected packet with a large response. Keep aggregate reject counts by reason and bounded per-activation traces for diagnosis. This is operational guidance, not permission to add a new queue to the live game during research.

## Profiling and acceptance plan

First measure the current validation stages with representative action mix, player counts and repeated bursts. Attribute work to parsing, schema checks, spatial queries, state updates and presentation dispatch. Report callback duration and total work separately from rendered frame pacing. Choose candidate weights from that evidence, then compare the same workload and gameplay outcomes. A lower admitted-request count alone is not success.

Acceptance requires unchanged legal action timing inside the supported operating envelope, predictable overload behavior, no cross-player budget leakage, bounded retained records, and clear rejection reasons. Keep current M1 recovery and scoped control exceptions intact. The limiter must not become an accidental balance patch that slows approved combinations or changes BZ1 movement.

## Claude task prompt

Map one current server action from remote entry through expensive work. Identify the earliest cheap rejection, the authority checks and the work that can be optional. Draft a server-owned cost policy and a repeatable burst fixture. Test a valid action after a spam burst, many legitimate players, a player leaving, NaN, clock regression and expired queued work. Record fairness and gameplay consequences. Describe costs as abstract estimates until a real profiler capture supports the weights.
''',[42,45,1]),
44:('Swept contacts and the initial overlap blind spot', '''
## Primary API boundary

WorldRoot.Spherecast returns a first collision along a spherical sweep. Its description explicitly excludes parts that initially intersect the shape. Direction magnitude is the travel distance, and invalid radius or direction inputs can raise errors. A missing result therefore does not mean the starting volume was empty. [Spherecast reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot#Spherecast).

## Original SMASH failure case

A fast punch proxy begins near an opponent's torso. The visual arm then moves through the body between two sampled poses. Checking only the end pose can miss the contact entirely. Replacing that check with one sweep improves a particular blind spot, but it introduces a false assumption if the fist already intersects at the beginning: the sweep method's documented initial-overlap exclusion remains.

Treat start occupancy and travel contact as separate questions. At the authoritative attack phase, establish the permitted target set and determine whether the starting proxy is already overlapping an eligible target. Then evaluate travel under the chosen approximation. Merge the evidence using the ability's existing hit identity so the same target is not damaged twice merely because both queries found it. A start overlap may be legal contact, an invalid spawn configuration, or an ignored self-intersection; that decision belongs in the ability contract.

The physical R6 arm remains a rigid block. A collision proxy is an explicit gameplay approximation, not a new elbow or invisible animation correction. If the animation looks wrong, do not enlarge the proxy until the outcome happens to match. Keep the authored shoulder arc, root motion and approved timings available in the capture, and explain how the proxy follows them.

## Executed ideal-geometry witness

The new Python artifact models two spheres translating linearly during one normalized interval. It solves their relative-motion contact and separately classifies initial overlap or touch. A sphere moving from minus five to plus five past a stationary sphere has first contact at normalized time 0.4 when the combined radius is one. Both endpoint-only checks miss. When the target moves from plus five to minus five, relative motion changes first contact to 0.45. These are actual executed model results, not Roblox solver results.

Other tests cover tangent contact, a nearby miss, equal velocities with constant separation, common-coordinate translation and invalid radius input. The translation check prevents accidental dependence on the world origin. The equal-velocity case prevents a false sweep from one body's motion alone. These are useful counterexamples because an endpoint-only or stationary-target shortcut would pass many ordinary clips while failing them.

## Where the model stops

One engine query observes a world state; this study does not claim it reconstructs every other object's movement throughout the interval. The mathematical witness knows both bodies' start and end positions. Obtaining trustworthy historical positions, deciding latency tolerance and handling discontinuous teleports are separate production problems. Never treat a client-reported endpoint as authoritative history merely because it fits the equation.

A rotating arm does not trace a straight line between all its surface points. A sphere following the hand can approximate a bounded arc, but a very large interval can cut across space the authored strike never occupied. Subdivision may improve the approximation while increasing queries. Choose an error tolerance related to proxy radius and curvature, then verify the intended contact opportunity. Do not assume a universal number of subdivisions makes every move correct.

## Optimization experiment

Capture sample interval, start overlap outcome, sweep result, candidate identity, deduplication decision and target state. Compare a baseline with a bounded adaptive subdivision policy on the same synthetic or recorded motion. Report query counts as counts, not milliseconds. Later, a Studio profiler can establish cost on the actual scene. The offline witness neither calls WorldRoot nor measures broad-phase complexity.

Acceptance requires no missed declared crossing in the fixture set, no duplicate damage, no self-hit from an omitted filter, and no hit attributed to an expired activation. Include high speed, a target crossing the path, a starting intersection, a teleport, a wall and a stationary hold. Keep the current approved hit and control rules unchanged; this is a detector investigation rather than a balance change.

## Claude task prompt

For one existing contact move, show the actual proxy, authoritative sampling interval and target history available. Separate initial occupancy from travel. Reproduce the endpoint-only miss before proposing a sweep. Bound approximation error for curved motion and list unsupported cases. Preserve the rigid R6 performance and intended hit window. Report the exact engine tests still required instead of claiming that the algebra proves production hit detection.
''',[45,5,26]),
45:('Spatial candidate limits without invisible missed targets', '''
## Narrow source evidence

Roblox distinguishes bounding-box overlap queries from GetPartsInPart's occupied-volume check. A bounds result is a candidate, not necessarily a geometric contact. OverlapParams.MaxParts limits returned parts; zero means no limit. Current documentation also distinguishes IncludeInstances=nil from an empty inclusion list, gives exclusions precedence, and describes collision-group and CanQuery/CanCollide filtering. [WorldRoot](https://create.roblox.com/docs/reference/engine/classes/WorldRoot), [OverlapParams](https://create.roblox.com/docs/reference/engine/datatypes/OverlapParams).

## Original failure scenario

An area ability requests up to twenty overlapping parts, then removes scenery and deduplicates the remaining parts into characters. A dense decorative object contributes many candidate parts. The target the player expects to hit never reaches the post-filter stage. The profiler shows fewer returned entries, but the apparent optimization has made gameplay depend on decoration density.

This is not solved by sorting the truncated list afterward. Sorting cannot recover a candidate that was never returned. Nor should the implementation assume the returned order is nearest-first unless its chosen API explicitly guarantees that ordering. Establish the eligible population before limiting the result where the supported filter contract permits it. If the ability means the nearest three characters, query or maintain a suitable character candidate set, deduplicate it, evaluate the relevant distance and visibility rules, then apply the character-level selection.

One character can have multiple eligible parts. Therefore a part count is not a target count. Record both. A fifteen-part result containing one character and a three-part result containing three characters have very different gameplay meaning. Retain the link between a query result and the authoritative character identity instead of assuming the first ancestor named Model is the combat actor.

## A falsifiable fixture design

Construct a disposable query scene with one legal target, a hollow decorative shell whose bounds overlap the attack, several irrelevant colliders, an excluded attacker and a target with multiple body parts. Keep two captures: the broad candidate set and the final eligible actor set. Vary only the decorative density, then vary the MaxParts policy. A valid optimization must preserve the selected legal actors under the declared ability rules.

This session did not execute that scene in Studio. The fixture is an actionable future test, not a measured result. The offline contact witness in EP44 provides a distinct ideal-geometry counterexample; it does not emulate Roblox's broad phase, filtering or ordering. Keeping those evidence boundaries separate prevents a passing Python test from falsely approving an engine query configuration.

## Reusable filters without shared mutation races

Current docs allow reusable OverlapParams objects. Reuse can avoid repeated construction, but a mutable object shared between independent ability jobs needs clear ownership. If one job changes an exclusion list while another expects its own filter, a later query can silently use the wrong population. Prefer a stable per-policy configuration or a scoped owner that prepares all fields before the synchronous query. Do not make one global mutable filter a hidden communication channel between abilities.

The modern inclusion fields are a source-discovered option, not proof that every installed Studio/runtime build supports them. Inspect the actual target build before a migration. Document the existing compatible route when necessary. Do not mix new and legacy filter semantics without a deliberate test that establishes which fields govern the result. The empty-list versus nil distinction deserves a specific case because a refactor that replaces missing data with an empty array can change inclusion from everything to nothing.

## Cost and correctness measurements

Measure query count, candidate part count, unique actor count, narrow-phase work and final selected actor count. Keep category definitions identical between baseline and candidate. A smaller candidate list is a useful intermediate observation, but only real timing captures can establish the cost improvement. A lower total duration obtained by omitting legal targets fails the quality contract.

For a bounded attack, compare a broad query followed by meaningful filtering against a more precise query under realistic scene density. Keep the same geometry, eligible actors, attack path and authoritative frame. Do not enable brute-force diagnostic settings as a production optimization. If the intended target population is naturally small, an explicit actor registry might simplify completeness, but its lifecycle and streaming assumptions must then be tested rather than hidden.

## Claude task prompt

Inspect one area ability's full selection path. State whether limits apply to parts, actors or selected hits. Show where filtering and deduplication occur. Prepare a decoration-density negative control, an empty inclusion list case, a multi-part actor and an excluded self. Report completeness before performance. Keep a proposed filter migration separate from gameplay tuning and verify its target-build compatibility in an isolated scene before any live change.
''',[44,43,9]),
46:('Mass-aware impulses and authority without accidental spin', '''
## Narrow primary anchors

BasePart.ApplyImpulse applies at assembly center of mass; ApplyImpulseAtPosition uses a world position and can introduce rotation when off center. AssemblyMass includes assembly contributions under documented massless rules and is infinite for an assembly containing an anchored part. Ownership affects where impulses can take effect. Roblox also warns that client-owned physics cannot be trusted as authoritative verification. [BasePart](https://create.roblox.com/docs/reference/engine/classes/BasePart), [Network ownership](https://create.roblox.com/docs/physics/network-ownership).

## Original SMASH decision

Suppose an approved knockback should add the same linear velocity change to two otherwise different physical assemblies. Applying the same impulse to both does not express that goal: impulse divided by mass determines the ideal linear velocity change. Conversely, if the intention is a fixed physical impulse, equal velocity is not the correct acceptance criterion. Write the desired contract first. Do not switch between those goals because one clip looks more dramatic.

For the velocity-change goal, the ideal proposal is impulse equals current finite assembly mass multiplied by desired delta velocity. Validate mass and target state before computing it. An anchored assembly does not fit the finite dynamic-body model. A stale mass cached before a rig or constraint change may no longer represent the same assembly. This study does not authorize changing the current game's knockdown, carry, movement or gravity policies.

Separate contact position from the desired physical response. A visually appealing spark can occur at a shoulder while the approved physical push is intentionally applied through center of mass. If the design wants a spin, an off-center impulse is one possible input, but its angular response depends on the body's inertia and constraints. Do not claim a fixed angular speed from lever arm alone.

## Executed vector witness

The offline artifact computes ideal delta velocity and delta angular momentum. With mass two and impulse (0,10,0), delta velocity is (0,5,0). Doubling mass halves that change. Applying the same impulse one unit along the positive x axis from center gives angular momentum change (0,0,10), while the linear change stays the same. A centered application has zero angular momentum change in this model.

Tests also translate the entire setup by one hundred units and preserve the torque result. This catches the mistake of crossing the impulse with the absolute world contact position instead of the offset from center. The artifact intentionally does not compute angular velocity because it has no inertia tensor. It rejects nonfinite, nonpositive and outside-domain masses rather than returning misleading infinite results. These calculations were actually executed, but no engine assembly, Humanoid or collision solver was involved.

## Ownership and the jitter trap

A correct impulse vector can still appear wrong if two owners or controllers repeatedly correct the result. Inspect who owns the assembly, which code writes its velocity, and whether an animation/root controller separately moves the body. A server-authoritative hit decision does not automatically imply that forcing every physical object to server ownership is the best presentation choice. The source explicitly identifies responsiveness tradeoffs. Measure the actual operation under the existing architecture before proposing a change.

Do not accept a client Touched event or a client-owned body's reported trajectory as sufficient proof of a hit. Keep eligibility and hit identity under the authoritative combat contract. Cosmetic motion may follow approved server decisions with a different presentation strategy, but it must not alter cooldown, damage or target selection. This boundary is particularly important when a powerful cinematic move temporarily controls the camera and makes physical disagreement hard for the attacker to notice.

## Falsifiable engine pilot

On an authorized isolated duplicate, capture assembly identity, mass, center of mass, initial velocity, impulse vector, application position, ownership state and subsequent motion. Test centered and offset input, two masses, an anchored case, an interrupted ability and an existing velocity writer. Compare attacker, victim and bystander views. The relevant acceptance is the declared response and absence of conflicting corrections, not a single attractive camera angle.

Report timing separately from physical correctness. Fewer physics objects or different ownership can reduce some work while changing fairness or jitter. A candidate must retain the same approved control window and contact opportunity. Avoid global gravity edits or locomotion rewrites as a shortcut to tuning one impulse. Those changes reach far beyond the isolated ability and conflict with preserved project behavior.

## Claude task prompt

For one approved physical response, state whether its target is impulse, velocity change, displacement or cinematic presentation. Inspect current assembly and ownership before selecting an API. Derive the centered case and an offset negative control, retaining world-space units. Explain why angular momentum is not angular speed. Propose only a bounded isolated verification and identify all live behavior that must remain unchanged.
''',[44,5,6]),
47:('Bounded catch-up with explicit time debt and replay effects', '''
## Primary timing boundary

RunService.PreSimulation and PostSimulation describe a simulation delta that can differ from actual time between frames. The current BindToSimulation documentation requires Workspace.UseFixedSimulation and describes callbacks during client resimulation, with synchronized-access restrictions. These are explicit preconditions, not evidence that this game has enabled the model. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService).

## Original problem to isolate

A custom effect or gameplay subsystem accumulates elapsed time and performs fixed-size updates. After a long frame, it runs many updates at once. The extra work can extend the next frame, which produces more accumulated work. A developer caps the input delta to make the spike disappear. The graph improves, but part of the elapsed time is silently erased, potentially delaying an expiry, slowing a projectile or shifting the moment an opponent can act.

Choose the time policy explicitly. A subsystem can retain debt and catch up under a work cap, discard time under a documented presentation rule, jump to an analytically evaluated current state, or stop an obsolete effect. Those choices are not equivalent. An authoritative ability timer and a decorative drifting particle should not automatically share the same overload policy merely because both update every frame.

The new witness uses a fixed step and a maximum number of callbacks per advance. Unprocessed time remains debt. It records total received time, processed time, remaining debt and explicit discarded time. The accounting invariant is received equals processed plus debt plus discarded, within numerical tolerance. This does not demand that every subsystem simulate every old cosmetic frame; it demands that any omission be named and attributable.

## Actual synthetic outcome

With a step of 0.01 seconds, maximum four steps and an elapsed input of 0.25 seconds, the model performs four callbacks and retains 0.21 seconds. Six zero-elapsed advances can drain that debt with callback counts four, four, four, four, four and one. A separate test explicitly discards the debt and still balances the ledger. A naive clamp to 0.04 seconds would have erased the other 0.21 seconds without a record.

The fixture also rejects negative or nonfinite elapsed input and unreasonable values outside its declared domain before changing its ledger. The model is bounded to avoid presenting floating-point overflow as a scheduling result. It does not step Roblox physics, impose an engine frequency or measure a device. Its callback counts are evidence about the original accumulator only.

## Quality-preserving alternatives

For a purely cosmetic fade, evaluating opacity from a trusted activation start time can be better than replaying every missed incremental subtraction. For a collision-bearing trajectory, jumping directly to the endpoint can miss an encounter; combine the chosen time policy with a declared swept-contact approximation and an authoritative state check. For an expired impact flash, catching up historical emission can be worse than discarding it because it shows a hit that is no longer occurring.

Retained debt also has a cost. If the arrival rate permanently exceeds processing capacity, bounded work per callback alone does not stabilize the system. Record debt age and growth, then choose a separate overload action. Do not celebrate a low callback duration while the visual state falls seconds behind. Acceptance includes bounded latency to the useful phase, not merely bounded iteration count.

## Replay and presentation side effects

The documented resimulation behavior creates another distinction: pure state update versus one-time visible side effect. If a simulated step can be replayed, blindly emitting a burst or playing a sound on every invocation can duplicate presentation. A future implementation needs a defined event identity and reconciliation policy. Store simulation output separately from presentation consumption, and ensure a rollback can correct pending presentation without reopening an obsolete activation.

Do not retrofit the fixed-simulation API into the live project solely because the documentation exists. Establish current availability, synchronization rules and controller compatibility in an isolated pilot. The preserved BZ1 movement and flying controls are not a convenient test bed for an unreviewed architecture migration. Existing authoring timing should remain the reference for the new capture.

## Acceptance and Claude task prompt

Choose one overloaded subsystem and identify its actual clock source, authority role and useful lifetime. Build a trace with an ordinary frame, a large gap, repeated overload and interruption. Report received, processed, debt and discarded time alongside phase correctness. Compare bounded catch-up, analytic evaluation and explicit expiry without inventing engine guarantees. If using a replay-capable API, show that repeated simulation does not duplicate sound, VFX or damage. Keep measured callback work separate from displayed frame pacing and do not claim a speedup until the actual target environment has been profiled.
''',[21,24,44])
}

def link(number):
    path=next(ROOT.glob(f'EP{number:02d} *.md'))
    return f'[{path.stem}]({quote(path.name)})'

for number,(name,content,related) in studies.items():
    title=f'EP{number:02d} {name}'
    body=f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [smashbrain, engineering, performance, session006]\nreview_state: primary-source-synthesis-with-bounded-offline-models\n---\n\n# {title}\n\n'+content.strip()+'\n\nRelated: PLACEHOLDER\n'
    (ROOT/(title+'.md')).write_text(body,encoding='utf-8')
for number,(_,_,related) in studies.items():
    path=next(ROOT.glob(f'EP{number:02d} *.md'))
    body=path.read_text(encoding='utf-8').replace('PLACEHOLDER',', '.join([*(link(n) for n in related),'[Delivery and contact witness guide](Tools/Delivery%20and%20contact%20witness%20guide.md)','[INDEX](INDEX.md)']))
    path.write_text(body,encoding='utf-8')

guide='''---
title: "Delivery and contact witness guide"
date: 2026-10-25
tags: [smashbrain, engineering, synthetic-evidence, session006]
review_state: executed-offline-python
---

# Delivery and contact witness guide

This is an original standard-library Python diagnostic with six deliberately bounded models: replaceable cosmetic delivery, abstract cost admission, ideal translating-sphere contact, candidate-selection completeness, impulse vector relationships and time-debt accounting. The candidate model uses an explicit synthetic input order and asserts nothing about WorldRoot result ordering. It does not call Roblox, create sockets, operate a plugin, run a renderer or benchmark a device. Its results are counterexamples and invariants, not approval of production combat code.

Run from this Tools folder with the existing Python interpreter:

```text
python -B -m unittest test_delivery_contact_witness -v
python -B delivery_contact_witness.py
```

The [implementation](delivery_contact_witness.py) and [tests](test_delivery_contact_witness.py) are original. The [execution record](../Records/session006-diagnostic.json), [test output](../Records/session006-test-output.txt) and [witness JSON](../Records/session006-witness.json) identify actual executed files by SHA-256. Re-execution does not authenticate an external capture; there is no input capture here.

## Twenty-eight distinct test cases

Six delivery cases examine reorder/duplicates, expired high sequences, unauthorized generation changes, terminal close, future/nonfinite samples and legal sequence gaps. Four admission cases examine burst/refill, impossible oversized cost, regressed/invalid inputs and per-player budget isolation. Eight contact cases exercise an endpoint-only negative control, moving targets, initial overlap, tangency/near miss, equal velocity, coordinate translation, invalid geometry and a fixed-seed 500-case closest-approach oracle. The seeded cases count as one test method. Three candidate cases test a decoration-density early-cap negative control, actor deduplication/selection and invalid or inconsistent distance data. Three impulse cases exercise mass scaling, offset angular momentum and translated origins/invalid mass. Four time-ledger cases exercise bounded work, debt draining, explicit discard and invalid elapsed input.

The receiver assumes the caller already established a trusted common clock and an authorized generation. It cannot synchronize clocks or validate a real packet. The bucket's cost is a server-selected abstract quantity, not CPU time or network bytes. The sphere model assumes linear translation and spherical shapes with bounded coordinates, without rotation, acceleration, mesh geometry or collision filters. The impulse model returns angular momentum change, never angular velocity. The step ledger is a custom synthetic scheduler, not an engine stepping API.

## Useful expected evidence

The endpoint-only control misses a crossing that the ideal sweep finds at normalized time 0.4. Opposite target motion changes the contact time to 0.45. Initial overlap has its own classification. An expired high sequence does not poison a fresh lower sequence, and a packet cannot reopen a closed activation. A 0.25-second arrival with four 0.01-second steps retains 0.21 seconds of debt; explicit discard remains visible in the conservation ledger.

These cases do not answer how much real server or client work a proposed change saves. A later isolated engine pilot must inspect current APIs, actual ownership and filters, and preserve intended gameplay and visual timing. Do not copy Python into Luau without a separately reviewed port and environment-specific tests.

Related: LINK42, LINK44, LINK47, [INDEX](../INDEX.md)
'''
for n in (42,44,47):
    p=next(ROOT.glob(f'EP{n} *.md'))
    guide=guide.replace(f'LINK{n}',f'[{p.stem}](../{quote(p.name)})')
(ROOT/'Tools'/'Delivery and contact witness guide.md').write_text(guide,encoding='utf-8')

gaps=ROOT/'FUTURE GAPS.md'
text=gaps.read_text(encoding='utf-8')
insert='''31. **Actual cosmetic transport:** verify clock mapping, lifecycle authorization, sequence handling, loss and payload size in an isolated two-view capture. The new receiver is synthetic and does not serialize Roblox packets.
32. **Workload admission and fairness:** profile real validation/query/fan-out costs, then verify legal actions survive other players' bursts and optional-effect overload. Abstract cost weights are not timings.
33. **Engine spatial completeness:** test starting overlap, curved strikes, moving targets, decoration density, target deduplication and filter compatibility. Python spheres do not emulate WorldRoot queries.
34. **Physical response and ownership:** capture assembly mass/center/ownership and competing writers on an isolated duplicate before changing an approved impulse. No live physical response was tested.
35. **Overload time policy:** record actual received/processed/debt/discarded time and phase usefulness; validate replay-side-effect identity only if the current architecture uses replay-capable simulation.

'''
if '31. **Actual cosmetic transport:**' not in text:
    text=text.replace('Every future performance claim',insert+'Every future performance claim')
    gaps.write_text(text,encoding='utf-8')
print('Wrote EP42–47, witness guide and focused future gaps.')
