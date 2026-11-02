from pathlib import Path
from urllib.parse import quote
import json,re
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
if not (R/'session004-manifest-snapshot.json').exists():(R/'session004-manifest-snapshot.json').write_bytes((L/'manifest.json').read_bytes())
sources=[
dict(id='S39',title='Jin Kum — Nimona storyboard-plus production account',url='https://www.linkedin.com/posts/jin-kum-a8340217_nimona-fight-sequence-storyboard-plus-reel-activity-7315743099488514049-wsMo',state='Creator post body read previously and reused; linked reel newly inspected this session',new_body_read=False),
dict(id='S40',title='Jin Kum — Nimona fight sequence storyboard-plus reel',url='https://www.youtube.com/watch?v=jRwfcPj_-qs',state='Creator-linked preproduction reel downloaded; sampled stills inspected; not a finished-film comparison',new_body_read=False),
dict(id='S41',title='Capcom Street Fighter — Marisa character guide',url='https://www.youtube.com/watch?v=kZiy7hkBPIY',state='Official guide video sampled, including cinematic ending; captions inspected; no live balance verification',new_body_read=False),
dict(id='S42',title='Capcom Street Fighter — Manon character guide',url='https://www.youtube.com/watch?v=On9nmbUvCTw',state='Official guide video sampled, including paired action and cinematic presentation; no active-frame or balance verification',new_body_read=False),
dict(id='S43',title='Delphine Zombo — Manon entrance and super-art animation',url='https://delphinezn.artstation.com/projects/OGWkz6',state='First-person animator account read; creator Vimeo embed unavailable with401, not visually reviewed',new_body_read=True),
dict(id='S44',title='Erik Aadahl interviewed by Miguel Isaza — animation sound design',url='https://designingsound.org/2010/03/16/erik-aadahl-special-animation-sound-design-exclusive-interview/',state='Primary participant interview body read; no audio audition or listening test',new_body_read=True),
dict(id='S45',title='Capcom Street Fighter — Akuma teaser trailer',url='https://www.youtube.com/watch?v=3sAU1fPK0K4',state='Official finished teaser downloaded and sampled; no continuous playback or audio review',new_body_read=False)]
for s in sources:s.update(session='005',derived_word_budget=200,summary_policy='Bounded source anchor only; majority original production proposals. No full transcript or quotation. Prior discovery is not relabeled as newly watched evidence.')
notes=[]
def add(n,title,ids,peers,sheets,body):notes.append(dict(n=n,title=title,sources=ids,peers=peers,sheets=sheets,body=body.strip()))
add(43,'Nimona rough fight boards assign action before detail',['S39','S40'],[6,17,28,42],['jRwfcPj_-qs-s005-overview-sheet.jpg','jRwfcPj_-qs-s005-team-action-sheet.jpg'],r'''
## A creator reel with a specific evidence boundary

Jin Kum's creator post describes expanding a Nimona storyboard before translation into 3D, with some ideas absent from the final film. In the linked reel, samples at 18–24 seconds alternate a weapon threat, an extended arm and a colored sweeping accent. At 28–38, wider drawings separate a swordsman, opponents and a pink animal form. These are preproduction drawings. No shot-by-shot match to the released movie or continuous timing judgment is claimed.

The useful production problem is whether the director can assign a readable action to every participant before adding a polished rig and environment. A rough drawing can expose unclear ownership quickly. It is not valuable because roughness itself makes animation better; it is valuable when it lets a specific decision change while that change is still cheap.

## Assign the action and the question

For an original two-hero encounter, give each hero a different responsibility. One could protect a route while the other draws attention away from it. Name the threat that each actor notices, the action they attempt and the consequence that changes the partner's options. If both heroes are merely attacking whoever is nearest, a montage may look busy without communicating teamwork.

Make a small set of composition cards with roots, facing arrows, hand or weapon lines, and the necessary environmental boundary. Use neutral stand-ins before costume design. The cards need to show which actor owns the next important event. A colored annotation may help the director track that ownership, but it is production notation rather than a demand for colored energy in the final game.

At each proposed cut, ask what the audience is waiting to learn. If the previous view establishes an incoming threat, the next view should reveal a response or a consequential failure. A close-up that merely looks dramatic can delay the answer without adding meaning. Preserve the source's lesson of clear visual questions while making a new sequence suited to the approved game.

## Transfer the plan into rigid R6 honestly

Separate a drawing's dramatic function from its anatomy. A drawn shoulder curl or curved spine may indicate compression, confidence or avoidance. In R6, express that function through root travel, torso orientation, head direction and whole-limb placement. Do not invent extra elbows, knees or a flexible torso to make the tracing fit.

Use the approved rig for both male and female heroes and retain approved locomotion. A cinematic action can have its own authored pose sequence without quietly replacing the movement system. Matching catalog or UGC hair remains a separate asset requirement. Character-specific shape and costume do not excuse a different underlying rig contract.

Once the first rough camera pass exists, compare it with the cards. If the intent has become unclear, identify the translation loss: an arm now merges with the torso, a root route crosses another actor, or a camera crop removes the action owner. Fix that loss instead of adding a trail that asks the audience to infer the missing body action.

## A review that produces useful revisions

Ask a reviewer to describe the encounter without character names. They should be able to say who creates an opening, who uses it and who pays for a failed decision. Record the first place where their description differs from the plan. That location is a concrete revision target; a general request for more excitement is not.

Revise one variable at a time. Change the actor assignment, then the route, then the camera, while keeping the intended outcome stable. Preserve rejected versions with a sentence explaining the problem they exposed. This prevents Claude from returning to the same attractive but confusing composition after another polish pass.

Accept the plan only when it survives the actual R6 blockout and a rough continuous export. The creator reel supports preproduction reasoning, not proof that a SMASH scene has good spacing, collision, sound or runtime behavior. Those remain later checks, and the source's unfinished or discarded ideas must never be presented as verified final-film choreography.
''')
add(44,'Marisa separates reach support and impact framing',['S41'],[4,5,6,18],['kZiy7hkBPIY-s005-heavy-contact-sheet.jpg','kZiy7hkBPIY-s005-cinematic-contact-sheet.jpg'],r'''
## The sampled source is a guide and a cinematic presentation

Capcom's Marisa guide shows a raised leg near Ryu at 12.2 seconds, a lowered recipient at 12.6, a new preparation at 14.6, an extended leg with a contact accent at 15, and an airborne recipient at 15.4. Later samples at 46–48.8 place Marisa over a grounded opponent from several close angles. These are distinct sampled examples, not one continuous combo or measured active-frame sequence.

The production question is how a powerful character remains readable when the camera gets close. Apparent strength can come from a clear support relationship, a committed route and a visible consequence. It does not require every joint to move rapidly or every shot to shake. The original exercise below tests those elements separately.

## Establish reach without cheating the body

Draw the starting root and the intended contact location in a neutral side view. Determine which part of the route is root travel and which part is whole-limb swing. If the limb alone cannot reach, either adjust the root path, change the starting distance or redesign the action. Extending an R6 limb's apparent length through an unexplained scale change is not a valid fix.

For a kick, identify the supporting leg and the direction of the torso counterbalance. A rigid leg cannot reproduce the source's knee articulation, so the adaptation must preserve the large direction and weight transfer with the allowed controls. Avoid copying the exact pose while silently relying on anatomy the rig does not possess.

Inspect the preparation and recovery as carefully as the contact. A heavy action needs a reason to begin from its starting stance and a credible route into the next state. Do not insert an unrelated bounce after impact because the pose otherwise feels still. If a recovery is needed, state which balance or facing problem it solves.

## Let the close camera inherit proven geography

After the side-view action is understandable, choose a cinematic angle that adds character attitude. A lower angle can emphasize commitment; a close recipient view can emphasize the impending consequence. Neither replaces the need to know where the bodies and support surface are.

Write an entry condition for the close shot. The attacker, recipient and prop positions must agree with the preceding coverage. Record which contacts are visible and which are outside the crop. An unseen foot still needs a sensible support state even if the final shot cannot prove it. Use a diagnostic wide angle to catch problems that the beauty view hides.

A change from a standing exchange to a grounded cinematic is a state transition, not just another camera key. The source guide contains multiple examples and edits; it does not authorize linking them into a new uninterrupted move or importing their gameplay control rules. Any actual SMASH move must preserve the current dated combat constraints.

## Separate three kinds of polish

First review reach and support with all effects hidden. Next review the camera with the same motion. Finally add a limited nonmesh accent that makes the intended contact easier to identify. If the accent is doing the work of hiding a miss, return to the first pass.

Use sound only after deciding which event it should reinforce, and audition the real export. This source review did not include audio, so no claim is made about the guide's punch sound, loudness or synchronization. A louder impact cannot prove that the body motion is forceful.

The acceptance question is concrete: can a viewer identify the preparation, the committed contact direction and the resulting state from the final framing? Then inspect support and attachment independently. Reject an impressive close-up if its wider view reveals root sliding, a drifting recipient or a limb passing through the wrong part of the body. The next authoring test should record both views, the exact defect and the repair, rather than merely scoring the scene as powerful.
''')
add(45,'Manon paired throws require one shared spatial plan',['S42'],[6,15,16,34],['On9nmbUvCTw-s005-paired-throw-sheet.jpg','On9nmbUvCTw-s005-overview-sheet.jpg'],r'''
## What the selected frames establish

In Capcom's Manon guide, the 19.4–20.2 second samples show the two fighters closely paired, with a tighter camera at 19.8. At 20.6 the recipient is inverted; by 21.4 he is low at the edge of the frame while Manon is upright. Separate later samples introduce a more theatrical presentation. The selected stills do not establish grip forces, exact contact timing or a complete uninterrupted throw.

The authoring problem is that two independently attractive animations can fail when they must share a contact. A hand can appear correct in each actor's local preview and miss the partner once the characters are positioned together. The pair needs one spatial plan and explicit transition states.

## Define the relationship before animating details

For an original paired cinematic, record the two starting roots, facing directions and intended interaction location. Choose the controlling relationship for each phase. Initially both actors may stand independently. During a planned contact, one actor's motion may be staged relative to the other. After release, their motion separates again. Write these phases down before refining poses.

Identify a small number of important contact points. A rigid R6 arm does not contain a fully articulated hand, so do not design a close finger-lock shot that the model cannot support. Choose a readable grip region and camera scale appropriate to the actual geometry. Physical props may provide clearer handles when the character's approved fiction supports them.

Use a shared scene to review the pair. Playing two clips separately and assuming their durations match is insufficient. The relevant question is whether their spatial and temporal relationships match at each important event. A single synchronized start does not prevent drift later in the action.

## Treat a cinematic camera cut as an additional constraint

List what must remain continuous at a cut: which side each actor occupies, who faces the camera, where the interaction sits, and what surface supports the pair. If the shot changes scale, preserve the relationship rather than merely making both characters fill the new frame.

An insert can clarify a grip or reaction, but it can also conceal a mismatch. Review the uncropped scene at the same time. If the animation only works when the partner's root is offscreen, the setup needs repair. Do not solve the problem by independently teleporting both actors at every cut unless a deliberately designed transition makes that discontinuity meaningful and safe.

For a gameplay adaptation, camera ownership and player control are separate design decisions. A dramatic pairing does not grant an unlimited opponent lock. Retain the current hold, recovery and launch rules and their named exceptions. A launch is not automatically a knockdown, and a cinematic pose does not define the actual gameplay state.

## A practical failed-pair diagnosis

Review three exports: a fixed wide diagnostic view, the intended camera, and a version with contact markers visible only for production review. If the grip slips in the wide view, inspect the relative actor path. If it is stable wide but appears detached in the intended camera, inspect perspective and occlusion. If the body relation holds but the release looks abrupt, inspect the transition from paired to independent motion.

Keep the visual markers out of the shipped scene. Their purpose is to make a defect measurable during authoring, not to expose implementation details to players. Record which relation failed and at what exported frame; avoid saying only that the throw looks weird.

Acceptance requires the pair to remain readable through entry, contact, release and recovery. Review interruption paths separately so cancellation cannot leave a participant attached, hidden or under the wrong camera. This note is an original production method supported by sampled presentation evidence. It does not claim that a paired R6 animation, runtime attachment system or safe interruption mechanism was implemented or tested.
''')
add(46,'Authored entrances turn captured motion into character',['S43'],[1,19,25,35],[],r'''
## A first-person animator account

Delphine Zombo describes Manon's entrance as beginning with a motion-capture walk and pose, then being reshaped through her own catwalk and dance experience. She identifies added character gestures and manually keyed facial work. Her linked Vimeo entrance was unavailable in this session, so this study relies on the written account rather than pretending to have inspected that performance.

The useful distinction is between a motion source and a directed character performance. A capture can provide a practical starting rhythm, but the final entrance still needs an attitude, an attention target and a decision. The following exercise adapts that production principle to the approved rigid R6 system rather than attempting to copy realistic hips, fingers or facial anatomy.

## Give the entrance a playable reason to exist

Choose what the character wants the other people in the scene to believe. A confident hero may deliberately occupy a space; a suspicious hero may inspect it before committing; an impatient hero may interrupt someone else's performance. Write the intention as an observable behavior rather than a personality adjective alone.

Use a short entrance with a beginning, a change of attention and a settled result. The result might be a stance facing the opponent, a weapon presented, or a deliberate refusal to acknowledge the crowd. Each choice should influence the route and timing. A generic walk followed by a random pose does not become character-specific because the costume is accurate.

In an actual project, preserve approved locomotion. This is a separately authored cinematic entrance, not an invitation to overwrite the existing walk cycle. Make the transition back to ordinary movement explicit so the performance does not leak into normal controls or leave the root offset incorrectly.

## Work within the R6 expressive vocabulary

Use head direction, torso angle, whole-arm gesture, root placement and pauses with a clear attention target. A raised chin can be expressed through head orientation; a confident presentation can use shoulder and arm placement; a change of thought can redirect the entire body. These are available channels even without facial animation.

Do not create a special flexible rig for a female hero. The same blocky R6 structure applies. If the reference's appeal depends on detailed hands or facial expressions, transfer the intention into a different readable gesture or choose a more suitable camera scale. Matching catalog or UGC hair remains an asset requirement, not a modeling shortcut.

Separate the body's main statement from secondary activity. A prop, cloth element or small nonmesh accent may support the entrance, but it should not carry a personality that the body never communicates. Start with a plain rig and minimal environment so the performance can be judged without those supports.

## Compare authored choices instead of asking for more flair

Make two alternatives with the same start and end positions. In one, the character notices the opponent early; in the other, they deliberately delay acknowledgment. Keep the camera and approximate duration stable. Ask a reviewer what the character seems to think of the opponent and which visible action caused that reading.

If both alternatives read identically, the difference may be too small or hidden in an unreadable part of the body. If one reads as nervous instead of dismissive, examine the frequency of direction changes and the stability of the settled pose. Rapid repeated adjustments can look indecisive even when each individual key seems polished.

Record the selected intention and the reason for rejecting the other version. This gives Claude a precise target for cleanup. It also prevents a later request for smoother motion from erasing a deliberate hesitation or attitude change.

The entrance is accepted only after the actual export communicates the intended relationship and returns cleanly to the approved game state. The source account supports the importance of authored choices after capture; it does not prove that a new entrance is appealing, that the inaccessible reel has been watched, or that a different rig's anatomy can be copied directly into R6.
''')
add(47,'Give combatants different sonic materials',['S44'],[9,23,41,48],[],r'''
## What the sound designer reports

In Miguel Isaza's interview, Erik Aadahl describes Kung Fu Panda characters through different sonic palettes and contrasts Po's elastic deflection with Tai Lung's force. He also explains that an initially aggressive treatment was revised toward a more playful, less punishing experience. This is a participant's production account. No source audio was auditioned in this session.

The original SMASH problem is how to make two combatants recognizable without giving each one a louder version of the same impact. Character identity can come from material, articulation, pitch movement and the relationship between preparation and contact. Those choices need to support the character and the game rather than advertise the sound library.

## Build a small identity palette

For a proposed character, identify three roles: movement preparation, successful contact and recovery or release. Describe each role in plain perceptual terms. A precise technological fighter might have a short controlled preparation and a clean mechanical release. A blunt physical fighter might have a heavier transient and a different decay. These are original design directions, not copied source recipes.

Keep the palette small enough to remain recognizable. Adding a new unrelated sound to every move can dilute identity. Conversely, repeating one identical impact for every action can make different moves feel interchangeable. Variation should preserve the character's common material and change according to the specific action's purpose.

Distinguish the physical weapon or prop from ordinary energy. Their sounds can interact, but a glowing trail does not necessarily need its own constant tone. The visual effects remain within the nonmesh policy where applicable. Sound selection does not authorize adding unapproved mesh effects or changing combat behavior.

## Direct sound against the actual body event

In the cinematic packet, name the visual event each important sound supports. Is it preparation, acceleration, contact, a change in pressure, or the end of a hold? Do not label every event simply as impact. A preparation sound that continues unchanged through the release can obscure the shape of the action.

Review body motion without sound first to confirm the action is understandable. Then audition the complete export. If the sound makes a visibly weak contact seem strong, record that as a dependency rather than claiming the animation is fixed. If the animation works but the sound suggests a different material or scale, revise the palette.

Use the current owner preference that Battle Beast's obnoxious hit sound needs restraint as a concrete guardrail. The remedy is not automatically to lower every sound equally. Identify which layer, repetition, tonal feature or transient makes the action unpleasant, then compare a controlled alternative in the actual scene.

## An original comparison exercise

Choose one short exchange and prepare two coherent sound palettes at comparable listening levels. Keep the animation, camera and edit unchanged. Ask a listener to describe each combatant's perceived material and attitude without naming the character. Ask which action feels like the main event and whether any repetition becomes tiring.

Test the result in the intended playback conditions as well as a focused review environment. A dense match can mask a detail that is obvious in an isolated cinematic. Preserve the information needed for gameplay and let decorative character texture yield when necessary. A source film's mix is not a ready-made Roblox mix specification.

Acceptance requires documented listening results, not a waveform screenshot or an untested adjective list. This session supplies the source-backed rationale and a production experiment; it does not claim that any sounds were created, auditioned, licensed or integrated. The next useful artifact is a small named palette with event assignments and an actual before-and-after export, keeping the current character rules and approved interface unchanged.
''')
add(48,'Judge sound scale in the actual playback context',['S44'],[9,12,23,47],[],r'''
## A primary account of a misleading review condition

Aadahl's interview describes a Monsters vs. Aliens review in which effects felt too small on the editorial room's stereo playback alongside dialogue and temporary music. A fuller multichannel presentation changed that assessment. He also describes supplying effects mixes during the picture's development. The source supports checking review conditions; it does not establish a universal mix target for games.

For SMASH, the practical problem is that a request such as make it bigger can refer to several different failures. The effect may be masked, too brief, too narrow in its perceived material, incorrectly timed, or merely heard under different playback conditions. Increasing volume before diagnosing the cause can make the final scene worse.

## Make the review reproducible

Attach a short context card to a sound review. Identify the exact exported scene, playback device or route, whether music and dialogue are enabled, and the comparison version. Keep the listening level consistent for an A/B judgment. The goal is not to prescribe a particular loudness number in advance; it is to prevent two different conditions from masquerading as a creative disagreement.

Ask the reviewer what event should feel large and why. A towering environmental collapse, a precise single strike and a character's quiet decision do not need the same sonic treatment. The scene's scale should follow its story and gameplay purpose. Constant maximum intensity removes the contrast that lets a meaningful event stand out.

If a cue works alone but disappears in the full scene, inspect masking and priority. If it sounds detached from the body, inspect synchronization and perspective. If it dominates every viewing, inspect duration, repetition and contrast. These diagnoses lead to different changes and should not be collapsed into one request for louder audio.

## Use temporary sound as an explicit hypothesis

A temporary track can help the team understand a proposed rhythm, but it must be labeled temporary. Record which parts are timing guides, which are character ideas and which are placeholders awaiting approved media. Do not let a placeholder become an unnoticed dependency that cannot be delivered or legally reused.

Keep the animation and camera event map readable without the temporary track. When a sound is intended to trigger a character reaction, the actor's attention change must be authored at a known point. Later replacement of the sound should not require guessing which gesture was meant to answer it. Eclipse and Forge timing work should refer to the same named scene events when those tools are used.

This note does not claim that those installed tools expose a particular audio feature or that an export was tested. Inspect the actual project and available tooling at implementation time. The research role is to make the handoff precise enough that a test can reveal a real mismatch.

## A small revision protocol

For one approved scene, hold the picture fixed and compare the existing mix with one targeted repair. Change the suspected cause only: shorten a competing tail, shift an onset to the correct event, reduce one masking layer, or revise the cue's material. Save both exports with meaningful names and record the listener's response.

Then test the chosen version under the expected player listening conditions. A cinematic may be heard through headphones, ordinary speakers or a noisy environment. A cue that relies entirely on one playback characteristic may lose its intended meaning elsewhere. The test should preserve the important event even when decorative detail is less audible.

Acceptance is a recorded comparison that improves the intended event without damaging dialogue, accessibility or comfort. It is not a claim that all listeners will agree or that a film studio's playback setup has been reproduced. No audio was listened to during this research session, so these procedures remain proposed. They are designed to turn an ambiguous quality complaint into a specific authoring decision and a repeatable review.
''')
add(49,'Akuma teaser makes the environment a witness',['S45'],[1,2,21,35,42],['3sAU1fPK0K4-s005-overview-sheet.jpg','3sAU1fPK0K4-s005-environment-force-sheet.jpg'],r'''
## The inspected teaser compositions

Capcom's Akuma teaser samples show candles at 13 seconds, a cavern and small central figure at 21, a close character view at 45, and a large statue-like form at 61–63. At 69–71, a red graphic treatment surrounds a forward fist. Wider samples at 73–75 show the character, large environmental forms and fragments; 77 returns to a close view. Sparse stills do not establish exact impact timing, destruction causality or the sound design.

The original direction problem is how an environment can make a character's preparation feel consequential. A room should do more than provide an attractive color palette. Its scale, relevant objects and visible state can give the audience something concrete against which to judge the character's decision.

## Introduce the witness before changing it

For an original heavy-character teaser, choose one environmental object whose state can be understood immediately. It might be a suspended training weight, a physical barrier or a large static monument. Establish its location and relation to the actor before the decisive action. Do not introduce a convenient object only in the impact frame.

Use a wide composition to establish scale and a closer view to establish intention. The wide view needs enough information to locate the character; the close view needs an attention target or physical preparation. If the actor merely poses while unrelated background effects intensify, the scene may advertise power without making any event intelligible.

Record the object's state in the director packet: whole, stressed, displaced or broken, as appropriate to the proposed story. The exact states depend on the scene. They should be visible changes that the camera can communicate, not a list of decorative particles added after animation.

## Keep the performance and environment synchronized

Author the body action first against a simple proxy for the relevant object. For rigid R6, use a clear whole-body preparation, committed route and resulting stance. Do not copy a realistic shoulder compression by distorting the approved body. The current high-jump spin-haymaker reference also must not be replaced by a low lunge because a new heavy-character teaser happens to use a grounded action.

Identify what the audience should see before any nonmesh energy becomes bright. A directed arc can reinforce the route; a brief accent can mark a change; atmosphere can reveal depth. None of these should conceal the fact that the fist missed the object or that the object changed state before the action reached it.

Physical sets and debris have their own modeling allowance. Ordinary energy remains nonmesh, with the established construct exception handled separately. The teaser's sophisticated render treatment is a visual reference, not permission to duplicate its technical pipeline or a claim that Roblox supports the same shading operations.

## Give the aftermath a distinct job

After the decisive event, show enough of the new situation for the viewer to understand the consequence. This could be a changed opening, displaced weight or a character who has become newly visible. Avoid ending every teaser on the brightest frame. Without a result, the preparation can feel like a promise that was never answered.

The aftermath should also preserve continuity. If an environmental piece has moved, keep it in the correct later location. If the scene is reset or interrupted, define what remains and what is restored. A promotional cut cannot substitute for a safe gameplay reset, and this research does not implement either behavior.

## A falsifiable teaser review

Build a rough version with body and environment only, then add the proposed energy treatment. Ask a reviewer what the character attempted, what changed, and which shot made the result clear. If the answers depend on reading the script, revise the information order. If the effects improve spectacle while hiding the consequence, reduce the responsible layer or change the framing.

Review a continuous export before judging the duration of preparation or aftermath. These still samples support composition and state questions, not a claim that the teaser's rhythm has been fully analyzed. The proposed SMASH version is accepted only when its actual motion, effects, camera and return state work together under the current character and combat rules.
''')
existing={int(p.name[:2]):p.name for p in L.glob('[0-9][0-9] *.md')};existing.update({n['n']:f"{n['n']:02d} {n['title']}.md" for n in notes});smap={s['id']:s for s in sources}
for n in notes:
 p=L/existing[n['n']]
 if p.exists():raise RuntimeError('Refusing to overwrite '+str(p))
 text='---\ntitle: '+json.dumps(n['title'])+'\ndate: 2026-10-25\ntags: [smash-universe, cinematics, r6-animation, source-study]\n---\n\n# '+n['title']+'\n\n'+n['body']+'\n\n## Sources and local evidence\n\n'
 for sid in n['sources']:
  s=smap[sid];text+=f"- [{s['title']}]({s['url']}) — {s['state']}.\n"
 for f in n['sheets']:text+=f'- [Inspected contact sheet](Media/{f})\n'
 if n['sheets']:text+='- [Exact sample and image records](Records/session005-video-samples.json)\n'
 text+='\nRelated:\n\n'
 for k in n['peers']:text+=f'- [{existing[k][3:-3]}]({quote(existing[k])})\n'
 text+='- [Lane index](INDEX.md)\n';p.write_text(text,encoding='utf-8')
