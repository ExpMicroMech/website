(function(){var h=document.querySelector('.topbar'),b=h.querySelector('.menu-btn');
function set(o){h.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.textContent=o?'Close':'Menu';}
b.addEventListener('click',function(){set(!h.classList.contains('open'));});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&h.classList.contains('open')){set(false);b.focus();}});
h.querySelectorAll('.sub-btn').forEach(function(s){s.addEventListener('click',function(){s.setAttribute('aria-expanded',s.parentNode.classList.toggle('expanded'));});});
var row=h.querySelector('.subnav ul'),cur=row&&row.querySelector('[aria-current]');
if(cur){row.scrollLeft+=cur.getBoundingClientRect().left-row.getBoundingClientRect().left-row.clientWidth/2+cur.offsetWidth/2;}})();
