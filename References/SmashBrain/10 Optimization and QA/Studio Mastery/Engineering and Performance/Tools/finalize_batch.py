"""Rebuild this owned research batch's local metadata and audit records only."""
from __future__ import annotations
import datetime as dt
import hashlib
import json
import os
import re
import subprocess
import sys
from types import SimpleNamespace
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parent.parent
VAULT = ROOT.parents[2]
RECORDS = ROOT/'Records'
PREFIX = ROOT.relative_to(VAULT).as_posix()
RECORDS.mkdir(exist_ok=True)

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write_json(path, data): path.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
def front(title,tags,state):
    return f'---\ntitle: "{title}"\ndate: 2026-10-25\ntags: [{tags}]\nreview_state: {state}\n---\n\n'
def body(text): return re.sub(r'\A---\s*\n.*?\n---\s*\n','',text,flags=re.S)
def words(text):
    text=body(text)
    text=re.sub(r'```.*?```','',text,flags=re.S)
    text=re.sub(r'\[([^\]]+)\]\([^)]*\)',r'\1',text)
    text=re.sub(r'\[\[([^]|]+)(?:\|([^]]+))?\]\]',lambda m:m[2] or m[1],text)
    return len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b",text))

sources=json.loads((RECORDS/'sources.json').read_text(encoding='utf-8'))
by_source_url={s['url']:s for s in sources['sources']}
for supplement_path in sorted(RECORDS.glob('session*-sources.json')):
    supplement=json.loads(supplement_path.read_text(encoding='utf-8'))
    for source in supplement['sources']:
        existing=by_source_url.get(source['url'])
        if existing:
            for field in ('notes','sections'):
                existing[field]=list(dict.fromkeys(existing.get(field,[])+source.get(field,[])))
            receipt={'session':supplement['session'],'revision':source.get('revision'),'source_url':source.get('source_url'),'review_mode':source.get('review_mode'),'sections':source.get('sections',[])}
            reviews=existing.setdefault('additional_review_receipts',[])
            if receipt not in reviews:reviews.append(receipt)
        else:
            sources['sources'].append(source)
            by_source_url[source['url']]=source
write_json(RECORDS/'sources.json',sources)
studies=sorted(ROOT.glob('EP*.md'))
for p in studies:
    t=p.read_text(encoding='utf-8').replace('[[INDEX]]',f'[[{PREFIX}/INDEX|Batch index]]').replace(f'[[{PREFIX}/INDEX]]',f'[[{PREFIX}/INDEX|Batch index]]')
    p.write_text(t,encoding='utf-8')