p=L/'INDEX.md';t=p.read_text(encoding='utf-8');t+='\n\n## Session 005 — authored character action and sound direction\n\nSeven studies connect creator preproduction, Capcom finished game footage, a first-person character animator account and an animation sound designer interview. Sampled images, written testimony and proposed authoring exercises remain separate evidence classes.\n\n'
for n in notes:t+=f"- [{n['title']}]({quote(existing[n['n']])})\n"
t+='- [Session 005 evidence and limits](Session%20005%20evidence.md)\n';p.write_text(t,encoding='utf-8')
(R/'session005-note-plan.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False),encoding='utf-8')
ledger=json.loads((L/'source-ledger.json').read_text(encoding='utf-8'));ledger['sources']=[s for s in ledger['sources'] if s['id'] not in smap]+sources;(L/'source-ledger.json').write_text(json.dumps(ledger,indent=2,ensure_ascii=False),encoding='utf-8')
receipt=dict(session_start_utc='2026-10-25T11:30:33Z',sources=sources,new_primary_written_bodies=2,reused_creator_body=1,limits=['No audio review','No continuous video review','Nimona reel is preproduction, not final-film proof','Vimeo embed401; no bypass attempted','Two bridge clips unavailable; no observations attributed to them'],unavailable=[dict(url='https://www.youtube.com/watch?v=E1vypmprTMo',result='Unavailable'),dict(url='https://www.youtube.com/watch?v=MckptWW8jWQ',result='Unavailable'),dict(url='https://player.vimeo.com/video/936268225?app_id=122963&dnt=1',result='401 unauthorized; no further access attempted')],tool_failures=['Sample script first attempted unavailable fourth source; corrected to skip missing inputs and rebuilt first3 receipts','One inline shell quoting edit failed without changing source; file patched with apply_patch'])
(R/'session005-sources.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps(dict(new_studies=len(notes),prose_words={n['n']:len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",n['body'])) for n in notes}),indent=2))
