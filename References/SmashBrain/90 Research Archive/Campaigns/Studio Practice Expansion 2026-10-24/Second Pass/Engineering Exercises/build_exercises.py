from pathlib import Path
import json,re,hashlib,datetime
from urllib.parse import quote,unquote
ROOT=Path(__file__).parent
notes=[]
def add(slug,title,sources,body):
    notes.append(dict(slug=slug,title=title,sources=sources,body=body.strip()))

add('01 Two abilities spending the same resource','Two abilities spending the same resource',['luau-unions'],r'''
## Primary evidence and exercise boundary

Luau's union-type documentation describes tagged records that can distinguish successful and failed results. This supplies a language mechanism for explicit outcomes; it does not supply transactional gameplay semantics. [Luau union and intersection types](https://luau.org/types/unions-and-intersections/). The scenario, algorithm, and tests below are original proposed SMASH work. The pseudocode is illustrative and has not been run in Studio.

## The production failure

A player has exactly enough meter for one move. Two eligible requests arrive close together. Both read the same available amount, both begin preparing assets, and both later spend the meter. The obvious symptom is negative meter, but simply clamping it to zero hides the fact that two moves were admitted. A second variant charges once, cancels twice, and refunds twice. A third variant refunds a move after its damaging consequence already committed.

This exercise extends broad ability-state guidance by making the resource reservation itself a reviewable object. Work with an isolated synthetic resource, not a real player's currency or progression. Define the cost snapshot, reservation identity, action identity, and transition table before implementing helpers. A reservation can be pending, committed, or released. Repeated release of the same identity must be harmless; a new action must not inherit a previous reservation.

## Proposed implementation reasoning

Keep the eligibility check and reservation creation in one non-yielding authoritative section. Availability is balance minus pending reservations. The resource amount and cost must be finite and within the authored domain. Resolve the cost from the accepted move definition rather than from client data. After reservation, asynchronous presentation preparation may continue, but it cannot acquire a second reservation by retrying the same admitted action.

That boundary must have one actual state owner. Non-yielding code in separate Actors is not a universal cross-worker transaction. Route contested reservations through the same serial owner, or prove a different coordination contract explicitly. Include a fresh legitimate request after each rejected duplicate so an overbroad lock cannot masquerade as correct conservation.

```lua
-- Illustrative policy pseudocode; omitted helpers are not Roblox APIs.
local held = ledger:reserve(actionId, costVersion, cost)
if held.kind == "denied" then return held end
-- Any yielding preparation happens after the reservation exists.
if not actionStillValid(actionId) then
    ledger:release(actionId, "cancelled-before-commit")
    return
end
ledger:commit(actionId) -- duplicate commit returns the prior outcome
```

Decide exactly what commitment means for the move. A cast may consume its cost at admission even if it misses, while another action may reserve until a charge threshold. These are design choices, not universal refund rules. Encode the permitted transitions so cancellation after commitment cannot accidentally return the full cost. Partial refunds, if approved, need their own explicit operation identity and bounded amount.

## Adversarial timeline

Start with ten synthetic units and two requests costing seven. Pause request A after reservation, admit B, then resume A. The expected result is one reservation and one denial, with no negative availability. Next, cancel A twice before commitment: balance returns to ten once. Repeat after commitment: the authored refund policy applies once, not whatever the cleanup function happens to do.

Inject a definition update between reservation and commitment. The reserved action retains its accepted cost version unless the design explicitly cancels it. A newly admitted action may use the new version. This prevents one action from reserving a cheap cost and committing an unrelated expensive definition. Replace the actor before preparation finishes and verify that the old reservation resolves without granting the replacement actor a free move.

## Evidence and acceptance

Capture a compact ledger with initial balance, reservation transitions, final balance, and rejected reasons. Assert conservation: starting resources plus authorized grants minus committed costs plus authorized refunds equals final resources. Pending reservations must also reconcile with availability. A pass must include the denied request receiving a clear terminal outcome rather than remaining stuck in preparation.

Do not use successful visual playback as proof of a correct ledger. Conversely, a correct ledger does not prove the animation's anticipation or contact is good. Preserve current BZ1-based locomotion, unchanged flying characters, and the current scoped control rules throughout any later integration. This research changes none of them.

## Claude task prompt

“Inspect the current meter owner and demonstrate the two-request race with an isolated ledger fixture. Propose one non-yielding reservation boundary, one explicit refund policy, and a conservation assertion. Show the result for duplicate cancel, late completion, and definition change. Keep unrelated ability timing unchanged and label all unexecuted checks.”

Related: [Same-step arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Typed move compiler](04%20Compiling%20move%20definitions%20before%20play.md) · [Index](INDEX.md).
''')

add('02 Same-step interrupt arbitration','Same-step interrupt arbitration',['runservice'],r'''
## Primary evidence and exercise boundary

Roblox's RunService reference distinguishes callbacks before and after physics simulation. That ordering is relevant when a game reads and changes state around a step, but it does not define SMASH's combat-priority policy. [RunService reference](https://create.roblox.com/docs/reference/engine/classes/RunService). Relevant simulation-event descriptions were read. This is an original arbitration exercise; no live combat timing was changed.

## The production failure

On one update, a fighter receives a hit, releases a charged ability, and reaches a recovery boundary. If three independent callbacks mutate state immediately, whichever callback runs first may decide the outcome accidentally. Reordering scripts can then change whether the player attacks, becomes interrupted, or regains control. A “fix” that adds a short wait simply relocates the race and can make animation feel twitchier.

Create a pure policy exercise that gathers candidate events for one authoritative decision boundary, evaluates them against a snapshot, and commits the selected outcome. Do not assume every event in the same rendered frame is simultaneous in gameplay. Preserve event sequence and the chosen simulation boundary. The exercise asks which order the game intends, not which order a particular machine happened to execute callbacks.

## Proposed policy table

List event categories, eligibility, priority, tie handling, and whether their effects can coexist. Death and actor replacement usually require different cleanup than a recoverable interrupt. A legal parry may invalidate an incoming consequence under the current approved design, but this note does not invent a wider parry window. Current M1, parry, X/C/V, and finisher rules must be read from the active contract rather than inferred from older blanket restrictions.

Use a stable sequence for genuine ties. Avoid selecting the winner by dictionary traversal or by a particle callback. Keep presentation events downstream of the committed decision. If a release loses arbitration, the local presentation needs a cancellation or continuation policy appropriate to that outcome; it should not finish a full attack while the server has already rejected the action.

```lua
-- Illustrative pseudocode, not a production scheduler.
local decision = resolveBoundary(snapshot, orderedCandidates, rulesVersion)
assert(decision.actorGeneration == snapshot.actorGeneration)
commitDecision(decision)
publishPresentationOutcomes(decision)
```

The important property is that `resolveBoundary` does not yield, query changing global state halfway through, or mutate the world while evaluating alternatives. External facts needed by the policy should be supplied deliberately. A spatial query and a later health check can represent different moments; document that distinction rather than calling the whole operation atomic.

## Adversarial cases

Permute callback arrival order while preserving the same declared event order and verify the decision remains the same. Then intentionally change the declared order and confirm the appropriate cases change. This guards against a test that always returns one answer regardless of input. Include release exactly on recovery, interrupt just before commitment, death after commitment, and replacement between collection and commit.

Add two attackers alternating legal hit attempts. Verify that the current recovery and control-return policy still prevents an unintended permanent lock. Do not extend control denial to make the exercise simpler. Include a rejected duplicate event, because duplicate delivery must not raise an event's priority by appearing twice in the candidate list.

## Expected behavior and evidence

The output should identify the winning transition, suppressed transitions with reasons, committed consequences, and presentation outcomes. A concise trace must explain why the player could or could not act at the boundary. Record the rules version and actor generation. A visual clip is useful for the resulting readability, but the arbitration trace establishes the policy decision.

An acceptance failure includes a different result after harmless callback registration order changes, multiple mutually exclusive terminal states, or a recovery event that restores input after the actor has already been replaced. A remaining uncertainty is how the pure policy integrates with the actual engine scheduling mode; that requires a later isolated Studio test.

## Claude task prompt

“Create the smallest arbitration table for this specific conflict, preserving current combat permissions. Show three event timelines and the expected winner before modifying code. Prove that dictionary order and duplicate callbacks cannot choose the result. Explain the losing action's animation exit and resource release separately.”

Related: [Resource reservation](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Input epochs](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).
''')

add('03 Charge release across round boundaries','Charge release across round boundaries',['unreliable'],r'''
## Primary evidence and exercise boundary

Roblox documents UnreliableRemoteEvent as unordered and unreliable, intended for ephemeral or continuously changing information. This makes it unsuitable as the sole record of a required charge-release transition. [UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent). The description was read in the official Markdown reference. The protocol below is original, illustrative, and untested.

## The production failure

A player holds an ability while a round ends. The next round starts, or the character respawns, before the release message arrives. A handler keyed only by player identity interprets that old release as belonging to the new character. Another implementation forgets a lost release and charges forever. A third queues the release behind a menu and unexpectedly attacks when the menu closes.

Give each input lifecycle a scope: connection session, round epoch, actor generation, action identity, and input sequence. Not every field needs to be sent verbatim if the server can derive it, but the server's internal record must distinguish them. The request to start a charge establishes a specific charge instance. Updates and release refer to that instance rather than to “whatever is currently charging.”

## Proposed lifecycle

Model idle, charging, committed, cancelled, and expired outcomes. The server determines the allowed maximum duration and resource rules. Client hold updates can improve presentation, but they do not extend the authoritative maximum indefinitely. A release for an unknown or terminal charge returns a bounded result; it does not create a new charge implicitly.

Bind the charge to the authenticated sender at admission and check that ownership before accepting later messages. A guessed charge identifier must not let another player release someone else's action. The abbreviated guard below demonstrates epoch checks only; it is not a complete network validation layer.

```lua
-- Illustrative protocol guard; validation helpers are project-specific.
if request.roundEpoch ~= currentRoundEpoch then return "old-round" end
local charge = charges[request.chargeId]
if not charge or charge.actorGeneration ~= currentActorGeneration then
    return "stale-charge"
end
return resolveRelease(charge, serverNow, acceptedDefinition)
```

Choose what happens on focus loss, device disconnection, menu entry, and actor replacement. These are not all equivalent to a deliberate release. A cancellation may be safer than firing an attack the player no longer intends, but the choice belongs in the action contract. Keep an explicit client presentation exit so an expired charge does not leave a glowing pose or looped sound behind.

## Adversarial exercise

Use a synthetic sequence with start in round seven, round transition to eight, new actor creation, then old release. Expected behavior: the new actor does not attack and the old charge reaches a terminal state exactly once. Repeat with release duplicated, release arriving before its start is admitted, and start rejected for insufficient resources. The presentation must not display a confirmed charge for a denied start.

Simulate the disappearance of optional hold updates. The server still reaches its authored expiration or maximum-charge policy. Then simulate delayed confirmation and ensure the local charge object is reconciled rather than replaced by a second loop. Test that a fresh valid charge immediately after the stale release still succeeds; globally disabling input is not a meaningful safety pass.

## Expected behavior and quality implications

Record the entire lifecycle with start identity, epoch, accepted definition, terminal reason, and the time control returned. The animation should transition from the actual outcome, not merely from the physical button's current state. A player who cancels during anticipation should not snap through a full release pose just because the clip contains one.

For R6, review the cancel pose and recovery in a fixed camera. The rigid limbs need a deliberate route back to the approved locomotion, rather than an abrupt track stop that exposes a mismatched torso pose. Preserve the BZ1-based default movement and unchanged flying characters. The exercise is about command lifetime; it is not permission to replace locomotion or expand crowd control.

## Acceptance and Claude prompt

A pass requires all stale messages to be inert with respect to the new round and actor, each charge to terminate, and legitimate fresh input to remain responsive. The report must distinguish a dropped optional update from a missing required transition. No claim of reliability should be made merely because a local test delivered every message in order.

“Inspect the current charge lifecycle and define its epoch boundaries. Build a table for late start, late release, duplicate release, focus loss, death, and round transition. Give each case a mechanical result and an authored animation exit. Demonstrate the smallest isolated fixture before touching the live input path.”

Related: [Interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Late-join state](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).
''')

