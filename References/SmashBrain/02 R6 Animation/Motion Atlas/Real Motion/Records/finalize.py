from pathlib import Path
from urllib.parse import quote,unquote
import os,re,json,datetime,hashlib
from PIL import Image
import yaml

ROOT=Path(__file__).resolve().parent.parent
NOTES=sorted(ROOT.glob('[0-9][0-9] *.md'))
NOW=datetime.datetime.now(datetime.timezone.utc).isoformat()
def local(label,path):
    return '['+label+']('+quote(os.path.relpath(path,ROOT).replace('\\','/'),safe='/')+')'
def words(text):
    s=re.sub(r'^---\n.*?\n---\n','',text,flags=re.S).split('\n## Related production notes')[0]
    s=re.sub(r'^#+ .*$', '',s,flags=re.M)
    s=re.sub(r'!?\[([^\]]*)\]\([^)]+\)',r'\1',s)
    return len(re.findall(r"\b[\w]+(?:[’'-][\w]+)*\b",s))
study=[]
for p in NOTES:
    s=p.read_text(encoding='utf8')
    study.append({'file':p.name,'bodyWords':words(s),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'sourceURLs':sorted(set(re.findall(r'\]\((https?://[^)]+)\)',s)))})
media=json.loads((ROOT/'Records/media.json').read_text())['items']
samples=[json.loads((ROOT/'Records'/f).read_text()) for f in ['overview-samples.json','dense-samples.json','targeted-samples.json']]
frames=[f for s in samples for f in s['frames']]
sheets=[f for s in samples for f in s['sheets']]
unique={(f['sourceID'],f['decodedPTSSeconds']) for f in frames}
roles={'6xcXMVR5oOA':'screened-rejected-for-contact-analysis','Z8SpUUu-C88':'secondary-held-pose-comparison'}
identity={
 '7CH782gvC_g':'England Boxing Stay Active page links this exact video under Wimborne ABC; uploader now Dave Boxing Coach.',
 'Z8SpUUu-C88':'England Boxing Stay Active page links this exact switch-stance video; held segment sampled, not a verified full switch.',
 '6xcXMVR5oOA':'Official Kukkiwon channel ID matches the channel used by the clearer selected official production; overview mostly obstructed.',
 'Lt917gacJho':'Official Kukkiwon channel @kukkiwonpr named by Kukkiwon press release; metadata credits World Taekwondo Academy and verified channel.',
 'zbBtzBd9Eg4':'IJF article directly links channel UCtF6tu7GuZYkZzht5MIv8UQ and describes the Kodokan/IJF/French federation production.',
 'lUNB-CH2gOQ':'Athlete-named original channel and self-presented demonstration; Nile Wilson Gymnastics first-party page corroborates the athlete and founder identity.',
 'z1w7HyrEL40':'Original World Gymnastics channel @gymnasticschannel; indexed federation announcement identifies same channel. Live news template sometimes shell-only.',
 'aJjy6jFzNrs':'Rokoko first-party website links @RokokoMotion; video metadata links back and names Sam and capture equipment.'}
media_rows=[]
for row in media:
    m=json.loads((ROOT/'Records'/('metadata-'+row['id']+'.json')).read_text(encoding='utf8'))
    media_rows.append({**row,'title':m['title'],'sourceURL':m['webpage_url'],'channel':m['channel'],'channelID':m['channel_id'],'uploadDate':m['upload_date'],'durationSeconds':m['duration'],'role':roles.get(row['id'],'principal-study'),'identityEvidence':identity[row['id']],'sampledFrames':True,'continuousViewing':False,'audioReviewed':False,'nativeImplementationTested':False})
receipt={'utc':NOW,'mode':'visual inspection of displayed contact sheets','inspectedSheets':[s['path'] for s in sheets],'sheetCount':len(sheets),'extractionRecords':len(frames),'uniqueSourceDecodedPTSPairs':len(unique),'continuousViewing':False,'audioReviewed':False,'worldSpaceMeasurements':False,'notes':'All listed sheets were actually displayed and inspected. Dense sequences remain sampled stills; sampling does not certify continuous movement or force.'}
(ROOT/'Records/visual-inspection.json').write_text(json.dumps(receipt,indent=2),encoding='utf8')
index='''---
title: "Real Motion — reference to rigid R6"
date: 2026-10-17
tags: [animation, r6, real-motion, index]
status: researched-proposed
implementation: false
---

# Real Motion — reference to rigid R6

Six primary-reference studies translate visible human movement into original R6 production questions and prompts. The owner’s approved torso-leg overlap is preserved. These are animation-appearance studies, not real-world fighting or stunt instruction.

## Studies

| Study | Body words |
|---|---:|
'''
for row,p in zip(study,NOTES):index+='| '+local(p.stem[3:],p)+' | '+str(row['bodyWords'])+' |\n'
index+='\n## Evidence ledger\n\n'
index+=f"{len(media)} nonduplicate downloaded videos, {sum(r['bytes'] for r in media):,} bytes. Six principal source videos, one secondary held-pose comparison, and one screened event video rejected for detailed contact analysis. {len(sheets)} inspected contact sheets; {len(frames)} extraction records and {len(unique)} unique source-ID/decoded-PTS pairs.\n\n"
index+='| Source | Local video | Role | Upload date |\n|---|---|---|---|\n'
for row in media_rows:
    index+='| ['+row['title'].replace('|','—')+']('+row['sourceURL']+') | '+local(row['id'],Path(row['path']))+' | '+row['role']+' | '+row['uploadDate']+' |\n'
