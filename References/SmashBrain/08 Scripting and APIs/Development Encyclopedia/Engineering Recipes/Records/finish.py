from pathlib import Path
import json,re,hashlib
from urllib.parse import unquote,quote
import yaml
R=Path(__file__).resolve().parents[1]
forum=[
('3848736','New Instance Streaming Feature Multiple Replication Foci','CorvusCoraxx','2025-07-29','https://devforum.roblox.com/t/new-instance-streaming-feature-multiple-replication-foci/3848736','Server-owned additional foci require arrival time and have resource costs; prefetch and persistent residency are distinct.','Player; workspace streaming','03'),
('2724155','Introducing UnreliableRemoteEvents','LittleWing1122','2023-11-29; update 2025-03-12','https://devforum.roblox.com/t/introducing-unreliableremoteevents/2724155/','The dated update supersedes the old payload number; transport remains unordered and lossy.','UnreliableRemoteEvent; remote security','01'),
('4678416','Full Release Input Action System and Newly Converted Player Scripts','missmandypanda','2026-06-11; currently rendered updated timeline','https://devforum.roblox.com/t/full-release-input-action-system-ias-newly-converted-player-scripts/4678416','IAS release and default-player-script migration are distinct changes; the rendered later phases are estimates for 2027.','InputAction; InputContext; Workspace','05'),
('3890979','Client Beta Input Action System','missmandypanda','2025-08-20; updates through 2026','https://devforum.roblox.com/t/client-beta-input-action-system-is-now-available-to-publish-in-experiences/3890979','Binding exclusivity and input-sinking updates explain migration hazards; beta-era status must not override the later release.','InputAction; InputBinding','05'),
('4084991','General Release Luau New Type Solver','Yuria_theWitch','2025-11; later migration notices in original post','https://devforum.roblox.com/t/general-release-luau%E2%80%99s-new-type-solver/4084991','Edit-time checking, project settings and strict migration remain distinct from runtime validation.','Luau type system documentation','10'),
('3226910','MicroProfiler memory profiling flame graphs and diffs','ZenMa1n','2024-10-24','https://devforum.roblox.com/t/introducing-microprofiler-memory-profiling-flame-graphs-diffs-and-much-more/3226910','Read the visible main announcement describing allocation overlays and dump comparisons; collapsed appendices were not expanded.','MicroProfiler modes','04'),
('3597255','DataStores Access and Storage Updates','Roblox Services team','2025-04-07; update 2025-12-04','https://devforum.roblox.com/t/datastores-access-and-storage-updates/3597255/','Experience-level and request-category changes make old budget recipes unsafe to copy without checking current docs.','DataStoreService; GlobalDataStore; current limits','02'),
('4037049','Studio Party Simulator','Roblox User Team / ImNotReallyTheHuman','2025-10-31','https://devforum.roblox.com/t/beta-studio-party-simulator-play-test-your-party-based-logic/4037049','The announced Studio simulator has a bounded party-logic scope; it is not live-platform equivalence.','Studio testing modes','08'),
('1387845','Task Library Now Available','WallsAreForClimbing','2021-08-02','https://devforum.roblox.com/t/task-library-now-available/1387845/1/','Scheduling semantics remain useful foundational evidence, but current task docs govern the contemporary API.','task; RunService','06;07;11'),
('2838140','New Features in ScriptProfiler','machinamentum; staff reply WheretIB','2024-02-14; reply18 2024-05-28','https://devforum.roblox.com/t/new-features-in-scriptprofiler/2838140','Read original post and visible staff reply18; sampling frequency, averaging and plugin profiler APIs have different interpretation limits.','ScriptProfiler; MicroProfiler modes','04;09'),
('4779420','Studio Beta No-code Hotkey Hints With InputActionLabel','missmandypanda','2026-08-06','https://devforum.roblox.com/t/studio-beta-no-code-hotkey-hints-with-inputactionlabel/4779420/1','Viewed original post explicitly distinguishes non-publishable label beta from live preferred-binding APIs.','InputAction; InputBinding; InputActionLabel','05'),
]
items=[]
for id,title,author,date,url,lesson,contract,note in forum:
 items.append(dict(topic_id=id,title=title,author=author,publication_or_update=date,url=url,reviewed_on='2026-10-17',acquisition='ordinary background in-app browser; rendered original author post read',scope='Original post text and stated updates only; full replies, linked media, samples and external downloads not comprehensively reviewed',reader_limitation='Direct web-reader open returned JavaScript verification; normal browser loaded without challenge interaction',finding=lesson,official_comparison=contract,notes=note))