add('04 Compiling move definitions before play', 'Compiling move definitions before play', ['luau-unions'], r'''
## Production failure

A designer changes a move from a projectile to a held beam. The definition retains projectile speed, loses its end condition, and still refers to a release marker that the new animation never emits. Every individual field looks plausible. The first playtest creates a beam that cannot terminate. Adding more runtime defaults conceals the authoring mistake and makes two clients produce different presentations.

This exercise concerns the boundary between an editable move description and an admitted runtime definition. Its goal is to reject impossible combinations before a character enters a match, while reporting errors in language an animator or VFX author can use. It is not a replacement for validating hostile player input.

## Source evidence

[Luau's union documentation](https://luau.org/types/unions-and-intersections/) explains how a literal tag can distinguish table variants and permit type refinement. That supports representing different move families explicitly. The compiler, diagnostics, and dependency contracts below are original SMASH production guidance; the language documentation does not supply a game-specific ability compiler.

## Original SMASH adaptation

Separate an authoring document from a compiled definition. Authoring can include readable seconds, names, comments, and editor references. Compilation resolves names, checks all dependencies, normalizes permitted units, and produces a stable revision. Runtime code consumes only an accepted compiled result. A failed compile leaves the last accepted revision identifiable; it must not silently combine old timing with new art.

Define move families with exclusive requirements. A projectile needs a travel policy and termination policy. A held beam needs a maximum lifetime, a cancellation path, and a sampling policy. A melee strike needs an active contact window and target eligibility rule. Shared fields such as cost and recovery remain shared, but a meaningless projectile speed on a melee definition is reported as an unexpected field rather than ignored.

Illustrative, untested Luau shape:

```lua
type Move =
    {kind: "Projectile", speed: number, lifetime: number}
    | {kind: "HeldBeam", maxHold: number, cancelPolicy: string}
    | {kind: "Strike", activeStart: number, activeEnd: number}
```

Types catch structural mistakes in trusted source. A runtime validator still handles imported JSON, editor attributes, stale modules, and non-finite numbers. Cross-field checks must reject an active end before its start, a zero-length required contact window, unsupported control effects, and a release marker absent from the accepted clip. Bounds should have units and rationale; a mystery maximum of one thousand is not an authoring contract.

## Concrete authoring exercise

Prepare three definitions that are individually valid, then introduce one defect into each: a renamed clip marker, an invalid variant field, and a cancellation that leaves a required effect alive. The compiler should produce a diagnostic path such as `IronBeam.release.marker`, expected condition, actual value, affected dependency revision, and proposed next inspection. Do not automatically invent a new animation marker or alter the move's identity to make the error disappear.

Give diagnostics stable codes so an automated report can group errors without parsing prose. Keep the explanation friendly: “Release marker is missing from clip revision 12” is better than “invalid value.” Display warnings separately from hard admission failures. A missing optional secondary spark may permit a declared fallback; a missing mechanical termination path must not.

Compile the same input twice and compare its canonical result. Sort unordered authoring collections before hashing and exclude volatile timestamps from identity. Record the compiler version separately. If a tool upgrade changes normalization, the report should distinguish a semantic move change from an output format change. Preserve the original editable document for correction.

## Adversarial checks and expected behavior

Try missing keys, unknown keys, duplicated identifiers, empty collections, negative times, infinity, and a dependency that exists under the wrong owner or rig. Test a valid R6 clip whose duration is shorter than the authored recovery. Also test a legitimate long anticipation: the compiler should not punish artistic pacing just because a sample move is faster.

A pass requires valid inputs to remain usable, invalid inputs to identify their exact cause, and no partial runtime registration after a failed compile. The fixture should demonstrate that a previous accepted revision stays intact without being mislabeled as the new one. Current combat controls, BZ1 locomotion, and flying characters remain outside this compiler exercise.

## Claude task prompt

“Inspect three current move definitions and derive their actual variants. Propose a small compiler with explicit units, dependency revisions, cross-field invariants, and actionable diagnostics. Show failing examples before implementation. Do not paper over missing art or change control permissions. Deliver an isolated fixture and report every untested engine assumption.”

Related: [Marker revision contract](08%20Animation%20marker%20contracts%20after%20clip%20revision.md) · [Resource reservations](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Index](INDEX.md).
''')

add('05 Mixed-version profile migration with dual readers', 'Mixed-version profile migration with dual readers', ['data-versioning'], r'''
## Production failure

A new release changes a player's unlocked moves from a flat list into entries with upgrade levels. New servers write the richer structure. An older server is still running, reads the record, and saves only the fields it understands. Nothing crashes, yet earned upgrades disappear. A unit test of the new migration passes because it never simulates an older writer returning after the migration.

The exercise is a compatibility rehearsal across overlapping server generations. It extends ordinary version transforms by asking which readers and writers may coexist, what each preserves, and whether a rollback can still understand records created by the attempted release. Never rehearse against live profiles.

## Source evidence

[Roblox's data-store versioning documentation](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching) describes hourly version behavior, snapshots, and read caching. Consequently, “there will be a separate historical version for every save” is not a safe recovery assumption. The staged compatibility protocol below is original guidance, not a built-in transactional migration service.

## Original SMASH adaptation

Design an expand, transition, and contract sequence. Expansion adds a new representation while every deployed reader can still consume the old one or deliberately refuse unsupported future data. During transition, writers preserve information they do not own and maintain any explicitly required compatibility representation. Contraction removes the old form only after evidence shows that incompatible writers can no longer update it.

Give the record both a schema revision and a semantic content revision. The first identifies how to decode the structure; the second identifies what a particular catalog entry means. They solve different problems. Record the minimum compatible reader or writer policy explicitly. A newer number is not proof that all older code may safely ignore unknown fields.

Create a compatibility table with rows for old reader, bridge reader, new reader, and rollback reader. Columns contain old, expanded, and contracted records. Each cell states accept, preserve without interpretation, or refuse. Refusal must have a controlled player-facing outcome and must not overwrite the record with defaults. A temporary unavailable profile is preferable to an apparently successful session that destroys ownership.

## Concrete rehearsal

Use local immutable fixture files representing two fake players. One owns the common move; the other owns a retired special variant and an unknown field introduced by another system. Run this sequence: old read, bridge write, new write, delayed old write attempt, rollback read. The expected result is that no permitted operation loses either player's ownership or silently resets upgrade levels.

Model writes through the existing concurrency boundary rather than a naïve “load once, save later” replacement. The exercise should expose stale base revisions and require a fresh transform or rejection. Do not claim an optimistic revision field alone solves all session ownership; integrate with the actual session protection contract described in the first engineering pass.

Make conversion idempotent. Running it twice should not add a second upgrade credit or wrap an already converted value. Give malformed data a distinct diagnostic from unsupported future data. A malformed value may require quarantine and review; future data may be perfectly valid to a newer writer. Neither should trigger a destructive universal reset.

## Rollback and evidence

The rollback package includes the compatibility reader, migration version, fixture set, and the exact configuration that controls writing. Reverting code without reverting an incompatible writer policy is incomplete. Before any authorized deployment, identify the recovery source and rehearse restoration into an isolated destination. A recovery plan that depends on an unavailable per-save backup has not passed review.

Verify unknown write outcomes with the intended cache behavior and current API contract, while accounting for request cost. Do not turn every normal read into a cache bypass. The specific question is whether the previous mutation was committed, not whether the engineer can force a newer-looking timestamp.

## Adversarial checks

Exercise missing revisions, extremely old records, future revisions, duplicate owned identifiers, alias cycles, concurrent reward grants, and a save timeout after apparent completion. Compare semantic ownership sets rather than serialized key order. Confirm that a valid player can continue after a rejected stale write and that retrying does not award anything twice.

A pass includes the compatibility table, a reproducible failure under the unsafe old sequence, and a successful isolated sequence under the proposed bridge policy. It includes no assertion that the live store was migrated. This note is a production design exercise and does not authorize data access or changing active schemas.

## Claude task prompt

“Design a mixed-version migration for one real schema change. Identify every writer that can remain alive, build the reader/writer compatibility table, and demonstrate an old-writer replay against fake profiles. Preserve unknown ownership. Produce a reversible transition and state exactly when contraction becomes safe.”

Related: [Catalog identity remap](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md) · [Release revert](16%20Reverting%20a%20release%20across%20dependent%20versions.md) · [Index](INDEX.md).
''')

