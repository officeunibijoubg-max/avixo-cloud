import re, json, os, subprocess
S='/tmp/claude-0/s/535339115168/scratchpad/'
D='/home/user/avixo-cloud/funnels/trio-vanilla/'
X=open('/home/user/avixo-cloud/funnels/christmas-5/sales-xmas.src.html').read()
GIFT='https://content.app-sources.com/s/698084040813523351/uploads/Images/2458160d-07f8-4d8e-a176-9b5b9a1600b2-7570212.png?format=webp'
css=X[X.index('<style>'):X.index('</style>')]
css=css.replace('#xm','#hv').replace('xm-','hv-').replace('@keyframes xm','@keyframes hv').replace('animation:xm','animation:hv')
css=re.sub(r'\bxm([A-Z])',r'hv\1',css)
# палитра: еспресо + ванилия + злато
css=css.replace('--pine:#0b3a2c; --pine2:#06271d;','--pine:#3a2414; --pine2:#1e120a;').replace('--gold:#d8ac55; --gold2:#f3d58c;','--gold:#c99a52; --gold2:#f0d49a;').replace('--red:#c8102e; --red2:#e3243f;','--red:#b3122c; --red2:#d3203c;')
css=css.replace('linear-gradient(180deg,#0e4434,#06271d)','linear-gradient(180deg,#2e1d12,#140b06)')
extra=open(S+'hv/extra.css').read()
body=open(S+'hv/page.html').read()
js=X[X.index('<script>'):]
js=js.replace('XM_','HV_').replace('xm-','hv-').replace('.xmc','.hvc').replace("getElementById('xm')","getElementById('hv')")
js=re.sub(r'\bxm([A-Z])',r'hv\1',js).replace("'xm_'","'hv_'").replace('Коледен комплект – 5 парфюма','Тройно комбо – Eclat Vanilla, Lara White, Humrah Buni').replace('value:29.90','value:23.90')
head='''<!-- =====================================================================
     ТРОЙНО КОМБО · ECLAT VANILLA + LARA WHITE + HUMRAH BUNI (3 × 100 МЛ) + ПОДАРЪК ИЗНЕНАДА · 23,90 € — ЛЕНДИНГ
     Един HTML (code) блок най-отгоре. Префикс hv-. Чекаутът е най-долу на същата страница.
     Снимките са вградени в кода – не трябва да се качват.
     ===================================================================== -->
'''
t=head+css+extra+'</style>\n\n'+body+'\n'+js
run='<b>✦ Тройно комбо</b><i>✦</i><em>Eclat Vanilla · Lara White · Humrah Buni</em><i>✦</i><b>Само 23,90 €</b><i>✦</i><em>+ подарък изненада</em><i>✦</i><b>Плащаш при получаване</b><i>✦</i>'
t=t.replace('<!--TOPRUN-->',run*4).replace('U_gift',GIFT)
PH=json.load(open(S+'hv/ph.json'))
for i,p in enumerate(PH):
    if i!=1: t=t.replace('@@PH%d@@'%i,p['url'])
for k in ['<!--TOPRUN-->','U_gift','xm-','#xm','XM_','крафт','29,90','Коледа','коледн']:
    assert k not in t, k
open(S+'hv/expanded.html','w').write(t)
os.makedirs(D,exist_ok=True)
subprocess.run(['python3',S+'imp.py',S+'hv/expanded.html',D+'sales-hv.html'])
# снимката за картите се слага след imp.py (в нея има „;“)
o=open(D+'sales-hv.html').read(); assert o.count('@@PH1@@')==1; o=o.replace('@@PH1@@',PH[1]['url']); assert '@@PH' not in o; open(D+'sales-hv.html','w').write(o)
