"""Social kit: profile pictures, launch posts (1080x1350), stories and reel covers (1080x1920), highlight covers."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = '/home/user/Jordanian-cards'
OUT = os.path.join(REPO, 'brand', 'social')
F = lambda *p: 'file://' + os.path.join(REPO, *p)
M = lambda k: F('brand', 'mascot', 'svg', f'shammogh-{k}.svg')
ART = lambda k: F('website', 'out', 'assets', 'art', k + '.svg')
sys.path.insert(0, os.path.join(REPO, 'website'))
from cards_data import TOTAL, N_CATS, ar as AR  # card counts straight from the game
RAW = lambda k: F('brand', 'store', 'raw', k + '.png')
HANDLE = '@walakelmeh'
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Almarai:wght@800&family=Cairo:wght@600;800&display=swap">'
THEME = {'cream': ('#f4ecdd', '#2a1f1a', '#b5121b', '#7a6650'), 'red': ('#b5121b', '#fff8ee', '#fff8ee', '#ffd9d3'), 'night': ('#17110e', '#f4ecdd', '#ec5f66', '#b5a28a')}
LOCK = {'cream': F('brand', 'logo', 'lockup', 'lockup-arabic-horizontal-on-light.svg'), 'night': F('brand', 'logo', 'lockup', 'lockup-arabic-horizontal-on-dark.svg'),
        'red': F('brand', 'logo', 'wordmark', 'wordmark-arabic-on-red.svg')}

def doc(w, h, theme, body, css=''):
    bg, ink, accent, muted = THEME[theme]
    return f'''<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">{FONTS}<style>
*{{box-sizing:border-box}} body{{margin:0;width:{w}px;height:{h}px;overflow:hidden;position:relative;background:{bg};color:{ink};font-family:Cairo,sans-serif}}
.weave{{position:absolute;inset:0;background-image:repeating-linear-gradient(0deg,rgba(90,60,30,.05) 0 2px,transparent 2px 12px),repeating-linear-gradient(90deg,rgba(90,60,30,.05) 0 2px,transparent 2px 12px)}}
.band{{position:absolute;left:0;right:0;height:30px;background:repeating-linear-gradient(45deg,#b5121b 0 15px,#f6efe3 15px 30px)}}
.band.dark{{background:repeating-linear-gradient(45deg,#2a1f1a 0 15px,#f6efe3 15px 30px)}}
h1{{margin:0;font:800 96px/1.15 Almarai,sans-serif;color:{accent}}} h2{{margin:0;font:800 64px/1.2 Almarai,sans-serif;color:{ink}}}
p{{margin:0;font:600 40px/1.5 Cairo,sans-serif;color:{muted}}}
.handle{{position:absolute;bottom:58px;left:64px;font:800 30px Cairo,sans-serif;color:{muted};direction:ltr}}
.logo{{position:absolute;bottom:44px;right:64px;height:64px}}
.masc{{position:absolute;filter:drop-shadow(0 18px 24px rgba(23,17,14,.3))}}
.card{{background:#b5121b;color:#fff8ee;border-radius:40px;text-align:center;box-shadow:0 14px 0 #8e0e16;outline:4px dashed rgba(255,248,238,.5);outline-offset:-22px;display:grid;place-content:center;gap:8px}}
.card b{{font:800 120px/1.2 Almarai,sans-serif}} .card span{{font:600 40px Cairo,sans-serif;color:#ffd9d3;direction:ltr}}
.chip{{display:inline-block;background:{accent};color:{bg};font:800 34px Cairo,sans-serif;padding:10px 30px;border-radius:999px}}
{css}</style></head><body><div class="weave"></div>{body}</body></html>'''

def foot(theme, logo=True):
    return f'<span class="handle">{HANDLE}</span>' + (f'<img class="logo" src="{LOCK[theme]}">' if logo else '')

# ---------- launch posts (1080x1350) ----------
P = []
def post(name, theme, body, css=''):
    P.append((f'post-{len(P)+1:02d}-{name}', 1080, 1350, doc(1080, 1350, theme, body, css)))

post('arrived', 'red', f'''<div class="band dark" style="top:0"></div>
<img src="{F('brand','logo','symbol','symbol-light.svg')}" style="position:absolute;top:150px;left:50%;transform:translateX(-50%);width:300px">
<img src="{LOCK['red']}" style="position:absolute;top:500px;left:50%;transform:translateX(-50%);width:760px">
<div style="position:absolute;top:880px;left:0;right:0;text-align:center;display:grid;gap:18px"><h1 style="font-size:84px">وصلت!</h1><p>لعبة التمثيل الأردنية للسهرات</p></div>
{foot('red', False)}''')
post('meet-shammogh', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:120px;right:80px;left:80px;display:grid;gap:22px"><span class="chip" style="justify-self:start">تعرّفوا على</span><h1>شمّوغ</h1>
<p style="max-width:560px">الشماغ اللي ما بقدر يسكت… بلعبة ممنوع فيها الحكي.</p></div>
<img class="masc" src="{M('wave')}" style="width:620px;bottom:120px;left:40px">{foot('cream')}''')
post('how-it-works', 'night', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:130px;right:80px;left:80px;display:grid;gap:44px"><h1>مثّلها… بس ولا كلمة!</h1>
<ol style="margin:0;padding:0;list-style:none;display:grid;gap:34px">{''.join(f'<li style="display:flex;gap:28px;align-items:center"><span style="flex:none;width:96px;height:96px;border-radius:50%;background:#b5121b;color:#fff8ee;display:grid;place-items:center;font:800 50px Almarai">{n}</span><h2 style="font-size:54px">{t}</h2></li>' for n, t in (('١', 'طلّع البطاقة'), ('٢', 'مثّلها بالحركات بس'), ('٣', 'فريقك بحزر قبل ما يخلص الوقت')))}</ol></div>
{foot('night')}''')
post('card-mansaf', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:110px;left:0;right:0;text-align:center;display:grid;gap:14px"><span class="chip" style="justify-self:center">🍽️ أكل وشرب</span><h2>مين بيقدر يمثّلها؟</h2></div>
<div class="card" style="position:absolute;top:400px;left:200px;right:200px;height:560px"><b>منسف</b><span>Mansaf</span></div>
<img class="masc" src="{M('shh')}" style="width:300px;bottom:110px;left:40px">
<p style="position:absolute;bottom:150px;right:80px;width:520px;text-align:right">اكتبوا بالتعليقات كيف بتمثّلوها 👇</p>{foot('cream', False)}''')
post('three-modes', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:110px;left:0;right:0;text-align:center"><h1 style="font-size:88px">٣ طرق للعب</h1></div>
<div style="position:absolute;top:330px;left:70px;right:70px;display:grid;gap:26px">{''.join(f'<div style="display:flex;gap:30px;align-items:center;background:#fbf6ec;border:3px dashed #c7b08a;border-radius:34px;padding:26px 30px"><img src="{ART("mode-" + k)}" style="width:130px;height:130px;object-fit:contain;background:#f6efe3;border-radius:24px;padding:10px"><div><h2 style="font-size:52px">{n}</h2><p style="font-size:34px">{d}</p></div></div>' for k, n, d in (('classic', 'تمثيل', 'واحد بمثّل وفريقه بحزر'), ('headsup', 'عالجبين', 'الجوال على جبينك والكل بمثّلك'), ('fastest', 'مين أسرع؟', 'بدون فرق، أول واحد بياخذ النقطة')))}</div>
{foot('cream')}''')
cats = ['food', 'places', 'screen', 'life', 'sayings', 'heritage', 'animals', 'weddings', 'nineties']
post('categories', 'red', f'''<div class="band dark" style="top:0"></div>
<div style="position:absolute;top:110px;left:0;right:0;text-align:center;display:grid;gap:10px"><h1>{AR(TOTAL)} بطاقة</h1><p style="color:#ffd9d3">{AR(N_CATS)} فئة… من المنسف للجاهة</p></div>
<div style="position:absolute;top:420px;left:150px;right:150px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px">{''.join(f'<div style="aspect-ratio:1;background:#f6efe3;border-radius:36px;display:grid;place-items:center;outline:4px dashed #e8c9b4;outline-offset:-14px"><img src="{ART("cat-" + c)}" style="width:62%"></div>' for c in cats)}</div>
{foot('red', False)}''')
post('saying', 'night', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:130px;left:0;right:0;text-align:center;display:grid;gap:14px"><span class="chip" style="justify-self:center">🗣️ حكي أردني</span></div>
<div style="position:absolute;top:330px;left:0;right:0;text-align:center;display:grid;gap:20px"><h1 style="font-size:180px;color:#f4ecdd">يا زلمة!</h1><p>مثّلها… بدون ما تحكيها 😏</p></div>
<img class="masc" src="{M('compete')}" style="width:380px;bottom:110px;right:50%;transform:translateX(50%)">{foot('night', False)}''')
post('heads-up', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:110px;right:80px;left:80px;display:grid;gap:18px"><h1>عالجبين!</h1><p style="max-width:620px">الجوال على جبينك، والكل بمثّلك. نزّله إذا عرفتها، ارفعه لتتخطّى.</p></div>
<div style="position:absolute;top:560px;left:90px;width:620px;height:350px;border-radius:44px;background:#17110e;padding:14px;transform:rotate(-5deg);box-shadow:0 24px 48px rgba(23,17,14,.3)"><img src="{RAW('headsup')}" style="width:100%;height:100%;border-radius:32px;object-fit:cover"></div>
<img class="masc" src="{M('headsup')}" style="width:420px;bottom:110px;right:40px">{foot('cream', False)}''')
post('play-now', 'night', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:120px;left:0;right:0;text-align:center;display:grid;gap:22px"><h1 style="font-size:110px">يلا نلعبها</h1><p>مجانية · بدون حساب · بتشتغل بدون إنترنت</p>
<span class="chip" style="justify-self:center;font-size:40px">الرابط بالبايو 🔗</span></div>
<img class="masc" src="{M('yay')}" style="width:600px;bottom:120px;left:50%;transform:translateX(-50%)">{foot('night', False)}''')
post('one-month', 'red', f'''<div class="band dark" style="top:0"></div>
<div style="position:absolute;top:120px;left:0;right:0;text-align:center;display:grid;gap:16px"><span class="chip" style="justify-self:center;background:#fff8ee;color:#b5121b">شهر على ولا كلمة 🎉</span><h1 style="font-size:120px">شكراً إلكم</h1>
<p style="color:#ffd9d3">على كل سهرة، كل ضحكة، وكل بطاقة اقترحتوها</p></div>
<img class="masc" src="{M('love')}" style="width:700px;bottom:100px;left:50%;transform:translateX(-50%)">{foot('red', False)}''')


# ---------- New Year (shown 20 Dec to 7 Jan, like the game's festive look) ----------
GOLD = 'background:linear-gradient(180deg,#f4d58a,#d9a93f);color:#5a3d06'
def flake(x, y, size, color='#c9ccf2'):
    """A cross-stitch snowflake, drawn like the game's stitches."""
    rows = ['..b..', 'b.b.b', '.bbb.', 'b.b.b', '..b..']
    d = ''.join(f'M{c+.17} {r+.17}L{c+.83} {r+.83}M{c+.83} {r+.17}L{c+.17} {r+.83}' for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == 'b')
    return f'<svg viewBox="0 0 5 5" style="position:absolute;left:{x}px;top:{y}px;width:{size}px;opacity:.8"><path d="{d}" fill="none" stroke="{color}" stroke-width=".3" stroke-linecap="round"/></svg>'