add('06 Catalog identity remap without lost ownership', 'Catalog identity remap without lost ownership', ['guerrilla-scale','data-versioning'], r'''
## Production failure

A creator reuploads an animation after correcting its owner permissions. An engineer uses the new Roblox asset number as the move's identity. Existing players appear to have lost the move, favorites no longer resolve, and replay records point at an unrelated version. The art change was legitimate; the mistake was treating a delivery address as the meaning of the player's entitlement.

This exercise separates semantic identity, authored revision, imported artifact, and platform delivery identity. It is especially important when Blender exports, Eclipse animation revisions, and VFX packages are rebuilt frequently. Good iteration should not force gameplay records to pretend that every corrected export is a new ability.

## Source evidence

David Marcelis's [Guerrilla publication on scaling tools for Horizon Forbidden West](https://www.guerrilla-games.com/read/scaling-tools-for-millions-of-assets-for-horizon-forbidden-west), dated May 2, 2023, describes a redesign separating resident metadata from streamed content. Only the publication abstract was reviewed here; its full presentation was not. [Roblox documents data-store namespace identity](https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching) as including store, scope, and key. These facts motivate careful identity boundaries; the game catalog design below is original.

## Original SMASH adaptation

Assign a stable semantic key such as `hero.move.slot.variant`, chosen by the game's content model rather than by a filename. Store ownership against that key. Point a particular catalog revision to the animation, visual effects, audio, icons, and gameplay definition revisions it requires. A platform asset number is a delivery dependency, not the entitlement itself.

Keep immutable aliases for intentional renames. An alias records old semantic key, destination, reason, effective catalog revision, and whether ownership transfers automatically. Not all replacements should transfer: splitting one move into two requires a deliberate grant policy. Merge and split operations need explicit product decisions instead of a string-replace script.

Avoid resolving aliases indefinitely at runtime. Validate the alias graph for cycles and multiple competing destinations, then compile a bounded canonical mapping for the accepted catalog. Preserve the historical identifier in the migration receipt so a support investigation can explain why a player owns the new entry. Do not erase evidence simply because the current UI displays a friendlier name.

## Concrete exercise

Prepare a local catalog with a renamed move, a retired cosmetic, a replacement animation asset, and a character whose ability identifier was misspelled in an early build. Create fake profiles with each combination. Run a proposed catalog migration without accessing real data. Compare the ownership ledger before and after, including favorites, loadout slots, and unresolved historical references.

Expected behavior differs by case. A delivery-only animation replacement changes no ownership. A declared rename preserves ownership through one canonical destination. A retired item remains recorded with an explicit availability state. A genuinely unknown key remains unresolved and visible to diagnostics; it is not converted into the first vaguely similar entry.

Include a schema-independent semantic report: “owned A before; owns canonical B after because alias R17 applies.” This is more useful than a giant JSON diff. Report grants, removals, unresolved records, and content-only replacements separately. An unauthorized removal should fail the rehearsal even when total ownership count stays unchanged through an accidental compensating grant.

## Authoring and reference implications

For Blender and animation work, place the semantic key and revision in the export manifest, not merely in a filename. Bind a review image or motion report to the artifact hash it actually inspected. A beautiful screenshot from an earlier export cannot certify the newest mesh. Source identity, exported bytes, imported asset, and live dependency are distinct steps with separate evidence.

Have the authoring tool display references that will be affected by a change before it commits a new catalog revision. A renamed marker can invalidate a move definition even when the animation asset loads correctly. A replacement material can alter silhouette readability without changing a mesh identifier. Dependency checks should express these meaningful relationships instead of counting how many files were produced.

## Adversarial checks and acceptance

Test self-aliases, two-node cycles, long chains, case-only renames, duplicate canonical keys, a removed destination, and a migration repeated after partial interruption. Include a valid unknown future entry to verify preservation. Confirm that the compiled result is deterministic and that a catalog rollback can still explain newly encountered identities.

A pass requires exact ownership conservation under content-only replacements, declared outcomes for every rename or retirement, and traceable artifact identity for new exports. It does not require copying a professional studio's infrastructure. The transferable skill is knowing which identity each decision consumes and which evidence proves that relationship.

## Claude task prompt

“Trace one ability from ownership key through catalog revision, art revision, exported bytes, and platform assets. Show where identities are currently conflated. Build fake-profile rename, retirement, and reupload cases. Propose the smallest explicit mapping that preserves ownership and makes every unresolved reference visible.”

Related: [Mixed-version profiles](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) · [Move compiler](04%20Compiling%20move%20definitions%20before%20play.md) · [Index](INDEX.md).
''')

add('07 Undoable authoring patches and stale selections', 'Undoable authoring patches and stale selections', ['plugins'], r'''
## Production failure

A tool previews changing the selected effect's attachments. While the preview is visible, the user selects another character. Clicking Apply edits the new selection using the old preview. Another version edits the correct object but errors after changing half its attachments, then records Undo too late to recover. Neither failure is solved by making the button look more professional.

This exercise treats an authoring action as a reviewable patch against a known scene state. It applies to Studio plugins, Blender export helpers, and AI-driven editor tools, while respecting each application's different undo system. It does not install a plugin or change the live scene.

## Source evidence

[Roblox's plugin documentation](https://create.roblox.com/docs/studio/plugins) demonstrates selection-aware actions and recording changes with ChangeHistoryService. It notes that a plugin can have one active recording and that reloading does not automatically cancel it. The preview binding, conflict detection, and recovery protocol below are original engineering guidance.

## Original SMASH adaptation

Represent a proposed edit as a patch containing target identities, expected prior values, intended values, dependency revision, and scope. The preview should describe the exact targets rather than saying “current selection.” At Apply, re-resolve and compare those targets. If a target has disappeared, been replaced, or changed incompatibly, invalidate the preview and explain the conflict.

Selection is a user interface input, not a durable identity. Name is also insufficient when duplicate objects are legal. Use the tool's appropriate stable reference for the lifetime of the operation, and fail clearly if persistence across file reopening is unsupported. Do not pretend an in-memory instance handle remains meaningful after an unrelated scene load.

Validate the complete patch before starting mutations where possible. Check types, ranges, edit permissions, required descendants, and whether the requested operation is actually supported. Partition genuinely independent targets only when the UI explicitly offers partial application. A single button that claims to apply a coherent rig correction must not quietly leave half the rig on a new convention.

## Concrete exercise

Build an isolated fixture with three fake effect hierarchies: one valid, one missing an attachment, and one with the same display name but a different identity. Generate a preview for the valid hierarchy. Then change selection, rename it, modify an expected value, and delete a required child in separate trials. The tool should distinguish a harmless display rename from an actual conflict and must never redirect the patch to the duplicate by name.

Begin the application's supported change recording immediately before mutations, keep its identifier, and finish or cancel it on every terminal path. Do not assume an undo recording is a database transaction: verify what cancellation and failed operations do in the specific API. Maintain an explicit rollback plan for mutations that the recording does not cover. External files, uploads, and network requests need their own receipts and cannot be recovered by a scene Undo shortcut.

If the tool cannot begin recording, the operation should not proceed as though it were reversible. Report the actual condition and leave the scene intact. A previous unfinished recording needs deliberate recovery, not an endless sequence of new attempts. Plugin reload tests should check this case using isolated fixtures rather than a user's active production scene.

## Evidence and adversarial cases

Inject a failure after each individual mutation. Compare the resulting scene against the known starting state and expected patch state. Require the report to say whether recovery was automatic, undo-mediated, manual, or incomplete. A caught exception is not evidence that nothing changed.

Test re-entrant Apply clicks, a delayed preview computation returning after a newer preview, an object moved under a different parent, and a user edit to one property between preview and apply. For optimistic conflicts, preserve the user's newer edit; do not overwrite it because an older AI suggestion was waiting.

Capture a compact before/after manifest and hash any external outputs. Store the tool version and patch identifier with the receipt. A screenshot can show visual success, but it cannot prove that the correct target was edited or that Undo restores the right state. Conversely, a clean manifest cannot certify artistic quality. Both kinds of evidence have distinct jobs.

## Acceptance and Claude task prompt

A pass requires correct target identity, explicit stale-preview rejection, recoverable failure at every mutation boundary, and no untracked external side effects. The tool should make valid work easier without creating an invisible second editing history.

“Build a preview/apply contract for this authoring operation. State which identifiers survive selection changes and which do not. Demonstrate stale selection, partial failure, duplicate names, repeated Apply, and Undo recovery on isolated fixtures. Keep all live project files untouched until the patch is reviewable and its limitations are stated.”

Related: [Catalog identity](06%20Catalog%20identity%20remap%20without%20lost%20ownership.md) · [Marker contract](08%20Animation%20marker%20contracts%20after%20clip%20revision.md) · [Index](INDEX.md).
''')

add('08 Animation marker contracts after clip revision', 'Animation marker contracts after clip revision', ['animation-events'], r'''
## Production failure

An animator improves a punch by adding a longer anticipation and a cleaner recovery. The code still expects the old `Hit` marker at an old time. A replacement clip emits two markers with that name, producing duplicate flashes and sound. Another clip has none, so an ability never cleans up. The animation can look better in isolation while making the move less reliable in play.

The exercise establishes a small interface between an accepted animation revision and the systems that consume its events. Its purpose is to let animation improve freely while making affected dependencies visible. It must not force every character into identical timing or turn a local animation marker into unquestioned combat authority.

## Source evidence

[Roblox's animation event documentation](https://create.roblox.com/docs/animation/events) describes named markers, optional string parameters, and GetMarkerReachedSignal. It also permits intentionally repeated names, such as footsteps. Therefore uniqueness is a consumer-specific requirement, not a universal rule that every repeated marker is invalid. The revision contract below is original SMASH guidance.

## Original SMASH adaptation

For each clip role, declare required event semantics, allowed count, parameter format, ordering constraints, and what happens if playback is interrupted. For example, `WindupVisible` may be optional, `ReleaseCue` may be exactly once in a non-looping attack, and `Footstep` may repeat with a left/right parameter. Do not infer meaning from a marker named `Event1` without an explicit mapping.

Bind the contract to the accepted clip revision and rig. The check should know whether it inspected the old asset, the exported animation, or the actual imported asset used by the move. If engine tools cannot expose all relevant marker data offline, report that gap and require the corresponding isolated playback evidence. Never substitute a handwritten marker list and label it as extracted verification.

Separate presentation events from mechanical transitions. A local `ReleaseCue` can start a muzzle flash at the correct pose, while the server's admitted action state governs whether an attack exists. If a sound marker fails, cleanup must still terminate. If a marker arrives after an action was cancelled, a generation check prevents it from resurrecting the effect.

## Concrete revision exercise

Start with a known short attack and author a second revision that extends anticipation, moves release later, and smooths recovery. List every dependent item: hit timing definition, camera cue, sound, trails, particle burst, weapon attachment, and exit transition. Compare the two contracts rather than merely checking that both animation files load.

Create four deliberately broken variants: missing release, duplicate release, invalid footstep parameter, and cleanup marker placed beyond the intended interrupted segment. Each should produce a precise outcome. Missing required release blocks admission or invokes an explicitly approved fallback. Duplicate cosmetic footsteps may be valid. Duplicate release must not spend resources or emit the same one-shot effect twice.

Illustrative, untested consumer guard:

```lua
if event.actionId ~= active.actionId then return end
if active.phase == "Cancelled" then return end
if event.kind == "ReleaseCue" and active.releasePresented then return end
-- Admission and server authority are checked elsewhere.
```

The guard is not an event extractor or a complete event system. It illustrates why a callback needs action identity and phase context, not just a matching marker string. An attacker or stale callback must not manufacture trusted action membership.

## Animation quality and failure signatures

Review the new R6 clip at normal speed and a slower diagnostic rate from fixed cameras. Look for foot translation during supposed support, instant torso reversals, weapon alignment errors, and abrupt return to locomotion. Marker correctness cannot repair weak posing. Conversely, smoother interpolation cannot repair an event that belongs to the wrong action.

Preserve the BZ1-based default walk/run and unchanged flying characters. Test the approved exit blend instead of replacing locomotion to hide a bad final pose. A cutscene may use an authored extended recovery, but it still needs a directed handoff when control returns. If the clip is retimed, recheck camera cuts and effects; “all assets individually passed” is not the same as a coherent sequence.

## Acceptance and Claude task prompt

A pass includes a revision-specific event report, expected counts and order, interruption cases, and visible playback of affected poses. It distinguishes static contract checks from actual playback review and from multiplayer gameplay tests. The fixture should include a valid repeated footstep event so an overstrict validator cannot pass by rejecting everything.

“Compare the current and proposed clip as production dependencies. Extract what you can, label anything manually asserted, and list every consumer affected by retiming. Demonstrate missing, duplicated, late, and cancelled markers. Then review the R6 support and recovery poses before calling the animation finished.”

Related: [Move compilation](04%20Compiling%20move%20definitions%20before%20play.md) · [Charge lifetime](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).
''')

