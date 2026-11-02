from pathlib import Path
import json
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session006_samples.py').read_text(encoding='utf-8-sig')
a=s.index('jobs=');b=s.index("p=R/",a)
s=s[:a]+"jobs=[('ohDdackUz-g','acting',[0,2,4,6,8,10,12,14,16,18,20,22]),('ohDdackUz-g','late-process',[23,23.4,23.8,24.2,24.6,25,25.4,25.8,26.2,26.6,27,27.4]),('n1S4KysXcE4','breakdown',[0,2,4,6,8,10,12,14,16,18,20,22]),('n1S4KysXcE4','layout',[23,24,25,26,27,28,29,30,31,32,33,34])]\n"+s[b:]
s=s.replace('session006','session007').replace('-s006-','-s007-')
(R/'session007_samples.py').write_text(s,encoding='utf-8')
old=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/90 Research Archive/Campaigns/Cinematic VFX Atlas 2026-10-15/Records/cumulative-sampled-timestamps.json')
print('Previous Hex timestamps:',json.loads(old.read_text(encoding='utf-8'))['videos']['6McCtGP5wiY'])
