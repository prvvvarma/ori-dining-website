"""Builds the extra pages of the premium site from one shared header and footer.
Links point to premium-A.html (the home page on the D drive); publishing rewrites them to index.html."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
HOME = 'premium-A.html'
MARK = '<svg viewBox="0 0 40 24" fill="none" stroke="#c6a66a" stroke-width="1.4" aria-hidden="true"><path d="M4 20h32"/><path d="M8 20a12 12 0 0 1 24 0"/><circle cx="20" cy="5" r="2" fill="#c6a66a" stroke="none"/></svg>'
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&display=swap" rel="stylesheet">'


def head(title, desc, extra_css=''):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · ORI Dining</title>
<link rel="icon" type="image/png" href="img/favicon.png">
<meta name="description" content="{desc}">
{FONTS}
<link rel="stylesheet" href="site.css">
<style>{extra_css}</style>
</head>
<body>
<script>(function(){{try{{if('scrollRestoration' in history)history.scrollRestoration='manual'}}catch(e){{}}if(location.hash)return;var done=false,t=function(){{if(!done)window.scrollTo(0,0)}},stop=function(){{done=true}};['touchstart','wheel','keydown','pointerdown'].forEach(function(e){{addEventListener(e,stop,{{passive:true,once:true}})}});t();document.addEventListener('DOMContentLoaded',t);addEventListener('load',function(){{t();[150,500,1200,2500].forEach(function(d){{setTimeout(t,d)}})}});addEventListener('pageshow',function(e){{if(e.persisted){{done=false;t()}}}})}})();</script>
<nav><div class="wrap">
  <a class="mark" href="{HOME}" aria-label="ORI Dining, home"><img src="img/logo-ivory.png" alt="ORI Dining"></a>
  <ul><li><a href="{HOME}#companions">The companions</a></li><li><a href="{HOME}#evening">The experience</a></li><li><a href="for-restaurants.html"{{cur_r}}>For restaurants</a></li><li><a href="about.html"{{cur_a}}>About</a></li></ul>
  <a class="book" href="{HOME}#demo">Book a private demo</a>
  {{MENU}}</nav>
'''


FOOT = f'''
<section class="signoff"><div class="wrap"><img class="so-logo" src="img/logo-ivory.png" alt="ORI Dining"><p class="so-tag">Intelligence with a human touch.</p></div></section>
<footer><div class="wrap">
  <div><b>ORI Dining</b><span>The dining companion for premium dining.</span></div>
  <div><b>Explore</b><ul><li><a href="{HOME}">Home</a></li><li><a href="for-restaurants.html">For restaurants</a></li><li><a href="about.html">About</a></li><li><a href="{HOME}#demo">Book a private demo</a></li></ul></div>
  <div><b>Contact</b><address><a href="mailto:sales@gi5.si">sales@gi5.si</a><br><a href="https://wa.me/971504079974" target="_blank" rel="noopener">+971 50 407 9974</a><br>A5 Building, Dubai Digital Park,<br>Dubai Silicon Oasis, UAE</address></div>
  <div class="legal"><span>© 2026 ORI Dining. The product, the companions and their artwork are the intellectual property of ORI Dining. Sold and supported in the UAE by Gi5.si, our authorised commercial partner.</span><span><a href="privacy.html">Privacy</a> · <a href="terms.html">Terms</a></span></div>
</div></footer>
''' + menu.JS + f'''
<script>document.addEventListener('contextmenu',e=>{{if(e.target.closest('img'))e.preventDefault()}});</script>
</body>
</html>
'''


def page(name, title, desc, body, css='', cur=None):
    h = head(title, desc, css).replace('{MENU}', menu.markup(HOME, cur or '')).replace('{cur_r}', ' aria-current="page"' if cur == 'r' else '').replace('{cur_a}', ' aria-current="page"' if cur == 'a' else '')
    with open(os.path.join(OUT, name), 'w') as f:
        f.write(h + body + FOOT)


# ---------- For hospitality (file: for-restaurants.html) ----------
R_CSS = """
.bh{position:relative;overflow:hidden;border-bottom:1px solid var(--hair)}
.bh img{position:absolute;top:0;right:0;width:72%;height:100%;object-fit:cover;object-position:55% 40%;opacity:.9;transform:scale(1.08);animation:push 18s ease-out forwards}
@keyframes push{to{transform:scale(1)}}
.bh:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--night) 0%,rgba(15,17,21,.85) 38%,rgba(15,17,21,.2) 75%),linear-gradient(0deg,var(--night) 0%,rgba(15,17,21,0) 40%)}
.bh .wrap{position:relative;z-index:2;padding-top:130px;padding-bottom:120px}
.bh p{color:#cfc9be;font-size:19px;line-height:1.6;max-width:30em;margin-top:24px}
.bh .acts{display:flex;flex-wrap:wrap;gap:22px;align-items:center;margin-top:40px}
.bh .acts a.link{display:inline-block;padding:10px 0 6px;font-size:12.5px;letter-spacing:.18em;text-transform:uppercase;border-bottom:1px solid var(--champagne);padding-bottom:6px}
.for{padding:64px 0 56px;border-bottom:1px solid var(--hair);overflow:hidden}
.reel{margin:26px 0 22px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.track{display:flex;align-items:center;gap:38px;width:max-content;animation:reel 46s linear infinite}
.reel:hover .track{animation-play-state:paused}
.track span{font-family:var(--serif);font-style:italic;font-size:clamp(34px,4.2vw,60px);line-height:1.1;color:var(--ivory);white-space:nowrap}
.track span:nth-of-type(even){color:var(--champagne)}
.track i{flex:none;width:9px;height:9px;border:1px solid var(--champagne);transform:rotate(45deg)}
@keyframes reel{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion: reduce){.track{animation:none;flex-wrap:wrap;width:auto;padding:0 44px}}
.for p{color:var(--mist);font-size:16px}
.inc{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--hair);border:1px solid var(--hair);margin-top:54px}
.inc div{background:var(--night);padding:34px 30px;opacity:0;transform:translateY(14px);transition:opacity .8s ease,transform .8s ease}
.inc.in div{opacity:1;transform:none}
.inc div:nth-child(2){transition-delay:.1s}.inc div:nth-child(3){transition-delay:.2s}.inc div:nth-child(4){transition-delay:.3s}.inc div:nth-child(5){transition-delay:.4s}.inc div:nth-child(6){transition-delay:.5s}
.inc svg{width:40px;height:40px;fill:none;stroke:var(--champagne);stroke-width:1.3;stroke-linecap:round;stroke-linejoin:round}
.inc h3{font-family:var(--serif);font-weight:500;font-size:25px;margin:16px 0 8px}
.inc p{color:var(--mist);font-size:15.5px;line-height:1.6}
.valwrap{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:56px;align-items:center;margin-top:50px}
.kpic{margin:0}
.kpic img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.kpic figcaption{font-family:var(--serif);font-style:italic;font-size:18px;line-height:1.4;color:var(--champagne-deep);margin-top:14px}
.val{display:grid;grid-template-columns:repeat(2,1fr);gap:0;border-top:1px solid var(--stone)}
.val div{padding:28px 30px 28px 0;border-bottom:1px solid var(--stone)}
.val div:nth-child(odd){border-right:1px solid var(--stone)}
.val div:nth-child(even){padding-left:30px;padding-right:0}
.val h3{font-family:var(--serif);font-weight:400;font-size:clamp(25px,2.2vw,32px);line-height:1.1;color:var(--ink)}
.val p{font-size:16.5px;line-height:1.6;margin-top:10px}
.steps4{display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin-top:56px}
.steps4 > div{opacity:0;transform:translateY(16px);transition:opacity .9s ease,transform .9s ease}
.steps4.in > div{opacity:1;transform:none}
.steps4 > div:nth-child(2){transition-delay:.15s}.steps4 > div:nth-child(3){transition-delay:.3s}.steps4 > div:nth-child(4){transition-delay:.45s}
.steps4 figure{margin:0 0 20px;aspect-ratio:4/3;overflow:hidden;border:1px solid var(--hair)}
.steps4 figure img{width:100%;height:100%;object-fit:cover;transition:transform 1.2s ease}
.steps4 > div:hover figure img{transform:scale(1.04)}
.steps4 > div > span{display:block;border-top:1px solid var(--hair);padding-top:16px}
.steps4 span{font-family:var(--serif);font-style:italic;font-size:22px;color:var(--champagne)}
.steps4 h3{font-family:var(--serif);font-weight:500;font-size:26px;margin:8px 0 10px}
.steps4 p{color:var(--mist);font-size:16px;line-height:1.6}
.faq{max-width:860px}
.faq details{border-bottom:1px solid var(--stone)}
.faq details:first-of-type{border-top:1px solid var(--stone)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:24px 0;font-family:var(--serif);font-size:25px;color:var(--ink)}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";color:var(--champagne-deep);font-family:var(--sans);font-weight:300;font-size:26px;transition:transform .3s}
.faq details[open] summary:after{transform:rotate(45deg)}
.faq details p{font-size:17px;line-height:1.7;padding:0 0 26px;max-width:40em}
.endcta{text-align:center}
.endcta h2{margin:16px auto 34px;max-width:14em}
.endcta .acts{display:flex;justify-content:center;flex-wrap:wrap;gap:16px}
@media (max-width:900px){.bh img{width:100%;opacity:.55}.bh .wrap{padding-top:80px;padding-bottom:80px}.inc{grid-template-columns:1fr}.valwrap{grid-template-columns:1fr;gap:30px}.kpic img{aspect-ratio:4/3}.val{grid-template-columns:1fr}.val div,.val div:nth-child(odd),.val div:nth-child(even){padding:26px 0;border-right:0}.steps4{grid-template-columns:1fr 1fr;gap:28px 20px}.faq summary{font-size:21px}}
"""
I = {
 'device':'<svg viewBox="0 0 40 40"><rect x="12" y="5" width="18" height="24" rx="2"/><path d="M12 22H7v12M7 34h8"/></svg>',
 'face':'<svg viewBox="0 0 40 40"><circle cx="20" cy="16" r="7"/><path d="M9 34c2-6 6-9 11-9s9 3 11 9"/><path d="M30 8l2-2M33 13h3"/></svg>',
 'dish':'<svg viewBox="0 0 40 40"><path d="M5 26h30M8 26a12 12 0 0 1 24 0"/><circle cx="20" cy="11" r="1.6"/><path d="M5 31h30"/></svg>',
 'order':'<svg viewBox="0 0 40 40"><rect x="9" y="5" width="22" height="30" rx="2"/><path d="M14 13h12M14 19h12M14 25h7"/><path d="M24 28l2.5 2.5L31 26"/></svg>',
 'person':'<svg viewBox="0 0 40 40"><circle cx="20" cy="13" r="6"/><path d="M8 34c1.5-7 6.5-11 12-11s10.5 4 12 11"/></svg>',
 'spark':'<svg viewBox="0 0 40 40"><path d="M20 5v8M20 27v8M5 20h8M27 20h8M10 10l5 5M25 25l5 5M30 10l-5 5M15 25l-5 5"/></svg>',
}
faq = [
    ('How is it priced?', 'One monthly subscription per table, with the companion device included. Every establishment is different, so we tailor the arrangement with you in a private consultation.'),
    ('Do you take a commission on our sales?', 'No. The subscription is all you pay. Your food and beverage revenue stays yours.'),
    ('Does it replace our staff?', 'No. The companion looks after the moments in between: welcome, suggestions and stories. Your team stays at the heart of the service, and a guest can always ask for a person.'),
    ('Which languages does it speak?', 'English, Arabic and Hindi today, with more languages coming soon.'),
    ('Do guests need an app or their phone?', 'No. The companion is at the table. Guests simply talk or touch.'),
    ('Does it handle payments?', 'No. Keep your existing payment arrangements. Orders go to your kitchen and waiter screens, and your team handles the bill as they do today.'),
    ('What about allergies?', 'Allergy questions are handed straight to your staff, so a person always confirms them.'),
    ('Can we choose the companion?', 'Yes. Choose the personality that suits your restaurant: Rashid, Hana or Jassi Ji. Subscribers receive new companions as the library grows.'),
    ('We run several venues. Does it scale?', 'Yes. It suits a single signature restaurant as well as restaurant groups across several locations.'),
]
r_body = f"""
<header class="bh">
  <img src="img/proto-table.jpg" alt="">
  <div class="wrap">
    <div class="eyebrow">For restaurants</div>
    <h1 style="margin-top:18px">Exceptional dining.<br><em>Effortless investment.</em></h1>
    <p>A companion at every table, with everything included in one simple subscription. You focus on your guests. We take care of the technology.</p>
    <div class="acts"><a class="btn solid" href="{HOME}#demo">Book a private consultation</a><a class="link" href="#included">What is included</a></div>
  </div>
</header>

<section class="for" aria-label="Made for">
  <div class="wrap"><div class="eyebrow">Made for</div></div>
  <div class="reel"><div class="track">
    <span>Hotel restaurants</span><i></i><span>Fine dining</span><i></i><span>Premium casual dining</span><i></i><span>Cafes and lounges</span><i></i><span>Beach clubs</span><i></i><span>Restaurant groups</span><i></i>
    <span aria-hidden="true">Hotel restaurants</span><i></i><span aria-hidden="true">Fine dining</span><i></i><span aria-hidden="true">Premium casual dining</span><i></i><span aria-hidden="true">Cafes and lounges</span><i></i><span aria-hidden="true">Beach clubs</span><i></i><span aria-hidden="true">Restaurant groups</span><i></i>
  </div></div>
  <div class="wrap"><p>From a single signature restaurant to a group across several cities.</p></div>
</section>

<section class="sec" id="included"><div class="wrap">
  <div class="eyebrow">One subscription</div>
  <h2 style="margin-top:16px">Everything included. Nothing to buy upfront.</h2>
  <div class="inc">
    <div>{I['device']}<h3>The companion device</h3><p>A dedicated device on an elegant table-edge stand, at every table.</p></div>
    <div>{I['face']}<h3>Your companion</h3><p>A personality, a voice and the languages your guests speak.</p></div>
    <div>{I['dish']}<h3>Menu discovery</h3><p>Personal recommendations and the stories behind your dishes.</p></div>
    <div>{I['order']}<h3>Ordering assistance</h3><p>Orders reach your kitchen and waiter screens, clearly.</p></div>
    <div>{I['person']}<h3>Guest assistance</h3><p>A member of your team is always one tap away.</p></div>
    <div>{I['spark']}<h3>Always evolving</h3><p>New capabilities as the platform grows, with support from our team.</p></div>
  </div>
</div></section>

<section class="sec light"><div class="wrap">
  <div class="eyebrow" style="color:var(--champagne-deep)">The business of dining</div>
  <h2 style="margin-top:16px">Designed around your guests.<br>Built for your business.</h2>
  <div class="valwrap"><figure class="kpic"><img src="img/edge-folded.jpg" alt="The slim arm folded down at the table edge, leaving the table free"><figcaption>A slim arm clamps to the table edge. When it is not needed, it folds down out of the way, and the table stays yours.</figcaption></figure>
  <div class="val">
    <div><h3>Little upfront investment</h3><p>The device comes with the subscription. No large technology purchase.</p></div>
    <div><h3>Predictable cost</h3><p>One monthly subscription per table, simple to plan and to scale.</p></div>
    <div><h3>Your revenue stays yours</h3><p>No commission on food and beverage. Keep your payment arrangements.</p></div>
    <div><h3>Natural opportunities</h3><p>Guests discover the special, the pairing and the dessert worth saving room for. Never pushy.</p></div>
  </div></div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="eyebrow">How it works</div>
  <h2 style="margin-top:16px">From first meeting to first evening.</h2>
  <div class="steps4">
    <div><figure><img src="img/biz-meet.jpg" alt="A restaurant manager and head chef looking at the companion at a set table"></figure><span>i</span><h3>Meet</h3><p>A private demonstration at your venue. See the evening from your guest’s side.</p></div>
    <div><figure><img src="img/choose-companions.jpg" alt="Rashid, Hana and Jassi Ji, the companions to choose from"></figure><span>ii</span><h3>Choose</h3><p>Your companion, your languages and your look.</p></div>
    <div><figure><img src="img/biz-chef.jpg" alt="A chef in black gloves plating sea bass with tweezers"></figure><span>iii</span><h3>Prepare</h3><p>Your menu, photos and stories go in. You approve every detail.</p></div>
    <div><figure><img src="img/proto-guests.jpg" alt="The companion on its slim arm at the edge of a table as guests dine"></figure><span>iv</span><h3>Welcome guests</h3><p>Devices on your tables, screens for your team. The first evening begins.</p></div>
  </div>
</div></section>

<section class="sec light"><div class="wrap">
  <div class="eyebrow" style="color:var(--champagne-deep)">Questions</div>
  <h2 style="margin:16px 0 44px">What restaurant teams ask us.</h2>
  <div class="faq">
    {''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)}
  </div>