add('09 Per-participant asset readiness outcome ledgers', 'Per-participant asset readiness outcome ledgers', ['content-provider'], r'''
## Production failure

A cutscene's preload call returns and the loading UI declares success. One required animation failed, a texture pack was never a supported preload target, and a late-joining participant has a different local asset state. The camera moves to an empty composition. The bug is a false claim about readiness, not simply an insufficiently long delay.

This exercise designs evidence for readiness without changing the live loading screen, streaming settings, or current repair work. It asks what was requested, what outcome was observed, which participant observed it, and which shot depends on it. Any implementation belongs to the authorized loading task after comparison with current code.

## Source evidence

The [ContentProvider PreloadAsync documentation](https://create.roblox.com/docs/reference/engine/classes/ContentProvider) says individual fetch failures do not make the method itself error and that a callback reports final status per asset. It identifies SurfaceAppearance and MaterialVariant as unsupported preload targets and notes that invisible textures may later leave memory. A returned call is therefore narrower evidence than “everything required is visibly ready.”

## Original SMASH adaptation

Maintain a requested dependency ledger for each participant and sequence revision. Entries identify the semantic dependency, platform content reference, requested operation, observed status, observation time, and whether the dependency is mandatory for the next transition. Distinguish discovered, requested, fetch succeeded, fetch failed, unsupported, timed out by policy, and visibly verified. These states are not interchangeable.

Avoid a single percentage over arbitrary descendants. A thousand optional decorative textures can dominate the count while one missing camera rig or animation blocks the shot. Group requirements by the decision they enable: first controllable frame, next shot, required combat representation, or optional embellishment. Weighting is a product decision, not a reason to mislabel failed assets as complete.

Use a readiness token tied to the participant, sequence revision, and current scene generation. A reply from an earlier scene cannot satisfy a new barrier. Likewise, one player's successful fetch is not evidence about another player's client. The server may coordinate a policy, but it cannot directly observe every local rendered result merely by receiving a message saying “ready.”

## Concrete diagnostic exercise

Create a fake dependency set with one valid asset, one invalid reference, one unsupported preload target, one optional decoration, and a dependency introduced after the initial set was collected. Feed synthetic status events into a ledger. Expected behavior is an honest mixed outcome with a specific unresolved blocker, not a general success because the method returned.

Then reorder and duplicate callbacks. The ledger must converge without double-counting. Include an old generation's late success after the new scene begins and verify that it cannot clear the current blocker. Record the reason a dependency was excluded from the initial set; an unobserved asset is not automatically an optional asset.

A policy deadline should produce a named policy outcome. It may allow a deliberately composed fallback, keep a participant in a safe state, or cancel the sequence according to the game's requirements. It must not simply relabel every outstanding entry as successful. This note does not choose the live loading policy or bypass any current requirement to load before play.

## Visual readiness and quality

Separate content fetch from scene presence and scene composition. A downloaded mesh can still be absent because its instance was not replicated, its parent was not ready, or the camera targets the wrong revision. A correctly loaded animation can still have the wrong rig mapping. A picture of the shot can expose these failures, but the picture must be associated with the exact client and sequence state.

For expensive sequences, make the minimal required shot understandable even when optional dust or small ambient effects are absent. This is an authoring resilience goal, not permission to downgrade the requested art silently. Record which optional substitutions occurred so a visual reviewer does not approve a fallback thinking it is the complete effect.

## Acceptance and adversarial checks

Test disconnect during preparation, a new participant arriving after a barrier was formed, a dependency list changing during a tool rebuild, and a local success followed by later eviction or object destruction. Define which events require rechecking and which retain sufficient evidence. Avoid endless polling of every asset when a clear generation change can invalidate the relevant subset.

A pass is an accurate outcome ledger with no false success under the synthetic cases, plus a documented distinction between fetched content and observed rendering. It does not certify runtime behavior until the corresponding isolated engine tests are performed.

## Claude task prompt

“Inspect the current loading contract without changing it. Build a diagnostic ledger for one sequence and distinguish individual fetch outcomes, unsupported targets, scene presence, and visible readiness. Simulate stale and duplicated callbacks. Report blockers honestly and leave loading-screen or streaming policy changes to the authorized live task.”

Related: [Spatial disagreement](10%20Server%20and%20client%20spatial%20query%20disagreement.md) · [Late-join recovery](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).
''')

add('10 Server and client spatial query disagreement', 'Server and client spatial query disagreement', ['worldroot','roblox-streaming'], r'''
## Production failure

The local camera sees an unobstructed punch path, but the server rejects the contact because a barrier exists in authoritative geometry. Another client has the barrier and sees a different story. A developer “fixes” the problem by trusting the client's miss or hit result, turning a presentation disagreement into a combat exploit. The actual issue may be incomplete geometry, different query filters, or a mismatched query time.

This exercise makes spatial disagreement diagnosable. It is not a proposal to change the project's current streaming mode, map hierarchy, or combat authority. First compare the active implementation with its intended contract and reproduce the discrepancy in an isolated fixture.

## Source evidence

[Roblox's streaming documentation](https://create.roblox.com/docs/workspace/streaming) describes partial client scene availability. The [WorldRoot query reference](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) distinguishes bounding-box overlap queries from actual occupied geometry. These are two separate reasons apparently similar queries can disagree. The diagnostic protocol and presentation policy below are original SMASH adaptation.

## Original SMASH adaptation

Capture a query receipt, not just a Boolean result. Include action identity, actor generation, query kind, shape dimensions, origin and direction in a named coordinate frame, authoritative time or step, filter revision, collision policy, and candidate identities. A raw world position without the scene revision does not explain what geometry was available when it was evaluated.

Classify disagreements before proposing a fix. Availability mismatch means a client lacks an object. Filter mismatch means both sides possess it but apply different rules. Temporal mismatch means they query different poses. Shape mismatch means one uses a ray and another a swept volume. Identity mismatch means they compare different actor generations. These categories require different remedies and should not be collapsed into “lag.”

The mechanical result remains governed by the intended authoritative combat contract. Local prediction may provide a reversible anticipation or provisional effect, but must not make permanent claims about damage, resource awards, or another player's state. When correction occurs, choose a presentation that communicates uncertainty without repeatedly snapping the actor or obscuring important counterplay.

## Concrete exercise

Build a fixture with one attacker, one target, and one thin barrier. Run two simulated observers: one has the full geometry set; the other intentionally omits the barrier in its query model. Keep the same origin, shape, and filters. This demonstrates availability disagreement separately from network timing. Then restore the barrier and deliberately change one filter to demonstrate the second category.

Repeat with a long decorative mesh whose bounding box overlaps the attack but whose occupied geometry does not. If a broadphase overlap returns it, the code must treat it as a candidate rather than proof of contact. Add a narrowphase or explicit shape policy appropriate to the gameplay. Do not switch query methods until their costs and semantics fit the actual contact definition.

Finally, move the target between two recorded time samples while keeping scene availability constant. The resulting discrepancy should be labeled temporal. A diagnostic tool that attributes every disagreement to missing assets has failed this exercise even if it correctly diagnoses the first trial.

## What to show the reviewer

Render the two query shapes and their result categories in an isolated diagnostic view. Label world-space coordinates and the sample step. Use different symbols as well as colors so the result is readable without relying on hue. Display a short explanation such as “barrier absent from client sample” instead of a misleading green “hit” label.

Keep these debug shapes out of normal gameplay and exclude them from subsequent queries. Otherwise the diagnostic tool changes the phenomenon it measures. Logs should identify the filter version and scene generation without serializing the whole map on every attack.

For cutscene contact, inspect the visible pose separately. A server-confirmed contact can still look unconvincing if the fist misses in the camera view. Solve that through authored staging, valid pose alignment, and timing; do not secretly expand the hitbox until poor animation appears to connect.

## Acceptance and Claude task prompt

A pass correctly classifies all three controlled disagreement sources, preserves authority, and distinguishes broadphase candidates from confirmed contact. Fresh valid attacks must still work. Include a negative control in which both observers use identical inputs and agree, so a diagnostic system cannot pass by flagging every attack.

“Reproduce one client/server contact disagreement using a complete query receipt. Separate availability, filtering, shape, identity, and time. Build three controlled fixtures and explain the required presentation correction. Preserve current streaming and locomotion settings; do not replace authoritative results with client claims or enlarge hitboxes to conceal weak posing.”

Related: [Readiness ledger](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Projectile sweeps](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md) · [Index](INDEX.md).
''')

add('11 Projectile sweeps at initial overlap and rotation', 'Projectile sweeps at initial overlap and rotation', ['worldroot'], r'''
## Production failure

A fast projectile sweeps from its previous position to its next position and usually collides correctly. When spawned partly inside a wall, it escapes through the wall. A spinning wide blade misses a target swept by its edge because the code tests only center translation with one fixed orientation. Both bugs can survive an ordinary straight-line test.

This exercise concerns the geometric assumptions behind a sweep. The objective is to define what volume the mechanic occupies over a step, how initial overlap is treated, and which approximation error is acceptable. It does not authorize adding new destructive abilities or changing the game's control rules.

## Source evidence

The [WorldRoot Blockcast documentation](https://create.roblox.com/docs/reference/engine/classes/WorldRoot) states that the cast does not detect parts initially intersecting its shape. Its inputs describe a starting orientation and a direction, not a full changing-orientation path. The need for a separate rotation-aware coverage policy below is an engineering inference from that interface, not a claim that the engine implements it automatically.

## Original SMASH adaptation

Specify an initial-overlap policy before choosing code. A projectile may reject an invalid spawn, resolve immediately against an eligible overlapping blocker, or move to an explicitly validated muzzle position. It should not accidentally inherit a behavior from whichever query happens to return nothing. Exclude the owner's permitted geometry deliberately, with a bounded rule; excluding every character forever is not a collision fix.

For translation, sweep the accepted gameplay shape through the actual displacement. Keep displacement and velocity distinct: a velocity in studs per second is not the direction argument until multiplied by the appropriate elapsed step. Use the current engine method contract, including its invalid-input behavior, and reject non-finite or nonsensical dimensions before querying.

For significant rotation, choose an approximation with an explicit coverage bound. Options include multiple orientation samples, a conservative enclosing volume followed by a narrower test, or a simpler gameplay capsule whose silhouette is designed to fit the visual attack. A large cosmetic blade does not require its every triangle to be authoritative, but the visual and mechanical stories must remain intelligible.

## Concrete exercise

Prepare five isolated trajectories: a normal straight shot, a shot beginning inside a blocker, a near-tangent pass, a zero-displacement step, and a blade rotating ninety degrees while its center barely moves. Record the expected eligible targets for each using independently drawn geometry or an analytically simple fixture.

Test the initial-overlap query before the translation sweep and apply the declared policy. Then verify that a valid clear spawn still launches. A common overcorrection rejects every projectile near its owner because the overlap filter was not aligned with the action's rules. Include a narrow doorway where the intended shape fits, so a massively inflated conservative volume cannot pass every safety check by refusing all shots.

For the rotating blade, subdivide based on motion error rather than a fixed claim that two samples are always enough. A point at radius r moves farther under the same angular change than a point near the center. Establish a maximum permitted uncovered distance relative to the smallest relevant target or obstacle, then choose and measure the approximation. Document where the chosen representation intentionally differs from art.

## Multiple contacts and ordering

Define what happens when a sweep crosses two eligible targets and a wall in the same step. Order results by the mechanic's contact policy, not dictionary iteration. For a piercing attack, each target may require a per-action hit record and a remaining penetration budget. For a single-hit projectile, stop at the accepted earliest blocker and terminate once.

Do not let a duplicated query callback generate two rewards or effects. Pair the geometric result with the action's admitted lifetime and terminal state. Geometry discovers candidates; ability policy decides which consequences are allowed. Keep this distinction visible in test names so a collision pass does not pretend to verify resource or damage correctness.

## Acceptance and Claude task prompt

A pass includes correct initial-overlap behavior, a documented rotation approximation, stable contact ordering, and preserved valid near-miss and doorway cases. Report the tested speed, angular change, geometry sizes, and step range. No finite fixture set proves arbitrary speeds or all possible meshes are safe.

“Inspect the actual projectile volume and motion integration. Demonstrate initial overlap, tangent contact, zero motion, large angular motion, and two targets before a wall. State the coverage error of your sweep approximation and keep damage authority separate from candidate discovery. Use a small isolated fixture and label all untested engine behavior.”

Related: [Spatial receipts](10%20Server%20and%20client%20spatial%20query%20disagreement.md) · [Support release](12%20Release%20from%20rotating%20supports%20and%20gravity.md) · [Index](INDEX.md).
''')