index+='''
## How to use this track

Read the relevant study and open its linked sample sheets. Use source timestamps to locate the demonstration in the local video. Before production, watch the relevant continuous interval and inspect the actual target rig. Keep source observation, owner requirement, original proposal, and implementation result separate in the animation brief.

The studies cover boxing guard/weight-transfer appearance, kicking support and recovery, cooperative judo travel/redirection, landing and proposed deceleration studies, parkour support changes, and human/mocap-to-R6 adaptation. Wrestling-specific technique and force measurement are not claimed. The judo footage is cooperative, the landing footage contains an edit, and parkour camera motion prevents direct world-distance inference.

No continuous viewing, audio review, live game edits, native R6 implementation, installation, motion-pack import, or model-weight training occurred. Download and complete video decode do not mean watched. Visual quality and zero-bug claims require the future animation and its own tests. Ordinary moves cannot acquire opponent control denial; only G owns that behavior. Approved locomotion/UI remain unchanged.

## Audit records

- [Source metadata, roles and checks](manifest.json)
- [Actually inspected sheets and evidence limits](Records/visual-inspection.json)
- [Duplicate scan](Records/duplicate-scan.json)
- [Source-time sampling requests and decoded timestamps](Records/targeted-samples.json)
- [Complete video decode results](Records/decode.json)
- [Local links, frontmatter and media validation](Records/validation.json)
'''
index+='\n## Related\n\n- '+local('Owner crouch and kick standard',ROOT.parents[2]/'02 R6 Animation/Development Studies/Animation and rigging/R6 crouches and kicks owner standard.md')+'\n- '+local('Reference-first creation and visual acceptance',ROOT.parents[2]/'14 Studio Production/Workflows/Reference-first creation and visual acceptance.md')+'\n- '+local('Roblox combat visual studies',ROOT.parents[2]/'02 R6 Animation/Development Encyclopedia/Combat Animation Studies/Roblox Combat/INDEX.md')+'\n'
(ROOT/'INDEX.md').write_text(index,encoding='utf8')
manifest={'utc':NOW,'date':'2026-10-17','status':'research-complete-implementation-untested','studyCount':len(study),'totalBodyWords':sum(r['bodyWords'] for r in study),'minimumStudyBodyWords':min(r['bodyWords'] for r in study),'bodyWordMethod':'Exclude YAML, headings, Related section and link URLs; retain displayed prose/link labels. Regex word tokens.','studies':study,'sourceURLs':sorted(set(u for r in study for u in r['sourceURLs'])),'media':media_rows,'mediaBytes':sum(r['bytes'] for r in media),'visualEvidence':receipt,'gaps':['No continuous source playback or audio review.','No calibrated world-space kinematics, force, or physical-risk measurement.','No native Roblox animation or runtime test.','Judo source is cooperative movement; wrestling-specific study not completed.','Screened 2015 breaking event excluded from detailed contact claims.'],'rules':['Owner torso-leg overlap allowed for crouch/chamber illusion; no imaginary R6 knees/ankles.','Owner numerical kick checks are project requirements, not measured sports laws.','G-only opponent control denial.','All VFX non-mesh except Green Lantern constructs; physical props remain distinct.','Approved locomotion and UI unchanged.']}
(ROOT/'manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf8')
if not (ROOT/'Records/validation.json').exists():
    (ROOT/'Records/validation.json').write_text('{"status":"validation-in-progress"}',encoding='utf8')
errors=[];links=0
for p in [*NOTES,ROOT/'INDEX.md']:
    s=p.read_text(encoding='utf8');fm=yaml.safe_load(s.split('---',2)[1])
    for key in ['title','date','tags','status','implementation']:
        if key not in fm:errors.append({'file':p.name,'error':'missing metadata '+key})
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',s):
        if target.startswith(('https://','http://','#')):continue
        links+=1;dest=(p.parent/unquote(target.split('#')[0])).resolve()
        if not dest.exists():errors.append({'file':p.name,'missing':str(dest)})
for f in {f['path'] for f in frames}:
    try:
        with Image.open(f) as im:im.verify()
    except Exception as e:errors.append({'frame':f,'error':str(e)})
for row in media:
    p=Path(row['path'])
    if hashlib.file_digest(p.open('rb'),'sha256').hexdigest()!=row['sha256']:errors.append({'media':row['id'],'error':'hash mismatch'})
decode_path=ROOT/'Records/decode.json'
decode=json.loads(decode_path.read_text()) if decode_path.exists() else {'items':[]}
if len(decode['items'])!=len(media):errors.append({'error':'decode receipt incomplete'})
for row in decode['items']:
    if row['videoDecodeExitCode'] or row['stderr']:errors.append({'decode':row})
result={'utc':NOW,'studyCount':len(study),'totalBodyWords':manifest['totalBodyWords'],'localLinksChecked':links,'extractionRecords':len(frames),'uniqueSourceDecodedPTSPairs':len(unique),'inspectedSheets':len(sheets),'mediaBytes':manifest['mediaBytes'],'videoDecodesPassed':sum(x['videoDecodeExitCode']==0 and not x['stderr'] for x in decode['items']),'errors':errors}
(ROOT/'Records/validation.json').write_text(json.dumps(result,indent=2),encoding='utf8')
(ROOT/'Records/study-counts.json').write_text(json.dumps(study,indent=2),encoding='utf8')
print(json.dumps(result,indent=2))
