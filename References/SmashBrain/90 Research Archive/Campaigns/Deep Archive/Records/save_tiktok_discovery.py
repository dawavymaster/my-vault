from pathlib import Path
import json
A=Path(__file__).resolve().parents[1]
vfx='''vysdev|7690338692728147222|VFX showcase
lyricvfx|7684559342066076958|Learning VFX, day two
starfall.wav|7689503598283099422|Amictus / Dominus Infinitum body aura
blovica|7690294293059161357|Castorice ultimate cutscene commission
corektvfx|7695085027662630166|Learning VFX, day ten
solodev_t|7693327737167121696|Gloves and effects production showcase
lyricvfx|7696340154285427999|Learning VFX, day three
solodev_t|7695102365577252128|Work-in-progress power preview
sixervfx|7694273933817744673|Roblox VFX showcase
pr0_devv|7679364442194234646|Bezier curves in Roblox Studio
frozpitality|7651610511825521933|Abstract VFX showcase
wrathypoo|7680369659580796173|Skybeam showcase
dev_forgestudio|7591987449778179359|Building Roblox VFX
starfall.wav|7685127068882898206|Starfall effect
lihfolk|7691032710998985998|AI model and animation promotion
donovannnneely|7694142013112896799|Rock animation and VFX
welpyfr|7687875450281970957|Blender and Moon Animator tagged showcase
fadewhizz|7685500646224678157|Haymaker VFX showcase
ollymyster|7690499977335819526|Loki-inspired effect, explicitly unoptimized
syuaey_|7689557302894152963|Anime game preview
crep_vfx|7630571325895036182|Orb effect
northheastt|7680854653382233358|Roblox VFX and Luau showcase
uksd._|7596320329467825429|Science-fiction sound-design showcase
alisorv2|7665291899816643862|Garou move inspired by The Strongest Battlegrounds'''
anim='''xellimoa|7692911663867088142|Combat sneak preview
notkitzu|7588820259222621495|Murderszu versus Metal7090
1nonlyli2ium|7658715062969879829|Work-in-progress dramatic animation
rivkuyo|7633474126212107534|Supercube episode-seven fight recreation
welpyfr|7692586265128094990|Combat animation practice
vexxdev1|7677958003248631073|Combat animation, VFX and SFX showcase
hovark_|7679473346433584392|Wall combo reference from TSB
stayglide0_o|7288024554797010222|Unnamed anime game preview
scared_ofbeans|7619579531187260686|Fight animation
megaphonicman_|7651940536588258581|Combat Initiation animation
pryor386|7689979648704335118|Movie Maker 4 fight animation
ryozekiroetengen|7310293062436064518|Combat animation search result
maxwilson160|7591901355695050005|One-versus-three fighting animation
djzed360_|7676850732527537426|Garou versus Tanktop Master recreation
_ji1yuw4s_tak3n|7643358089646804245|Combat SFX practice, animation credited to drowsy.rbx
n4i_1x|7677108225983958293|Combat Initiation edit
garffcurikatanaacheron|7615274514993319175|Bus-stop two-versus-six animation
xxsurfcatxx|7618109421700402462|Combat Gods II recreation and impact-frame experiment
therottenoliveofficial|7695608014123912456|Animation practice
argon_animates|7649462620071726358|Moon Animator fight-scene showcase
mrguy0071|7690929396093439263|Late-night combat animation practice
dumidot79|7696498533377019167|Combat Initiation movement animation
6umi_rblx|7646092247427075350|Anime RPG promotional overview
kaku_hatsu|7578216021832568095|Boxer moveset animations'''
items=[]
for category,rows in [('VFX search',vfx),('Combat animation search',anim)]:
 for line in rows.splitlines():
  creator,ident,title=line.split('|')
  items.append({'publisher_handle':creator,'video_id':ident,'label':title,'url':f'https://www.tiktok.com/@{creator}/video/{ident}','discovery':category,'review_scope':'Search-result caption and link inspected; footage not reviewed unless separately listed in the study.','downloaded':False})
assert len(items)==48 and len({x['video_id'] for x in items})==48
(A/'Records/tiktok_authenticated_candidates.json').write_text(json.dumps({'date_local':'2026-10-14','count':48,'discovery_method':'Signed-in TikTok browser search; publicly rendered result captions and links.','scope':'Reference leads, not blanket recommendations or verified authorship; no private account data recorded.','items':items},indent=2),encoding='utf-8')
print('Saved 48 distinct observed TikTok reference links.')