add('12 Release from rotating supports and gravity', 'Release from rotating supports and gravity', ['basepart-velocity','runservice'], r'''
## Production failure

A character releases a held prop while standing on a rotating platform. The prop inherits only the platform center's linear velocity and appears to jerk sideways relative to the hand. A second implementation adds the platform velocity twice because the held object already inherited part of it. A third advances custom gravity with render time while collision uses simulation time, producing different trajectories under frame drops.

This exercise separates coordinate frames, velocity composition, and integration ownership. It applies to authored cinematic props and permitted ability objects. It does not replace BZ1 movement, alter flying characters, change world gravity, or introduce new control effects.

## Source evidence

[BasePart:GetVelocityAtPosition](https://create.roblox.com/docs/reference/engine/classes/BasePart) returns assembly velocity at a world-space point, accounting for the difference between points on a rotating assembly. [RunService](https://create.roblox.com/docs/reference/engine/classes/RunService) documents that simulation timing is distinct from render timing. The release composition and test design below are original adaptation.

## Original SMASH adaptation

Write down the frame for every vector before composing it. A hand-relative throw direction must be transformed into world orientation. A world-space support velocity must not be transformed again as though it were local. A support-relative position needs the support's actual transform at the release sample. Position, direction, and velocity have different transformation rules.

For a rigid support, the standard relationship is point velocity equals center velocity plus angular velocity crossed with the offset from the rotation center. Prefer the engine's appropriate point-velocity query where its contract matches the object, then verify the resulting sample. Do not substitute a nearby object's AssemblyLinearVelocity without checking whether it describes the relevant assembly and point.

Choose exactly one motion owner after release. Either the engine simulates the released assembly under its intended forces, or an explicitly authored kinematic path owns placement and collision. A hybrid that sets positions every render frame while also applying physics impulses can produce jitter that no animation smoothing will cure.

## Concrete release exercise

Use a simple rotating support with a marked center, a marked release point, and a prop held at that point. Sample support orientation, point velocity, hand pose, and prop state at the same declared simulation boundary. Release with zero relative throw first. Expected behavior is continuity with the support point's instantaneous velocity, followed by the declared forces, without an artificial sideways jump.

Then add a known local throw velocity. Convert it once into world space and combine it with the intentionally inherited support contribution. Record whether the prop already possessed that contribution before release. This prevents double inheritance. Repeat with stationary support, pure translation, pure rotation, and translation plus rotation; the stationary case serves as a useful negative control.

For a custom ballistic diagnostic, use a fixed initial state and compare the sampled trajectory against the analytic constant-acceleration path. If the actual game relies on engine physics, this diagnostic is a reference expectation, not a replacement solver. Contacts, constraints, drag, or changing acceleration invalidate a simple free-flight comparison and must be labeled separately.

## Time-step reasoning

Illustrative, untested semi-implicit integration:

```lua
velocity += acceleration * dt
position += velocity * dt
```

This update has numerical error and is not an engine-equivalent physics simulation. Compare it over equal elapsed time using different step partitions, including one unusually long step. Decide whether the resulting error fits the visual and collision tolerance. If substeps are required, bound their cost and preserve the remainder rather than silently dropping time.

Do not use an arbitrary fixed display-frame increment because a clip was authored at thirty frames per second. Clip sampling, rendering, and physical integration can have different rates. Synchronize the release event through the accepted action timeline, then let the chosen motion owner advance it under its own explicit clock.

## Failure signatures and acceptance

An error that increases with distance from the platform center suggests missing angular contribution. An error proportional to support speed suggests double or absent inheritance. A trajectory that changes with rendering performance suggests a clock or integration mismatch. These are diagnostic hypotheses, not proof; confirm them with the controlled variants.

A pass shows continuous release pose, correct frame conversion, one motion owner, and an error envelope measured across the chosen step range. Inspect the animation as well: the hand should open and the body should follow through in a directed way, rather than relying on correct physics to make an abrupt pose convincing.

## Claude task prompt

“Draw the coordinate frames and name every velocity contribution at release. Build stationary, translating, and rotating-support fixtures. Demonstrate that inheritance occurs once, compare integration across step partitions, and show the release pose at normal speed. Preserve current locomotion and gravity configuration; report the exact limits of the isolated test.”

Related: [Projectile coverage](11%20Projectile%20sweeps%20at%20initial%20overlap%20and%20rotation.md) · [Metamorphic tests](17%20Metamorphic%20ability%20tests%20and%20counterexamples.md) · [Index](INDEX.md).
''')

add('13 Bounded diagnostics without cardinality explosions', 'Bounded diagnostics without cardinality explosions', ['network-profiler'], r'''
## Production failure

An engineer adds a log entry for every ability update to investigate one desynchronization. The logger allocates strings, serializes whole state tables, and labels every event with a unique action identifier. The game slows down, the telemetry service receives an unbounded number of distinct series, and the original rare issue becomes harder to distinguish from the logging load.

This exercise designs a diagnostic system that preserves a useful causal window while controlling memory, CPU, network traffic, and label cardinality. The objective is not maximum logging. It is enough correctly scoped evidence to answer a specific production question without substantially changing the game under observation.

## Source evidence

[Roblox's network profiling documentation](https://create.roblox.com/docs/performance-optimization/microprofiler/network) distinguishes the richer, more costly High capture from Low capture and describes packet categories and asset requests. It also states that network data appears in frame dumps rather than the real-time overlay. The bounded event ledger and sampling strategy below are original engineering guidance.

## Original SMASH adaptation

Separate aggregate metrics from individual diagnostic events. An aggregate label should come from a bounded set such as move family, phase, result class, or release version. An action identifier belongs inside a sampled event or trace, not in the name of a permanent metric series. Player names and arbitrary text should not become unbounded labels.

Use a fixed-capacity ring buffer for recent local causal events. Store compact structured values, such as sequence number, action identity, phase, reason code, and selected state digest. When a targeted invariant fails, preserve the relevant preceding window and a bounded following window. Define what happens if several failures occur before upload or export; never let the queue grow indefinitely.

Sampling should preserve rare failures and a small comparison set of successful actions. A log containing only failures cannot answer whether the alleged signature is also normal. Conversely, recording every success at full detail makes rare evidence expensive to find. Choose a deterministic sample rule when reproducibility matters and record its version with the result.

## Concrete exercise

Generate a local synthetic stream with ten thousand successful action phases and a handful of deliberately invalid transitions. Include a burst of duplicate failures and a period where the diagnostic sink is unavailable. The expected buffer size remains bounded, failure evidence remains interpretable, and dropped records are counted honestly.

Measure the number of distinct aggregate label combinations. It should stay within the declared design even when every synthetic action uses a new identity. A metric key such as `ability.failure.<actionId>` should fail the exercise. A fixed metric with a bounded reason label and an action identifier in an event payload is a different structure with different costs.

Test whether the ring captures the event immediately before the failure. An implementation that records only after detecting the problem may miss the resource reservation or stale callback that caused it. Include a marker for gaps and dropped records so a reviewer cannot mistake a truncated sequence for proof that nothing happened earlier.

## Correlating multiplayer evidence

Give client and server records a shared action or request identity but preserve their separate clocks and roles. Do not subtract their timestamps as though they were already synchronized. Record receive order and known clock relationship where available. For a specific discrepancy, compare the accepted action revision, generation, query receipt, and outcome rather than dumping entire scene trees.

Network traces answer different questions from gameplay ledgers. A packet category can expose traffic pressure without explaining why the ability state became invalid. An action ledger can show a rejected transition without proving packet loss. Keep the evidence connected through a reproducible scenario and time window, while stating what each tool actually observed.

Avoid sensitive content that is unnecessary to the diagnosis. A stable pseudonymous fixture identifier or ephemeral session identifier is usually enough for isolated tests. Diagnostic exports should omit secrets, access tokens, and raw player-entered text unless an explicitly authorized investigation requires them.

## Acceptance and failure signatures

A pass reports peak buffer size, event loss count, distinct label count, export size, and measured instrumentation overhead under the synthetic workload. It also demonstrates a successful action adjacent to the failure. An empty error log is not a pass if the sink was disabled or every event was dropped.

Signs of a bad diagnostic design include increasing memory during sink failure, frame spikes aligned with serialization, unreadably broad logs, and a different reproduction rate only when verbose tracing is active. These findings require adjusting the observation method before blaming the underlying gameplay code.

## Claude task prompt

“State the exact failure question, then design the smallest bounded event window that can answer it. Separate metric labels from trace identities, preserve a success control, simulate sink failure and duplicate bursts, and measure the observer cost. Do not claim a clean run when evidence was dropped or the relevant trace was never collected.”

Related: [Profiling experiments](15%20Profiling%20experiments%20with%20observer%20effects.md) · [Late-join state](18%20Late-join%20snapshots%20with%20a%20gap%20recovery%20path.md) · [Index](INDEX.md).
''')