SNOW_POST = ''.join(flake(x, y, s) for x, y, s in ((60, 70, 70), (930, 90, 60), (140, 520, 46), (880, 470, 54), (980, 860, 40), (60, 1010, 44), (520, 980, 36)))
SNOW_STORY = ''.join(flake(x, y, s) for x, y, s in ((70, 120, 80), (920, 160, 64), (160, 640, 50), (900, 620, 58), (60, 1180, 46), (960, 1260, 52), (500, 1560, 40)))
post('new-year', 'night', f'''<div class="band" style="top:0"></div>{SNOW_POST}
<div style="position:absolute;top:120px;left:0;right:0;text-align:center;display:grid;gap:18px"><span class="chip" style="justify-self:center;{GOLD}">✨ سنة حلوة ٢٠٢٧</span><h1 style="font-size:104px">سهرة راس السنة؟</h1><p>العبوا ولا كلمة مع العيلة والصحاب 🎆</p></div>
<div class="card" style="position:absolute;top:620px;left:330px;right:100px;height:390px;transform:rotate(3deg)"><b style="font-size:82px">كستنا عالصوبة</b><span>Kastana 3as-Sobba</span></div>
<p style="position:absolute;top:1060px;right:100px;font-weight:800;color:#ddae4a">❄️ فئة جديدة: راس السنة والشتوية</p>
<img class="masc" src="{M('yay')}" style="width:390px;bottom:110px;left:30px">{foot('night', False)}''')

