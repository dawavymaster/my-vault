from pathlib import Path
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session008_samples.py').read_text(encoding='utf-8');a=s.index('jobs=');b=s.index("p=R/",a);jobs=[('c2U3nex-8C4','variant-forward',[round(15+i*.2,2) for i in range(12)]),('c2U3nex-8C4','variant-rising',[round(34+i*.2,2) for i in range(12)])];s=s[:a]+'jobs='+repr(jobs)+'\n'+s[b:];(R/'session008_guide_targets.py').write_text(s,encoding='utf-8')