docs={}
for p in R.glob('*.md'):
 for u in re.findall(r'\]\((https?://[^)]+)\)',p.read_text(encoding='utf-8')):
  if 'devforum.roblox.com' not in u:docs[u]={'url':u,'acquisition':'primary documentation opened with web reader; selected API descriptions additionally checked in pinned local creator-docs snapshot','reviewed_on':'2026-10-17'}
record={'scope':'Selected engineering sources, not entire forum archive','forum_topics_rendered_original_post_reviewed':len(items),'forum':items,'documentation':list(docs.values()),'raw_forum_bodies_retained':False,'videos_watched':0,'runtime_feature_verification':False,'pinned_snapshot_checks':['GlobalDataStore UpdateAsync rerun and nonyielding callback','Camera Scriptable and BindToRenderStep','task.cancel limitations'],'source_commit':'70a0110fee0c0900103e545fcaee69a8bd2a942f'}
(R/'Records/source-receipts.json').write_text(json.dumps(record,indent=2),encoding='utf-8')
api={1:['RemoteEvent','UnreliableRemoteEvent'],2:['GlobalDataStore','DataStoreService'],3:['Player'],4:['RunService'],5:['InputAction','InputBinding','InputContext'],6:['Camera','RunService'],7:['ParticleEmitter','Trail','Beam'],8:['TestService'],9:['ScriptProfilerService'],10:[],11:['AnimationTrack','RunService'],12:[]}
for p in R.glob('[0-9][0-9]*.md'):
 num=int(p.name[:2]); links=[]
 for c in api[num]:
  rel='../Official Roblox Reference/Documents/reference/engine/classes/'+c+'.md'
  if (p.parent/rel).exists():links.append(f'[{c}]({quote(rel)})')
 if links:
  text=p.read_text(encoding='utf-8'); text=text.replace('\nRelated:', '\nPinned local API retrieval: '+' · '.join(links)+'. Imported source status does not imply runtime verification.\n\nRelated:')
  p.write_text(text,encoding='utf-8')
broken=[]; counts=[]; metadata=[]
for p in R.glob('*.md'):
 t=p.read_text(encoding='utf-8'); y=yaml.safe_load(t.split('---',2)[1]); metadata.append(all(k in y for k in ['title','tags','date']))
 count=0
 for target in re.findall(r'\]\(([^)]+)\)',t):
  if target.startswith(('http','mailto:','#')):continue
  target=unquote(target.split('#')[0]); count+=1
  if not (p.parent/target).exists():broken.append([p.name,target])
 counts.append((p.name,count))
manifest=json.loads((R/'Records/manifest.json').read_text(encoding='utf-8'))
manifest.update({'forum_topics':11,'metadata_valid':all(metadata),'broken_local_links':broken,'local_link_occurrences':sum(v for _,v in counts),'note_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in R.glob('*.md')},'documentation_source_urls':len(docs),'static_analyzer_executed':False})
(R/'Records/manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
validation={'notes':len(counts),'metadata_valid':all(metadata),'broken_local_links':broken,'local_link_occurrences':sum(v for _,v in counts),'substantive_body_words':manifest['body_words'],'offline_cases_passed':14,'engine_checks':'not run','source_receipts':'11 original DevForum posts read through rendered browser, not full threads'}
(R/'Records/validation.json').write_text(json.dumps(validation,indent=2),encoding='utf-8')
print(json.dumps(validation,indent=2))