# ---------- winter 2027 month (28 Dec – 26 Jan) ----------
post('happy-2027', 'night', f'''<div class="band" style="top:0"></div>{SNOW_POST}
<div style="position:absolute;top:120px;left:0;right:0;text-align:center;display:grid;gap:4px"><span class="chip" style="justify-self:center;{GOLD}">✨ كل سنة وانتو سالمين</span>
<h1 style="font-size:116px;margin-top:20px">سنة حلوة</h1><b style="font:800 230px/1 Almarai,sans-serif;color:#ddae4a">٢٠٢٧</b>
<p style="margin-top:18px">أول سهرة بالسنة… خلّوها ولا كلمة 🎆</p></div>
<img class="masc" src="{M('yay')}" style="width:500px;bottom:100px;left:50%;transform:translateX(-50%)">{foot('night', False)}''')
post('winter-card', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:110px;left:0;right:0;text-align:center;display:grid;gap:14px"><span class="chip" style="justify-self:center">❄️ راس السنة والشتوية</span><h2>مين بيقدر يمثّلها؟</h2></div>
<div class="card" style="position:absolute;top:400px;left:150px;right:150px;height:540px;background:#3b3f7a;box-shadow:0 14px 0 #262a5c"><b style="font-size:84px">صوبة علاء الدين</b><span style="color:#d7d9f5">Sobbet 3ala2 Id-Deen</span></div>
<img class="masc" src="{M('think')}" style="width:300px;bottom:110px;left:40px">
<p style="position:absolute;bottom:150px;right:70px;width:640px;text-align:right">اكتبوا بالتعليقات كيف بتمثّلوها 👇</p>{foot('cream', False)}''')
post('snow-day', 'night', f'''<div class="band" style="top:0"></div>{SNOW_POST}
<div style="position:absolute;top:130px;left:0;right:0;text-align:center;display:grid;gap:16px"><h1 style="font-size:130px;color:#f4ecdd">إذا ثلجت…</h1><p>بتعرفوا شو تلعبوا ❄️</p></div>
<div style="position:absolute;top:500px;left:90px;right:90px;display:grid;grid-template-columns:1fr 1fr;gap:34px">
<div class="card" style="height:300px;transform:rotate(-3deg);background:#3b3f7a;box-shadow:0 14px 0 #262a5c"><b style="font-size:66px">عطلة الثلجة</b><span style="color:#d7d9f5">3utlet Ith-Thaljeh</span></div>
<div class="card" style="height:300px;transform:rotate(3deg)"><b style="font-size:66px">حرب ثلج</b><span>7arb Thalj</span></div></div>
<img class="masc" src="{M('laugh')}" style="width:430px;bottom:100px;left:50%;transform:translateX(-50%)">{foot('night', False)}''')
post('school-holiday', 'cream', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:120px;right:80px;left:80px;display:grid;gap:22px"><span class="chip" style="justify-self:start">🎒 عطلة نص السنة</span><h1 style="font-size:112px">العطلة بلّشت؟</h1>
<p style="max-width:640px">الولاد بالبيت، والسهرة جاهزة: العبوا ولا كلمة مع العيلة 🎭</p></div>
<img class="masc" src="{M('cool')}" style="width:600px;bottom:110px;left:40px">{foot('cream')}''')
post('ramadan-soon', 'night', f'''<div class="band" style="top:0"></div>
<div style="position:absolute;top:120px;left:0;right:0;text-align:center;display:grid;gap:18px"><span class="chip" style="justify-self:center;{GOLD}">🌙 رمضان قرّب</span><h1 style="font-size:100px">سهرات رمضان جاهزة</h1><p>فئة «رمضان والعيد» باللعبة… من السحور للعيدية</p></div>
<div style="position:absolute;top:590px;left:90px;right:90px;display:grid;grid-template-columns:1fr 1fr;gap:34px">
<div class="card" style="height:300px;transform:rotate(-3deg)"><b style="font-size:66px">مسحّراتي</b><span>Mesa7arati</span></div>
<div class="card" style="height:300px;transform:rotate(3deg);background:#4f6b2c;box-shadow:0 14px 0 #2f5f22"><b style="font-size:54px">بسطة قطايف</b><span>Bastet 2atayef</span></div></div>
<img class="masc" src="{M('wink')}" style="width:400px;bottom:100px;left:50%;transform:translateX(-50%)">{foot('night', False)}''')

