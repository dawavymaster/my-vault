"""Original mathematical raster/atlas experiment, not a Roblox renderer or imported artwork."""
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import json,hashlib,math,csv
E=Path('C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/03 VFX/Non-mesh Production/Expansion 02');L=E/'Lab';L.mkdir(parents=True,exist_ok=True)
S=128;N=16;G=8
y,x=np.mgrid[0:S,0:S];cx=cy=(S-1)/2
frames=[]
for i in range(N):
 t=i/(N-1);r=np.hypot(x-cx,y-cy);ang=np.arctan2(y-cy,x-cx)
 radius=10+38*t;line=np.exp(-((r-radius)/2.2)**2)
 variation=.7+.3*np.sin(5*ang-3*t)**2
 alpha=line*variation*(.25+.75*np.sin(np.pi*(.07+.86*t)))
 alpha[:G,:]=0;alpha[-G:,:]=0;alpha[:,:G]=0;alpha[:,-G:]=0
 rgba=np.zeros((S,S,4),dtype=np.uint8);rgba[:,:,:3]=[80,200,255];rgba[:,:,3]=np.rint(alpha*255).astype(np.uint8)
 frames.append(rgba)
 Image.fromarray(rgba).save(L/f'frame-{i:02d}.png')
atlas=np.zeros((S*4,S*4,4),dtype=np.uint8)
for i,f in enumerate(frames):atlas[(i//4)*S:(i//4+1)*S,(i%4)*S:(i%4+1)*S]=f
Image.fromarray(atlas).save(L/'atlas-4x4.png')
reloaded=np.array(Image.open(L/'atlas-4x4.png'))
equal=[np.array_equal(reloaded[(i//4)*S:(i//4+1)*S,(i%4)*S:(i%4+1)*S],f) for i,f in enumerate(frames)]
badrow=reloaded.reshape(4,S,4,S,4)[::-1].reshape(S*4,S*4,4)
rowwrong=sum(not np.array_equal(badrow[(i//4)*S:(i//4+1)*S,(i%4)*S:(i%4+1)*S],f) for i,f in enumerate(frames))
edges=[int(np.max(np.concatenate([f[:G,:,3].ravel(),f[-G:,:,3].ravel(),f[:,:G,3].ravel(),f[:,-G:,3].ravel()]))) for f in frames]
oversized=np.exp(-((np.hypot(x-cx,y-cy)-63)/3)**2)
badedge=int(np.count_nonzero(oversized[0,:]>.1))
hashes=[hashlib.sha256(f.tobytes()).hexdigest() for f in frames]
duplicated=list(hashes);duplicated[8]=duplicated[7]
shifts=[(-1 if i%2 else 1)*(3+i%5) for i in range(N)]
registration={'cleanMaxInjectedShift':0,'badMaxInjectedShift':max(abs(s) for s in shifts),'badAdjacentShiftMax':max(abs(b-a) for a,b in zip(shifts,shifts[1:]))}

# Explicit synthetic linear-channel math, not inferred engine filtering.
opaque=np.array([1.,0.,0.,1.]);hidden=np.array([0.,0.,1.,0.]);naive=(opaque+hidden)/2
premult=(opaque[:3]*opaque[3]+hidden[:3]*hidden[3])/2;meanAlpha=(opaque[3]+hidden[3])/2
correct=np.r_[premult/meanAlpha,meanAlpha];bg=np.array([.2,.2,.2])
naiveComposite=naive[:3]*naive[3]+bg*(1-naive[3]);correctComposite=correct[:3]*correct[3]+bg*(1-correct[3])

# A synthetic one-shot frame-index schedule with 16 cells across 0.4 seconds.
life=.4;peak=7
def index_at(t):return min(N-1,int(math.floor(t/life*N+1e-9)))
samples={str(fps):[{'time':i/fps,'index':index_at(i/fps)} for i in range(math.ceil(life*fps))] for fps in [30,60,144]}
peakcounts={fps:sum(s['index']==peak for s in arr) for fps,arr in samples.items()}

checks={
 'png_rgba_and_row_major_roundtrip':Image.open(L/'atlas-4x4.png').mode=='RGBA' and all(equal),
 'reversed_row_control_detected_in_all_16_cells':rowwrong==16,
 'all_16_frames_have_zero_alpha_in_eight_pixel_border':max(edges)==0,
 'oversize_control_reaches_top_border':badedge>0,
 'duplicate_control_reduces_unique_frames_16_to_15':len(set(hashes))==16 and len(set(duplicated))==15,
 'registration_control_has_more_than_ten_pixel_adjacent_jump':registration['badAdjacentShiftMax']>10,
 'alpha_weighted_filter_removes_hidden_blue_contamination':naiveComposite[2]>.3 and abs(correctComposite[2]-.1)<1e-9,
 'single_cell_peak_missed_at_30_seen_at_60':peakcounts['30']==0 and peakcounts['60']==1,
}
checks={k:bool(v) for k,v in checks.items()}
results={'scope':'Offline synthetic image/atlas and sampling experiment; no Roblox render or GPU test','checks':checks,'allChecksPass':all(checks.values()),
 'frameCount':N,'cellSize':S,'atlasSize':[S*4,S*4],'gutter':G,'uncompressedRGBABytes':int(atlas.size),'rowReverseMismatches':rowwrong,'oversizeBorderSamples':badedge,
 'registration':registration,'linearSyntheticComposites':{'naive':naiveComposite.tolist(),'alphaWeighted':correctComposite.tolist()},'singlePeakCell':peak,'lifetimeSeconds':life,'peakSamplesByFPS':peakcounts,
 'caveats':['Pixel and alpha checks do not prove good artistic texture design.','Eight-pixel transparent border is this experiment input, not a universal safe mip budget.',
 'No assumption that Roblox uses the deliberately incorrect synthetic filter.','PNG bytes, decoded storage and GPU residency are different quantities.','No alpha screenshot can establish smooth motion.']}
(L/'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8');(L/'sampling.json').write_text(json.dumps(samples,indent=2),encoding='utf-8')
(L/'expansion_lab.py').write_text(Path(__file__).read_text(encoding='utf-8'),encoding='utf-8')

# Scientific comparison board generated from our own analytic arrays, not editing any supplied artwork.
board=Image.new('RGB',(1200,760),(20,23,30));d=ImageDraw.Draw(board)
d.text((24,15),'OFFLINE ATLAS LAB | synthetic controls, not Roblox rendering',fill='white')
for col,(name,color) in enumerate([('Dark background',(18,25,38)),('Light background',(215,220,224))]):
 base=Image.new('RGBA',(512,512),color+(255,));base.alpha_composite(Image.fromarray(atlas));board.paste(base.convert('RGB'),(24+col*580,55));d.text((24+col*580,36),name,fill='white')
for j,(name,col) in enumerate([('Naive hidden-blue blend',naiveComposite),('Alpha-weighted blend',correctComposite)]):
 xx=24+j*290;d.rectangle((xx,600,xx+245,660),fill=tuple(int(v*255) for v in col));d.text((xx,675),name,fill='white')
d.text((625,606),'Single-frame peak sample count:',fill='white')
for j,(fps,count) in enumerate(peakcounts.items()):d.text((625,630+j*22),f'{fps} Hz: {count}',fill='white')
d.text((24,724),'RGBA atlas: 16 x 128px cells | 8px transparent borders | 1,048,576 decoded RGBA bytes',fill='white')
board.save(L/'comparison.png')
print(json.dumps(results,indent=2));assert all(checks.values())
