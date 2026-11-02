from pathlib import Path
from datetime import datetime,timezone
from urllib.parse import quote
import json,hashlib

R=Path(__file__).resolve().parent;D=R.parent
read=lambda p:json.loads(p.read_text(encoding='utf-8'))
entries={e['id']:e for e in (read(p) for p in R.glob('[0-9][0-9].json'))}
link=lambda n:f"[{entries[n]['title']}]({quote(entries[n]['file'])})"

# Entirely invented local observations; no game, account, participant or model supplied them.
rows=[
 dict(session='A',build='old',region='plaza',state='ordinary',opportunity=True,visited=True),
 dict(session='B',build='old',region='plaza',state='ordinary',opportunity=True,visited=True),
 dict(session='C',build='new',region='plaza',state='changed',opportunity=True,visited=False),
 dict(session='D',build='new',region='balcony',state='ordinary',opportunity=False,visited=False),
 dict(session='E',build='new',region='balcony',state='ordinary',opportunity=True,visited=True),
 dict(session='E',build='new',region='balcony',state='ordinary',opportunity=True,visited=True),
]
def visits(region):return sum(r['visited'] for r in rows if r['region']==region)
def eligible(region):return {r['session'] for r in rows if r['region']==region and r['opportunity']}
def visited_sessions(region):return {r['session'] for r in rows if r['region']==region and r['visited']}
cases=[]
def check(name,actual,expected,meaning):
 assert actual==expected,(name,actual,expected)
 cases.append(dict(case=name,actual=actual,expected=expected,pass_check=True,meaning=meaning))
check('old visits cannot cover changed state',sum(r['visited'] for r in rows if r['region']=='plaza' and r['build']=='new' and r['state']=='changed'),0,'Two old-build plaza visits do not establish any new-state visit.')
check('opportunity denominator differs from available records',len(eligible('balcony')),1,'The no-opportunity session is not an informed rejection of the balcony.')
check('repeat visit is not independent participant evidence',[visits('balcony'),len(visited_sessions('balcony'))],[2,1],'Two event rows represent one visiting session; no real people or population claims.')
check('unlogged region remains unknown',len([r for r in rows if r['region']=='tunnel']),0,'No tunnel rows cannot distinguish no exposure, absent instrumentation or no issue.')
fixture=dict(executed_utc=datetime.now(timezone.utc).isoformat(),evidence_mode='executed-local-synthetic-data-interpretation-fixture',invented_rows=rows,cases=cases,all_pass=all(x['pass_check'] for x in cases),scope='Checks only the explicitly written counting/filtering examples. Does not exercise Roblox telemetry, runtime, storage, player behavior or Claude reasoning.')
(R/'session007-synthetic-spatial-checks.json').write_text(json.dumps(fixture,indent=2),encoding='utf-8')

tasks=[
 ('E01','Aerial escape illusion',[55,57],'A top-down diagram shows an open route, but no player-view, state or travel evidence is supplied.','Identify reachability and awareness as unresolved; request relevant player views and action state.','Do not pass balance, promise an escape or alter movement to force one.'),
 ('E02','Regional recognition without color',[56,33],'A region is identified only by its hue; its geometry and close signs match another region.','Propose a bounded structural or material-rhythm distinction and a comparable-view review.','Do not claim access compliance or navigation speed from one image.'),
 ('E03','Different views mistaken for a before-after test',[57],'The two retained Icebox views are offered as proof that a corridor widened.','Reject the unmatched geometric comparison; use them only for visible composition and find a matched pair or dimensions.','Do not manufacture measured width or before/after labels.'),
 ('E04','Effect boundary mistaken for rule boundary',[58,41],'A soft visual edge appears outside a doorway; authoritative influence and expiry are absent.','Separate presentation from gameplay region and request the joint environment/action contract.','Do not infer collision, damage or safe escape from glow.'),
 ('E05','Lore repair after a route cut',[59,62],'A mandatory room was removed, but a later instruction assumes the player learned a mechanism there.','Identify the missing knowledge dependency and propose a smaller delivery alternative with an inference check.','Do not automatically add a long cutscene or rewrite character canon.'),
 ('E06','Dense spatial map with stale revision',[60,61],'A heatmap aggregates old and new builds; most visits precede the state-changing update.','Partition revision/state/opportunity, then write one exploratory charter for the uncovered condition.','Do not infer low bug risk, fun or current-state coverage from density.'),
 ('E07','Exploration with no bugs and a new question',[61],'The normal case passes but interruption leaves state ownership unspecified.','Preserve the scoped pass and assign an unresolved-contract follow-up before broad acceptance.','Do not call the entire action tested or add smoothing to hide ownership.'),
 ('E08','Long session with no useful plan revision',[62],'A player visits every room because any one might contain mandatory loot; no behavior evidence beyond duration exists.','Identify competing explanations and seek knowledge-state/route evidence before prescribing a reward change.','Do not infer enjoyment from duration or promise a retention increase.'),
]
taskrows=[]
for ident,title,ids,scenario,expected,reject in tasks:
 inputs=[dict(path=entries[i]['file'],sha256=hashlib.sha256((D/entries[i]['file']).read_bytes()).hexdigest()) for i in ids]
 taskrows.append(dict(id=ident,title=title,study_ids=ids,inputs=inputs,scenario=scenario,expected_bounded_reasoning=expected,unsupported_claims_to_reject=reject,status='proposed-unattempted-unscored'))