# ---------- stories (1080x1920; keep the top 250px and bottom 300px clear) ----------
S = []
def story(name, theme, body):
    S.append((f'story-{len(S)+1:02d}-{name}', 1080, 1920, doc(1080, 1920, theme, body)))
story('guess-the-word', 'red', f'''<div style="position:absolute;top:300px;left:0;right:0;text-align:center;display:grid;gap:20px"><h1 style="font-size:110px">احزر الكلمة!</h1><p style="color:#ffd9d3">شمّوغ بمثّل… شو بتكون؟</p></div>
<img class="masc" src="{M('think')}" style="width:560px;top:640px;left:50%;transform:translateX(-50%)">
<div style="position:absolute;top:1280px;left:120px;right:120px;height:260px;border:5px dashed #fff8ee;border-radius:40px;display:grid;place-items:center;font:800 40px Cairo;color:#ffd9d3">ضيفوا ستيكر «اختبار» هون</div>''')
story('game-night', 'night', f'''<div style="position:absolute;top:280px;left:0;right:0;text-align:center;display:grid;gap:24px"><span class="chip" style="justify-self:center">ليلة ولا كلمة</span><h1 style="font-size:120px">كل خميس</h1><p>الساعة ٨ · اسم المحل هون</p></div>
<img class="masc" src="{M('cool')}" style="width:560px;top:820px;left:50%;transform:translateX(-50%)">
<div style="position:absolute;bottom:330px;left:0;right:0;text-align:center"><p style="color:#f4ecdd">الفريق الفايز بياخذ: <b style="color:#ddae4a">الجائزة هون</b></p></div>''')
story('suggest-a-card', 'cream', f'''<div style="position:absolute;top:300px;right:90px;left:90px;display:grid;gap:22px"><h1 style="font-size:100px">عندك بطاقة؟</h1><p>اقترح كلمة أو موقف، وإذا انضاف للعبة بنكتب اسمك بقائمة الشكر.</p></div>
<img class="masc" src="{M('love')}" style="width:520px;top:820px;right:60px">
<div style="position:absolute;bottom:330px;left:90px;right:90px;height:200px;border:5px dashed #c7b08a;border-radius:40px;display:grid;place-items:center;font:800 38px Cairo;color:#7a6650">ستيكر «سؤال» أو رابط الموقع</div>''')
story('this-or-that', 'cream', f'''<div style="position:absolute;top:300px;left:0;right:0;text-align:center"><h1 style="font-size:96px">شو أصعب تمثّل؟</h1></div>
<div style="position:absolute;top:620px;left:90px;right:90px;display:grid;gap:60px">
<div class="card" style="height:380px"><b style="font-size:96px">الجاهة</b><span>Il-Jaha</span></div>
<div style="text-align:center;font:800 70px Almarai;color:#7a6650">ولّا</div>
<div class="card" style="height:380px;background:#4f6b2c;box-shadow:0 14px 0 #2f5f22"><b style="font-size:96px">نتايج التوجيهي</b><span>Nataij It-Tawjihi</span></div></div>''')
story('new-card-drop', 'night', f'''<div style="position:absolute;top:300px;left:0;right:0;text-align:center;display:grid;gap:18px"><span class="chip" style="justify-self:center">بطاقة جديدة 🎉</span><h2>انضافت للعبة</h2></div>
<div class="card" style="position:absolute;top:640px;left:140px;right:140px;height:620px"><b>مسخّن</b><span>Msakhan</span></div>
<p style="position:absolute;bottom:340px;left:0;right:0;text-align:center">اقتراح: الاسم هون 🙏</p>''')
story('thank-you', 'red', f'''<div style="position:absolute;top:300px;left:0;right:0;text-align:center;display:grid;gap:22px"><h1 style="font-size:116px">أول ليلة</h1><p style="color:#ffd9d3">شكراً إلكم 🙏 كمّلوا لعب وشاركونا النتيجة</p></div>
<img class="masc" src="{M('yay')}" style="width:620px;top:700px;left:50%;transform:translateX(-50%)">''')
story('thursday-night', 'night', f'''<div style="position:absolute;top:300px;left:0;right:0;text-align:center;display:grid;gap:22px"><span class="chip" style="justify-self:center">الخميس 🌙</span><h1 style="font-size:104px">شو بتلعبوا الليلة؟</h1></div>
<img class="masc" src="{M('wink')}" style="width:520px;top:720px;left:50%;transform:translateX(-50%)">
<div style="position:absolute;bottom:330px;left:120px;right:120px;height:240px;border:5px dashed #b5a28a;border-radius:40px;display:grid;place-items:center;font:800 40px Cairo;color:#b5a28a">ضيفوا ستيكر «تصويت» هون</div>''')
story('install', 'cream', f'''<div style="position:absolute;top:290px;right:90px;left:90px;display:grid;gap:18px"><h1 style="font-size:96px">ثبّتها على جوالك</h1><p>وبتشتغل زي التطبيق، حتى بدون إنترنت.</p></div>
<div style="position:absolute;top:720px;left:90px;right:90px;display:grid;gap:30px">{''.join(f'<div style="background:#fbf6ec;border:3px dashed #c7b08a;border-radius:34px;padding:30px 36px;display:grid;gap:8px"><h2 style="font-size:52px">{t}</h2><p style="font-size:36px">{d}</p></div>' for t, d in (('أندرويد', 'افتحوا walakelmeh.com واكبسوا «ثبّتها على جوالك»'), ('آيفون', 'من Safari: زر المشاركة ⬆️ ثم «إضافة إلى الشاشة الرئيسية»')))}</div>
<img class="masc" src="{M('card')}" style="width:340px;bottom:300px;left:70px">''')