index=front('Engineering and Performance — production studies','smashbrain, research, engineering, index','original-production-studies')
index+='# Engineering and Performance — production studies\n\n'
index+='Sixty-four original production studies investigate difficult failure cases. They use focused primary-source reading and original applied reasoning. No Studio state, live scripts, settings or assets were changed. Six original Python diagnostics were executed on synthetic offline fixtures. Session 004 adds actual isolated background Blender 4.4.3 export/import evidence and a read-only saved-scene rotation probe. Session 005 executes selected Eclipse companion producer/curve functions in disposable background Blender without registration or transport. Session 006 adds bounded offline delivery, admission, contact, impulse and time-debt models; no engine or device performance was measured. Session 007 adds finite persistence conflict, acknowledgement, queue and selective-recovery models without service access. Session 008 adds camera ownership, cleanup, pending-event and profiler interval witnesses; no engine or audio playback was run. No interactive Blender document was changed. Three generated diagnostic stills were viewed in session004; no continuous footage or audio was reviewed.\n\n'
index+='The emphasis is diagnosis and evidence: preserve approved movement and visuals, identify a concrete failure, then choose the smallest justified correction. Current BZ1 Movement Pack 322/flying locomotion, Theme089/Inked Steel, blocky R6, nonmesh spatial VFX and scoped combat exceptions remain constraints. The current M1 recovery is 1.1 seconds; the approved Spider-Man X carry exception is not a blanket control rule.\n\n'
index+='## Studies\n\n'
descriptions=[
 'Late predicted impacts, respawn generations and owned cleanup.',
 'Costume changes that alter assemblies, contact and physical behavior.',
 'Joint writer conflicts, scheduler phase and additive drift.',
 'Attacker/bystander fidelity and per-generation track lifetime.',
 'Separate trajectory, body direction and camera without changing global gravity.',
 'Authority/presentation clocks and contact-frame work placement.',
 'Preserve effect roles while measuring worst screen coverage.',
 'Lease generations, old expiry callbacks and role-specific particle tails.',
 'Stream-out, rebinding and asynchronous completion ownership.',
 'Required first-playable state beyond successful preload attempts.',
 'Clock domains, sequence gaps, capture losses and honest conclusions.',
 'Original offline checker, actual synthetic test evidence and limits.',
 'Separate emitter-space direction from rendered particle orientation.',
 'Beam control axes and trail history during teleportation and reuse.',
 'Depth cues, rendering offsets and truthful occlusion conclusions.',
 'Export identity, public/local runtime mismatch and per-activation cleanup.',
 'Distinguish successful completion, cancellation and eventual cleanup.',
 'World-space cameras, moving parents and a round-trip false-pass witness.',
 'Field-of-view axis, aspect, projection and unsupported lens features.',
 'Key-density measurement, interpolation error and missed spin witnesses.',
 'Throughput, percentile blind spots and contact-window capture evidence.',
 'Separate property/update work, transparent rendering and synchronization waits.',
 'Preserve opponent information while reducing optional effect richness.',
 'Phase-aware readiness prevents obsolete impacts from replaying.',
 'Bounded pool saturation and memory counters that may be unavailable.',
 'Moving-surface R6 contact metrics with interior-slide negative controls.',
 'Clip, presentation and authority time during speed changes and pauses.',
 'Per-joint blend diagnosis that preserves support and fast pose accents.',
 'A measured fractional-timebase discrepancy concealed by matched reimport.',
 'Evaluated constraint motion survives as a baked representation, without editable constraints.',
 'Integer-only passes miss a half-frame pulse; a dense control preserves declared samples.',
 'Declare clip origins before comparisons, without best-fit alignment hiding defects.',
 'Versioned artifacts, retained failures, geometry metric boundaries and actual review modes.',
 'A read-only local-rotation probe exposes quarter-sample spacing changes hidden at midpoints.',
 'Keep the custom companion take and glTF evidence boundaries distinct.',
 'Adaptive samples can miss an off-grid pulse while raw curve metadata retains its key.',
 'A moving driver-only source needs an explicit delivery time domain.',
 'Actual reversed, repeated NLA authored-time discovery matches a declared scene schedule.',
 'Selective cache signatures can miss output-changing dependencies despite positive controls.',
 'Measure cooperative work with appropriate clocks and verify failure cleanup.',
 'Actual scalar curve metadata preserves tested crossing handles, clipping and retiming.',
 'Expired, reordered and next-generation cosmetic messages cannot silently revive an effect.',
 'Server-owned abstract cost admission with separate validation and fairness contracts.',
 'Initial occupancy, endpoint-only misses and relative-motion contact counterexamples.',
 'Candidate part caps, target completeness and mutable filter ownership.',
 'Mass-scaled linear response, off-center angular momentum and ownership evidence.',
 'Bounded callback work retains or explicitly discards elapsed-time debt.',
 'Parallel query proposals retain a serial correctness and profiling boundary.',
 'Retryable transforms separate proposed values from irreversible external side effects.',
 'Unknown write outcomes require fresh operation evidence, not fallback profiles.',
 'Temporary queue visibility and acknowledgement cannot substitute for durable completion.',
 'Purchase acknowledgement follows idempotent entitlement evidence and actual retry semantics.',
 'Selective recovery rejects ABA history and missing field-lineage proof.',
 'Bounded shutdown saving preserves request ownership and unresolved outcomes.',
 'Backfill checkpoints, current-value guards and live-budget protection are separate concerns.',
 'Validation command names do not define whether callback setup executes externally.',
 'Camera handoffs retain generation identity through interruption and external replacement.',
 'Render-step dependencies need explicit order and bounded work.',
 'Deferred queued callbacks require intent guards as well as resource disposal.',
 'Cleanup attempts continue after failures without falsely claiming reclamation.',
 'Nested and parallel profiler spans are not additive elapsed frame costs.',
 'Cinematic diagnostics declare clock domains and synchronization uncertainty.',
 'Seek and resume reconstruct ongoing cues without replaying skipped transients.',
 'Cleanup library contracts require pinned source and non-vacuous test evidence.'
]
for p,description in zip(studies,descriptions): index+=f'- [[{p.stem}]] — {description}\n'
index+='\n## Evidence and operation\n\n'
index+=f'- [[{PREFIX}/SOURCE LEDGER|Source ledger]] — exact URLs, selected review sections and available file revisions.\n'
index+=f'- [[{PREFIX}/Tools/README|Offline authority ledger audit guide]] — schema, command, limits and executable files.\n'
index+=f'- [[{PREFIX}/Tools/Camera witness guide|Offline camera and transform witness guide]] — declared math, negative controls and executed synthetic tests.\n'
index+=f'- [[{PREFIX}/Tools/Presentation evidence guide|Offline frame and contact evidence guide]] — bounded capture declarations, source hashes and synthetic false-pass cases.\n'
index+=f'- [[{PREFIX}/Tools/Blender interchange guide|Disposable Blender interchange guide]] — actual source/destination scenes, twelve diagnostic assertions and three rotation-probe assertions.\n'
index+=f'- [[{PREFIX}/Tools/Eclipse producer witness guide|Eclipse companion producer witness guide]] — selected source functions, sixteen producer assertions and seven scalar-curve assertions without plugin registration or transport.\n'
index+=f'- [[{PREFIX}/Tools/Delivery and contact witness guide|Delivery and contact witness guide]] — twenty-eight executed offline model cases, including one fixed-seed 500-case independent contact oracle.\n'
index+=f'- [[{PREFIX}/Tools/Persistence fault witness guide|Persistence fault witness guide]] — twenty-five executed offline methods, finite interleavings and crash-boundary counterexamples.\n'
index+=f'- [[{PREFIX}/Tools/Lifecycle and span witness guide|Lifecycle and span witness guide]] — twenty-five executed offline methods including one bounded 630-run camera history oracle.\n'
index+=f'- [[{PREFIX}/FUTURE GAPS|Future evidence gaps]] — runtime, visual and device work still required.\n'
index+='- [Machine-readable manifest](Records/manifest.json), [local audit](Records/validation.json), [test output](Records/test-output.txt).\n'
index+='- Session 002: [source review receipt](Records/session002-sources.json), [execution receipt](Records/session002-receipt.json), [math test output](Records/session002-test-output.txt), [synthetic witness](Records/session002-witness.json).\n'
index+='- Session 003: [source review receipt](Records/session003-sources.json), [execution receipt](Records/session003-receipt.json), [local audit](Records/session003-audit.json), [diagnostic test output](Records/session003-test-output.txt), [synthetic witness](Records/session003-witness.json).\n'
index+='- Session 004: [source review receipt](Records/session004-sources.json), [execution receipt](Records/session004-receipt.json), [local audit](Records/session004-audit.json), [Blender run log](Records/session004-blender-v3-log.txt), [rotation probe](Records/session004-rotation-probe.json).\n'
index+='- Session 005: [source review receipt](Records/session005-sources.json), [execution receipt](Records/session005-receipt.json), [local audit](Records/session005-audit.json), [source identity audit](Records/session005-source-identity.json), [curve witness](Records/session005-curve-witness.json).\n'
index+='- Session 006: [source review receipt](Records/session006-sources.json), [execution receipt](Records/session006-receipt.json), [local audit](Records/session006-audit.json), [diagnostic record](Records/session006-diagnostic.json), [synthetic witness](Records/session006-witness.json).\n'
index+='- Session 007: [source review receipt](Records/session007-sources.json), [execution receipt](Records/session007-receipt.json), [local audit](Records/session007-audit.json), [diagnostic record](Records/session007-diagnostic.json), [fault witness](Records/session007-witness.json).\n'
index+='- Session 008: [source review receipt](Records/session008-sources.json), [library inspection](Records/session008-library-sources.json), [execution receipt](Records/session008-receipt.json), [local audit](Records/session008-audit.json), [diagnostic record](Records/session008-diagnostic.json), [synthetic witness](Records/session008-witness.json).\n'
index+='\n## Existing work to reuse\n\n'
index+='- [[10 Optimization and QA/Tool Research/Roblox Engineering and Optimization/Workflows/W02 Frame-time investigation across combat horror FPS and realistic scenes|Existing profiling workflow]] — tool selection and broad genre comparison; this batch narrows the timing and effect hypotheses.\n'
index+='- [[10 Optimization and QA/Tool Research/Roblox Engineering and Optimization/Workflows/W03 Repeated ability lifecycle - separate useful caches from leaks|Existing lifecycle workflow]] — retained-cache measurement; this batch adds the pooled lease race and streamed binding distinction.\n'
index+='- [[10 Optimization and QA/Tool Research/Roblox Engineering and Optimization/Workflows/W04 Multiplayer ability evidence - late messages and legal cleanup|Existing multiplayer evidence workflow]] — setup and views; this batch adds the explicit authority-ledger checker.\n'
index+=f'\nRelated: [[EP03 R6 twitch from competing pose writers]], [[EP07 Nonmesh effects and screen coverage budgets]], [[{PREFIX}/FUTURE GAPS]]\n'
(ROOT/'INDEX.md').write_text(index,encoding='utf-8')

