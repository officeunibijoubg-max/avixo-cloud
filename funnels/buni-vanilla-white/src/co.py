import re
SRC='/home/user/avixo-cloud/funnels/trio-vanilla/checkout-hv.html'
OUT='/home/user/avixo-cloud/funnels/buni-vanilla-white/checkout-bvw.html'
t=open(SRC).read()
a=t.index('/* без bump'); b=t.index('</style>')
skin=t[a:b]; js=t[t.index('<script>'):]
# --- кожа на widget-а: червено -> еспресо/шампанско злато, по-малки радиуси, шрифтове
rep=[('rgba(200, 16, 46','rgba(176, 141, 87'),('rgba(200,16,46','rgba(176,141,87'),
 ('#C8102E','#2A1C14'),('#c8102e','#2A1C14'),('#9E0B22','#8A6A3E'),
 ('linear-gradient(100deg, #a50b23, #d4152f 50%, #a50b23)','#2A1C14'),('#e3263f','#3D2A1E'),
 ('#e25041','#A3402E'),('#FFF6E0','#F8F2EA'),('#F1E2C3','#EFE4D6'),('#FFFDF8','#FFFDF9'),('#C99A45','#B08D57'),('#A87A2A','#B08D57'),('%23A87A2A','%23B08D57'),
 ("'Helvetica Neue', Arial, sans-serif","'Manrope', Arial, sans-serif"),("'Georgia', serif","'Cormorant Garamond', Georgia, serif"),
 ("'Oswald',sans-serif","'Manrope',sans-serif"),("'Golos Text'","'Manrope'"),('\\25C6  ','')]