story('new-year', 'night', f'''{SNOW_STORY}
<div style="position:absolute;top:290px;left:0;right:0;text-align:center;display:grid;gap:22px"><span class="chip" style="justify-self:center;{GOLD}">✨ سنة حلوة ٢٠٢٧</span><h1 style="font-size:112px">سهرة راس السنة؟</h1><p>فئة جديدة باللعبة: ٣٠ بطاقة شتوية ❄️</p></div>
<div style="position:absolute;top:760px;left:90px;right:90px;display:grid;grid-template-columns:1fr 1fr;gap:34px">
<div class="card" style="height:330px;transform:rotate(-3deg)"><b style="font-size:62px">صوبة علاء الدين</b><span>Sobbet 3ala2 Id-Deen</span></div>
<div class="card" style="height:330px;transform:rotate(3deg);background:#3b3f7a;box-shadow:0 14px 0 #262a5c"><b style="font-size:62px">عطلة الثلجة</b><span>3utlet Ith-Thaljeh</span></div></div>
<img class="masc" src="{M('yay')}" style="width:440px;top:1150px;left:50%;transform:translateX(-50%)">''')

# ---------- reel / TikTok covers (1080x1920; title in the middle third) ----------
R = []
def reel(name, theme, title, mood):
    R.append((f'reel-cover-{len(R)+1:02d}-{name}', 1080, 1920, doc(1080, 1920, theme, f'''
<img class="masc" src="{M(mood)}" style="width:640px;top:430px;left:50%;transform:translateX(-50%)">
<div style="position:absolute;top:1080px;left:70px;right:70px;text-align:center"><h1 style="font-size:104px;line-height:1.2">{title}</h1></div>
<div class="band" style="bottom:0"></div>''')))
reel('auntie-mansaf', 'cream', 'لما خالتك تمثّل «منسف» 😂', 'laugh')
reel('family-vs-friends', 'red', 'العيلة ضد الصحاب: مين بيفوز؟', 'compete')
reel('impossible-card', 'night', 'أصعب بطاقة باللعبة 😳', 'shock')