ledger=front('Engineering and Performance source ledger','smashbrain, engineering, sources','focused-primary-source-reading')
ledger+='# Engineering and Performance source ledger\n\n'
ledger+='Sources were accessed on 2026-10-25. Evidence includes official Roblox descriptions, selected Blender camera source, pinned Eclipse/Forge author repositories, and Intel/PresentMon metric documentation. Bodies or named functions were read; these are not search-snippet-only anchors. Access date is not publication date. Unless explicitly identified otherwise, GitHub hashes below identify file blobs, not a repository commit or an installed build. The machine ledger records available commit pins and subsequent review receipts separately. No source was copied as a full article. Narrow factual anchors are separated from original production guidance.\n\n'
ledger+='| Source | Body sections reviewed | Revision and study use |\n|---|---|---|\n'
for s in sources['sources']:
    rev=f"`{s['revision']}`" if s['revision'] else 'Live page; no revision asserted'
    use=', '.join(s['notes']) or 'Consulted background; not a study anchor'
    sections='; '.join(s['sections'])
    ledger+=f"| [{s['title']}]({s['url']}) | {sections} | {rev}; {use} |\n"
ledger+='\n## Evidence boundaries\n\n'
ledger+='Authors and available dates are identified per source in the machine ledger. Missing publication dates remain unknown. Source facts do not verify current live implementation, API availability in a particular installed build, performance on a device, or visual quality. In particular, public Forge cleanup capabilities must not overwrite the project record of a different local runtime contract.\n\n'
ledger+='The three earlier Python diagnostics use synthetic fixtures without an engine connection. Session 004 separately executes a disposable background Blender 4.4.3 scene export/import and a read-only rotation probe. These are actual application runs on synthetic scenes, not production R6, Eclipse or Roblox tests. Installed source hashes identify what was inspected; the upstream glTF repository URL is a locator and does not assert that its current main branch equals the installed addon. Three generated stills were viewed, without continuous playback or audio. Original prompts describe later work, not completed tasks. Community orientation/key-density reports remain unverified leads. Failed documentation routes are recorded separately from bodies actually read. No external graphics profiler was installed or executed.\n\n'
ledger+='[Machine-readable source ledger](Records/sources.json)\n\n'
ledger+='Session 005 reuses the pinned creator implementation with new producer-stage and scalar-curve experiments. Public release tag v1.5.16 resolves to the same commit previously studied. Snapshot line endings/trailing newlines were normalized; the source-identity record reconstructs each original Git blob and confirms AST equality. No installed Eclipse destination or network transport was exercised.\n\n'
ledger+='Session 006 adds fresh official API/security/parallel-source reading and six original bounded Python models. Twenty-eight test methods include a single independent closest-approach oracle over 500 seeded cases. No real packets, WorldRoot queries, Actors, physics solver or device timings were exercised.\n\n'
ledger+='Session 007 adds focused official persistence/queue/purchase/budget source reading and an original finite fault model. Twenty-five test methods include two methods enumerating twenty two-writer schedules each. No real storage service, receipt, queue, cache, shutdown or operational backfill was executed. Field-mutation lineage is a declared synthetic application assumption, not a Roblox API guarantee.\n\n'
ledger+='Session 008 adds primary lifecycle/scheduling/profiling/clock/audio source sections and pinned Trove implementation/test inspection. Twenty-five offline test methods exercise declared ownership and interval contracts; one method contains 630 bounded camera schedules. No real camera, audio, event scheduler, profiler capture or upstream library was executed.\n\n'
ledger+=f'Related: [[{PREFIX}/INDEX]], [[EP11 Diagnostic traces with honest coverage]], [[EP12 Auditing a synthetic authority ledger]]\n'
(ROOT/'SOURCE LEDGER.md').write_text(ledger,encoding='utf-8')

