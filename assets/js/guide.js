const PAGES=(()=>{try{return JSON.parse(document.getElementById('pages-data').textContent)}catch(e){return[]}})();
const sb=document.getElementById('searchbox'),si=document.getElementById('searchinput'),sr=document.getElementById('searchresults'),sc=document.getElementById('searchcount');
let lastFocus=null;
function openSearch(){lastFocus=document.activeElement;sb.classList.add('open');document.querySelector('.layout').inert=true;document.querySelector('.masthead').inert=true;si.focus();render(si.value)}
function closeSearch(){sb.classList.remove('open');document.querySelector('.layout').inert=false;document.querySelector('.masthead').inert=false;if(lastFocus)lastFocus.focus()}
function render(q){
  const toks=q.toLowerCase().replace(/['’]/g,'').split(/\s+/).filter(Boolean);
  const hits=PAGES.filter(p=>{const hay=(p.title+' '+p.keywords).toLowerCase().replace(/['’]/g,'');return toks.every(t=>hay.includes(t))});
  sr.textContent='';if(!hits.length){const e=document.createElement('p');e.textContent='No matches.';sr.appendChild(e)}hits.forEach(p=>{const a=document.createElement('a');a.href=p.file;const b=document.createElement('b');b.textContent=p.num;a.append(b,document.createTextNode(' '+p.title));sr.appendChild(a)});
  if(sc)sc.textContent=hits.length+' of '+PAGES.length+' sections';
}
document.getElementById('searchbtn').onclick=openSearch;
si.oninput=()=>render(si.value);
si.onkeydown=e=>{if(e.key==='Enter'){const a=sr.querySelector('a');if(a)location.href=a.getAttribute('href')}if(e.key==='ArrowDown'){e.preventDefault();const a=sr.querySelector('a');if(a)a.focus()}};
sr.onkeydown=e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();const links=[...sr.querySelectorAll('a')];const i=links.indexOf(document.activeElement);const n=e.key==='ArrowDown'?links[i+1]:links[i-1];if(n)n.focus();else if(e.key==='ArrowUp')si.focus()}};
sb.onclick=e=>{if(e.target===sb)closeSearch()};
document.addEventListener('keydown',e=>{
  if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}
  if(e.key==='Escape'&&sb.classList.contains('open'))closeSearch();
});
const burger=document.getElementById('burger'),side=document.getElementById('side');
function setNav(open){side.classList.toggle('open',open);burger.setAttribute('aria-expanded',open);burger.setAttribute('aria-label',open?'Close navigation':'Open navigation');if(open){const a=side.querySelector('a');if(a)a.focus()}else burger.focus()}
burger.onclick=()=>setNav(!side.classList.contains('open'));
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&side.classList.contains('open'))setNav(false)});
// persistent checklists (keys by page + item index; storage failures tolerated)
document.querySelectorAll('.check input[type=checkbox]').forEach((c,idx)=>{
  const key='fivestar:check:'+location.pathname+':'+idx;
  try{c.checked=localStorage.getItem(key)==='1'}catch(e){}
  c.onchange=()=>{try{localStorage.setItem(key,c.checked?'1':'0')}catch(e){}};
  const span=c.parentElement.querySelector('span');
  if(span){span.style.cursor='pointer';span.onclick=()=>{if(window.getSelection&&String(window.getSelection()))return;c.checked=!c.checked;c.onchange()}}
});