# ---------- covers and banners (each platform crops differently; everything that matters sits in its safe box) ----------
C = []
def cover(name, w, h, safe):
    sx, sy, sw, sh = safe
    k = min(sh, sw * .4)   # content scale: fits the safe box both ways
    b = min(h, sh * 1.5)   # decoration size, so cards stay small on tall banners
    deco = ''.join(f'<div class="card" style="position:absolute;{pos};width:{b * .62:.0f}px;height:{b * .42:.0f}px;transform:rotate({rot}deg);border-radius:{b * .05:.0f}px;outline-offset:-{b * .03:.0f}px;box-shadow:0 {b * .02:.0f}px 0 #8e0e16;opacity:.9"><b style="font-size:{b * .1:.0f}px">{t}</b></div>'
                   for pos, rot, t in ((f'left:{w * .015:.0f}px;top:{h * .12:.0f}px', -8, 'منسف'), (f'left:{w * .07:.0f}px;bottom:-{b * .16:.0f}px', 6, 'عالجبين'), (f'right:-{b * .16:.0f}px;bottom:{h * .1:.0f}px', 7, 'يا زلمة!')))
    C.append((f'cover-{name}', w, h, doc(w, h, 'cream', f'''<div class="band" style="top:0;height:{max(10, h * .03):.0f}px"></div>{deco}
<div style="position:absolute;left:{sx}px;top:{sy}px;width:{sw}px;height:{sh}px;display:flex;align-items:center;justify-content:center;gap:{k * .08:.0f}px">
<img class="masc" src="{M('wave')}" style="position:static;height:{k * .9:.0f}px">
<div style="display:grid;gap:{k * .05:.0f}px;justify-items:start"><img src="{LOCK['cream']}" style="height:{k * .26:.0f}px">
<p style="font:800 {k * .1:.0f}px/1.3 Almarai,sans-serif;color:#2a1f1a;white-space:nowrap">مثّلها… بس ولا كلمة!</p>
<span class="chip" style="font-size:{k * .065:.0f}px;padding:{k * .02:.0f}px {k * .06:.0f}px;direction:ltr">walakelmeh.com</span></div></div>''')))
cover('facebook', 1640, 624, (330, 0, 1110, 624))           # phones show the middle 1110 px; the page picture sits bottom-left
cover('x', 1500, 500, (380, 70, 1040, 360))                  # the profile picture covers the bottom-left corner
cover('linkedin-company', 1128, 191, (230, 0, 880, 191))     # the logo overlaps the left end
cover('linkedin-profile', 1584, 396, (440, 0, 1100, 396))    # the photo overlaps the bottom-left
cover('youtube', 2560, 1440, (507, 508, 1546, 423))          # the middle 1546x423 shows on every device