for x,y in rep: skin=skin.replace(x,y)
skin=re.sub(r'border-radius:\s*(\d+)px',lambda m:'border-radius: %dpx'%min(int(m.group(1)),3) if int(m.group(1))<40 else m.group(0),skin)
# по-меки сенки на бутона
skin=re.sub(r'box-shadow: 0 (18|25|14)px [^!]*!important','box-shadow: 0 14px 30px -18px rgba(42, 28, 20, 0.55) !important',skin)
js=js.replace('hvcBottom','lvcBottom').replace('hvcUp','lvcUp').replace('hvc-nobump','lvc-nobump')
skin=skin.replace('hvc-nobump','lvc-nobump')
head='''<!-- =====================================================================
     ECLAT VANILLA · LARA WHITE · HUMRAH BUNI · 23,90 € · ЧЕКАУТ – ВСИЧКО В ЕДИН КОД
     Слага се в ЕДИН HTML (code) блок точно НАД checkout widget-а (най-долу на страницата).
     ===================================================================== -->
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500&family=Manrope:wght@400;500;600;700&display=swap');
.lvc.lvc.lvc.lvc *{ float:none !important; }
.lvc{ font-family:'Manrope',Arial,sans-serif !important; color:#2b221c !important; background:#f8f2ea !important; line-height:1.6 !important; position:relative !important; overflow:hidden !important; text-align:center !important; padding:46px 0 26px !important; }
.lvc *{ box-sizing:border-box !important; }
#pv-ship{ --pvc:#2a1c14 !important; }
.widget-checkout #pv-ship .pv-opt, .widget-checkout #pv-ship .pv-geo{ border-radius:3px !important; }
.lvc .lvc-wrap{ max-width:560px !important; margin:0 auto !important; padding:0 22px !important; }
.lvc .lvc-eb{ display:inline-flex !important; align-items:center !important; gap:12px !important; font:600 11px/1 'Manrope',sans-serif !important; letter-spacing:3.5px !important; text-transform:uppercase !important; color:#b08d57 !important; margin-bottom:14px !important; }
.lvc .lvc-eb::before, .lvc .lvc-eb::after{ content:'' !important; width:28px !important; height:1px !important; background:#b08d57 !important; }
.lvc h2.lvc-h{ font:600 36px/1.1 'Cormorant Garamond',Georgia,serif !important; color:#2a1c14 !important; margin:0 0 10px !important; }
.lvc h2.lvc-h em{ font-style:italic !important; font-weight:500 !important; color:#b08d57 !important; }
.lvc .lvc-sub{ font-size:14.5px !important; color:#76665a !important; margin:0 auto 22px !important; max-width:440px !important; }
.lvc .lvc-set{ background:#fffdf9 !important; border:1px solid rgba(176,141,87,.38) !important; padding:22px 22px 20px !important; text-align:left !important; position:relative !important; }
.lvc .lvc-set::before{ content:'' !important; position:absolute !important; inset:5px !important; border:1px solid rgba(176,141,87,.16) !important; pointer-events:none !important; }
.lvc .lvc-row{ display:flex !important; justify-content:space-between !important; gap:12px !important; padding:9px 0 !important; border-bottom:1px solid rgba(176,141,87,.25) !important; font-size:14px !important; color:#2b221c !important; }
.lvc .lvc-row span:last-child{ color:#8a6a3e !important; font-size:13px !important; white-space:nowrap !important; }
.lvc .lvc-tot{ display:flex !important; justify-content:space-between !important; align-items:baseline !important; padding-top:14px !important; }
.lvc .lvc-tot span{ font:600 10.5px/1 'Manrope',sans-serif !important; letter-spacing:2.5px !important; text-transform:uppercase !important; color:#76665a !important; }
.lvc .lvc-tot b{ font:600 34px/1 'Cormorant Garamond',Georgia,serif !important; color:#2a1c14 !important; }
.lvc .lvc-cod{ margin-top:16px !important; font-size:13px !important; color:#76665a !important; }
.lvc .lvc-cod b{ color:#2a1c14 !important; font-weight:600 !important; }
.lvc.lvc-bottom{ background:transparent !important; padding:22px 0 6px !important; }
.lvc .lvc-qa{ text-align:left !important; border-top:1px solid rgba(176,141,87,.38) !important; }
.lvc .lvc-qa details{ border-bottom:1px solid rgba(176,141,87,.38) !important; padding:13px 2px !important; }
.lvc .lvc-qa summary{ cursor:pointer !important; font:600 17px/1.3 'Cormorant Garamond',Georgia,serif !important; color:#2a1c14 !important; }
.lvc .lvc-qa p{ margin:6px 0 0 !important; font-size:13.5px !important; color:#76665a !important; }
.lvc .lvc-up{ display:inline-block !important; margin:16px auto 0 !important; font:600 11px/1 'Manrope',sans-serif !important; letter-spacing:2.5px !important; text-transform:uppercase !important; color:#8a6a3e !important; text-decoration:none !important; }
.lvc .lvc-foot{ margin-top:22px !important; padding-top:16px !important; border-top:1px solid rgba(176,141,87,.25) !important; }
.lvc .lvc-foot b{ display:block !important; font:600 11px/1 'Manrope',sans-serif !important; letter-spacing:5px !important; color:#2a1c14 !important; text-transform:uppercase !important; margin-bottom:6px !important; }
.lvc .lvc-foot span{ font-size:11.5px !important; color:#9a8b7f !important; }
'''
html='''</style>

<div class="lvc">
  <div class="lvc-wrap">
    <div class="lvc-eb">Поръчка</div>
    <h2 class="lvc-h">Твоят <em>комплект</em></h2>
    <p class="lvc-sub">Попълни името, телефона и къде да изпратим пратката. Нищо не плащаш сега.</p>
    <div class="lvc-set">
      <div class="lvc-row"><span>Eclat Vanilla</span><span>100 мл</span></div>
      <div class="lvc-row"><span>Lara White</span><span>100 мл</span></div>
      <div class="lvc-row"><span>Humrah Buni</span><span>100 мл</span></div>
      <div class="lvc-row"><span>Подарък изненада</span><span>включен</span></div>
      <div class="lvc-tot"><span>Комплект</span><b>23,90 €</b></div>
    </div>
    <p class="lvc-cod"><b>Наложен платеж</b> – плащаш на куриера, когато получиш пратката.</p>
  </div>
</div>

<div class="lvc lvc-bottom" id="lvcBottom" style="display:none">
  <div class="lvc-wrap">
    <div class="lvc-qa">
      <details><summary>Трябва ли да платя сега?</summary><p>Не. Плащаш с наложен платеж на куриера, когато получиш пратката.</p></details>
      <details><summary>Колко струва доставката?</summary><p>Зависи дали е до офис на Еконт или до адрес. Сумата се вижда във формата, преди да потвърдиш.</p></details>
      <details><summary>Какво има в пратката?</summary><p>Eclat Vanilla, Lara White и Humrah Buni – по 100 мл, плюс подарък изненада.</p></details>
    </div>
    <a href="#" class="lvc-up" id="lvcUp">↑ Обратно към формата</a>
    <div class="lvc-foot"><b>Uni Arabian</b><span>© 2026 · Всички права запазени</span></div>
  </div>
</div>

'''
o=head+skin+html+js
assert 'hvc' not in o, [m.start() for m in re.finditer('hvc',o)][:5]
open(OUT,'w').write(o); print(len(o))
