/* site layer: collapse-all control, and the search title kept on the home page */
;(function(){function sync(v){var b=v&&v.querySelector('[data-foldall]');if(!b)return;var any=[].some.call(v.querySelectorAll('details.fold'),function(d){return d.open});b.textContent=any?b.getAttribute('data-open'):b.getAttribute('data-shut');b.setAttribute('aria-expanded',any?'true':'false')}
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-foldall]');if(!b)return;var v=b.closest('section.view')||document,ds=v.querySelectorAll('details.fold'),any=[].some.call(ds,function(d){return d.open});[].forEach.call(ds,function(d){d.open=!any});sync(v)});
document.addEventListener('toggle',function(e){var d=e.target;if(d&&d.classList&&d.classList.contains('fold'))sync(d.closest('section.view'))},true);
var T=window.ES_TITLE;function fix(){var f=document.querySelector('main>section.view');if(T&&f&&!f.hidden&&document.title!==T)document.title=T}
window.addEventListener('resize',function(){setTimeout(fix,0)});window.addEventListener('hashchange',function(){setTimeout(fix,30)});fix();setTimeout(fix,400)})();