# ---------- profile + highlights ----------
X = []
X.append(('profile-patch', 1080, 1080, doc(1080, 1080, 'cream', f'<img src="{F("brand","logo","symbol","symbol-primary.svg")}" style="position:absolute;inset:150px;width:780px">')))
X.append(('profile-shammogh', 1080, 1080, doc(1080, 1080, 'red', f'<img src="{M("wink")}" style="position:absolute;width:820px;left:130px;top:150px">')))
HL = [('how', 'كيف تلعب', 'mode-classic'), ('cats', 'الفئات', 'cat-food'), ('shammogh', 'شمّوغ', None), ('nights', 'سهراتكم', 'mode-fastest'), ('cafes', 'للمقاهي', 'cat-heritage'), ('soon', 'قريباً', 'cat-nineties')]
for k, label, art in HL:
    icon = f'<img src="{ART(art)}" style="width:300px">' if art else f'<img src="{M("wave")}" style="width:380px">'
    X.append((f'highlight-{k}', 1080, 1920, doc(1080, 1920, 'cream', f'''<div style="position:absolute;top:50%;left:50%;transform:translate(-50%,-50%);width:620px;height:620px;border-radius:50%;background:#b5121b;display:grid;place-items:center;outline:8px dashed #f6efe3;outline-offset:-34px">
<div style="width:440px;height:440px;border-radius:50%;background:#f6efe3;display:grid;place-items:center">{icon}</div></div>
<p style="position:absolute;top:1360px;left:0;right:0;text-align:center;font:800 64px Almarai;color:#2a1f1a">{label}</p>''')))

