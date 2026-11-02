from pathlib import Path
from urllib.parse import quote
from datetime import datetime,timezone
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
if not (R/'session003-manifest-snapshot.json').exists():(R/'session003-manifest-snapshot.json').write_bytes((L/'manifest.json').read_bytes())
notes=[]
def add(n,title,sources,body,peers,sheets):notes.append(dict(n=n,title=title,sources=sources,body=body,peers=peers,sheets=sheets))
add(35,'Reunion prop inserts make a patient entrance specific',['S32'],r'''
## Observed evidence and its boundary

In the official Reunion short, sampled frames at 45 and 57 seconds isolate pie and a fork; 49 shows a cup above a Route 66 item; 53 isolates a clock. At 61–69, the diner windows and seated figure provide wider context. At 73 and 77 the food and cup return; 81 shows the hat from above, followed by the doorway at 89. These are sampled compositions, not a continuous rhythm or sound review.

The production opportunity is specific: a waiting character can be introduced through a task and its surrounding objects before their combat skill becomes the subject. The repeated food setup supplies an ordinary concern against which an interruption can be judged. That is an interpretation of the selected images, not a claim about an unseen acting transition or a director's stated intent.

## An original SMASH entrance built from an ordinary task

For a proposed character introduction, choose one physical activity the hero would plausibly continue while expecting trouble. A tactician could finish arranging equipment; an impatient brawler could test the weight of a real training object; a composed swordsman could complete a deliberate preparation. Do not give every hero a coffee cup because the reference contains one. Preserve the mechanism of attention and interruption while selecting a task appropriate to the hero.

Build four camera cards: the task, evidence of something outside it, the character's decision, and the resulting entrance. Each card must reveal information unavailable in the previous one. If the second insert merely repeats the first object's beauty, it has not earned more screen time. If the doorway appears before the viewer understands the task, the interruption may be mechanically clear but emotionally empty.

In a rigid R6 version, a hand is a block with limited articulation. A prop contact should therefore be planned at the grip or support relationship, not copied from a close-up of realistic fingers. Choose a prop size and camera distance that let the approved rig perform the action honestly. Physical props can be modeled; this does not authorize modeled hair or a change to the blocky female rig. Use matching catalog or UGC hair where needed.

## Preserve object state across the coverage

Record the prop's location, orientation and relevant condition at each cut. A cup that is lifted in one shot cannot already be standing on the table in the next unless the edit intentionally omits that action and makes the new state understandable. A weapon that changes hands requires an authored transfer or a clearly motivated ellipsis. Keep a simple continuity drawing beside the camera cards.

The important task for Claude is to name the decision. Does the character stop because they hear something, see a shadow or choose to acknowledge an opponent? This session reviewed no audio, so no sound trigger is attributed to Reunion. In the proposed scene, write the trigger explicitly and verify it in the eventual audiovisual export. A silent version must still communicate the decision if accessibility or playback conditions remove the cue.

## A focused revision exercise

Produce a rough entrance with only the actor, necessary prop and room boundaries. Review one version with every planned insert, then another with the least informative insert removed. Ask which version makes the hero's attitude clearer and which version merely takes longer. An unhurried scene is not a scene with redundant waiting; each pause must contain a new observation or a readable decision.

After the staging works, add restrained environmental movement and sound. Keep the hero's task readable. A billboard, dust burst or moving background figure should not steal the decision moment. Effects remain a supporting layer; nonmesh energy does not need to surround a character simply because the game is a fighter.

Accept the entrance when a reviewer can identify the task, interruption and decision without reading the script. Record the actual export and the reviewer response. The source images can guide composition and state continuity, but they do not prove that the new scene's pacing, prop contact or audio synchronization is successful.
''',[1,19,22,36],['PKYVvPNhRR0-s004-diner-reaction-sheet.jpg'])
add(36,'Reunion maps a lone fighter against an armed group',['S32','S36'],r'''
## What the sampled views establish

At 238 seconds, Reunion shows an elevated shooter on the left and the red-cloaked figure in the road. At 240 the camera is behind Ashe and nearby companions; 242–246 reverse toward their group with the lone figure partly foregrounded. The overhead at 256–258 restores the road and group separation. At 270–280, close face and clock views precede later weapon and movement samples. These images establish coverage choices; they do not establish exact shooting order or continuous timing.

Blizzard's 2018 announcement identifies Ashe as the Deadlock Gang leader and describes Bob, dynamite, the Coach Gun and the Viper rifle. That historical announcement supports identity and broad equipment context, not present-day balance numbers. The following staged encounter is original and is not a proposed change to the SMASH roster.

## Give each adversary a different spatial job

Plan a cinematic in which one hero faces a small group. Assign the group positions according to the pressure they create: a visible leader, a side threat that narrows escape, and a larger support figure that changes the silhouette of the group. If every actor stands on one evenly spaced line doing the same idle, the scene has more bodies but not more tactical information.

Draw the encounter from above before placing cameras. Mark the lone hero, each threat, the intended exit and one fixed environmental landmark. Then make a readable wide shot in which these relationships can be inferred. Only after that should the edit move into eyes, hands or weapon details. Close-ups intensify a known relationship; they cannot reliably replace the relationship's introduction.

The elevated threat is particularly useful as a design question. Can the hero see that position? Does the audience know more than the hero? Is the elevated actor an immediate danger or a future reveal? Answer one of these deliberately. A random extra gun in the background may create an unintended threat that the rest of the choreography ignores.

## Keep the group alive without synchronized fidgeting

For rigid R6 actors, give each background participant a simple attention target and a limited response. One watches the protagonist, another checks the leader, and a support figure guards an opening. Do not animate every head and shoulder at once. A coordinated reaction can be meaningful, but constant synchronized movement makes the cast look mechanically driven.

When the fight starts, determine which actor commits first and what prevents the others from acting simultaneously. The reason may be line of fire, a command, physical obstruction or a purposeful hesitation. Write that reason in the blocking notes. This avoids the familiar scene in which several enemies stand idle solely so the hero can defeat them one at a time.

## Translate the cinematic contract without changing gameplay rules

A cinematic can show an authored confrontation; an actual arena has player choice and interruptions. Keep those ownership modes separate. A hero reveal must not imply that ordinary abilities force multiple opponents into long uncontrollable holds. Current combat timing and approved locomotion remain in force. If the scene requires an authored hold, it needs a separately authorized cinematic context, not a hidden change to a playable move.

Create a rehearsal export from the wide camera and from the final edit. Ask the reviewer to sketch the encounter after each. If the final edit produces a different or contradictory map, inspect the cuts and foreground occlusion. If the wide view is already confusing, repair the actor positions before adding transitions, effects or dramatic zooms.

The acceptance result should name which threat was recognized, which was missed, and whether the first action felt motivated. The reference provides concrete examples of scale and angle changes, but no single camera layout should be copied blindly into a different arena. Preserve the clarity mechanism, then fit it to the actual hero, environment and number of participants.
''',[16,17,28,35],['PKYVvPNhRR0-s004-fight-geography-sheet.jpg','PKYVvPNhRR0-s004-shootout-sheet.jpg'])
add(37,'Samurai Jack separates crowded attackers by weapon shape',['S33'],r'''
## The inspected action evidence

Adult Swim's official compilation shows Jack among dark attackers against pale snow and tree trunks. At 176–178 seconds, chains and long weapons create different directions around his body. The 180 sample places him inverted above the group. At 182–190, closer views separate a reaction, an attacker and Jack's extended arm. At 192–198, the composition includes a chain across the foreground and a tree edge. This is sampled evidence, not a continuous account of every attack.

The useful visual distinction is not simply that the background is bright. The threats have different visible reach and directions. A chain can cross a broad area; a short blade commits near the body; a long weapon projects a clear line. The following exercise applies that reading to original cinematic blocking rather than reproducing the source choreography.

## Make a threat chart with visual consequences

Choose three opponents for a short authored R6 encounter. Give each a different silhouette of action: a direct thrust, a broad sweep and a delayed reach. These are animation roles, not newly authorized gameplay abilities. On a top-down drawing, mark the area each action would occupy and the route the protagonist intends to use. If every threat covers the same area at the same moment, the sequence may have no understandable escape.

Now assign an order. The first threat should produce a visible choice; the second should react to that choice; the third should exploit or fail to exploit the new position. This creates causality between opponents instead of a queue of unrelated attacks. Write one sentence explaining why each attacker acts when they do. If the sentence is only “because it is their turn,” revise the staging.

Use a different camera purpose for the wide and close views. The wide establishes the danger pattern and the available space. A close view can show recognition, grip or commitment. Return to a view that lets the audience understand the result of that decision. Do not let a series of close impacts substitute for the protagonist actually moving through the established geography.

## Rigid R6 translation

R6 cannot reproduce the source's flexible elbows, knees and torso. Translate the chosen threat through root travel, torso angle, whole-limb rotation and physical weapon orientation. The weapon must remain attached to a plausible grip while its arc stays readable. Do not bend the approved blocky limbs or replace the character rig to obtain a more literal drawing match.

For a sweep, inspect the visible weapon path and the body's commitment together. If the weapon changes sides while the torso stays square and both feet are fixed, the action may feel disconnected. For a thrust, check that the target direction is visible before the impact. For a chain-like physical prop, distinguish the prop from an energy trail; the former may use physical geometry, while ordinary energy still follows the nonmesh rule.

## A source-specific repair exercise

Create a body-and-weapon-only version against a plain background. Use three representative camera cards: group threat, protagonist choice and changed arrangement. Keep all three opponents identifiable by silhouette or position. Then remove one opponent and compare the sequence. If the scene becomes much clearer without losing its intended pressure, the removed actor was probably contributing clutter rather than a meaningful problem.

Restore the environment and check tree, pillar or wall edges. Strong vertical structures can frame an actor, but they can also merge with a weapon and obscure its reach. Move the camera or adjust the pose before adding outlines or brighter effects. A good silhouette should remain understandable at the intended game display size.

Do not claim success from stills alone. The sampled source supports the geometry questions; the authored result requires continuous playback to judge attack order, acceleration and recovery. The acceptance review should ask which threat caused the protagonist's next move and whether the other attackers remained believable during that move. Record uncertainty instead of calling every busy exchange well choreographed.
''',[6,17,29,38],['ZUOIEhiX6VE-s004-multi-opponent-sheet.jpg'])
add(38,'Samurai Jack turns a chain into a changing spatial problem',['S33'],r'''
## A bounded observed sequence

The denser official-compilation samples at 232.50–233.25 seconds emphasize a hand, chain and attached blades. At 233.50 the attacker and weapon path are visible together. At 233.75–234.25 Jack faces the incoming area; 234.50 shows his arm raised across his body, and 234.75–235.25 show the chain near that raised forearm. Later samples at 239–247 involve both fighters and a tree. The omitted frames prevent exact contact-time or continuous-motion claims.

This study focuses on the changing relationship between actor, flexible weapon and environment. It is a cinematic analysis and original authoring exercise, not instruction for performing a real weapon technique. The physical source has a highly stylized graphic treatment; its expressive anatomy is not an allowed modification of the SMASH R6 body.

## Name the constraint at each stage

An extended weapon is not just an effect that connects two points. It creates a direction of pressure, a distance relationship and potential obstruction. In an original cinematic, define a few states: free weapon travel, an actor responding to its approach, a constrained relationship, and a release or redirection. Each state should change what the protagonist can visibly do.

For every state, draw the actor's root, the weapon's important points and the environmental anchor or obstacle. If a later shot depends on a tree or column, show enough of that object before the dependence becomes the payoff. Otherwise the solution can appear to arrive from outside the scene. The environment should participate in the action rather than serve as an interchangeable background.

## Keep physical and graphic layers separate

First author the actor and physical prop relationship without energy streaks. Check grip consistency, the prop's route, and the protagonist's stance. Then decide which nonmesh marks help the audience retain the path. A short trail might reinforce direction; a bright burst might identify a commitment or contact. Neither should hide a missing attachment or a prop teleport.

If the physical chain is simplified for performance, preserve the few large-scale bends that matter to the shot. The purpose is not to simulate every link in a research exercise. It is to maintain a coherent route and believable state changes. A procedural or simulated solution would need its own validation; this note does not claim that one was built or tested.

For a rigid R6 receiver, a raised whole arm can establish a clear defensive line, but it cannot reproduce a bent forearm from the drawing. Choose a legitimate blocky pose and camera that show the intended interception or avoidance. Do not claim anatomical accuracy. The acceptance target is readable intention and spatial continuity with the approved rig.

## Design the cut around the question

A close insert of a weapon can ask where it is going. The next view must answer with an actor or location. If the edit cuts instead to an unrelated face, the viewer may lose the route. A close contact view can reveal a changed constraint, but the following wider view must show what that constraint permits or prevents. This is the concrete editorial problem supplied by the selected source images.

Build a rough six-card sequence: route introduced, protagonist recognizes it, response commits, relationship changes, environment becomes relevant, and the encounter resolves. The cards are a planning scaffold, not a required number of cuts. Combine cards when one readable shot can carry two events. Split a shot only when doing so clarifies a change that otherwise remains hidden.

## Acceptance and repair

Ask a reviewer to trace the physical prop between its important points on three chosen frames. If their route jumps sides, inspect the cut and camera axis. If they cannot distinguish a free phase from a constrained phase, improve the pose and contact evidence. If effects make the route easier to see but conceal whether the actor is attached, reduce their width or lifetime.

The eventual continuous export must be checked for interpenetration, abrupt length changes, grip drift and implausible recovery. These problems cannot be ruled out by the sampled source or a storyboard. Record them as pending tests. Any proposed playable adaptation must retain the game's existing control and hold rules; a visually interesting constraint does not authorize an extended stun.
''',[15,16,33,37],['ZUOIEhiX6VE-s004-chain-contact-sheet.jpg','ZUOIEhiX6VE-s004-weapon-routes-sheet.jpg'])
add(39,'Yoruichi presents different attack intentions with one identity',['S34'],r'''
## What the official trailer actually shows

Bandai Namco's Yoruichi character trailer separates named actions with graphic panels. The displayed explanation distinguishes a normal action from a held counter. In the 23.0–25.8 samples, the characters change pose and a circular yellow cue appears around the exchange. The following section at 26.2–27.4 changes its label and shows a rushing encounter with a brighter contact image. These images and captions do not establish exact active frames, hitboxes or present-day balance.

The useful character lead is a close-range specialist whose presentation can distinguish an approach from a response. This is a candidate research direction, not approval to add Yoruichi to the roster or copy another game's inputs. The source is a game adaptation of a character; its mechanics should not be presented as universal canon.

## Distinguish intention before spectacle

For an original rigid R6 hero study, design two actions that share a visual identity but answer different situations. One commits forward toward a target. The other waits for a meaningful trigger and then responds. Give them different anticipation silhouettes and different routes into recovery. If both begin with the same crouch, flash and camera snap, the player may have no useful way to distinguish their intent.

A forward commitment should show where the character is going before the brightest contact. A response should show what the actor is attending to and why the reply begins. Avoid calling a defensive action a counter merely because a caption says so. The animation and VFX need a readable relationship to the incoming event, and the gameplay logic would need a separately verified trigger.

Use the existing combat rules when developing any actual move. Do not import the other game's hold durations, hitstun, damage values or input mapping. In particular, a dramatic counter scene must not silently become an unlimited lock on another player. The source supplies a presentation problem; it is not a balancing specification for SMASH.

## A rigid-body comparison exercise

Create a neutral side-view blockout of the two actions using the same R6 model, camera distance and target. In the first pass, disable effects and labels. Ask a reviewer which action advances and which action answers. If they cannot tell, adjust the root travel, torso facing and whole-arm preparation before adding a distinguishing color.

Then add one nonmesh cue per phase. A small anticipation mark can identify preparation; a path mark can identify travel; a contact accent can identify the interaction. Keep these roles separate. A full-body aura that remains equally bright throughout the entire action communicates identity but may communicate little about its current phase.

The source character's flexible posture is not a reason to add knees or elbows to R6. Preserve the intended direction and pose contrast with the available joints. Female heroes use the same approved blocky R6 structure. Hair must come from a suitable real catalog or UGC asset, rather than a modeled substitute created to mimic the trailer.

## Present the moves honestly in a trailer

The source's labeled sections suggest an educational trailer format: identify the situation, show the action and let the consequence remain visible. In a SMASH reveal, show an uninterrupted example when the timing relationship matters. A sequence of disconnected impact frames may advertise power but fail to teach the difference between a rush and a counter.

Keep production labels separate from player-facing design. Working names, event markers and source timestamps belong in the director packet. The final UI should respect the approved Theme089/Inked Steel design. Do not paste the source trailer's graphic layout or terminology into the live interface as an incidental part of animation research.

Acceptance requires a viewer to distinguish both intentions without a written explanation and to identify when each action has ended. The authoring result still needs actual playback, export and runtime checks. This session provides a visual and caption-based reference study, not proof of timing quality or a tested Yoruichi implementation.
''',[4,8,29,41],['MUKNiK5g-RM-s004-overview-sheet.jpg','MUKNiK5g-RM-s004-attack-detail-sheet.jpg'])
add(40,'Deadpool graphic comedy needs an explicit visibility contract',['S35','S37'],r'''
## Distinguish a deliberate obstruction from accidental clutter

The official Deadpool reveal shows a booklet-like interface at 59–61 seconds. At 65–67, comic faces and impact graphics overlap a combatant; later samples return to third-person combat. The official character page explicitly describes a vision-disruption ability and a damage-based way to end that disruption. That explains why some obscuration can be intentional. It does not prove that every busy frame in the trailer is desirable, nor establish how a different game's effect should behave.

The character opportunity is theatrical comedy that acknowledges the presentation itself. The production risk is that a funny graphic can hide the action the player needs to understand. A polished adaptation requires a contract: whose view changes, why it changes, how long it lasts, how it ends and what essential information remains available. Without that contract, “comic style” can become a blanket excuse for unreadable combat.

## Separate three kinds of graphic

For an original cinematic test, classify each graphic as identity, impact or deliberate disruption. Identity graphics establish personality but should not automatically block the target. Impact graphics emphasize an already established contact. Disruption graphics alter what a participant can perceive and therefore require explicit gameplay authorization and counterplay design. The same art asset can serve different roles, but the roles must not be confused in the implementation brief.

Build a three-beat visual gag in which the hero notices the audience, attempts a flourish and has to return to the fight. Keep the combat positions understandable before and after the gag. The humor should be a character choice, not a random sticker attached to a hit. Do not assume the source's dialogue or sound timing from these silent samples; write and later review the new audiovisual timing directly.

## Respect the R6 body and existing interface

A rigid R6 performance can communicate a boast through torso orientation, head direction, a held whole-arm gesture and a deliberate stance change. It does not need face rig complexity or constant limb jitter. Choose a pose that reads with the approved blocky body before letting a large graphic carry the whole joke.

Keep graphic authoring within its proper scope. Figma can support flat layout and art, while the existing effects pipeline handles the effect's placement and timing. This is not a claim that any particular export button or runtime property was tested. Inspect the actual installed Forge contract when implementation begins. Ordinary energy remains nonmesh; physical weapons and props have their separate allowance.

The approved Theme089/Inked Steel UI stays intact. A cinematic character gag is not authorization to redesign health bars, ability icons or the global interface. If a playful overlay is proposed, document it as a local, temporary treatment with a cleanup boundary. It must not persist after the scene, death, cancellation or return to normal play.

## A visibility comparison that can fail

Author the same short encounter with the graphics hidden, with only impact accents, and with the complete gag. Use the same actor motion and camera in all three. Ask where the target is, which action landed and where control returns. If those answers degrade only in the complete version, identify the exact layer and interval responsible rather than reducing every effect equally.

For an intentionally obstructive playable ability, the question changes: is the obstruction signaled, bounded and removable according to approved rules? That is a separate design review, not an automatic exception granted by this note. Do not copy the reference game's stun, damage, cooldown or invulnerability behavior into SMASH.

The acceptance result should preserve the joke while clearly distinguishing presentation from game state. A trailer can demonstrate a character's personality, but a busy promotional edit cannot substitute for testing readability in a real match. This study remains sampled visual research plus an official text check; no audio, continuous playback or runtime behavior was reviewed.
''',[8,15,23,32],['6Y1sQPyhz5s-s004-graphic-gag-sheet.jpg','6Y1sQPyhz5s-s004-overview-sheet.jpg'])
add(41,'Candidate tactics should produce different cinematic decisions',['S34','S36','S33'],r'''
## Candidate status and evidence boundary

This is a design exercise for three research leads: Ashe, Yoruichi and Samurai Jack. Their official material is studied elsewhere in this batch. None is being added to the live roster. The purpose is to test whether character research changes the decisions in a scene, rather than merely changing costume, color and weapon labels on one generic animation.

The three sketches below are original proposals for comparing tactical identities. They are not canonical move lists, copied ability specifications or claims that a finished implementation exists. Use the source studies for the bounded observations and retrieve deeper character material before approving a full moveset.

## Ashe lead: position and command

Explore a scene in which the character's main advantage is control of space through allies, range and preparation. The dramatic decision is where to stand and when to commit, rather than how many flips to perform. A proposed intro might establish a chosen firing lane, a glance toward an ally and a delayed commitment after an opponent crosses a visible boundary.

The camera should let the audience understand that boundary. A low angle can communicate authority, but it cannot replace a useful view of the lane. A wide composition should show why a retreat or lateral move matters. If a large companion participates, assign that companion a clear position and action, rather than making it appear solely as a sudden effect at the payoff.

For an R6 adaptation, emphasize stance, weapon line and decisive turns. Do not add unnecessary bouncing to make the idle seem alive. A precise stillness followed by a purposeful whole-body turn may better support the proposed identity. This remains a cinematic candidate sketch, not a specification for firearm mechanics or live abilities.

## Yoruichi lead: distance changes and response

Explore a scene in which the important choice is when to close distance and when to let an opponent commit first. The camera should preserve the start and destination of a fast approach. If a character seems to disappear, the audience still needs enough information to understand where the next interaction occurs and which way the recipient faces.

Draft two alternative scenes with the same encounter: one uses a proactive approach, the other a reactive answer. Keep their final contact location similar so the difference must be carried by preparation and causality. The comparison tests whether the identity is expressed through decision-making rather than only through a purple or yellow trail.

The approved female R6 geometry remains blocky. A fast female hero does not require a different anatomical rig, new elbow bends or modeled hair. The proposal should explain which pose compromises preserve direction and confidence with the actual available controls.

## Samurai Jack lead: economy and environmental use

Explore a scene in which the hero seeks a clear route through competing threats, making a small number of deliberate commitments. The environment should matter. A pillar, branch or doorway can define an opening or obstruction, but it must be introduced before it becomes a convenient solution.

Use a quiet recognition pose before a decisive action. That pause should contain a readable attention target and a changed plan, not a generic freeze. If several opponents are present, explain why each threat is active or delayed. Avoid presenting enemies as disposable waiting mannequins around a central hero.

The rough pass should work with body and physical weapon alone. Add nonmesh accents only where they clarify trajectory, pressure or a change of state. Do not make the weapon's energy brighter than the question the scene is asking. The research goal is economical action, not universal minimal effects.

## A comparison Claude can execute honestly

Give all three candidates the same arena, opponent count and rough duration. Ask Claude to produce a decision map for each: what information the hero notices, what risk they choose, what action follows and what consequence changes the scene. Reject maps that differ only in terminology. Then block a few representative poses with the approved rig and assess their silhouettes without costume color.

Keep candidate approval, implementation and evidence review separate. A successful concept comparison does not establish a finished moveset, correct character lore, tested balance or actual animation quality. The next step is deeper primary character research followed by an authorized isolated authoring test. Record the candidate's distinctive decisions and unresolved questions rather than claiming the research has already made the agent an expert.
''',[36,37,39,14],[])
sources=[
dict(id='S32',title='PlayOverwatch — Reunion animated short',url='https://www.youtube.com/watch?v=PKYVvPNhRR0',state='Official video-only file; overview and targeted still samples visually inspected; no continuous/audio review'),
dict(id='S33',title="Adult Swim — Samurai Jack's Best Fights",url='https://www.youtube.com/watch?v=ZUOIEhiX6VE',state='Official video-only compilation; selected early fight samples visually inspected; full compilation not watched'),
dict(id='S34',title='Bandai Namco — Yoruichi Shihoin character trailer',url='https://www.youtube.com/watch?v=MUKNiK5g-RM',state='Official video-only trailer; sampled frames and on-screen captions inspected; no active-frame verification'),
dict(id='S35',title='Marvel Rivals — Deadpool character reveal',url='https://www.youtube.com/watch?v=6Y1sQPyhz5s',state='Official video-only trailer; sampled compositions inspected; no continuous/audio review'),
dict(id='S36',title='Blizzard — Ashe introduction at BlizzCon',url='https://news.blizzard.com/en-us/article/22649421/new-overwatch-hero-ashe-reunites-with-an-old-acquaintance-in-latest-animated-short',state='Official 2018 announcement body read; historical identity/equipment context, not current balance'),
dict(id='S37',title='Marvel Rivals — Deadpool official character page',url='https://www.marvelrivals.com/20260115/41360_1281973.html',state='Official body sections on role labels and vision disruption read; values not imported into SMASH')]
for s in sources:s.update(session='004',derived_word_budget=200,summary_policy='Bounded short source observations only; majority of studies are original production interpretation and proposed exercises. No verbatim quotation.')
src={s['id']:s for s in sources};names={int(p.name[:2]):p.name for p in L.glob('[0-9][0-9] *.md')};names.update({n['n']:f"{n['n']:02d} {n['title']}.md" for n in notes})
for n in notes:
 p=L/names[n['n']]
 if p.exists():raise RuntimeError('Refusing to overwrite '+str(p))
 t=f'---\ntitle: {json.dumps(n["title"])}\ndate: 2026-10-25\ntags: [smash-universe, cinematics, visual-study, r6-animation]\n---\n\n# {n["title"]}\n\n'+n['body'].strip()+'\n\n## Sources and local evidence\n\n'
 for sid in n['sources']:
  s=src[sid];t+=f'- [{s["title"]}]({s["url"]}) — {s["state"]}.\n'
 for sheet in n['sheets']:t+=f'- [Inspected contact sheet]({quote("Media/"+sheet,safe="/")})\n'
 if n['sheets']:t+='- [Exact source/time and decoded-image receipt](Records/session004-video-samples.json)\n'
 t+='\nRelated:\n\n'
 for peer in n['peers']:t+=f'- [{names[peer][3:-3]}]({quote(names[peer])})\n'
 t+='- [Lane index](INDEX.md)\n';p.write_text(t,encoding='utf-8')
p=L/'INDEX.md';t=p.read_text(encoding='utf-8');t+='\n\n## Session 004 — finished action, ensembles and character decisions\n\nSeven new studies use fresh official Reunion, Samurai Jack, Yoruichi and Deadpool visual material. Source-specific observations are separated from original SMASH proposals. Candidate characters remain research leads; no roster, live game, rig or interface changes were made.\n\n'
for n in notes:t+=f'- [{n["title"]}]({quote(names[n["n"]])})\n'
t+='- [Session 004 evidence and limits](Session%20004%20evidence.md)\n';p.write_text(t,encoding='utf-8')
(R/'session004-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
(R/'session004-sources.json').write_text(json.dumps(dict(session_start_utc='2026-10-25T10:59:27Z',sources=sources),indent=2,ensure_ascii=False),encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'))
for s in sources:
 if not any(o['id']==s['id'] for o in ledger['sources']):ledger['sources'].append(s)
ledger['session004_limits']='Four official video-only sources sampled as stills; two official text bodies checked. No continuous viewing, audio, gameplay or animation test.'
(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
print('Wrote seven source-specific studies and owned index/source ledger.')
