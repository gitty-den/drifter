# Baut site/index.html (Alpha, mit Supabase) aus dev/index.html + dev/config.json
import json,os
here=os.path.dirname(os.path.abspath(__file__));root=os.path.dirname(here)
cfg=json.load(open(os.path.join(here,'config.json')))
s=open(os.path.join(here,'index.html')).read()
inj=('<script>window.HH_SUPA='+json.dumps({'url':cfg['url'],'key':cfg['key']})+';</script>\n'
     '<script src="https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.119.0/dist/umd/supabase.js"></script>\n')
i=s.index('<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js')
s=s[:i]+inj+s[i:]
# Spielcode in eine Funktion kapseln: keine globalen Variablen (P, stepPlayer, ...) für Konsole/Bookmarklets
j=s.index('<script>',s.index('three.min.js'))+len('<script>')
k=s.index('</script>',j)
s=s[:j]+'(()=>{\n'+s[j:k]+'\n})();'+s[k:]
os.makedirs(os.path.join(root,'site'),exist_ok=True)
open(os.path.join(root,'site','index.html'),'w').write(s)
print('site/index.html',len(s))