add('14 Parallel workers and stale result rejection', 'Parallel workers and stale result rejection', ['parallel'], r'''
## Production failure

A parallel worker evaluates target candidates for an ability. While it runs, the actor dies and respawns. The worker returns a valid answer for the old actor, and the serial commit applies it to the new actor because both share a player identifier. Another implementation launches two workers that both award a hit before either notices the other's result.

This exercise addresses the correctness boundary around asynchronous computation. Parallelism can improve throughput only when the result still belongs to the state that requested it. Faster stale work is still stale work. The goal is a small snapshot-compute-validate-commit protocol with measured benefit, not moving every script into Actors.

## Source evidence

[Roblox's Parallel Luau documentation](https://create.roblox.com/docs/scripting/multithreading) describes Actor isolation, serial and parallel phases, asynchronous messaging, and API thread-safety tags. It warns that missing safety tags mean unsafe access. These constraints inform the boundary below; the proposed generation protocol is original SMASH design rather than an engine guarantee.

## Original SMASH adaptation

Create an immutable work description containing actor generation, action identity, accepted definition revision, relevant scene revision, input data, and a request sequence. A worker computes from that snapshot and returns a result plus the same identity envelope. Avoid passing mutable shared tables and assuming their fields remain unchanged throughout the computation.

At serial commit, check that the requesting action is still active, its generation and required revisions still match, and the result is not already committed. Revalidate any state whose authority cannot be safely captured in the snapshot. If the action ended or a relevant dependency changed, discard the result with a bounded diagnostic reason. Do not apply it to whichever character happens to belong to the player now.

Illustrative, untested commit boundary:

```lua
if result.actorGeneration ~= actor.generation then return "StaleActor" end
if result.actionId ~= actor.activeActionId then return "StaleAction" end
if committed[result.requestId] then return "Duplicate" end
-- Revalidate authoritative eligibility, then commit once.
```

The example omits authentication, data bounds, cancellation, and memory cleanup. It illustrates identity checks only. A result structure supplied by an untrusted client must not be treated as a trusted worker result merely because it has the same fields.

## Concrete exercise

Use a fake worker queue whose completion order is controllable. Submit A, then B; complete B first and A later. If B supersedes A for the same action, A must be rejected. In another trial the two requests concern independent actions and both should remain valid. This prevents a simplistic “latest global request wins” rule from incorrectly discarding unrelated work.

Respawn the actor between submission and completion. Cancel the action without respawning. Change a definition revision. Remove a target. Duplicate the returned message. For each case, specify whether the result is rejected, recomputed, or partially usable. Never choose a blanket retry that can create an infinite loop under frequent state changes.

Then submit two workers that nominate the same target for a single-hit action. The serial decision must enforce one accepted consequence. If the ability legitimately permits multiple hits, use its actual per-target and per-phase policy rather than a universal once-per-player guard.

## API and performance discipline

Before moving an engine call into a parallel section, read its current safety tag and verify that the surrounding calls are also valid there. A safe read does not make subsequent mutation safe. Require modules where supported before entering parallel execution as the current documentation directs, and keep unsupported engine work in the serial boundary.

Measure total work, messaging cost, serial commit time, and scheduling overhead. A tiny calculation can become slower when distributed. If the serial validation remains the bottleneck, adding more workers will not solve it. Use the smallest workload that shows the intended benefit, then repeat under the actual concurrency and target count range.

## Acceptance and Claude task prompt

A pass rejects stale and duplicate results, preserves independent valid work, bounds retries and queued memory, and documents every engine API used in parallel. It includes a serial reference result for correctness comparison. No performance claim is justified without measurements under the same workload and instrumentation level.

“Identify one expensive pure computation and its authority boundary. Build a controllable fake worker queue and demonstrate reversed completion, actor replacement, cancellation, duplicate results, and independent valid work. Audit current thread-safety tags, retain a serial correctness reference, and only propose parallelization if measured benefit exceeds its coordination cost.”

Related: [Interrupt arbitration](02%20Same-step%20interrupt%20arbitration.md) · [Profiling experiments](15%20Profiling%20experiments%20with%20observer%20effects.md) · [Index](INDEX.md).
''')

add('15 Profiling experiments with observer effects', 'Profiling experiments with observer effects', ['network-profiler','luau-performance','riot-128'], r'''
## Production failure

A developer measures a slow scene with verbose diagnostics, applies a micro-optimization, then measures again with the profiler disabled. The second run is faster, so the optimization is declared successful. Another test compares a cold first load against a warm second load. The numbers are real, but the conclusion is unsupported because several conditions changed at once.

This exercise turns a performance claim into a controlled production experiment. The aim is to identify a practical bottleneck and measure a change without sacrificing correctness or visual quality. It does not promise a universal frame rate or import a different studio's server architecture into Roblox.

## Source evidence

[Roblox's network profiler](https://create.roblox.com/docs/performance-optimization/microprofiler/network) exposes capture levels with different overhead. [Luau's performance guide](https://luau.org/performance/) notes that temporary allocations still cost work despite runtime optimizations. Brent Randall's [VALORANT server article](https://www.riotgames.com/en/news/valorants-128-tick-servers), August 31, 2020, describes budgeting and profiling production workload. The experimental procedure below is original adaptation.

## Original SMASH adaptation

Write a hypothesis before editing: “Repeated effect setup creates allocation pressure during this twelve-player scenario.” Define the observable outcome, workload, device class, software revision, visual settings, camera route, cache state, and instrumentation level. A vague goal such as “make everything optimized” gives no basis for deciding whether a tradeoff helped.

Choose a representative scenario with a repeatable action sequence and a baseline correctness receipt. For a combat effect, preserve the same number of active participants, ability cadence, relevant camera exposure, and effect quality. If the optimized run secretly emits half the effects, it is a quality reduction experiment, not an equivalent implementation speedup.

Separate cold-path and warm-path questions. First asset exposure, initial shader or pipeline work, and steady repeated gameplay can have different costs. Report them separately. Do not average them into one value that obscures the user's actual pain, such as the first heavy ultimate after spawning.

## Concrete experiment

Run an A-B-B-A sequence where A is baseline and B is proposed implementation, with conditions reset according to the chosen cold or warm protocol. This order can expose gradual temperature, caching, or background-load effects. It is not a magic statistical guarantee; repeat enough trials to characterize variability and keep the raw summaries.

Measure a distribution of frame or action costs, not just a mean. Inspect worst relevant moments and the frequency of spikes. Include a trace around the intended bottleneck so a faster total can be related to a specific subsystem change. A lower average with worse combat spikes may be a regression for this game.

Perform a low-overhead measurement and a detailed diagnostic capture separately. Compare whether enabling the detailed capture materially changes the scenario. If it does, use it to locate work cautiously and use the lower-overhead method for the final quantitative comparison. State the observer effect rather than hiding it.

## Correctness and visual parity

Pair performance evidence with a parity checklist. Confirm the same accepted hits, resource changes, termination behavior, and effect lifetime. Review normal-speed video or matched frames for silhouette, particle density, timing, and camera composition when the change touches presentation. A mesh count reduction that removes the defining shape of an attack needs an explicit artistic decision.

For allocation improvements, inspect lifetime as well as creation rate. A pool that makes short tests faster but retains every peak allocation forever can increase long-session memory. Test repeated bursts, quiet recovery, and reuse after cancellation. The desired result is a bounded retained footprint and acceptable reuse cost, not merely fewer constructor calls.

Avoid premature folklore substitutions. Luau already optimizes many idiomatic operations, and microbenchmarks can reward a pattern irrelevant to the actual workload. Keep code readable unless measured benefit justifies complexity. Record the reason for an optimization near the implementation so later edits do not preserve a meaningless ritual.

## Acceptance and Claude task prompt

A pass includes a falsifiable hypothesis, controlled baseline and candidate conditions, repeated results, variability, instrumentation description, and correctness/visual parity evidence. It may conclude that the change is not worthwhile. That is a successful experiment if it prevents a risky rewrite with no demonstrated benefit.

Failure signatures include improved results only after warmup, different settings between runs, missing effects in the candidate, omitted long-session memory, and a result that disappears when the logging level is matched. Treat these as unresolved confounds, not as details to remove from the report.

“Design one controlled performance experiment around a real observed bottleneck. Keep workload, quality, cache state, and instrumentation explicit. Use repeated baseline/candidate ordering, inspect tail behavior, and verify semantic plus visual parity. Report a null result honestly rather than claiming optimization from an uncontrolled faster run.”

Related: [Bounded diagnostics](13%20Bounded%20diagnostics%20without%20cardinality%20explosions.md) · [Parallel workers](14%20Parallel%20workers%20and%20stale%20result%20rejection.md) · [Index](INDEX.md).
''')

add('16 Reverting a release across dependent versions', 'Reverting a release across dependent versions', ['configs'], r'''
## Production failure

A release introduces a new move definition, an updated animation, and a configuration key that selects its timing contract. A critical issue appears, so the team reverts the script. The configuration still selects the new contract and some servers hold older snapshots. The revert increases inconsistency because “previous code” is not the same as a previously valid combination of dependencies.

This exercise rehearses release and revert as transitions between compatible bundles. It does not publish code, stage configuration, restart servers, or modify live data. The output is a dependency table and an isolated decision fixture that can be reviewed before an authorized deployment.

## Source evidence

[Roblox's Experience configs documentation](https://create.roblox.com/docs/production/configs) explains that snapshots remain fixed until refreshed, unavailable keys return nil, and staged changes can be tested before live publication. It also documents fallback to a previously obtained snapshot after connection loss. The compatibility bundle and revert rehearsal below are original production guidance.

## Original SMASH adaptation

Define a release bundle containing code revision, move catalog revision, asset manifest, configuration schema, data writer policy, and test evidence identity. Distinguish a version label from a verified compatible combination. A file called `final_v2` is not enough to reconstruct which animation and timing configuration were used in the accepted test.

Write the adoption boundary for each dependency. Some configuration can change safely between rounds; an action already in progress may need its accepted immutable definition until termination. An asset delivery revision may become available on clients at different times. A data writer policy may remain active on old servers. The release plan must address these different lifetimes rather than assuming one global instant of change.

A kill switch should disable or route a specific problematic capability through a declared safe policy. It must not rely on a missing key accidentally evaluating as false. Give defaults an explicit meaning and verify them under unavailable configuration. Avoid a global switch that silently changes unrelated combat rules, locomotion, or approved presentation.

## Concrete rehearsal

Construct three fake server cohorts: old code with old snapshot, new code with new snapshot, and new code retaining a cached old snapshot. Add a fake client whose new animation dependency is unavailable. For each cohort, evaluate whether the move is admitted, deferred, or disabled and which definition revision it would use.

Then request a revert in the fixture. The intended outcome is a known compatible old bundle or an explicitly safe restricted mode, not a mixture of old scripts and new assumptions. Keep active actions on their accepted contract if that is the declared policy, while preventing new actions from selecting the faulty revision. Record how long the transition can remain mixed and what evidence proves convergence.

Include a data change that cannot be reversed by simply restoring an older script. The rollback reader must tolerate records already written during the attempted release, or the revert procedure must choose another safe path. This is why a release bundle includes writer compatibility rather than just executable files.

## Asset and evidence integrity

Bind the bundle to the exact artifacts reviewed. For a Blender model, keep export hash, source scene identity, scale convention, and review evidence. For animation, keep clip revision and marker contract. For VFX, record required attachments and lifetime policy. A newer asset uploaded under a familiar semantic name must not inherit an older approval automatically.

Do not declare success because an automated check is green without confirming which bundle it evaluated. Reports should include the same release identity used by the fixture. If a test ran against an old configuration snapshot, state that clearly. A cache can preserve valid behavior or preserve a defect; the word “cached” alone is not a diagnosis.

## Adversarial checks

Exercise missing keys, stale snapshots, partial asset availability, an unsupported future configuration schema, and a revert while an ability is mid-release. Simulate an unavailable configuration service after one successful fetch and before any successful fetch; these paths may have different outcomes. Confirm that the status report distinguishes them.

Test the operator's read-only verification path. It should reveal the accepted bundle, snapshot identity, active action revisions, and disabled capabilities without requiring a risky write. Avoid an emergency procedure whose first step destroys the evidence needed to understand the failure.

## Acceptance and Claude task prompt

A pass includes the cohort matrix, an explicit safe outcome for each incompatible combination, a rehearsal of the revert, and evidence that data written during the attempted release remains interpretable. It includes no claim that a real release was deployed or that live services were tested.

“Describe this release as a compatibility bundle. Rehearse old, new, stale-cache, and missing-asset cohorts, then revert during an active ability. Keep configuration, assets, and data writer policy in the analysis. Produce a read-only verification checklist and reject any success report that cannot identify the exact bundle tested.”

Related: [Profile compatibility](05%20Mixed-version%20profile%20migration%20with%20dual%20readers.md) · [Readiness ledger](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Index](INDEX.md).
''')

