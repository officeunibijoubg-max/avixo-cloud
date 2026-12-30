import json, os, subprocess
S='/tmp/claude-0/s/535339115168/scratchpad/'
D='/home/user/avixo-cloud/funnels/buni-vanilla-white/'
os.makedirs(D,exist_ok=True)
t=open(D+'src/src.html').read()
PH=json.load(open('/home/user/avixo-cloud/funnels/trio-vanilla/src/ph.json'))   # 0 тъмна, 1 светла с цветя, 2 подиум
t=t.replace('@@PH0@@',PH[0]['url']).replace('@@PH2@@',PH[2]['url'])
open(S+'lv/expanded.html','w').write(t)
subprocess.run(['python3',S+'imp.py',S+'lv/expanded.html',D+'sales-bvw.html'])
o=open(D+'sales-bvw.html').read()
# снимката за изрязаните бутилки – отделно правило след imp.py (в нея има „;“)
rule='#lv .lv-c { background-image:url('+PH[1]['url']+') !important; }\n'
assert o.count('</style>')==1
o=o.replace('</style>',rule+'</style>',1)
assert '@@PH' not in o
for k in ['крафт','Коледа','Само 23']: assert k not in o, k
open(D+'sales-bvw.html','w').write(o); print('ok',len(o))
