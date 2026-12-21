import re, subprocess
S='/tmp/claude-0/s/535339115168/scratchpad/'
D='/home/user/avixo-cloud/funnels/xmas-12/'
X=open('/home/user/avixo-cloud/funnels/christmas-5/sales-xmas.src.html').read()
B='https://content.app-sources.com/s/698084040813523351/uploads/Images/'
U={'hum50':B+'0-02-05-ab39d92cc185749616a9dd75b9bf41312b6c560b404dc765478f2f958251245f_22a373766b1-4375222.webp?format=webp',
   'bun50':B+'0-02-05-347e9bbe8edc2701593be6a2dc30e7ff3a9deabb8d623dfe30b5223c34fe5a41_22a3737f0f8-4375217.webp?format=webp',
   'inv':B+'7a1ef8e0-bdc3-4b4b-a92a-9f4d4314af7c-2134633.png?format=webp',
   'voro':B+'bc6bb449-efe1-4c05-870d-ea79986f828a-2134623.png?format=webp',
   'sav':B+'81056299-fe5e-4d77-ada0-c74817eb2708-2134598.png?format=webp',
   'dpink':B+'IMG_6420-0966253.jpeg?format=webp',
   'dgold':B+'IMG_6419-0966253.jpeg?format=webp',
   'choc':B+'57d5f244-4b0f-4077-b58f-7637d88f165e-2601562.png?format=webp',
   'conf':B+'a0828692-8860-477c-aa45-33aca10b470e-2601992.png?format=webp',
   'eclat':B+'ac8d5db3-07ae-4b97-b11c-b4360791d1c7-2602202.png?format=webp',
   'eclat2':B+'da53be3e-c482-453e-a82a-2003544798f3-3971838.png?format=webp',
   'cblack':'https://content.app-sources.com/s/698084040813523351/thumbnails/640x480/Images/3a52da47-83a0-41ed-9748-a554238863ca-0162751.png?format=webp',
   'gift':B+'2458160d-07f8-4d8e-a176-9b5b9a1600b2-7570212.png?format=webp'}
