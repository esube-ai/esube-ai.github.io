/* site layer: collapse-all control, and the search title kept on the home page */
;(function(){function sync(v){var b=v&&v.querySelector('[data-foldall]');if(!b)return;var any=[].some.call(v.querySelectorAll('details.fold'),function(d){return d.open});b.textContent=any?b.getAttribute('data-open'):b.getAttribute('data-shut');b.setAttribute('aria-expanded',any?'true':'false')}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-foldall]');if(!b)return;var v=b.closest('section.view')||document,ds=v.querySelectorAll('details.fold'),any=[].some.call(ds,function(d){return d.open});[].forEach.call(ds,function(d){d.open=!any});sync(v)});
document.addEventListener('toggle',function(e){var d=e.target;if(d&&d.classList&&d.classList.contains('fold'))sync(d.closest('section.view'))},true);
var T=window.ES_TITLE;function fix(){var f=document.querySelector('main>section.view');if(T&&f&&!f.hidden&&document.title!==T)document.title=T}
window.addEventListener('resize',function(){setTimeout(fix,0)});window.addEventListener('hashchange',function(){setTimeout(fix,30)});fix();setTimeout(fix,400)})();

/* display and type controls in the menu: colour skin, graphics quality, timeline spacing, text size. Each choice is kept on this device. */
;(function(){var R=document.documentElement,box=document.getElementById('es-ctl');if(!box)return;
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}function put(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function seg(n){return box.querySelector('.gx-seg[data-name="'+n+'"]')}
function choose(n,i){var t=seg(n)&&seg(n).querySelectorAll('[role="tab"]')[i];if(t&&t.getAttribute('aria-selected')!=='true'){quiet=true;t.click();quiet=false}}
var quiet=false,SK=['default','neon','acid','ember'],dn=box.querySelector('.gx-dn'),key=dn&&dn.getAttribute('data-key'),GF=['auto','full','lite','basic'];
/* the Light menu on the home page offers the same timeline choice */
document.addEventListener('gx-menu',function(e){if(e.detail.row==='density'){var t=seg('density').querySelectorAll('[role="tab"]')[e.detail.value==='Compact'?1:0];if(t)t.click()}});
document.addEventListener('gx-segment',function(e){var d=e.detail;if(quiet)return;
  if(d.name==='density'){R.classList.toggle('gx-on-compact',d.index===1);put('es-dense',d.index)}
  else if(d.name==='skin'){var v=SK[d.index];if(v==='default')R.removeAttribute('data-skin');else R.setAttribute('data-skin',v);if(key)put(key,v);if(window.npStarCols)npStarCols()}
  else if(d.name==='gfx'){var b=document.querySelector('#gfx [data-gfx="'+GF[d.index]+'"]');if(b)b.click()}});
/* the colour row follows the skin, whoever changed it; night belongs to the theme switch, so the row stays on the house colour */
function skinSync(){var c=R.getAttribute('data-skin'),i=SK.indexOf(c);choose('skin',i<0?0:i)}
new MutationObserver(skinSync).observe(R,{attributes:true,attributeFilter:['data-skin']});
var dial=box.querySelector('.gx-dial'),size=box.querySelector('.gx-dial')&&dial.closest('.gx-cell').querySelector('.gx-cell-s');
function sized(v){R.style.fontSize=v===100?'':v+'%';if(size)size.textContent=v+'%'}
document.addEventListener('gx-dial',function(e){if(e.detail.name==='textsize'){sized(e.detail.value);put('es-size',e.detail.step)}});
function key2(k){dial.dispatchEvent(new KeyboardEvent('keydown',{key:k,bubbles:true}))}
function boot(){skinSync();choose('gfx',Math.max(0,GF.indexOf(window.NPGFX||'auto')));
  if(get('es-dense')==='1'){R.classList.add('gx-on-compact');choose('density',1)}
  var s=parseInt(get('es-size'),10);if(dial&&s>=0&&s<=+dial.getAttribute('data-steps')&&s!==+dial.getAttribute('data-step')){key2('Home');for(var i=0;i<s;i++)key2('ArrowRight')}
  if(dial)sized(+dial.getAttribute('aria-valuenow'))}
setTimeout(boot,0);
/* the switches have no size while the menu is closed: place their thumbs when it opens */
new MutationObserver(function(){if(R.classList.contains('gx-side-open'))[60,420,900].forEach(function(t){setTimeout(function(){window.dispatchEvent(new Event('resize'))},t)})}).observe(R,{attributes:true,attributeFilter:['class']});
var gear=document.querySelector('.es-gear');if(gear)gear.addEventListener('click',function(){var t=document.getElementById('gx-side-t');if(t)t.click()});
})();
