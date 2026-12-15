CSS = """
.mtoggle{display:none}
.mtoggle,.mnav a{-webkit-tap-highlight-color:transparent}
.mtoggle:focus,.mnav a:focus{outline:none}
.mtoggle:focus-visible,.mnav a:focus-visible{outline:1px solid var(--champagne);outline-offset:4px}
.mnav{display:none}
@media (max-width:900px){
 nav .book{display:none}
 nav .wrap{grid-template-columns:1fr auto}
 .mark{position:relative;z-index:2}
 .mtoggle{display:flex;align-items:center;gap:12px;position:relative;z-index:2;justify-self:end;background:none;border:0;color:var(--ivory);font:400 11px/1 var(--sans);letter-spacing:.22em;text-transform:uppercase;padding:14px 0 14px 14px;cursor:pointer}
 .mtoggle i{position:relative;display:block;width:24px;height:10px}
 .mtoggle i:before,.mtoggle i:after{content:"";position:absolute;left:0;right:0;height:1px;background:var(--champagne);transition:transform .35s ease,top .35s ease}
 .mtoggle i:before{top:0}.mtoggle i:after{top:9px}
 .menu-open .mtoggle i:before{top:5px;transform:rotate(45deg)}
 .menu-open .mtoggle i:after{top:5px;transform:rotate(-45deg)}
 .mnav{display:flex;flex-direction:column;position:fixed;inset:0;z-index:1;background:var(--night);padding:110px 28px 36px;overflow-y:auto;opacity:0;visibility:hidden;transition:opacity .35s ease,visibility 0s .35s}
 .menu-open .mnav{opacity:1;visibility:visible;transition:opacity .35s ease}
 .menu-open nav{z-index:100;position:fixed;top:0;left:0;right:0;border-bottom-color:transparent}
 .menu-open,.menu-open body{overflow:hidden}
 .mnav ul{list-style:none;padding:0;margin:0;border-top:1px solid var(--hair)}
 .mnav li{border-bottom:1px solid var(--hair);opacity:0;transform:translateY(10px);transition:opacity .4s ease,transform .4s ease}
 .menu-open .mnav li{opacity:1;transform:none}
 .menu-open .mnav li:nth-child(2){transition-delay:.04s}.menu-open .mnav li:nth-child(3){transition-delay:.08s}.menu-open .mnav li:nth-child(4){transition-delay:.12s}.menu-open .mnav li:nth-child(5){transition-delay:.16s}
 .mnav ul a{display:flex;justify-content:space-between;align-items:center;padding:20px 0;font-family:var(--serif);font-size:32px;line-height:1.1;color:var(--ivory)}
 .mnav ul a:after{content:"";width:8px;height:8px;border-top:1px solid var(--champagne);border-right:1px solid var(--champagne);transform:rotate(45deg)}
 .mnav ul a[aria-current]{color:var(--champagne)}
 .mnav .mbook{display:block;margin-top:34px;background:var(--champagne);color:var(--night);text-align:center;padding:18px;font:500 12px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase}
 .mnav .mtag{margin-top:auto;padding-top:40px;font-family:var(--serif);font-style:italic;font-size:20px;color:var(--champagne)}
 .mnav .mcontact{margin-top:10px;font-size:14px;line-height:1.9;color:var(--mist)}
 .mnav .mcontact a{color:var(--ivory)}
 nav .mnav ul{display:block;justify-self:auto;white-space:normal;text-transform:none;letter-spacing:0;font-size:inherit;color:inherit;gap:0}
 nav .mnav ul a:hover{color:var(--champagne)}
}
@media (prefers-reduced-motion: reduce){.mnav,.mnav li,.mtoggle i:before,.mtoggle i:after{transition:none}}
"""
def markup(home, cur=''):
    def c(k): return ' aria-current="page"' if cur==k else ''
    return f'''<button class="mtoggle" type="button" aria-expanded="false" aria-controls="mnav"><span>Menu</span><i aria-hidden="true"></i></button>
</div>
<div class="mnav" id="mnav" aria-label="Menu">
  <ul><li><a href="{home or '#'}"{c('h')}>Home</a></li><li><a href="{home}#companions">The companions</a></li><li><a href="{home}#evening">The experience</a></li><li><a href="for-restaurants.html"{c('r')}>For restaurants</a></li><li><a href="about.html"{c('a')}>About</a></li></ul>
  <a class="mbook" href="{home}#demo">Book a private demo</a>
  <p class="mtag">Intelligence with a human touch.</p>
  <p class="mcontact"><a href="mailto:sales@gi5.si">sales@gi5.si</a><br><a href="https://wa.me/971504079974" target="_blank" rel="noopener">+971 50 407 9974</a></p>
</div>'''
JS = """<script>(function(){var b=document.querySelector('.mtoggle'),m=document.getElementById('mnav'),r=document.documentElement;if(!b||!m)return;
function set(o,k){r.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o);b.firstElementChild.textContent=o?'Close':'Menu';if(o&&k)m.querySelector('a').focus({preventScroll:true})}
b.addEventListener('click',function(e){set(!r.classList.contains('menu-open'),e.detail===0)});
m.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&r.classList.contains('menu-open')){set(false);b.focus()}});
matchMedia('(min-width:901px)').addEventListener('change',function(e){if(e.matches)set(false)});})();</script>"""
