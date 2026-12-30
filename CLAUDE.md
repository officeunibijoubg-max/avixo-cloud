# Правила за фуниите (ConvertBuilder · uni-arabian.eu)

## Отзиви — слагат се във ВСЯКА фуния (лендинг и ъпсел)
- Секция „Какво казват клиентите“ с този iframe (потвърдени покупки от potvardi.com) и бутон под нея като всяка друга секция:
  `<iframe src="https://potvardi.com/otzivi.php?k=97bc78218d48de8b&embed=1" style="width:100%;height:520px;border:0" loading="lazy"></iframe>`
  Обвива се в `<div class="{префикс}-otz">` с бял фон и заоблени ъгли (max-width 720px); на iframe-а `display:block`.
- Не се измислят други отзиви, звезди или имена.
- Старите 12 скрийншота от Facebook/Viber са в `funnels/_shared/reviews.json` (`.gitignore` игнорира `*.json` – за този файл има изключение). Ползват се само ако изрично се поискат.

## Технически правила (доказани в продукция)
- Код = фрагмент без `<html>/<head>/<body>`; фонът е на обвиващия блок; шрифтове с `@import`.
- Всички класове с уникален префикс на фунията (`dh-`, `fz-` …) — иначе се бият с CSS-а на платформата
  (`.after` и `article{float:left}` вече са чупили страници).
- `!important` на всичко, освен на анимираните свойства (box-shadow, border-color, text-shadow,
  opacity, transform, clip-path) — иначе анимацията замръзва. Изключи и `float` вътре във фунията.
- Бутоните към чекаута: пълен URL + `target="_top"`; бутон след всяка секция. Ако чекаутът е най-долу на същата страница (напр. `5-1m`), бутоните плъзгат до него (`.a5c`/`.widget-checkout`).
- Чекаут = един код над checkout widget-а: шапка + светъл скин (`.widget-checkout`) + блок с
  въпроси, който JS мести вътре в widget-а. Само наложен платеж (избран сам), скрити парола/флагче,
  телефон +359 (`.iti__country-container` също се скрива).
- Комплектите се описват САМО като комплект — никъде „за шише“, „избери аромат“ и т.н.
- Thank you: Viber пренасочване след 3 сек (линкът е в `funnels/freeze-in-flames/thank-you-freeze.src.html`).
- Thank you за Черния петък (обща за всички BF оферти): `funnels/early-bf-humrah/thank-you-ebf.src.html`.
- Ъпсел (общ за всички фунии): `funnels/upsell/upsell-dirham.src.html` – светъл; „Да“ натиска скрития widget „Upsell Button“ (`.upsell-positive-action`) и води към `/ty`, „Не“ → `/ty`.
- Ъпсел Humrah + Buni 50 ml за 11.90 €: `funnels/upsell-humrah-buni/upsell-humrah-buni.src.html` – като общия ъпсел, в кехлибарени цветове.
- Ъпсел Shafaq + Shafaq Intense 2 × 100 ml за 13.90 €: `funnels/upsell-shafaq/upsell-shafaq.src.html` (префикс `sq`) – като Humrah+Buni ъпсела, в розово-златни цветове; сменя го на всички 24 обикновени ъпсел страници.
- Ъпсел за Черния петък „Продукт изненада 4,50 €“ (общ за BF): `funnels/early-bf-humrah/upsell-surprise.src.html` – същата механика (скрит „Upsell Button“ с продукта изненада).
- Готовите фунии: `funnels/dirham-pink-gold/`, `funnels/freeze-in-flames/`, `funnels/men-5/`, `funnels/trio/`, `funnels/black-friday-mystery/`, `funnels/early-bf-humrah/`, `funnels/bf-12/` (8 + 4 парфюма за 28,90 €, случаен подбор – никога не се изброяват модели), `funnels/christmas-5/` (Коледа: 5 × 50 мл + изненада за 29,90 €, страница `christmas-5-50`; коледен ъпсел `upsell-xmas` – Shafaq + Shafaq Intense 13.90 €, префикс `xu`), `funnels/xmas-her/` (Коледен подарък за нея: Lara Pink + Eclat Banoffee + Great Girl подарък + кутия + изненада за 25.90 €, префикс `cg`; 4-те банера се слагат като линкове в `CG_BANNERS`), `funnels/xmas-12/` (коледната версия на bf-12 – 8 + 4 парфюма за 28,90 €, пакети 2 кутии 49,90 € / 3 кутии 69,90 €, страница `8-4-christmas`, префикс `xt`; лендингът се сглобява от `src/` с `build.py` – не се пуска imp.py направо върху src), `funnels/trio-vanilla/` (Тройно комбо Eclat Vanilla + Lara White + Humrah Buni 3 × 100 мл + подарък изненада за 23,90 €, префикс `hv`, топъл стил еспресо/ванилия/злато; трите снимки са вградени в кода – сглобява се от `src/` с `build.py`; **луксозната версия за страница `buni-vanilla-white` е `funnels/buni-vanilla-white/`** – префикс `lv`/`lvc`, кремаво/еспресо/шампанско злато, Cormorant Garamond + Manrope, без пулсиращи бутони, емоджита, бягаща лента и крещящи значки; сглобява се с `src/build.py` и `src/co.py`).