# Project format: relative Markdown links, with spaces URL-encoded.
# Normalize generated navigation and existing studies before auditing/hashing.
markdown_paths=list(ROOT.rglob('*.md'))
conversion_targets={}
for p in markdown_paths:conversion_targets.setdefault(p.stem,[]).append(p)
def markdown_link(owner, match):
    raw=match.group(1)
    target, separator, alias=raw.partition('|')
    path_text, anchor_separator, anchor=target.partition('#')
    if '/' in path_text:
        resolved=VAULT/(path_text if Path(path_text).suffix else path_text+'.md')
    else:
        candidates=conversion_targets.get(path_text,[])
        if len(candidates)!=1:raise ValueError(f'Ambiguous wikilink in {owner}: {raw}')
        resolved=candidates[0]
    if not resolved.is_file():raise ValueError(f'Missing wikilink target in {owner}: {raw}')
    relative=Path(os.path.relpath(resolved,owner.parent)).as_posix()
    destination=quote(relative,safe='/')
    if anchor_separator:destination+='#'+quote(anchor,safe='')
    label=alias if separator else Path(path_text).name
    label=label.replace('[','\\[').replace(']','\\]')
    return f'[{label}]({destination})'
for p in markdown_paths:
    original=p.read_text(encoding='utf-8')
    converted=re.sub(r'\[\[([^]]+)\]\]',lambda match:markdown_link(p,match),original)
    if converted!=original:p.write_text(converted,encoding='utf-8')

if '--reuse-passed-tests' in sys.argv:
    previous=json.loads((RECORDS/'validation.json').read_text(encoding='utf-8'))
    previous_manifest=json.loads((RECORDS/'manifest.json').read_text(encoding='utf-8'))
    previous_hashes={a['path']:a['sha256'] for a in previous_manifest['artifacts']}
    if not previous['success']:raise RuntimeError('Prior evidence did not pass')
    # Reuse only when both original implementation and tests still match recorded bytes.
    for name in ['authority_trace_audit.py','test_authority_trace_audit.py','camera_space_witness.py','test_camera_space_witness.py','presentation_evidence.py','test_presentation_evidence.py']:
        if sha(ROOT/'Tools'/name)!=previous_hashes['Tools/'+name]:raise RuntimeError('Prior test input changed: '+name)
    for field,log,witness in [('tests','test-output.txt',None),('camera_tests','session002-test-output.txt','session002-witness.json'),('presentation_tests','session003-test-output.txt','session003-witness.json')]:
        if sha(RECORDS/log)!=previous[field]['log_sha256']:raise RuntimeError('Prior log changed: '+log)
        if witness and sha(RECORDS/witness)!=previous[field]['witness_sha256']:raise RuntimeError('Prior witness changed: '+witness)
    started=previous['tests']['started_utc'];test_count=previous['tests']['count'];run=SimpleNamespace(returncode=previous['tests']['exit_code'])
    camera_started=previous['camera_tests']['started_utc'];camera_count=previous['camera_tests']['count'];camera_run=SimpleNamespace(returncode=previous['camera_tests']['exit_code'])
    presentation_started=previous['presentation_tests']['started_utc'];presentation_count=previous['presentation_tests']['count'];presentation_run=SimpleNamespace(returncode=previous['presentation_tests']['exit_code'])
