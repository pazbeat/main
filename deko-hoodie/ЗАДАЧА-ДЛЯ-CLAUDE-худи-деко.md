# Передача задачи: зип-худи DEKOXEMO

**Для Claude:** это задача от пользователя. Работай в его браузере Chrome через Claude in Chrome. Всё нужное есть в этом файле.

## Контекст
- Конкурс на дизайн зип-худи в Telegram-канале dekoxemo shop (t.me/dekoxemo). Приз $1000, приём до середины/конца декабря 2026, заявка через Google-форму из поста.
- Магазин: совместный бренд Деко (Денис «deko» Жуков, бывший снайпер 1win/Aurora, сейчас стример CS2, ~800K на Twitch) и em0k1d.
- Первая футболка (350 шт., распродана): чёрная, маленький принт на груди. Аниме-глаза разного цвета (красный с потёками и фиолетовый), бантик с черепом, неоновый скетч. На промо магазина также прицел в зрачке и разбитое сердце. Палитра: чёрный, фиолетовый, красный, белый, немного бирюзы.
- Мемы аудитории: 🤡 под каждым постом, «100к в сумке у папы», инпут-лаг, Билайн и пропадающий интернет, актимель, PREM41K, старый ник dek0cs.
- Нельзя использовать: логотипы Valve/CS2, BetBoom, Aurora, бренд Actimel; шутки про здоровье Деко.

## Что уже сделано
- Первые векторные концепты. Пользователь их отклонил: слишком схематично, не тот стиль, слабые идеи.
- Пользователь выбрал **аниме-иллюстрацию** и 4 идеи: Клоун, Ангел и демон, Снайпер, Чиби-маскот.
- промпты ниже в этом файле: готовые промпты под Google Flow (Nano Banana).
- Холст с v1: https://claude.ai/artifact/B7xFvSnnrs72MHb99x3E19

## Что сделать дальше
1. Через Claude in Chrome открыть Google Flow (labs.google/flow) в браузере пользователя (он уже вошёл в аккаунт).
2. Перед генерацией сверить цену в интерфейсе. Nano Banana на октябрь 2026 стоил 0 кредитов. Если генерация платная, сначала спросить пользователя.
3. Как референс загрузить аватарку канала dekoxemo shop. Если её нет на диске, попросить у пользователя.
4. Сгенерировать по промпты ниже в этом файле принты на спину и на грудь для 4 идей, по одной генерации на промпт.
5. Скачать лучшие варианты в папку deko-hoodie/v2-flow на компьютере и показать пользователю.
6. После выбора собрать мокапы зип-худи (спереди и сзади) и финальную подачу для конкурса.

---

# Промпты для Google Flow (Nano Banana)

Как пользоваться:
1. Flow → новый проект → картинка → модель **Nano Banana Pro** (или Nano Banana 2), формат указан у каждого промпта.
2. **Референс:** загрузи аватарку канала dekoxemo shop (персонаж с красным и фиолетовым глазом) или картинку первой футболки. С ней персонаж будет одинаковым во всех вариантах.
3. Копируй промпт целиком: блоки STYLE и CHARACTER уже вставлены, их не меняй, чтобы стиль совпадал.
4. Из 4 вариантов выбирай лучший, остальное не перегенерируй без нужды. Лучшие кидай в чат.

---

## Общие блоки (уже вставлены в каждый промпт)

**STYLE:** `Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark.`

**CHARACTER:** `an androgynous anime boy with messy white-pink hair, heterochromia: left eye blood-red with red tear streaks dripping down, right eye glowing violet with a sniper crosshair inside the pupil, a small skull hair clip with a violet bow, pale skin, tired emo expression`

---

## 1. КЛОУН (самоирония: 🤡 под каждым постом)

**Спина, вертикально 3:4**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. Half-body portrait of an androgynous anime boy with messy white-pink hair, heterochromia: left eye blood-red with red tear streaks dripping down, right eye glowing violet with a sniper crosshair inside the pupil, a small skull hair clip with a violet bow, pale skin, tired emo expression. He wears smeared sad-clown makeup: a crooked red clown nose, a white face paint half wiped off, a red painted smile running down like tears, holding a small clown mask in one hand. Melancholic, self-ironic, centered composition, fades to black at the bottom edge.
```

**Грудь через молнию, горизонтально 16:9** (центр кадра попадает на молнию)
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. Extreme close-up crop of the eyes only of an androgynous anime boy with heterochromia: left eye blood-red with red tear streaks dripping down, right eye glowing violet with a sniper crosshair inside the pupil, smeared white clown face paint and a small red clown nose at the bottom center, strands of white-pink hair across the forehead. Perfectly symmetrical composition split by a vertical line in the exact center.
```

## 2. АНГЕЛ И ДЕМОН

**Спина, вертикально 3:4**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. An androgynous anime boy with messy white-pink hair, heterochromia: left eye blood-red with red tear streaks dripping down, right eye glowing violet with a sniper crosshair inside the pupil, a small skull hair clip with a violet bow, pale skin, tired emo expression. His left half is a demon: one small black horn, a red tattered bat wing, red drips. His right half is an angel: a violet halo shaped like a sniper scope reticle, one white feathered wing. Wings spread wide behind him, symmetrical, frontal view, waist-up.
```

**Грудь через молнию, горизонтально 16:9**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. Close-up of the face of an androgynous anime boy split exactly in half by a vertical center line: left half demonic with a blood-red eye, red tear streaks and a small black horn; right half angelic with a glowing violet eye with a sniper crosshair in the pupil and part of a scope-reticle halo. Symmetrical composition.
```

## 3. СНАЙПЕР

**Спина, вертикально 3:4**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. An androgynous anime boy with messy white-pink hair, heterochromia: left eye blood-red with red tear streaks dripping down, right eye glowing violet with a sniper crosshair inside the pupil, a small skull hair clip with a violet bow, pale skin, tired emo expression. He wears an oversized black hoodie with the hood up and headphones, a long bolt-action sniper rifle resting across his shoulders behind his neck, wrists hanging over it. Silver chains and small violet bows hang from the rifle. Large faint sniper scope circle behind him. Waist-up, frontal, slightly low angle.
```

**Грудь, маленький принт, квадрат 1:1**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. Small emblem: a single glowing violet anime eye inside a round sniper scope with a thin crosshair, one red tear drop, a tiny skull with a bow on top. Simple, readable at small size, works as embroidery.
```

## 4. ЧИБИ-МАСКОТ (новая идея)

Милый маленький «талисман» бренда: продаётся лучше всего, работает и мелко на груди, и крупно на спине, и на изнанке капюшона.

**Лист маскота, квадрат 1:1**
```
Hand-drawn anime illustration for a streetwear screen print, rough expressive neon sketch linework on a pure black background, glowing violet and blood-red strokes, white highlights, small teal accents, emo goth aesthetic, limited palette (black, violet, blood red, white), high contrast, clean silhouette, no text, no logos, no watermark. Chibi mascot version of an androgynous anime boy with messy white-pink hair, big heterochromia eyes (left blood-red with a tiny tear, right violet with a crosshair pupil), skull hair clip with a violet bow, band-aid on the cheek, wearing an oversized black zip hoodie. Four poses on one sheet: hugging a sniper rifle bigger than himself; sleeping on a keyboard with headphones; crying with a tiny clown nose; holding a small yogurt bottle with a heart. Kawaii goth sticker style, thick outlines.
```

---

Важно: если в правилах конкурса нужна ручная работа, используй картинки из Flow как основу и референс, а потом перерисуй или векторизуй их для печати.