</div></section>

<section class="sec endcta"><div class="wrap">
  <div class="eyebrow">Private consultation · Dubai</div>
  <h2>Bring the experience to your establishment.</h2>
  <div class="acts"><a class="btn solid" href="{HOME}#demo">Book a private consultation</a><a class="btn" href="https://wa.me/971504079974" target="_blank" rel="noopener">Speak to our team</a></div>
</div></section>
<script>
{{const rm=matchMedia('(prefers-reduced-motion: reduce)').matches;document.querySelectorAll('.inc,.steps4').forEach(g=>{{if(rm){{g.classList.add('in');return}}new IntersectionObserver((es,o)=>es.forEach(e=>{{if(e.isIntersecting){{g.classList.add('in');o.disconnect()}}}}),{{threshold:.2}}).observe(g)}})}}
</script>
"""
page('for-restaurants.html', 'For restaurants', 'One subscription for a companion at every table: everything included, no commission on your sales.', r_body, R_CSS, 'r')

# ---------- About ----------
A_CSS = '''
.ah{position:relative;overflow:hidden;border-bottom:1px solid var(--hair);min-height:min(78vh,720px);display:flex;align-items:center}
.ah img{position:absolute;right:0;top:0;width:68%;height:100%;object-fit:cover;object-position:50% 62%;transform:scale(1.06);animation:push 18s ease-out forwards}
@keyframes push{to{transform:scale(1)}}
.ah:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--night) 30%,rgba(15,17,21,.75) 50%,rgba(15,17,21,.1) 80%),linear-gradient(0deg,var(--night) 0%,rgba(15,17,21,0) 35%)}
.ah .wrap{position:relative;z-index:2;padding-top:120px;padding-bottom:110px;width:100%}
.ah p{color:#cfc9be;font-size:19px;line-height:1.6;max-width:24em;margin-top:24px}
.story{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:80px;align-items:center}
.story p{color:var(--mist);font-size:19px;line-height:1.75;max-width:32em}
.story p+p{margin-top:20px}
.story h2+p{margin-top:28px}
.story figure{margin:0}
.story figure img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover;object-position:45% 50%}
.story figcaption{font-family:var(--serif);font-style:italic;font-size:19px;color:var(--champagne);margin-top:14px}
.cast{border-top:1px solid var(--hair)}
.cast .top{display:flex;justify-content:space-between;align-items:end;gap:30px;flex-wrap:wrap}
.cast .top a{font-size:12.5px;letter-spacing:.18em;text-transform:uppercase;border-bottom:1px solid var(--champagne);padding-bottom:6px}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:24px;margin-top:50px}
.cards figure{margin:0;opacity:0;transform:translateY(16px);transition:opacity .9s ease,transform .9s ease}
.cards.in figure{opacity:1;transform:none}
.cards figure:nth-child(2){transition-delay:.12s}.cards figure:nth-child(3){transition-delay:.24s}
.cards .ph{aspect-ratio:4/5;overflow:hidden}
.cards img{display:block;width:100%;height:100%;object-fit:cover;object-position:50% 8%;transition:transform 1.2s ease}
.cards figure:hover img{transform:scale(1.04)}
.cards figcaption{padding-top:18px}
.cards b{display:block;font-family:var(--serif);font-weight:500;font-size:30px}
.cards span{color:var(--mist);font-size:15px;letter-spacing:.04em}
.vals{display:grid;grid-template-columns:repeat(3,1fr);gap:40px;margin-top:56px}
.vals div{border-top:1px solid var(--stone);padding-top:22px}
.vals i{display:block;font-family:var(--serif);font-style:italic;font-size:46px;line-height:1;color:var(--champagne-deep)}
.vals h3{font-family:var(--serif);font-weight:500;font-size:28px;color:var(--ink);margin-top:18px}
.vals p{font-size:16px;line-height:1.6;margin-top:10px}
.where{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,7fr);gap:70px;align-items:center}
.where .crane{width:100%;max-width:300px;opacity:.9;justify-self:center}
.where address{font-style:normal;color:var(--mist);font-size:18px;line-height:1.8;margin-top:30px}
.where address a{color:var(--ivory)}
@media (max-width:900px){
 .ah{min-height:0}.ah img{width:100%;opacity:.7;object-position:60% 60%}
 .ah:after{background:linear-gradient(0deg,var(--night) 0%,rgba(15,17,21,.55) 60%)}
 .story,.where{grid-template-columns:1fr;gap:40px}
 .cards{grid-template-columns:1fr 1fr 1fr;gap:10px}.cards b{font-size:21px}.cards span{font-size:12.5px}
 .vals{grid-template-columns:1fr}
 .cast .top a,.where address a{display:inline-block;padding:9px 0}
 .where .crane{display:none}
}
@media (max-width:520px){.cards{grid-template-columns:1fr;gap:34px}.cards .ph{aspect-ratio:1/1}.cards b{font-size:28px}.cards span{font-size:15px}}
'''
a_body = f'''
<header class="ah"><img src="img/dish-sea-bass.jpg" alt="A plated sea bass on a candlelit restaurant table"><div class="wrap">
  <div class="eyebrow">About</div>
  <h1 style="margin-top:18px">Hospitality first.<br><em>Technology second.</em></h1>
  <p>The best restaurants are remembered for how they make people feel.</p>
</div></header>

<section class="sec"><div class="wrap story">
  <div><div class="eyebrow">Why we built it</div><h2 style="margin-top:16px">Every dish has a story worth telling.</h2>
    <p>On a busy night, even the best team cannot tell every table where the fish came from, why the chef chose that spice, or which dessert is worth saving room for.</p>
    <p>So the story stays in the kitchen, and the guest never hears it.</p></div>
  <figure><img src="img/biz-chef.jpg" alt="A chef plating a dish with care" loading="lazy"><figcaption>Behind every plate, a craft worth sharing.</figcaption></figure>
</div></section>

<section class="sec cast"><div class="wrap">
  <div class="top"><div><div class="eyebrow">So we created companions</div><h2 style="margin-top:16px">Personalities, <em>not software.</em></h2>
    <p class="lead">They welcome guests in their own language and share the stories behind your food. Your team stays at the heart of the evening.</p></div>
    <a href="{HOME}#companions">Meet the companions</a></div>
  <div class="cards">
    <figure><div class="ph" style="background:#fdeddf"><img src="img/rashid-0.jpg" alt="Rashid, an Emirati host companion" loading="lazy"></div><figcaption><b>Rashid</b><span>Gracious · generous · a born host</span></figcaption></figure>
    <figure><div class="ph" style="background:#fde6dc"><img src="img/hana-0.jpg" alt="Hana, a graceful host companion" loading="lazy"></div><figcaption><b>Hana</b><span>Graceful · thoughtful · quietly playful</span></figcaption></figure>
    <figure><div class="ph" style="background:#fde4d8"><img src="img/jassi-0.jpg" alt="Jassi Ji, a storytelling companion" loading="lazy"></div><figcaption><b>Jassi Ji</b><span>Warm · witty · full of stories</span></figcaption></figure>
  </div>
</div></section>

<section class="sec light"><div class="wrap">
  <div class="eyebrow" style="color:var(--champagne-deep)">What we stand for</div>
  <h2 style="margin-top:16px">Three promises.</h2>
  <div class="vals">
    <div><i>i</i><h3>People first</h3><p>The companion supports your team. It never replaces the warmth of real hospitality.</p></div>
    <div><i>ii</i><h3>Your restaurant, your rules</h3><p>You approve what it says, and your staff stay in control of every order.</p></div>
    <div><i>iii</i><h3>Respect for guests</h3><p>Guests choose when to talk. Their privacy is treated with care.</p></div>
  </div>
</div></section>

<section class="sec"><div class="wrap where">
  <img class="crane" src="img/crane.png" alt="" aria-hidden="true">
  <div><div class="eyebrow">Where to find us</div><h2 style="margin-top:16px">Made in Dubai, <em>for restaurants everywhere.</em></h2><p class="lead">ORI Dining is sold and supported in the UAE by our authorised commercial partner, Gi5.si.</p>
  <address>A5 Building, Dubai Digital Park, Dubai Silicon Oasis, UAE<br><a href="mailto:sales@gi5.si">sales@gi5.si</a> · <a href="https://wa.me/971504079974" target="_blank" rel="noopener">+971 50 407 9974</a></address></div>
</div></section>
<script>(function(){{var c=document.querySelector('.cards');if(!('IntersectionObserver' in window)){{c.classList.add('in');return}}new IntersectionObserver(function(e,o){{e.forEach(function(x){{if(x.isIntersecting){{c.classList.add('in');o.disconnect()}}}})}},{{threshold:.2}}).observe(c)}})();</script>
'''
page('about.html', 'About', 'Why we built a dining companion for premium dining, and what we stand for.', a_body, A_CSS, 'a')

# ---------- Privacy ----------
p_body = f'''
<header class="page-hero"><div class="wrap"><div class="eyebrow">Legal</div><h1 style="margin-top:18px">Privacy policy</h1><p>Last updated: <mark>[date of publishing]</mark></p></div></header>
<section class="sec"><div class="wrap doc">
  <p class="note">Draft for review by a legal adviser before publishing. Items in highlight need your company’s details.</p>
  <p>This website presents ORI Dining <mark>[brand legal entity, once formed]</mark>. Demo requests and enquiries sent through it are received and handled by Gi5.si <mark>[Gi5.si legal entity name]</mark>, the authorised commercial partner that sells and supports ORI Dining in the UAE (“we”, “us”). This policy explains how that information is handled. It covers the website only. Restaurants using the companion receive a separate agreement that covers the service at their tables.</p>
  <h2>What we collect</h2>
  <ul><li>Details you send in the demo request form or by email or WhatsApp: your name, restaurant name, email address, phone number (optional), the type of restaurant and any message you add.</li>
  <li>Basic technical information your browser sends when you visit, such as device type and pages viewed, if we use analytics. <mark>[confirm whether analytics or cookies are used]</mark></li></ul>
  <h2>How we use it</h2>
  <ul><li>To reply to your request and arrange a demo.</li><li>To keep a record of our conversations with you.</li><li>To improve this website.</li></ul>
  <p>We do not sell your information, and we do not use it for unrelated marketing without your consent.</p>
  <h2>Who we share it with</h2>
  <p>Only with service providers that help us run this website and our email, under confidentiality, and with authorities where the law requires it.</p>
  <h2>How long we keep it</h2>
  <p>For as long as needed to respond to you and follow up on a possible partnership, and then for no longer than <mark>[retention period]</mark>, unless the law requires otherwise.</p>
  <h2>Your choices</h2>
  <p>You can ask us to see, correct or delete the personal information we hold about you, or to stop contacting you, by writing to <a href="mailto:sales@gi5.si">sales@gi5.si</a>.</p>
  <h2>Where it is stored</h2>
  <p><mark>[storage location and hosting provider]</mark>. We take reasonable steps to keep it secure.</p>
  <h2>Contact</h2>
  <p>Gi5.si <mark>[legal entity name]</mark>, A5 Building, Dubai Digital Park, Dubai Silicon Oasis, UAE · <a href="mailto:sales@gi5.si">sales@gi5.si</a></p>
</div></section>
'''
page('privacy.html', 'Privacy policy', 'How we handle personal information collected through this website.', p_body)

# ---------- Terms ----------
t_body = f'''
<header class="page-hero"><div class="wrap"><div class="eyebrow">Legal</div><h1 style="margin-top:18px">Terms of use</h1><p>Last updated: <mark>[date of publishing]</mark></p></div></header>
<section class="sec"><div class="wrap doc">
  <p class="note">Draft for review by a legal adviser before publishing. Items in highlight need your company’s details.</p>
  <p>These terms apply to your use of this website. By using the website you agree to them.</p>
  <h2>Who we are</h2>
  <p>ORI Dining <mark>[brand legal entity, once formed]</mark> creates and owns the product and all of its intellectual property. Gi5.si <mark>[Gi5.si legal entity name]</mark> is the authorised commercial partner that sells subscriptions to ORI Dining and supports restaurants in the UAE.</p>
  <h2>Our content</h2>
  <p>The product and the companions, including their names, characters, artwork, expressions and voices, together with the text, design, images and brand on this website, are the intellectual property of ORI Dining and are protected by intellectual property law. All rights are reserved. You may view the website for your own information. You may not copy, reproduce, adapt or use any of it, including the companion characters, without our written permission.</p>
  <h2>Information on this website</h2>
  <p>We describe the product in good faith. Features and availability may change, and nothing on this website is an offer or a contract. Subscriptions are offered by Gi5.si under a separate written agreement.</p>
  <h2>Acceptable use</h2>
  <p>Do not misuse the website, attempt to access it without authorisation, or use it to send unlawful or harmful content.</p>
  <h2>Links</h2>
  <p>Links to other websites, such as WhatsApp, are provided for convenience. We are not responsible for their content or practices.</p>
  <h2>Liability</h2>
  <p>The website is provided as it is. To the extent the law allows, we are not liable for any loss arising from its use.</p>
  <h2>Law</h2>
  <p>These terms are governed by the laws of the United Arab Emirates, as applied in the Emirate of Dubai. <mark>[confirm with legal adviser]</mark></p>
  <h2>Contact</h2>
  <p><a href="mailto:sales@gi5.si">sales@gi5.si</a> · A5 Building, Dubai Digital Park, Dubai Silicon Oasis, UAE</p>
</div></section>
'''
page('terms.html', 'Terms of use', 'Terms for using this website, including our ownership of the companions and content.', t_body)

# ---------- 404 ----------
n_css = '''.nf{min-height:70vh;display:flex;align-items:center;text-align:center}.nf .wrap{width:100%}.nf p{color:var(--mist);font-size:19px;margin:22px auto 38px;max-width:26em;line-height:1.6}
.nf img{width:120px;height:120px;border-radius:50%;object-fit:cover;object-position:50% 15%;box-shadow:0 0 0 1px rgba(240,211,154,.5);background:#fbf1e6;margin-bottom:30px}'''
n_body = f'''
<section class="nf"><div class="wrap">
  <img src="img/hana-3.jpg" alt="">
  <div class="eyebrow">Page not found</div>
  <h1 style="margin-top:16px">This table is <em>not set</em>.</h1>
  <p>The page you were looking for has moved or no longer exists. Let us take you back to the dining room.</p>
  <a class="btn solid" href="{HOME}">Back to the home page</a>
</div></section>
'''
page('404.html', 'Page not found', 'This page could not be found.', n_body, n_css)
print('pages written')
