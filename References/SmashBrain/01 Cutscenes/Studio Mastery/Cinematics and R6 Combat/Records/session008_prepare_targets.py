from pathlib import Path
L=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat');R=L/'Records'
s=(R/'session008_samples.py').read_text(encoding='utf-8');a=s.index('jobs=');b=s.index("p=R/",a)
jobs=[('yP0zYYpE5_o','low-support',[round(26+i*.2,2) for i in range(12)]),('yP0zYYpE5_o','aerial-cinematic',[round(84+i*.2,2) for i in range(12)]),('yP0zYYpE5_o','camera-coda',[round(91+i*.2,2) for i in range(12)]),('-VJMHCs45NE','first-exchange',[round(40+i*.2,2) for i in range(12)]),('-VJMHCs45NE','receiving',[round(44+i*.2,2) for i in range(12)]),('-VJMHCs45NE','reversal',[round(48+i*.2,2) for i in range(12)]),('-VJMHCs45NE','finish',[round(54+i*.2,2) for i in range(12)])]
s=s[:a]+'jobs='+repr(jobs)+'\n'+s[b:];(R/'session008_targeted_samples.py').write_text(s,encoding='utf-8')