else:
    from test_authority_trace_audit import fixture
    write_json(ROOT/'Tools'/'synthetic_valid.json',fixture())
    started=dt.datetime.now(dt.timezone.utc).isoformat()
    run=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(ROOT/'Tools'),'-p','test_authority_trace_audit.py','-v'],capture_output=True,text=True)
    test_text=run.stdout+run.stderr
    (RECORDS/'test-output.txt').write_text(test_text,encoding='utf-8')
    test_count_match=re.search(r'Ran (\d+) tests?',test_text)
    test_count=int(test_count_match[1]) if test_count_match else None
    camera_started=dt.datetime.now(dt.timezone.utc).isoformat()
    camera_run=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(ROOT/'Tools'),'-p','test_camera_space_witness.py','-v'],capture_output=True,text=True)
    camera_text=camera_run.stdout+camera_run.stderr
    (RECORDS/'session002-test-output.txt').write_text(camera_text,encoding='utf-8')
    camera_match=re.search(r'Ran (\d+) tests?',camera_text)
    camera_count=int(camera_match[1]) if camera_match else None
    witness_run=subprocess.run([sys.executable,'-B',str(ROOT/'Tools'/'camera_space_witness.py')],capture_output=True,text=True)
    if witness_run.returncode!=0:raise RuntimeError(witness_run.stderr)
    write_json(RECORDS/'session002-witness.json',json.loads(witness_run.stdout))
    presentation_started=dt.datetime.now(dt.timezone.utc).isoformat()
    presentation_run=subprocess.run([sys.executable,'-B','-m','unittest','discover','-s',str(ROOT/'Tools'),'-p','test_presentation_evidence.py','-v'],capture_output=True,text=True)
    presentation_text=presentation_run.stdout+presentation_run.stderr
    (RECORDS/'session003-test-output.txt').write_text(presentation_text,encoding='utf-8')
    presentation_match=re.search(r'Ran (\d+) tests?',presentation_text)
    presentation_count=int(presentation_match[1]) if presentation_match else None
    presentation_witness=subprocess.run([sys.executable,'-B',str(ROOT/'Tools'/'presentation_evidence.py')],capture_output=True,text=True)
    if presentation_witness.returncode!=0:raise RuntimeError(presentation_witness.stderr)
    write_json(RECORDS/'session003-witness.json',json.loads(presentation_witness.stdout))
    from presentation_evidence import frame_fixture,contact_fixture
    fixtures=ROOT/'Tools'/'Fixtures';fixtures.mkdir(exist_ok=True)
    for filename,document in [('session003_frames_steady.json',frame_fixture([10]*100)),('session003_frames_rare_hitch.json',frame_fixture([10]*99+[100])),('session003_contact_surface_hold.json',contact_fixture()),('session003_contact_interior_slide.json',contact_fixture(True))]:write_json(fixtures/filename,document)
    for name,arguments in [('comparison',['--input',str(fixtures/'session003_frames_steady.json'),'--compare',str(fixtures/'session003_frames_rare_hitch.json')]),('surface-hold',['--input',str(fixtures/'session003_contact_surface_hold.json')]),('interior-slide',['--input',str(fixtures/'session003_contact_interior_slide.json')])]:
        cli=subprocess.run([sys.executable,'-B',str(ROOT/'Tools'/'presentation_evidence.py'),*arguments],capture_output=True,text=True)
        if cli.returncode!=0:raise RuntimeError(cli.stderr)
        write_json(RECORDS/f'session003-cli-{name}.json',json.loads(cli.stdout))

files=list(ROOT.rglob('*.md')); errors=[]; graph={p:set() for p in files};links=0;external_links=0
pending_outputs={RECORDS/'manifest.json',RECORDS/'validation.json',RECORDS/'session003-audit.json',RECORDS/'session004-audit.json',RECORDS/'session005-audit.json',RECORDS/'session006-audit.json',RECORDS/'session007-audit.json',RECORDS/'session008-audit.json'}
by_stem={}
for p in files:by_stem.setdefault(p.stem,[]).append(p)
def resolve_wiki(target):
    target=target.split('|')[0].split('#')[0]
    if '/' in target:return VAULT/(target if Path(target).suffix else target+'.md')
    found=by_stem.get(target,[])
    return found[0] if len(found)==1 else None
for p in files:
    t=p.read_text(encoding='utf-8')
    for field in ['title','date','tags']:
        if not re.search(r'^'+field+r':',t,re.M):errors.append(f'{p.name}: missing {field}')
    if 'Related:' not in t:errors.append(f'{p.name}: missing Related line')
    if t.count('```')%2:errors.append(f'{p.name}: unbalanced code fences')
    if '[[' in t:errors.append(f'{p.name}: forbidden wikilink remains')
    for target in re.findall(r'\[\[([^]]+)\]\]',t):
        q=resolve_wiki(target);links+=1
        if q is None or not q.exists():errors.append(f'{p.name}: unresolved wiki {target}')
        elif q in graph:graph[p].add(q)
    for target in re.findall(r'(?<!!)\[[^]\n]+\]\(([^)\n]+)\)',t):
        if target.startswith(('https:','http:')):external_links+=1;continue
        if ' ' in target:errors.append(f'{p.name}: unencoded space in relative link {target}')
        q=(p.parent/unquote(target.split('#')[0])).resolve();links+=1
        if not q.exists() and q.resolve() not in pending_outputs:errors.append(f'{p.name}: missing local {target}')
        elif q.resolve() in graph:graph[p].add(q.resolve())

queue=[ROOT/'INDEX.md'];reachable=set()
while queue:
    p=queue.pop()
    if p in reachable:continue
    reachable.add(p);queue.extend(graph.get(p,()))
unreachable=[p.relative_to(ROOT).as_posix() for p in files if p not in reachable]
normalized={};duplicates=[]
for p in studies:
    digest=hashlib.sha256(re.sub(r'\s+',' ',body(p.read_text(encoding='utf-8'))).encode()).hexdigest()
    if digest in normalized:duplicates.append([normalized[digest],p.name])
    normalized[digest]=p.name

