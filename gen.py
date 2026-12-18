# Writes ble-world/places.js from cands.json minus rejects in reject.txt
import json,re,urllib.parse
# places added by hand under a friendlier name: point at the real article
ART={'Big Pineapple, Bathurst, South Africa':'Bathurst, South Africa','Moai, Easter Island':'Moai','Twelve Apostles, Victoria':'The Twelve Apostles (Victoria)','The Motherland Calls, Volgograd':'The Motherland Calls'}
C=json.load(open('cands.json'));rej={int(x) for x in open('reject.txt').read().split()}
rename={'Christ the Redeemer (statue)':'Christ the Redeemer, Rio','Big Pineapple':'Big Pineapple, Queensland','Copacabana, Rio de Janeiro':'Copacabana Beach, Rio',
 'Kremlin':'Moscow Kremlin','Moai':'Moai, Easter Island','Sphinx':'Great Sphinx of Giza','Blue Mosque, Istanbul':'Blue Mosque, Istanbul'}
def nice(t): t=rename.get(t,t);return re.sub(r' \((statue|railway|Victoria|Peru|South Africa)\)$','',t)
P=[[nice(c['title']),round(c['lat'],4),round(c['lon'],4),c['thumb'].split('?')[0],re.sub(r'^(Photo|Photograph|Foto)\s*(by)?\s*:?\s*','',c['artist'],flags=re.I),c['lic'],c['page'],c['tier'],'https://en.wikipedia.org/wiki/'+urllib.parse.quote(ART.get(c['title'],c['title']).replace(' ','_'))] for i,c in enumerate(C) if i not in rej]
open('/home/claude/work/noclasss/ble-world/places.js','w',encoding='utf-8').write(json.dumps(P,ensure_ascii=False,separators=(',',':')))
from collections import Counter;print(len(P),Counter(p[7] for p in P))