# CSS от коледната фуния (xm → xt)
css=X[X.index('<style>'):X.index('</style>')]
css=css.replace('#xm','#xt').replace('xm-','xt-').replace('@keyframes xm','@keyframes xt').replace('animation:xm','animation:xt').replace(', xm',', xt')
css=re.sub(r'\bxm([A-Z])',r'xt\1',css)
extra=open(S+'xt/body.html').read()
body=open(S+'xt/page.html').read()
js=X[X.index('<script>'):]
js=js.replace('XM_','XT_').replace("'xm'","'xt'").replace('xm-','xt-').replace('.xmc','.xtc').replace("getElementById('xm')","getElementById('xt')")
js=re.sub(r'\bxm([A-Z])',r'xt\1',js)
BANJS="""/* ▼▼▼ КОЛЕДНИТЕ БАНЕРИ ▼▼▼  Качи банерите в ConvertBuilder и сложи линковете им тук.
   1 – първи екран (червено-златен), 2 – „Какво има в кутията“ (снежен),
   3 – офертата (тъмносин), 4 – финал (с камбанките).
   Банерите вече са вградени в кода. Ако ги качиш в ConvertBuilder, можеш да сложиш линка вместо дългия текст.
   Празно = този банер не се показва.        */
var XT_BANNERS = [
  'BAN0',  /* 1 */
  'BAN1',  /* 2 */
  'BAN2',  /* 3 */
  'BAN3'   /* 4 */
];
(function(){
  document.querySelectorAll('#xt [data-ban]').forEach(function(a){
    var u=(XT_BANNERS[+a.getAttribute('data-ban')]||'').trim(), sec=a.closest('section,header');
    if(!u){ a.style.setProperty('display','none','important'); return; }
    var img=a.querySelector('img'); img.src=u; if(sec) sec.classList.add('xt-hasban');
    img.addEventListener('error',function(){ a.style.setProperty('display','none','important'); if(sec) sec.classList.remove('xt-hasban'); });
  });
})();
"""
js=js.replace('<script>','<script>\n'+BANJS,1).replace("'xm_'","'xt_'").replace('Коледен комплект – 5 парфюма','Коледна кутия – 12 парфюма').replace('value:29.90','value:28.90')
head='''<!-- =====================================================================
     КОЛЕДА · 8 ПАРФЮМА + 4 ПОДАРЪК + КУТИЯ + ИЗНЕНАДА · 28,90 € — ЛЕНДИНГ
     Един HTML (code) блок най-отгоре. Префикс xt-. Чекаутът е най-долу на същата страница.
     ===================================================================== -->
'''
t=head+css+extra+'</style>\n\n'+body+'\n'+js
run='<b>🎄 Коледна оферта</b><i>✦</i><em>8 + 4 парфюма подарък</em><i>✦</i><b>Само 28,90 €</b><i>✦</i><em>Подаръци за цялото семейство</em><i>✦</i><b>Плащаш при получаване</b><i>✦</i>'
t=t.replace('<!--TOPRUN-->',run*4).replace('<!--LIGHTS-->','<i></i>'*16)
BOX='''<svg viewBox="0 0 300 175" role="img" aria-label="Кафява кутия за доставка">
<path d="M40 62 L196 62 L250 34 L94 34 Z" fill="#d8a56c"/><path d="M196 62 L250 34 L250 128 L196 162 Z" fill="#a9733f"/>
<rect x="40" y="62" width="156" height="100" fill="#c99760"/>
<rect x="104" y="62" width="26" height="100" fill="#9c6b38" opacity=".38"/><path d="M104 62 L130 62 L184 34 L158 34 Z" fill="#9c6b38" opacity=".38"/>
<rect x="52" y="86" width="44" height="38" rx="4" fill="#fffaf0"/><rect x="52" y="86" width="44" height="11" rx="3" fill="#c8102e"/>
<text x="74" y="94.5" font-family="Oswald,Arial" font-size="7" font-weight="700" fill="#fff" text-anchor="middle">КОЛЕДА</text>
<text x="74" y="110" font-family="Oswald,Arial" font-size="13" font-weight="700" fill="#0b3a2c" text-anchor="middle">12</text>
<text x="74" y="119.5" font-family="Oswald,Arial" font-size="6" font-weight="700" fill="#0b3a2c" text-anchor="middle">ПАРФЮМА</text>
<path d="M150 128 l6 -8 l6 8 M156 120 v16 M168 128 l6 -8 l6 8 M174 120 v16" stroke="#6b4422" stroke-width="2.2" fill="none" opacity=".55"/>
</svg>'''
BOXMINI='<svg viewBox="0 0 120 100" aria-hidden="true"><path d="M10 34 L82 34 L104 18 L32 18 Z" fill="#cfa067"/><path d="M82 34 L104 18 L104 76 L82 94 Z" fill="#9f6d3d"/><rect x="10" y="34" width="72" height="60" fill="#c99760"/><rect x="40" y="34" width="12" height="60" fill="#9c6b38" opacity=".45"/><path d="M40 34 L52 34 L74 18 L62 18 Z" fill="#9c6b38" opacity=".45"/></svg>'
import json
BN=json.load(open(S+'xt/bans640.json'))
for i,bn in enumerate(BN): t=t.replace("'BAN%d'"%i,"'"+bn['url']+"'")
t=t.replace('<!--BOX-->',BOX).replace('<!--BOXMINI-->',BOXMINI)
DIS='Парфюмите в комплекта се подбират на случаен принцип според наличността. Показаните изображения са илюстративни и конкретните аромати могат да се различават.'
t=t.replace('<!--DISCLAIMER-->',DIS)
grid=lambda ns:''.join(f'<div><img src="{U[n]}" alt="" width="600" height="600" loading="lazy"></div>' for n in ns)
t=t.replace('<!--GRID8-->',grid(['hum50','dpink','dgold','eclat','bun50','choc','cblack','conf'])).replace('<!--GRID4-->',grid(['inv','eclat2','sav','voro']))
for k,v in U.items(): t=t.replace('U_'+k+'"',v+'"')
for k in ['<!--','U_gift','xm-','#xm','XM_','крафт',"'BAN"]:
    body_only=t.split('<style>')[0]+t.split('</style>')[1]
    if k=='<!--': assert not re.search(r'<!--[A-Z0-9]+-->',body_only), re.findall(r'<!--[A-Z0-9]+-->',body_only)
    else: assert k not in t, k
open(S+'xt/expanded.html','w').write(t)
import os; os.makedirs(D,exist_ok=True)
subprocess.run(['python3',S+'imp.py',S+'xt/expanded.html',D+'sales-x12.html'])