presentation_test_record={'started_utc':presentation_started,'python':sys.version,'interpreter':sys.executable,'exit_code':presentation_run.returncode,'count':presentation_count,'scope':'offline synthetic frame-spacing statistics and rigid-surface contact points only','log_sha256':sha(RECORDS/'session003-test-output.txt'),'witness_sha256':sha(RECORDS/'session003-witness.json')}
session_audit={'schema_version':1,'session':'003','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'presentation_tests':presentation_test_record,'success':not(errors or unreachable or duplicates) and presentation_run.returncode==0 and presentation_count==42,'scope':'Entire owned-lane navigation checked; new artifact executed only with synthetic fixtures.'}
# Preserve historical session003 audit; current whole-lane results belong to004.
if not (RECORDS/'session003-audit.json').exists():write_json(RECORDS/'session003-audit.json',session_audit)
blender_folder=ROOT/'Tools'/'BlenderEvidence'/'session004-v3'
blender_result=json.loads((blender_folder/'results.json').read_text(encoding='utf-8'))
rotation_result=json.loads((RECORDS/'session004-rotation-probe.json').read_text(encoding='utf-8'))
channel_result=json.loads((RECORDS/'session004-glb-channel-probe.json').read_text(encoding='utf-8'))
blender_checks=[]
blender_checks.append(blender_result['script_sha256']==sha(ROOT/'Tools'/'blender_interchange_witness.py'))
blender_checks.append(rotation_result['script_sha256']==sha(ROOT/'Tools'/'blender_rotation_probe.py'))
blender_checks.append(channel_result['script_sha256']==sha(ROOT/'Tools'/'glb_channel_probe.py'))
blender_checks.append(channel_result['input_glb_sha256']==sha(blender_folder/'integer-rate.glb'))
blender_checks.append(channel_result['input_probe_sha256']==sha(RECORDS/'session004-rotation-probe.json'))
for source in blender_result['source_files']:blender_checks.append(source['sha256']==sha(Path(source['path'])))
for source in rotation_result['inputs']:blender_checks.append(source['sha256']==sha(blender_folder/source['file']))
for case in ['integer-rate','fractional-rate','dense-timebase']:
    comparison=json.loads((blender_folder/(case+'-comparison.json')).read_text(encoding='utf-8'))
    blender_checks.append(comparison['encoded']['sha256']==sha(blender_folder/(case+'.glb')))
blender_test_record={'execution_scope':blender_result['scope'],'blender_version':blender_result['blender_version'],'addon_version':'4.4.56','run_started_utc':blender_result['started_utc'],'run_finished_utc':blender_result['finished_utc'],'diagnostic_assertions':blender_result['total'],'passed':blender_result['passed'],'rotation_probe_assertions':rotation_result['total'],'rotation_probe_passed':rotation_result['passed'],'provenance_hash_checks':len(blender_checks),'provenance_hash_mismatches':sum(not c for c in blender_checks),'results_sha256':sha(blender_folder/'results.json'),'probe_sha256':sha(RECORDS/'session004-rotation-probe.json'),'success':blender_result['success'] and blender_result['passed']==12 and rotation_result['success'] and rotation_result['passed']==3 and all(blender_checks),'meaning':'Diagnostic assertions include correctly detected failures; not approval of baseline export or production animation.'}
session004_audit={'schema_version':1,'session':'004','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'blender_evidence':blender_test_record,'success':not(errors or unreachable or duplicates) and blender_test_record['success'],'scope':'Owned-lane navigation plus hashes of already executed isolated Blender evidence; Blender was not rerun by this audit.'}
blender_test_record['binary_channel_probe_assertions']=channel_result['total']
blender_test_record['binary_channel_probe_passed']=channel_result['passed']
blender_test_record['success']=blender_test_record['success'] and channel_result['success'] and channel_result['passed']==4
session004_audit['success']=session004_audit['success'] and blender_test_record['success']
# Keep each historical navigation snapshot; current whole-lane audit is session005.
if not (RECORDS/'session004-audit.json').exists():write_json(RECORDS/'session004-audit.json',session004_audit)
bridge_folder=ROOT/'Tools'/'BridgeEvidence'/'session005-v2'
bridge=json.loads((bridge_folder/'results.json').read_text(encoding='utf-8'))
curve=json.loads((RECORDS/'session005-curve-witness.json').read_text(encoding='utf-8'))
identity=json.loads((RECORDS/'session005-source-identity.json').read_text(encoding='utf-8'))
bridge_hash_checks=[bridge['script_sha256']==sha(ROOT/'Tools'/'eclipse_sampling_witness.py'),curve['script_sha256']==sha(ROOT/'Tools'/'eclipse_curve_witness.py')]
for source in bridge['sources']+curve['sources']:bridge_hash_checks.append(source['sha256']==sha(ROOT/'Tools'/'BridgeEvidence'/'session005-source'/source['file']))
for source in identity['files']:bridge_hash_checks.append(source['tested_snapshot_sha256']==sha(ROOT/'Tools'/'BridgeEvidence'/'session005-source'/source['file']))
bridge_record={'scope':bridge['scope'],'producer_assertions':bridge['total'],'producer_passed':bridge['passed'],'curve_assertions':curve['total'],'curve_passed':curve['passed'],'run_started_utc':bridge['started_utc'],'run_finished_utc':bridge['finished_utc'],'source_commit':bridge['resolved_commit'],'provenance_hash_checks':len(bridge_hash_checks),'provenance_hash_mismatches':sum(not v for v in bridge_hash_checks),'producer_receipt_sha256':sha(bridge_folder/'results.json'),'curve_receipt_sha256':sha(RECORDS/'session005-curve-witness.json'),'source_identity_sha256':sha(RECORDS/'session005-source-identity.json'),'success':bridge['success'] and bridge['passed']==16 and curve['success'] and curve['passed']==7 and identity['success'] and all(bridge_hash_checks),'meaning':'Diagnostic source-function assertions include expected limitations; no destination playback or performance approval.'}
session005_audit={'schema_version':1,'session':'005','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'companion_source_evidence':bridge_record,'success':not(errors or unreachable or duplicates) and bridge_record['success'],'scope':'Owned-lane navigation and provenance of already executed isolated source-function witnesses; no Blender rerun by this audit.'}
if not (RECORDS/'session005-audit.json').exists():write_json(RECORDS/'session005-audit.json',session005_audit)
delivery=json.loads((RECORDS/'session006-diagnostic.json').read_text(encoding='utf-8'))
delivery_checks=[delivery['script_sha256']==sha(ROOT/'Tools'/'delivery_contact_witness.py'),delivery['test_script_sha256']==sha(ROOT/'Tools'/'test_delivery_contact_witness.py'),delivery['test_output_sha256']==sha(RECORDS/'session006-test-output.txt'),delivery['witness_sha256']==sha(RECORDS/'session006-witness.json')]
delivery_record={**delivery,'provenance_hash_checks':len(delivery_checks),'provenance_hash_mismatches':sum(not v for v in delivery_checks)}
delivery_record['success']=delivery['success'] and delivery['test_count']==28 and all(delivery_checks)
session006_audit={'schema_version':1,'session':'006','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'delivery_contact_tests':delivery_record,'success':not(errors or unreachable or duplicates) and delivery_record['success'],'scope':'Owned-lane navigation and hashes of executed original offline models; no engine operations or performance measurement.'}
if not (RECORDS/'session006-audit.json').exists():write_json(RECORDS/'session006-audit.json',session006_audit)
receipt_path=RECORDS/'session006-receipt.json'
receipt=json.loads(receipt_path.read_text(encoding='utf-8'))
if receipt.get('status')=='research-and-diagnostic-complete; local manifest audit follows' and session006_audit['success']:
    finished=dt.datetime.now(dt.timezone.utc)
    receipt['status']='complete'
    receipt['finished_utc']=finished.isoformat()
    receipt['elapsed_active_minutes']=round((finished-dt.datetime.fromisoformat(receipt['observed_helper_start_utc'])).total_seconds()/60,3)
    receipt['local_audit']='Records/session006-audit.json'
    write_json(receipt_path,receipt)
persistence=json.loads((RECORDS/'session007-diagnostic.json').read_text(encoding='utf-8'))
persistence_checks=[persistence['script_sha256']==sha(ROOT/'Tools'/'persistence_fault_witness.py'),persistence['test_script_sha256']==sha(ROOT/'Tools'/'test_persistence_fault_witness.py'),persistence['test_output_sha256']==sha(RECORDS/'session007-test-output.txt'),persistence['witness_sha256']==sha(RECORDS/'session007-witness.json')]
persistence_record={**persistence,'provenance_hash_checks':len(persistence_checks),'provenance_hash_mismatches':sum(not v for v in persistence_checks)}
persistence_record['success']=persistence['success'] and persistence['test_count']==25 and all(persistence_checks)
session007_audit={'schema_version':1,'session':'007','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'persistence_fault_tests':persistence_record,'success':not(errors or unreachable or duplicates) and persistence_record['success'],'scope':'Owned-lane navigation and hashes of executed original offline persistence models; no platform service or performance test.'}
if not (RECORDS/'session007-audit.json').exists():write_json(RECORDS/'session007-audit.json',session007_audit)
receipt007_path=RECORDS/'session007-receipt.json'
receipt007=json.loads(receipt007_path.read_text(encoding='utf-8'))
if receipt007.get('status')=='research-and-diagnostic-complete; local manifest audit follows' and session007_audit['success']:
    finished007=dt.datetime.now(dt.timezone.utc)
    receipt007['status']='complete'
    receipt007['finished_utc']=finished007.isoformat()
    receipt007['elapsed_active_minutes']=round((finished007-dt.datetime.fromisoformat(receipt007['observed_helper_start_utc'])).total_seconds()/60,3)
    receipt007['local_audit']='Records/session007-audit.json'
    write_json(receipt007_path,receipt007)
lifecycle=json.loads((RECORDS/'session008-diagnostic.json').read_text(encoding='utf-8'))
lifecycle_checks=[lifecycle['script_sha256']==sha(ROOT/'Tools'/'lifecycle_span_witness.py'),lifecycle['test_script_sha256']==sha(ROOT/'Tools'/'test_lifecycle_span_witness.py'),lifecycle['test_output_sha256']==sha(RECORDS/'session008-test-output.txt'),lifecycle['witness_sha256']==sha(RECORDS/'session008-witness.json')]
lifecycle_record={**lifecycle,'provenance_hash_checks':len(lifecycle_checks),'provenance_hash_mismatches':sum(not v for v in lifecycle_checks)}
lifecycle_record['success']=lifecycle['success'] and lifecycle['test_count']==25 and all(lifecycle_checks)
mutations=json.loads((RECORDS/'session008-mutation-audit.json').read_text(encoding='utf-8'))
mutation_checks=[mutations['base_model_sha256']==sha(ROOT/'Tools'/'lifecycle_span_witness.py'),mutations['base_test_sha256']==sha(ROOT/'Tools'/'test_lifecycle_span_witness.py')]
for mutant in mutations['mutants']:
    for path_key,hash_key in [('model_path','model_sha256'),('test_path','test_sha256'),('log_path','log_sha256')]:
        mutation_checks.append(mutant[hash_key]==sha(ROOT/mutant[path_key]))
mutation_record={'scope':mutations['scope'],'checks':mutations['mutation_checks'],'detected':mutations['detected'],'provenance_hash_checks':len(mutation_checks),'provenance_hash_mismatches':sum(not v for v in mutation_checks),'receipt_sha256':sha(RECORDS/'session008-mutation-audit.json'),'success':mutations['success'] and mutations['detected']==5 and all(mutation_checks),'counting':mutations['counting']}
session008_audit={'schema_version':1,'session':'008','audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'lifecycle_span_tests':lifecycle_record,'lifecycle_mutation_evidence':mutation_record,'success':not(errors or unreachable or duplicates) and lifecycle_record['success'] and mutation_record['success'],'scope':'Owned-lane navigation and provenance of executed original offline lifecycle/span witnesses; no engine, media or performance capture.'}
write_json(RECORDS/'session008-audit.json',session008_audit)
receipt008_path=RECORDS/'session008-receipt.json'
receipt008=json.loads(receipt008_path.read_text(encoding='utf-8'))
if receipt008.get('status')=='research-and-diagnostic-complete; local manifest audit follows' and session008_audit['success']:
    finished008=dt.datetime.now(dt.timezone.utc)
    receipt008['status']='complete'
    receipt008['finished_utc']=finished008.isoformat()
    receipt008['elapsed_active_minutes']=round((finished008-dt.datetime.fromisoformat(receipt008['observed_helper_start_utc'])).total_seconds()/60,3)
    receipt008['local_audit']='Records/session008-audit.json'
    write_json(receipt008_path,receipt008)
artifacts=[]
for p in sorted(ROOT.rglob('*')):
    if not p.is_file() or p.name in ('manifest.json','validation.json') or '__pycache__' in p.parts:continue
    kind='production_study' if p in studies else ('navigation_or_evidence' if p.suffix=='.md' else 'code_or_record')
    relative=p.relative_to(ROOT).as_posix()
    evidence_state='original-synthesis-primary-docs' if p in studies and not p.name.startswith('EP12') else 'local-artifact-or-synthetic-evidence'
    if 'BlenderEvidence' in relative or 'session004-rotation-probe' in relative:evidence_state='isolated-blender-execution-on-synthetic-scenes'
    if 'BridgeEvidence/session005-source' in relative:evidence_state='primary-source-snapshot-not-installed'
    elif 'BridgeEvidence/session005-v' in relative or 'session005-curve-witness' in relative:evidence_state='isolated-source-functions-on-synthetic-blender-scenes'
    artifacts.append({'path':relative,'kind':kind,'sha256':sha(p),'bytes':p.stat().st_size,'body_words':words(p.read_text(encoding='utf-8')) if p.suffix=='.md' else None,'evidence_state':evidence_state})
study_batches={}
for session,numbers in [('001',range(1,13)),('002',range(13,21)),('003',range(21,29)),('004',range(29,35)),('005',range(35,42)),('006',range(42,49)),('007',range(49,57)),('008',range(57,65))]:
    members=[a for a in artifacts if a['kind']=='production_study' and int(a['path'][2:4]) in numbers]
    study_batches[session]={'study_count':len(members),'body_words':sum(a['body_words'] for a in members),'paths':[a['path'] for a in members]}
manifest={'schema_version':2,'created_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'scope':PREFIX,'study_count':len(studies),'study_body_words':sum(x['body_words'] for x in artifacts if x['kind']=='production_study'),'study_batches':study_batches,'source_count':len(sources['sources']),'cited_source_count':sum(bool(x['notes']) for x in sources['sources']),'artifacts':artifacts,'limits':['No live Studio tests/changes or interactive Blender document changes.','Session004 executed separate background Blender on disposable synthetic scenes only.','Three generated diagnostic stills viewed; no continuous footage/audio review or external media acquisition.','Authority-ledger tests are synthetic, not Roblox replay.','Camera witness is isolated rigid/pinhole math, not a renderer or plugin conformance test.','No Eclipse or Roblox animation interchange guarantee.','Session006 is original bounded offline protocol/algebra evidence, not engine or device benchmarking.','Session007 uses fake persistence/queue/recovery models; no real service, transaction, shutdown or backfill.','Session008 uses original synthetic camera/lifecycle/span models; no actual media or profiler capture.','Manifest and validation exclude their own hashes to avoid circular digests.']}
write_json(RECORDS/'manifest.json',manifest)
validation={'schema_version':2,'audit_utc':dt.datetime.now(dt.timezone.utc).isoformat(),'metadata_errors':errors,'markdown_files':len(files),'local_links_checked':links,'external_link_occurrences':external_links,'external_link_validation':'Sources opened during research; no blanket final HTTP-status claim.','unreachable_markdown':unreachable,'exact_duplicate_studies':duplicates,'tests':{'started_utc':started,'python':sys.version,'interpreter':sys.executable,'exit_code':run.returncode,'count':test_count,'scope':'offline synthetic authority ledger only','log_sha256':sha(RECORDS/'test-output.txt')},'camera_tests':{'started_utc':camera_started,'python':sys.version,'interpreter':sys.executable,'exit_code':camera_run.returncode,'count':camera_count,'scope':'offline synthetic rigid-transform and symmetric pinhole camera math only','log_sha256':sha(RECORDS/'session002-test-output.txt'),'witness_sha256':sha(RECORDS/'session002-witness.json')},'manifest_sha256':sha(RECORDS/'manifest.json'),'success':not(errors or unreachable or duplicates) and run.returncode==0 and test_count==48 and camera_run.returncode==0 and camera_count==38}
validation['presentation_tests']=presentation_test_record
validation['blender_evidence']=blender_test_record
validation['companion_source_evidence']=bridge_record
validation['delivery_contact_tests']=delivery_record
validation['persistence_fault_tests']=persistence_record
validation['lifecycle_span_tests']=lifecycle_record
validation['lifecycle_mutation_evidence']=mutation_record
validation['prior_test_reuse']='Hash-verified existing passed Python evidence reused' if '--reuse-passed-tests' in sys.argv else 'Prior Python tests rerun'
validation['success']=validation['success'] and session_audit['success'] and session004_audit['success'] and session005_audit['success'] and session006_audit['success'] and session007_audit['success'] and session008_audit['success']
write_json(RECORDS/'validation.json',validation)
for pending in pending_outputs:
    if not pending.is_file():raise RuntimeError('Expected generated record missing: '+str(pending))
    json.loads(pending.read_text(encoding='utf-8'))
print(json.dumps({'manifest':{k:v for k,v in manifest.items() if k!='artifacts'},'validation':validation},indent=2))
sys.exit(0 if validation['success'] else 1)