def render(items, sub):
    d = os.path.join(OUT, sub); os.makedirs(d, exist_ok=True)
    jobs = []
    for name, w, h, html in items:
        f = os.path.join(HERE, 'html', name + '.html'); os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, 'w', encoding='utf-8').write(html)
        jobs.append({'src': f, 'out': os.path.join(d, name + '.png'), 'w': w, 'h': h})
    return jobs
ONLY = set(sys.argv[1:])  # optional: render just these names, e.g. post-10-one-month
P, S, R, X, C = ([i for i in L if not ONLY or i[0] in ONLY] for L in (P, S, R, X, C))
jobs = render(P, 'posts') + render(S, 'stories') + render(R, 'reel-covers') + render(X, 'profile') + render(C, 'covers')
json.dump(jobs, open(os.path.join(HERE, 'jobs.json'), 'w'))
open(os.path.join(HERE, 'render.cjs'), 'w').write('''const { chromium } = require('/opt/node22/lib/node_modules/playwright');
const jobs = require(process.argv[2]);
(async () => { const b = await chromium.launch(); const p = await b.newPage();
  for (const j of jobs) { await p.setViewportSize({ width: j.w, height: j.h }); await p.goto('file://' + j.src); await p.waitForTimeout(700);
    await p.screenshot({ path: j.out }); }
  await b.close(); })();''')
subprocess.run(['node', os.path.join(HERE, 'render.cjs'), os.path.join(HERE, 'jobs.json')], check=True, timeout=400)
print('rendered', len(jobs))