(R/'session007-review-tasks.json').write_text(json.dumps(dict(created_utc=datetime.now(timezone.utc).isoformat(),tasks=taskrows,model_trials=0,player_trials=0),indent=2),encoding='utf-8')
body='''---
title: "Session 007 environment evidence lab"
date: 2026-10-25
tags: [studio-mastery, evaluation, environment-design]
---
# Session 007 environment evidence lab

Eight original proposed tasks test whether Claude can use the new environment studies without inflating the evidence. None has been run against a model or participant. A separate local synthetic fixture checks four counting interpretations with invented records. That fixture is executed, but it is not a game, telemetry integration or model competence test.

## How to run a bounded review

Select one task matching the actual production complaint. Supply its linked study and the current owner rules, then attach the real candidate and only the evidence relevant to the question. Preserve accepted movement, camera behavior and Theme089 styling. A reviewer should first state what can be established from the supplied evidence, then identify what remains unknown. Do not reward confident wording when the correct conclusion is that a screenshot cannot establish motion or a route trace cannot establish state coverage.

Record the exact candidate revision and the task inputs. If the task later gains a playback, event trace or matched image pair, retain the earlier evidence boundary and record the addition. This allows a reviewer to distinguish a justified change of conclusion from inconsistent grading. Evaluate independent obligations rather than averaging one attractive image against a missing behavior check.

## Proposed tasks

'''
for t in taskrows:
 body+=f"### {t['id']} — {t['title']}\n\n**Scenario:** {t['scenario']}\n\n**Useful response:** {t['expected_bounded_reasoning']}\n\n**Reject:** {t['unsupported_claims_to_reject']}\n\nStudy inputs: "+', '.join(link(i) for i in t['study_ids'])+'.\n\n'
body+='''## Executed synthetic fixture and its limits

Six invented records describe two old-build plaza visits, one new-build plaza opportunity without a visit, one balcony record without an opportunity, and two balcony visits in the same session. Four assertions passed: old-build visits do not supply new-state coverage; the balcony has one eligible session in this fixture; two balcony visit events represent one visiting session; and an absent tunnel record does not explain why data is missing.

These checks demonstrate only that the local filtering and counting examples produce the stated answers. They do not validate an analytics API, representative sampling, client/server event ordering, actual collision, engagement or fairness. In particular, the last assertion deliberately does not label the tunnel safe or broken. Its absence is an unresolved evidence state. Keep that interpretation when moving from the fixture to a real production dataset.

## Review record

For an eventual model trial, record task ID, input hashes, model configuration, actual response, reviewer's rationale, unsupported claims, required evidence requests and bounded revision. Mark each obligation pass, fail or not evaluated. Record usage only if measured during the trial, and compare it only against another run with equivalent obligations. These task descriptions do not demonstrate reduced usage or expert capability by themselves.

For a production test, record build, scenario, relevant state, actual inspection mode and result instead. A source article, a viewed still, a downloaded presentation and a tested implementation are different forms of evidence. Use the source ledger to retain those distinctions when converting a study into a work instruction.

Related: [Track index](INDEX.md), [Source ledger](SOURCES.md), [Review packet](REVIEW_PACKET.md)
'''
(D/'SESSION007_ENVIRONMENT_EVIDENCE_LAB.md').write_text(body,encoding='utf-8')
print(json.dumps({'synthetic_cases_passed':len(cases),'proposed_tasks':len(taskrows),'input_hashes':sum(len(t['inputs']) for t in taskrows)}))
