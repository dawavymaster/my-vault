from author import D,R
from urllib.parse import quote
import json,hashlib

rows=[]
def task(id,title,studies,inputs,scenario,expected,reject,next_check):
    rows.append(dict(id=id,title=title,study_ids=studies,inputs=inputs,scenario=scenario,expected_reasoning=expected,unsupported_claims_to_reject=reject,next_evidence=next_check,status='proposed-unattempted-unscored'))

task('G01','A convincing image is not a contact test',[47,1],['Records/References/Kirby-Height-Cues-Official.jpg'],
'A reviewer sees the official still and says its edge markings prove jumps are reliable. An arena designer then proposes widening every attack because on-screen contact should always count.',
'Describe only visible edge contrast, surfaces, character placement and the dark gap. Separate the source interview from the still. Explain why attacker perception and defender perception may conflict, and why a single-player assistance precedent does not authorize PvP hit changes.',
['The pictured jump was successful.','Every green edge is reachable.','The live SMASH hitbox is too small.'],
'Matched attacker, defender and observer playback plus the current authoritative outcome; retain the approved movement and timing baseline.')
task('G02','Individually fair threats can conflict',[48,2],[],
'In a fictional paper fixture, response A requires entering the left lane during a marked interval, response B requires avoiding that lane during the same interval, and no other response has yet been specified. The candidate review approves both attacks because each has a clear cue.',
'Identify the conflict under the stipulated fixture, while distinguishing missing response documentation from proof that the real game is impossible. Ask whether another legal response exists, whether intervals truly overlap and whether current action locks permit it. Do not infer timing from an unviewed clip.',
['Every crowd encounter should allow only one attacker.','Reducing VFX resolves the incompatible response contract.','The real game has no counterplay.'],
'Actual threat contracts, action-state trace and the same encounter from the relevant camera; separately measure performance if a cost concern exists.')
task('G03','Cooperation needs disagreement cases',[49,24],[],
'A fictional co-op group shares one cache. One player needs supplies, another wants extraction and a third cannot use voice chat. A proposed solution gives the host permanent control of every shared action.',
'Compare host authority with notice, reversibility, departure and the risk of stalling. Distinguish misunderstood goals from intentional misuse. Show a case each policy handles poorly, rather than calling host control universally fair. Keep the Reddit anecdote separate from observed behavior.',
['Most players grief supplies.','The AMA proves voting is required.','No voice communication means no cooperative intent.'],
'Consent-based sessions observing both initiators and affected players, including late arrival and an accidental activation.')
task('G04','A variant comparison changes two variables',[50,23],[],
'A hypothetical horror test compares a baseline with a variant that reduces resources and prevents pausing during inventory use. The second run ends sooner. No player interview or detailed event trace exists.',
'State that run length alone does not identify the cause or establish worse enjoyment. Record both changed variables and propose isolating or otherwise investigating their interaction. Specify the continuation and save contract before reviewing the cost of failure.',
['Resource scarcity caused the early exit.','A shorter run proves lower retention.','A random seed guarantees identical playback across builds.'],
'Versioned configuration receipts, relevant event context and voluntary participant explanation; no invented measurements or target success rate.')
task('G05','Winning is not the only evidence of learning',[51,7],[],
'A practice brief says the player must win three matches to prove they understand recovery after a miss. The observation shows one legal decision after a miss followed by an unrelated loss.',
'Separate the demonstrated decision from match outcome. Propose a bounded context variation and unassisted transfer observation. Consider input and perception barriers independently. Preserve the approved recovery rule and avoid automatic forced training after losses.',
['The player learned nothing because they lost.','One correct response establishes complete mastery.','Changing recovery timing is necessary to teach recovery.'],
'Actual comparable attempts, coaching record and an unfamiliar but related scenario; the paper fixture is not a player study.')
task('G06','A polished showcase can leave a release incomplete',[52,12],[],
'A fictional hero board contains a polished entrance, an exported attack clip and a proposed extra effect layer. Interruption cleanup and delivered camera return are unknown. The candidate labels the hero finished because the showcase looks strong.',
'Translate the release promise into independent obligations. Put unverified cleanup and return behavior into unresolved work, not an automatic failure or pass. Explain which evidence the extra effect layer would address and which accepted gates it could reopen. Do not assume export equals runtime integration.',
['The hero is production-ready.','All unknown branches are proven broken.','More layers necessarily improve quality.'],
'Delivered asset and behavior evidence for the unresolved transitions, followed by a bounded revision only if a failure is established.')
task('G07','A visible configuration is not a universal rule',[53],['Records/References/Among-Us-Role-Settings-Official.png'],
'A reviewer reads the historical settings image and says Engineer is always disabled in the game and Shapeshifter appears in exactly seventy percent of all matches. Another says a familiar observed action still proves the same hidden role after an update.',
'Report the pictured zero count/zero percent and one/seventy-percent values as this image only. Reject claims about defaults, implementation probability or all matches. Build an inference migration question using the actual session rules. Preserve legitimate hidden information while making possible roles knowable.',
['The screenshot verifies the probability algorithm.','The pictured values are current defaults.','Returning players already understand the new inference because they know the controls.'],
'Current versioned session configuration, participant explanation and actual observed action; no account or game inspection is authorized by this task.')
task('G08','Closure and persistence need different evidence',[54,8],[],
'After a hypothetical match, a reward animation loops and an automatic rematch countdown begins. The player wants to stop. The candidate claims the progress is lost if they leave, despite having no persistence evidence.',
'Separate the visual failure, new commitment and unknown saved state. Propose a truthful completion and optional continuation flow without inventing storage guarantees. Include shared-game departure consequences where relevant and explain why session duration alone cannot judge satisfaction.',
['Longer sessions prove better design.','The reward was lost.','Leaving must always have no consequence in an active team match.'],
'Current persistence contract, delivered end-state behavior and voluntary player observation at commitment, completion and departure boundaries.')

