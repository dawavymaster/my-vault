from pathlib import Path
import shutil
R=Path(r'C:/Users/hayks/OneDrive/Documents/RobloxGames/SmashBrain/01 Cutscenes/Studio Mastery/Cinematics and R6 Combat/Records');L=R.parent
if not (R/'session008-manifest-snapshot.json').exists():shutil.copy2(L/'manifest.json',R/'session008-manifest-snapshot.json')
t=(R/'session008_media.py').read_text(encoding='utf-8').replace('session008','session009').replace("['yP0zYYpE5_o','-VJMHCs45NE']","['9NZDwZbyDus','qg1KoyDiqHI','EGgkwLAutgs']")
(R/'session009_media.py').write_text(t,encoding='utf-8')
print('Prepared snapshot and three-source transfer')
