# 314: R6 FK checker for MVPClips310-format tracks (RosterMotion Hermite sampler ported from MVPStage310.sampleTrack)
import numpy as np, math, json, sys, re

def sample(track,t):
    n=len(track)
    if t<=track[0][0]: return track[0][1:4]
    if t>=track[-1][0]: return track[-1][1:4]
    i=0
    while i<n-2 and track[i+1][0]<t: i+=1
    a,b=track[i],track[i+1]; span=b[0]-a[0]; u=(t-a[0])/span
    out=[]
    ease=a[4] if len(a)>4 else None
    for ax in (1,2,3):
        va,vb=a[ax],b[ax]
        if ease=='l': out.append(va+(vb-va)*u)
        elif ease=='q': out.append(va+(vb-va)*u*u)
        else:
            slope=(vb-va)/span; m0=m1=0.0
            if slope!=0:
                if i>0: p=track[i-1]; m0=(vb-p[ax])/(b[0]-p[0])
                if i+1<n-1: q=track[i+2]; m1=(q[ax]-va)/(q[0]-a[0])
                m0=0 if m0*slope<=0 else math.copysign(min(abs(m0),abs(slope)*3),slope)
                m1=0 if m1*slope<=0 else math.copysign(min(abs(m1),abs(slope)*3),slope)
            u2,u3=u*u,u*u*u
            out.append((2*u3-3*u2+1)*va+(u3-2*u2+u)*span*m0+(-2*u3+3*u2)*vb+(u3-u2)*span*m1)
    return out

def Rx(a):c,s=math.cos(a),math.sin(a);return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def Ry(a):c,s=math.cos(a),math.sin(a);return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a):c,s=math.cos(a),math.sin(a);return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def ang(rx,ry,rz):return Rx(math.radians(rx))@Ry(math.radians(ry))@Rz(math.radians(rz))
def M(R=np.eye(3),p=(0,0,0)):
    m=np.eye(4);m[:3,:3]=R;m[:3,3]=p;return m
def T(x,y,z):return M(p=(x,y,z))

def pose(tr,t):
    P={}
    for j in ('Root','Neck','Right','Left','RLeg','LLeg'):
        P[j]=ang(*sample(tr[j],t))
    P['Pos']=sample(tr['Pos'],t)
    return P

def parts(tr,t):
    P=pose(tr,t)
    hrp=T(0,3,0)  # sole at y=0 at rest (s=1)
    torso=hrp@M(P['Root'],P['Pos'])
    out={'Torso':torso}
    out['RLeg']=torso@T(1,-1,0)@M(P['RLeg'])@T(-.5,-1,0)
    out['LLeg']=torso@T(-1,-1,0)@M(P['LLeg'])@T(.5,-1,0)
    out['RArm']=torso@T(1.12,.5,0)@M(P['Right'])@T(.5,-.5,0)
    out['LArm']=torso@T(-1.12,.5,0)@M(P['Left'])@T(-.5,-.5,0)
    out['Head']=torso@T(0,1,0)@M(P['Neck'])@T(0,.5,0)
    return out,P

CORN=[(x,-1,z) for x in(-.5,.5) for z in(-.5,.5)]
def legstats(m):
    pts=[(m@np.array([*c,1]))[:3] for c in CORN]
    low=min(p[1] for p in pts)
    sole=(m@np.array([0,-1,0,1]))[:3]
    return low,sole,pts

def geo(R1,R2):
    R=R1.T@R2;c=(np.trace(R)-1)/2;return math.degrees(math.acos(max(-1,min(1,c))))

def check(tr,length,events,name,fps=30,contact=()):
    N=int(length*fps)+1
    prev=None;rep={'maxstep':[],'below':[],'drift':{}}
    soles={'RLeg':[],'LLeg':[]}
    for f in range(N):
        t=f/fps
        o,P=parts(tr,t)
        if prev:
            for j in ('Root','Neck','Right','Left','RLeg','LLeg'):
                d=geo(prev[j],P[j])
                if d>20: rep['maxstep'].append((round(t,3),j,round(d,1)))
        prev=P
        for L in ('RLeg','LLeg'):
            low,sole,pts=legstats(o[L])
            if low<-.05: rep['below'].append((round(t,3),L,round(low,2)))
            soles[L].append((t,low,sole))
    # planted intervals after impact: low corner within .12 of ground
    for L in ('RLeg','LLeg'):
        run=[];runs=[]
        for t,low,sole in soles[L]:
            if t>=events['impact'] and low<.12: run.append((t,sole))
            else:
                if len(run)>2: runs.append(run)
                run=[]
        if len(run)>2: runs.append(run)
        for r in runs:
            per=max(np.linalg.norm(r[i][1][[0,2]]-r[i-1][1][[0,2]]) for i in range(1,len(r)))
            tot=np.linalg.norm(r[-1][1][[0,2]]-r[0][1][[0,2]])
            rep['drift'].setdefault(L,[]).append((round(r[0][0],2),round(r[-1][0],2),round(per,3),round(tot,3)))
    return rep

def load_lua(path):
    src=open(path,encoding='utf-8').read()
    body=src[src.index('return'):]
    body=body.replace('return','',1)
    # lua table -> python: {..} -> [..], key=val -> "key":val
    s=re.sub(r'(\w+)=',r'"\1":',body)
    s=s.replace('{','[').replace('}',']')
    return s
if __name__=='__main__':
    data=json.load(open(sys.argv[1]))
    for fam,tr in data['tracks'].items():
        r=check(tr,data['length'],data['events'][fam],fam)
        print(fam,'steps>20:',r['maxstep'][:12]);print('  below:',r['below'][:8]);print('  drift:',r['drift'])
