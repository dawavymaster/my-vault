from pathlib import Path
from urllib.parse import quote, unquote
from datetime import datetime, timezone
import json,re,hashlib,yaml
C=Path(r"C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/02 R6 Animation/Development Encyclopedia/Combat Animation Studies/Roblox Combat")
R=C/"Records"
def read(n):return json.loads((R/n).read_text(encoding="utf-8-sig"))
media=read("media.json"); base=read("samples.json"); hbg=read("hbg-samples.json"); dense=read("dense-samples.json"); decode=read("decode.json")
frames=base["frames"]+hbg["frames"]+[f for d in dense for f in d["frames"]]
unique={(f["sourceID"],f["decodedPTSSeconds"]) for f in frames}
notes=sorted(C.glob("[0-9][0-9]*.md"))
def count(s):
    s=re.sub(r"^---\n.*?\n---\n","",s,flags=re.S)
    s=s.split("## Related")[0]
    s=re.sub(r"^#+.*$","",s,flags=re.M)
    fence=chr(96)*3
    s=re.sub(fence+r".*?"+fence,"",s,flags=re.S)
    s=re.sub(r"!\[[^\]]*\]\([^)]*\)","",s)
    s=re.sub(r"\[([^\]]*)\]\([^)]*\)",r"\1",s)
    return len(re.findall(r"\b[\w]+(?:[-’'][\w]+)*\b",s))
study_ids={"01":"1JEQCHBOfXo","02":"TTN-C_7ErSY","03":"dN_3hJdGB5o"}
records=[]
for p in notes:
    s=p.read_text(encoding="utf-8")
    facts=s.split("## Production inference")[0]
    records.append({"path":p.name,"bodyWords":count(s),"sourceAndObservationSectionWords":count(facts),"sourceID":study_ids[p.name[:2]],"testedImplementation":False})
newbytes=sum(m["bytes"] for m in media if not m["reusedExisting"])
reusebytes=sum(m["bytes"] for m in media if m["reusedExisting"])
reviewed=["Frames/TTN-C_7ErSY/overview.jpg","Frames/4K-BY1Vl9Xg/overview.jpg","Frames/Wyl-pmhM55I/overview.jpg","Frames/1JEQCHBOfXo/overview.jpg",
"Frames/1JEQCHBOfXo/exchange-a.jpg","Frames/1JEQCHBOfXo/exchange-b.jpg","Frames/TTN-C_7ErSY/opening-exchange.jpg","Frames/TTN-C_7ErSY/close-exchange.jpg",
"Frames/dN_3hJdGB5o/overview-a.jpg","Frames/dN_3hJdGB5o/overview-b.jpg","Frames/dN_3hJdGB5o/m1-sequence.jpg","Frames/dN_3hJdGB5o/iida-sequence.jpg",
"Frames/1JEQCHBOfXo/kick-detail.jpg","Frames/dN_3hJdGB5o/turbine-detail.jpg"]
for m in media:
    p=Path(m["path"]);m["sha256"]=hashlib.sha256(p.read_bytes()).hexdigest()
    m["uniqueSampledPTSCount"]=len({t for sid,t in unique if sid==m["id"]})
    m["study"]=next((r["path"] for r in records if r["sourceID"]==m["id"]),None)
    m["evidence"]="sampled frames; metadata; local full decode validation"
    m["continuousViewing"]=False;m["audioReview"]=False;m["testedImplementation"]=False
    m["decode"]=next(x for x in decode if x["sourceID"]==m["id"])
    if m["id"]=="4K-BY1Vl9Xg":m["screeningDecision"]="Retained source; trailer overview dominated by presentation/graphics and flashes; excluded from combat study count."
    if m["id"]=="Wyl-pmhM55I":m["screeningDecision"]="Retained source; short sword/effect showcase and unfinished outro; secondary only, excluded from three punch/kick/footwork studies."
index='''---
title: "Roblox Combat Visual Studies"
date: 2026-10-17
tags: [animation, combat, r6, visual-study]
status: sampled-reference-atlas
implementation: false
---

# Roblox Combat Visual Studies

Three visual case studies turn actual creator footage into proposed R6 authoring exercises. These are sampled-frame studies, not a claim that the videos were watched continuously or that their gameplay implementations were tested. The older Tze source is explicitly early pre-release footage; Janxt is an authored animation showcase; Heroes Battlegrounds is a recent game update presentation.

## Read by the question being solved

'''
for r in records:
    index+="- ["+r["path"][:-3]+"]("+quote(r["path"])+") — "+str(r["bodyWords"])+" body words.\n"