add('17 Metamorphic ability tests and counterexamples', 'Metamorphic ability tests and counterexamples', ['riot-determinism'], r'''
## Production failure

A combat test expects the exact number returned by the same helper that the implementation uses. Both contain the same coordinate-frame bug, so every test passes. Another suite exercises only one arena position and one event order. The move fails when the entire fight is translated or when two independent requests arrive in a different order.

This exercise uses relationships between test cases when writing an exact oracle is difficult. It also includes independent simple oracles where possible. The objective is to expose hidden assumptions and produce small counterexamples, not to generate a huge number of meaningless green tests.

## Source evidence

Riot's [Determinism in League of Legends: Implementation](https://www.riotgames.com/en/news/determinism-league-legends-implementation), June 20, 2017, discusses controlling time, ordering, and asynchronous behavior for reproducible simulation. The metamorphic properties below are original test designs; they are not presented as Riot's exact test suite or as a guarantee of Roblox physics determinism.

## Original SMASH adaptation

A metamorphic relation states how an outcome should change when inputs are transformed. If a purely geometric melee fixture is translated by the same world-space offset, contact membership should remain the same. If actor and target labels are consistently renamed, resource conservation should remain the same. If an already accepted request is duplicated, its permanent consequence should not occur twice.

Every relation needs assumptions. Arbitrary rotation is not valid for a world with fixed downward gravity unless gravity and other directional fields rotate too. Translating a scene across a map boundary can legitimately change streaming or environment behavior. State what is held constant and test only the domain where the relation is supposed to apply.

Keep the test oracle independent. A sphere-sphere contact fixture can use the simple distance relationship directly instead of calling the same broadphase function as production. A resource test can compare totals before and after rather than reusing the spend helper to predict the result. The independent representation may be simpler and slower because it exists to challenge the implementation.

## Concrete exercise

Start with one admitted strike against one target in an isolated mathematical model. Run it at the origin, then translate both actors and all relevant geometry. Compare target identity, resource delta, and phase outcome, while allowing positions to translate. If a result changes, reduce the offset and geometry until the smallest failing case is found.

Next create two independent actions on different actors. Permute their input order and compare each actor's final state. This property is valid only if the actions truly share no contested resource or interaction. Add a contested-target version that intentionally requires a declared arbitration rule; it should not be expected to commute blindly.

Duplicate a request, a cancellation, and a visual cleanup event separately. Mechanical requests should follow the actual idempotency policy, while cosmetic cleanup should tolerate repeated terminal calls. Include a fresh request after the duplicate so a system cannot pass by rejecting every future action from that player.

## Counterexample reduction

When a generated case fails, preserve its seed, inputs, implementation revision, and property name. Then reduce actor count, event count, geometry complexity, and numeric magnitude while keeping the failure. A five-event reproduction is far more actionable than an unexplained ten-thousand-event trace.

Do not keep only the random seed if the generator algorithm can change. Store the concrete minimized input as well. Re-running a seed under a different generator version may produce a different scenario. Bind the fixture to its generator and schema revisions, and make the counterexample human-readable.

For floating-point comparisons, specify absolute or relative tolerance according to the quantity and scale. An enormous universal epsilon can hide a real collision error; exact equality can reject harmless numerical variation. Separate discrete outcomes, such as which actor was hit, from approximate values, such as a computed point on a surface.

## Scope and acceptance

Use this method first on pure policy and geometry functions, then add engine integration tests for behavior the pure model cannot represent. Do not label a mathematical fixture as a multiplayer or physics engine test. A fixed-step custom model may be reproducible even when the live assembly simulation is not bitwise identical.

A pass includes at least one intentionally broken implementation that the property catches, one valid transformed case, and one documented non-applicable case. This checks whether the test has discriminatory power. A property that always passes because both sides call the same flawed helper is not meaningful verification.

## Claude task prompt

“Choose three invariants from the actual ability contract and state their assumptions. Build independent simple oracles or metamorphic relations, include an intentionally broken implementation, and minimize a failing case. Preserve concrete inputs and revisions. Distinguish pure model evidence from engine, multiplayer, and visual quality evidence.”

Related: [Support frames](12%20Release%20from%20rotating%20supports%20and%20gravity.md) · [Resource conservation](01%20Two%20abilities%20spending%20the%20same%20resource.md) · [Index](INDEX.md).
''')

add('18 Late-join snapshots with a gap recovery path', 'Late-join snapshots with a gap recovery path', ['unreliable'], r'''
## Production failure

A spectator joins during a long effect. The client receives a “move effect to position” update before it receives the effect's creation state, so it discards the update. Later it receives an old creation snapshot after the effect has already ended and resurrects the visual indefinitely. Ordinary tests pass because both clients joined before the first ability began.

This exercise designs a baseline-and-update protocol with explicit gap recovery and terminal identity. It concerns state reconstruction, not replaying every historical event. A new client needs the relevant current state and a reliable way to learn that an object or action has ended.

## Source evidence

[Roblox's UnreliableRemoteEvent reference](https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent) describes unordered, lossy delivery appropriate to replaceable transient information. That is insufficient by itself for a lifecycle transition whose loss would leave a permanent effect. The snapshot, revision, and recovery scheme below is original SMASH guidance.

## Original SMASH adaptation

Give the reconstructed domain a generation and monotonic revision. A baseline declares the state at revision R, its schema, and which participant or visibility scope it covers. Updates refer to that domain and generation. An object identity includes its creation generation so reusing a short numeric identifier cannot accidentally connect an old cleanup to a new object.

Distinguish replaceable values from non-replaceable transitions. A recent effect position can supersede an older position. Creation, authoritative phase changes, and termination require a protocol that preserves lifecycle meaning. Do not assume ordering between different communication paths unless the current engine contract explicitly provides it; design the application state machine to reject stale messages.

Include tombstones or another bounded record of terminal identities where late creation data can arrive. A terminal record prevents an older baseline or delayed create message from reviving an ended action. Retention needs a policy tied to possible outstanding messages and baseline generation; an unbounded tombstone table creates a long-session leak.

## Concrete exercise

Use a fake transport that can reorder, duplicate, omit, and delay messages. Produce baseline R10, creation R11, position updates, and termination R14. Deliver termination before the baseline, then deliver the old creation. Expected behavior is a correct terminal result for that identity, followed by normal handling of a fresh independent effect.

In a second trial, deliver an update whose required predecessor is missing. The client should enter a bounded recovery path: request or await an authoritative current baseline according to the designed protocol, while avoiding a misleading confirmed visual state. Do not buffer unlimited future updates in hope that the missing one eventually arrives.

Create a new baseline while updates continue. Define the handoff so the client does not apply one update twice or miss the gap between snapshot capture and activation. The server or state owner should identify the baseline revision clearly; a timestamp alone does not prove which mutations it includes.

## Presentation during reconstruction

Decide which visuals may be reconstructed partway through their lifetime. A persistent aura may resume at the current phase, while a one-frame impact flash should not replay minutes late. A cinematic camera cut may be inappropriate for a late spectator even when the actor state is valid. Separate mechanical state reconstruction from authored presentation policy.

For a long R6 cutscene, a late joiner may need the current pose sample, action phase, and remaining duration, but cannot infer all of them from an effect's world position. The protocol should expose the minimum necessary stable state rather than sending an entire animation history. Preserve the directed control handoff and existing locomotion rules.

If required assets are unavailable, keep the readiness result distinct from protocol correctness. A client can have the right state and still fail to display it. Conversely, all assets can load while the client holds an obsolete state. Connect the diagnostic receipts without treating one as proof of the other.

## Acceptance and Claude task prompt

A pass converges to the authoritative current state after the declared recovery path under reordered, missing, duplicated, and stale messages. It never resurrects ended identities, bounds buffering and tombstones, and preserves valid new actions after recovery. Report the loss and delay model tested; a finite synthetic transport suite is not proof against every production network condition.

Include a snapshot whose schema the client does not support. The safe outcome must be explicit and must not interpret unknown fields as zero or apply a half-decoded state. Recovery messages themselves need rate and size bounds so a gap cannot produce a request storm.

“Build a fake transport rehearsal for one persistent ability visual. Define baseline revision, generation, lifecycle transitions, replaceable updates, and terminal retention. Demonstrate termination-before-create, a missing predecessor, a baseline captured during updates, and unsupported schema. Keep late-join presentation and asset readiness separate from state correctness.”

Related: [Readiness outcomes](09%20Per-participant%20asset%20readiness%20outcome%20ledgers.md) · [Charge epochs](03%20Charge%20release%20across%20round%20boundaries.md) · [Index](INDEX.md).
''')

source_specs = [
 ('luau-unions','Union and Intersection Types','https://luau.org/types/unions-and-intersections/','Luau',None,None,'documentation body reviewed','Tagged table unions, refinement, and intersection constraints.'),
 ('runservice','RunService','https://create.roblox.com/docs/reference/engine/classes/RunService','Roblox',None,None,'relevant official Markdown API descriptions reviewed','PreSimulation timing, physics boundary, Rollback mode qualification; not every API member.'),
 ('unreliable','UnreliableRemoteEvent','https://create.roblox.com/docs/reference/engine/classes/UnreliableRemoteEvent','Roblox',None,None,'official Markdown class description reviewed','Unordered unreliable delivery and suitability for replaceable transient values.'),
 ('data-versioning','Data store versioning, listing, and caching','https://create.roblox.com/docs/cloud-services/data-stores/versioning-listing-and-caching','Roblox',None,None,'documentation body reviewed','Version backup behavior, snapshots, namespace identity, read caching, and serialization.'),
 ('guerrilla-scale','Scaling Tools for Millions of Assets for Horizon Forbidden West','https://www.guerrilla-games.com/read/scaling-tools-for-millions-of-assets-for-horizon-forbidden-west','Guerrilla Games','David Marcelis','2023-05-02','publication abstract reviewed; presentation not reviewed','Metadata residency and streamed content in the publication summary. Presentation extraction was attempted but is not counted as reviewed.'),
 ('plugins','Studio plugins','https://create.roblox.com/docs/studio/plugins','Roblox',None,None,'documentation body reviewed','Selection example and ChangeHistoryService recording lifecycle, including reload behavior.'),
 ('animation-events','Animation events','https://create.roblox.com/docs/animation/events','Roblox',None,None,'documentation body reviewed','Named markers, repeated event names, string parameters, and marker signals.'),
 ('content-provider','ContentProvider','https://create.roblox.com/docs/reference/engine/classes/ContentProvider','Roblox',None,None,'relevant official Markdown API description reviewed','PreloadAsync individual statuses, failures, unsupported targets, and texture residency qualification.'),
 ('worldroot','WorldRoot','https://create.roblox.com/docs/reference/engine/classes/WorldRoot','Roblox',None,None,'relevant official Markdown API descriptions reviewed','Blockcast initial overlap, starting CFrame/direction inputs, bounding-box query semantics, BulkMoveTo constraints.'),
 ('roblox-streaming','Instance streaming','https://create.roblox.com/docs/workspace/streaming','Roblox',None,None,'documentation body reviewed in first pass; context reused','Stream-in/out semantics, partial client scene, model modes, and debugging. No streaming configuration changes.'),
 ('basepart-velocity','BasePart GetVelocityAtPosition','https://create.roblox.com/docs/reference/engine/classes/BasePart','Roblox',None,None,'relevant official Markdown API description reviewed','World-space point velocity and rotating assembly point differences.'),
 ('network-profiler','Network usage profiling','https://create.roblox.com/docs/performance-optimization/microprofiler/network','Roblox',None,None,'documentation body reviewed','Frame dumps, packet categories, asset request views, and Low/High observation cost.'),
 ('parallel','Parallel Luau','https://create.roblox.com/docs/scripting/multithreading','Roblox',None,None,'documentation body and relevant example reviewed','Actor execution, synchronization, safety tags, require boundaries, messaging, and serial result checking.'),
 ('luau-performance','How we make Luau fast','https://luau.org/performance/','Luau',None,None,'article body reviewed','Interpreter/compiler optimizations, idiomatic operations, temporary allocations, and garbage collection.'),
 ('riot-128',"VALORANT's 128-Tick Servers",'https://www.riotgames.com/en/news/valorants-128-tick-servers','Riot Games','Brent Randall','2020-08-31','relevant article sections reviewed in first pass; context reused','Subsystem budgets, instrumentation, workload changes, and production environment.'),
 ('configs','Experience configs','https://create.roblox.com/docs/production/configs','Roblox',None,None,'documentation body reviewed','Staging, fixed snapshots, refresh, missing keys, connection failure behavior, and restoring staged versions.'),
 ('riot-determinism','Determinism in League of Legends: Implementation','https://www.riotgames.com/en/news/determinism-league-legends-implementation','Riot Games',None,'2017-06-20','relevant article sections reviewed in first pass; context reused','Gameplay determinism, time, ordering, asynchronous processing, recorded inputs, and limitations.'),
]