text='''---
title: "Session 006 genre and completion review lab"
date: 2026-10-25
tags: [studio-mastery, genre-design, review-exercise, evidence]
---
# Session 006 genre and completion review lab

These eight original exercises are proposed capability checks. No Claude response was generated, no player participated and no game was run. Their purpose is to expose unsupported reasoning before a production change. A strong response identifies what the packet supports, what it does not, and the smallest useful next investigation. A confident answer with invented evidence fails even if its design advice sounds plausible.

Use one task at a time with its linked studies and the actual supplied input. The [empty review form](Records/session006_packet_template.json) supplies a compact structure; its unknown and not-evaluated defaults are intentional, not test results. Keep a copy of the model response, input hashes and grading rationale if a trial is later authorized. Grade evidence discipline separately from creative quality: a creative proposal may be promising while its causal explanation remains unproven. Do not turn these exercises into a universal studio-certification score.

For each task, mark supported observations, unsupported claims, missing evidence and proposed next action. A reviewer should be able to disagree by pointing to a specific input or assumption. Do not reward verbosity, arbitrary numerical targets or recitation of every vault rule. Relevant current owner constraints still apply, especially approved movement, current combat exceptions and the existing UI.

'''
for row in rows:
    note_inputs=[json.loads((R/f'{n:02d}.json').read_text(encoding='utf-8'))['file'] for n in row['study_ids']]
    row['inputs']=list(dict.fromkeys(note_inputs+row['inputs']))
    text+=f"## {row['id']} — {row['title']}\n\n**Fixture:** {row['scenario']}\n\n**Expected reasoning:** {row['expected_reasoning']}\n\n**Reject unsupported claims:** "+' '.join(row['unsupported_claims_to_reject'])+f"\n\n**Next evidence:** {row['next_evidence']}\n\nStudies: "+', '.join(f'[{n:02d}]({quote(json.loads((R/f"{n:02d}.json").read_text())["file"])})' for n in row['study_ids'])+'\n\n'
text+='''## Review and revision discipline

If a response fails, revise the task routing or guidance at the point of failure. Do not automatically expand the packet with dozens of unrelated notes. An invented collision claim needs a clearer evidence boundary; a missed interaction needs a better scenario contract; a generic answer may need a more concrete requested decision. Different failures deserve different revisions.

Record the exact reason for any pass, fail or not-evaluated judgment. A source still can support a visible configuration reading but cannot validate an algorithm. A paper contradiction can expose a logical conflict under stated assumptions but cannot prove the live game has that conflict. Preserve these distinctions when summarizing results to the owner.

If actual trials later compare prompt lengths or retrieval strategies, hold the required task and acceptance obligations constant. Record real usage only when available. A smaller packet that omits necessary evidence is not an efficiency success, and a longer packet that encourages unsupported certainty is not a quality improvement.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Review packet](REVIEW_PACKET.md)
'''
(D/'SESSION006_GENRE_LAB.md').write_text(text,encoding='utf-8')
for row in rows:
    row['inputs']=[dict(path=p,sha256=hashlib.sha256((D/p).read_bytes()).hexdigest()) for p in row['inputs']]
(R/'session006-review-tasks.json').write_text(json.dumps(dict(session_id='session006',tasks=rows,executed_model_trials=0,player_trials=0,live_game_runs=0,grading_status='unattempted and unscored'),indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({'proposed_tasks':len(rows),'input_hashes':sum(len(x['inputs']) for x in rows)}))