index+=f'''
## Evidence inventory

- {len(media)} sources screened: 3 selected studies and 2 secondary candidates.
- 4 newly downloaded videos: {newbytes:,} bytes ({newbytes/1e6:.2f} decimal MB).
- 1 reused vault video: {reusebytes:,} bytes; no duplicate download.
- {len(frames)} frame extraction records, resolving to {len(unique)} unique source-and-decoded-PTS pairs.
- 14 contact sheets inspected, plus one enlarged kick sample already represented in those sheets.
- All 5 source videos passed complete video decode. Decode success does not mean continuous viewing.
- Continuous viewing: none. Audio review: none. Runtime implementation testing: none.

Sources use their available native 720p or 1080p streams; no forced video upscaling. Analysis JPEGs are separate derivatives. The download selector was capped at 1080p. Source URLs, dates, channel IDs, byte counts, hashes, sampled timestamps, and decode receipts are in the [manifest](manifest.json) and [records](Records/media.json).

## Why two downloaded candidates are not counted as studies

[HBTV Trailer](https://www.youtube.com/watch?v=4K-BY1Vl9Xg) was screened through an overview. Its presentation, graphic cuts, and flashes did not provide enough clear footwork for the three selected studies. [Dancing Flash](https://www.youtube.com/watch?v=Wyl-pmhM55I) was screened as a short sword/effect reference with an unfinished outro; it remains secondary. Neither is silently counted as another combat analysis.

## Review discipline

Use each study's observed section to locate evidence, then treat its production exercise as a proposal. Bright effects cannot prove contact quality. A sampled foot image cannot prove a planted interval. Do not infer the source's mesh choices, rig hierarchy, hitbox code, or network architecture from the rendered result.

The briefs preserve SMASH Universe's approved locomotion, Theme089/Inked Steel, and G-only control denial. No live game files were changed.

## Related

- [Animation Research](../../Animation%20Research/INDEX.md)
- [Reference-first creation and visual acceptance](../../../../Workflows/Reference-first%20creation%20and%20visual%20acceptance.md)
'''
(C/"INDEX.md").write_text(index,encoding="utf-8")
errors=[];linkcount=0
for p in notes+[C/"INDEX.md"]:
    s=p.read_text(encoding="utf-8")
    try:
        fm=yaml.safe_load(s.split("---",2)[1])
        for key in ["title","date","tags","status","implementation"]:
            if key not in fm:errors.append({"file":p.name,"missing":key})
        if fm.get("implementation") is not False:errors.append({"file":p.name,"implementation":"must be false"})
    except Exception as e:errors.append({"file":p.name,"yaml":str(e)})
    for target in re.findall(r"!?\[[^\]]*\]\(([^)]+)\)",s):
        if target.startswith(("http:","https:","#")):continue
        dest=(p.parent/unquote(target.split("#")[0])).resolve()
        linkcount+=1
        if not dest.exists():errors.append({"file":p.name,"broken":target})
for f in frames:
    if f.get("exitCode")!=0 or not Path(f["path"]).exists():errors.append({"frame":f})
for p in reviewed:
    if not (C/p).exists():errors.append({"sheet":p})
manifest={"date":"2026-10-17","updatedUTC":datetime.now(timezone.utc).isoformat(),"scope":"Roblox combat animation visual evidence only; no live game changes",
"studies":records,"studyCount":len(records),"bodyWords":sum(r["bodyWords"] for r in records),"sources":media,
"newSourceVideoCount":4,"reusedSourceVideoCount":1,"newSourceVideoBytes":newbytes,"reusedSourceVideoBytes":reusebytes,
"extractionRecordCount":len(frames),"uniqueSourceDecodedPTSPairs":len(unique),"reviewedContactSheets":reviewed,"additionalEnlargedSample":"Frames/1JEQCHBOfXo/0015.150.jpg",
"continuousViewing":False,"audioReview":False,"testedImplementation":False,
"selectionLimits":["No Strongest Battlegrounds clip selected in this three-study batch.","Two game/developer sources plus one original animator; Janxt is not a live game benchmark.","Sparse overview covers sampled instants only; selected dense windows still skip intervening frames.","No source rig hierarchy or backend inspected."],
"validation":{"errors":errors,"checkedLocalMarkdownLinks":linkcount,"allFiveVideoDecodesPassed":all(d["fullDecodeExitCode"]==0 for d in decode),"allFiveSourceHashesDistinct":len({m["sha256"] for m in media})==5}}
(C/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")
(R/"validation.json").write_text(json.dumps(manifest["validation"],indent=2),encoding="utf-8")
print(json.dumps({"studies":records,"bodyWords":manifest["bodyWords"],"newBytes":newbytes,"frameRecords":len(frames),"uniquePTS":len(unique),"localLinks":linkcount,"errors":errors},indent=2))

