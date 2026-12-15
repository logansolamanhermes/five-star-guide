const PAGES=(()=>{try{return JSON.parse(document.getElementById('pages-data').textContent)}catch(e){return[]}})();
const sb=document.getElementById('searchbox'),si=document.getElementById('searchinput'),sr=document.getElementById('searchresults'),sc=document.getElementById('searchcount');
let lastFocus=null;
function openSearch(){lastFocus=document.activeElement;sb.classList.add('open');si.focus();render(si.value)}
function closeSearch(){sb.classList.remove('open');if(lastFocus)lastFocus.focus()}
function render(q){
  const toks=q.toLowerCase().replace(/['’]/g,'').split(/\s+/).filter(Boolean);
  const hits=PAGES.filter(p=>{const hay=(p.title+' '+p.keywords).toLowerCase().replace(/['’]/g,'');return toks.every(t=>hay.includes(t))});
  sr.innerHTML=hits.map(p=>`<a href="${p.file}"><b>${p.num}</b> ${p.title}</a>`).join('')||'<p>No matches.</p>';
  if(sc)sc.textContent=hits.length+' of '+PAGES.length+' sections';
}
document.getElementById('searchbtn').onclick=openSearch;
si.oninput=()=>render(si.value);
si.onkeydown=e=>{if(e.key==='Enter'){const a=sr.querySelector('a');if(a)location.href=a.getAttribute('href')}};
sb.onclick=e=>{if(e.target===sb)closeSearch()};
document.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}
  if(e.key==='Escape'&&sb.classList.contains('open'))closeSearch();
});
const burger=document.getElementById('burger'),side=document.getElementById('side');
burger.onclick=()=>{const open=side.classList.toggle('open');burger.setAttribute('aria-expanded',open);burger.setAttribute('aria-label',open?'Close navigation':'Open navigation')};
// persistent checklists (stable keys by item text hash; storage failures tolerated)
function hash(t){let h=0;for(let i=0;i<t.length;i++)h=(h*31+t.charCodeAt(i))|0;return h}
document.querySelectorAll('.check input[type=checkbox]').forEach(c=>{
  const label=c.closest('li')?c.closest('li').textContent.trim().slice(0,80):'';
  const key='fivestar:check:'+hash(label);
  try{c.checked=localStorage.getItem(key)==='1'}catch(e){}
  c.onchange=()=>{try{localStorage.setItem(key,c.checked?'1':'0')}catch(e){}};
  const span=c.parentElement.querySelector('span');
  if(span){span.style.cursor='pointer';span.onclick=()=>{c.checked=!c.checked;c.onchange()}}
});