facets = ['resources','scheduling','networking','authoring','data-migration','asset-identity','editor-tools','animation-integration','asset-readiness','spatial-queries','projectiles','physics','diagnostics','parallelism','profiling','release','testing','replication']

def prose_word_count(value):
    value=re.sub(r'```.*?```','',value,flags=re.S)
    value=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',value)
    value=re.sub(r'https?://\S+','',value)
    return len(re.findall(r"\b[\w]+(?:[-'][\w]+)*\b",value))

def digest_file(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def frontmatter(title,tags,status='research-study'):
    return '\n'.join(['---','title: '+json.dumps(title,ensure_ascii=False),'date: 2026-10-24','tags: '+json.dumps(tags),'status: '+status,'implementation_tested: false','---',''])

def build():
    generated=datetime.datetime.now(datetime.timezone.utc).isoformat()
    registry=[]
    for sid,title,url,publisher,author,published,mode,scope in source_specs:
        registry.append(dict(id=sid,title=title,url=url,publisher=publisher,author=author,published=published,review_mode=mode,review_scope=scope,reviewed_date_utc='2026-10-25',source_files_copied=False,embedded_video_reviewed=False,audio_reviewed=False,implementation_tested=False))
    source_by_id={s['id']:s for s in registry}
    study_records=[]
    evidence_totals={s['id']:0 for s in registry}
    for i,note in enumerate(notes):
        if not set(note['sources']) <= source_by_id.keys():
            raise ValueError('Unknown source ID '+note['slug'])
        first_evidence = re.search(r'## (?:Primary evidence and exercise boundary|Source evidence)\n(.*?)(?=\n## |\Z)',note['body'],re.S)
        evidence_words=prose_word_count(first_evidence.group(1)) if first_evidence else 0
        for sid in note['sources']:
            evidence_totals[sid]+=evidence_words
        filename=note['slug']+'.md'
        content=frontmatter(note['title'],['smash','engineering','applied-study','studio-practice',facets[i]])+'\n# '+note['title']+'\n\n'+note['body']+'\n'
        (ROOT/filename).write_text(content,encoding='utf-8')
        study_records.append(dict(path=filename,title=note['title'],prose_words=prose_word_count(note['body']),source_ids=note['sources'],review_mode='source body or explicitly scoped publication abstract plus original untested engineering exercise',implementation_tested=False,code_status='illustrative and untested where present',sha256=digest_file(ROOT/filename)))
    total=sum(n['prose_words'] for n in study_records)
    index=frontmatter('Engineering Exercises - Second Pass',['smash','engineering','index','studio-practice'],'research-index')+f'''\n# Engineering Exercises - Second Pass

This pass adds **{len(notes)} applied studies and {total:,} prose words**, excluding code blocks and link destinations. They address specific production failures beyond the first engineering pass. Sources are summarized narrowly; the scenarios, decisions, adversarial fixtures, acceptance criteria, and Claude task prompts are original proposals.

**Evidence boundary:** these are written research studies. No proposed Luau was executed in Studio, no live game or settings were changed, no new software was installed, and no footage was downloaded or reviewed for this pass. The Guerrilla source is explicitly an abstract-level review; the other sources were read at the scopes recorded in the manifest. Reading material does not permanently train a model or certify professional competence.

## Applied study map

| Study | Focus | Prose words |
| --- | --- | ---: |
'''
    for n,facet in zip(study_records,facets):
        index+=f"| [{n['title']}]({quote(n['path'])}) | {facet} | {n['prose_words']} |\n"
    index+='''
## Use this as an evidence workflow

For a relevant task, retrieve the matching exercise and its linked prerequisites. Inspect the actual project implementation, state the intended behavior, build the smallest isolated fixture, and report the observed result. Do not copy illustrative pseudocode into live combat as though it were tested. A code pass does not prove animation quality, and an attractive clip does not prove authoritative state correctness.

Preserve the approved BZ1-based default walk/run, unchanged flying characters, Theme089/Inked Steel, and current scoped combat controls. Older blanket G-only guidance is superseded by the current owner contract. This pass makes no control changes. Loading repair is owned by the concurrent live task; readiness studies provide diagnostic reasoning only and do not authorize changes to streaming, loading screens, or player access policy. E-RIDE is excluded.

## Sources and audit

Read the [source catalog](SOURCES.md) for authors, dates when available, exact URLs, and review scopes. The machine-readable [source manifest](source_manifest.json), [study manifest](study_manifest.json), and [validation report](validation.json) preserve provenance and file checksums. The retained build script regenerates only this assigned folder's authored outputs.

Related: [First engineering pass](../../Engineering%20and%20Reliability/INDEX.md) · [Current movement-pack context](../../../../Knowledge/Development/Animation%20and%20rigging/Movement%20pack%20322.md).
'''
    (ROOT/'INDEX.md').write_text(index,encoding='utf-8')
    catalog=frontmatter('Engineering Exercises - Sources',['smash','engineering','sources','studio-practice'],'source-catalog')+'\n# Engineering Exercises - Sources\n\nReviewed October 25, 2026 UTC (October 24 local project date). Unknown authors or publication dates remain unknown. API pages can change; recheck their current contract before implementation. Video/audio playback and runtime implementation were not performed.\n\n'
    for s in registry:
        used=[n for n in study_records if s['id'] in n['source_ids']]
        catalog+=f"## {s['title']}\n\n- Source: [{s['publisher']}]({s['url']})\n- Author: {s['author'] or 'Not individually identified'}\n- Published: {s['published'] or 'Not stated; living documentation'}\n- Review mode: {s['review_mode']}.\n- Reviewed scope: {s['review_scope']}\n- Used by: "+' · '.join(f"[{n['title']}]({quote(n['path'])})" for n in used)+'.\n\n'
    catalog+='Related: [Study index](INDEX.md).\n'
    (ROOT/'SOURCES.md').write_text(catalog,encoding='utf-8')
    for s in registry:
        s['conservative_evidence_section_words_this_pass']=evidence_totals[s['id']]
        s['evidence_word_accounting']='Whole evidence section assigned to each source used by the study; conservative bound, including original boundary statements. Source URLs and code omitted.'
    source_manifest=dict(generated_utc=generated,source_count=len(registry),source_summary_limit_words=200,sources=registry)
    (ROOT/'source_manifest.json').write_text(json.dumps(source_manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    manifest=dict(generated_utc=generated,project_date='2026-10-24',owner='studio_engineering',scope='Second Pass/Engineering Exercises only',study_count=len(notes),prose_words=total,word_count_method='Visible prose including headings and labels; fenced code and Markdown link destinations removed',source_count=len(registry),new_media_files=0,media_bytes=0,live_game_changes=False,installations=False,implementation_tested=False,studies=study_records,limitations=['No Studio runtime, multiplayer, physics, or visual playback tests performed.','All Luau and algorithm examples are illustrative.','Guerrilla publication abstract reviewed; presentation not reviewed.','No claim of permanent AI model training or guaranteed expertise.'])
    (ROOT/'study_manifest.json').write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    # Validate actual written bytes, metadata, local links, and index reachability.
    (ROOT/'validation.json').write_text(json.dumps({'status':'pending','generated_utc':generated})+'\n',encoding='utf-8')
    paths=list(ROOT.glob('*.md'))
    issues=[]
    edges={}
    local_links=0
    for path in paths:
        value=path.read_text(encoding='utf-8')
        if not value.startswith('---\n'): issues.append(f'Missing frontmatter: {path.name}')
        fm=value.split('---',2)[1] if value.startswith('---') else ''
        for key in ('title:','date:','tags:','status:','implementation_tested:'):
            if key not in fm: issues.append(f'Missing {key}: {path.name}')
        if 'Related:' not in value: issues.append(f'Missing Related: {path.name}')
        edges[path.resolve()]=[]
        for raw in re.findall(r'\[[^\]]*\]\(([^)]+)\)',value):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:',raw) or raw.startswith('#'): continue
            target=(path.parent/unquote(raw.split('#',1)[0])).resolve()
            local_links+=1
            if not target.exists(): issues.append(f'Broken link: {path.name} -> {raw}')
            elif target.suffix.lower()=='.md': edges[path.resolve()].append(target)
    visited=set()
    queue=[(ROOT/'INDEX.md').resolve()]
    while queue:
        current=queue.pop()
        if current in visited: continue
        visited.add(current)
        queue.extend(edges.get(current,[]))
    for n in study_records:
        if not 650<=n['prose_words']<=1000: issues.append(f'Word range: {n["path"]} {n["prose_words"]}')
        if digest_file(ROOT/n['path'])!=n['sha256']: issues.append(f'Hash mismatch: {n["path"]}')
        if (ROOT/n['path']).resolve() not in visited: issues.append(f'Unreachable: {n["path"]}')
    if len({n['sha256'] for n in study_records})!=len(study_records): issues.append('Duplicate study bytes')
    for sid,words in evidence_totals.items():
        if words>200: issues.append(f'Evidence summary budget exceeded: {sid} {words}')
    validation=dict(validated_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),passed=not issues,study_count=len(notes),markdown_files=len(paths),prose_words=total,prose_word_range=[min(n['prose_words'] for n in study_records),max(n['prose_words'] for n in study_records)],source_count=len(registry),local_links_checked=local_links,all_studies_reachable_from_index=all((ROOT/n['path']).resolve() in visited for n in study_records),study_hashes_verified=all(digest_file(ROOT/n['path'])==n['sha256'] for n in study_records),maximum_conservative_source_evidence_words=max(evidence_totals.values()),issues=issues,runtime_tests_performed=False)
    (ROOT/'validation.json').write_text(json.dumps(validation,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(validation,indent=2))
    if issues: raise SystemExit(1)

if __name__=='__main__':
    build()
