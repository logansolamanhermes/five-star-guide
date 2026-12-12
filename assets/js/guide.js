const PAGES=JSON.parse(document.getElementById('pages-data').textContent);
const sb=document.getElementById('searchbox'),si=document.getElementById('searchinput'),sr=document.getElementById('searchresults');
function openSearch(){sb.classList.add('open');si.focus();render('')}
function render(q){sr.innerHTML=PAGES.filter(p=>(p.title+' '+p.keywords).toLowerCase().includes(q.toLowerCase())).map(p=>`<a href="${p.file}"><b>${p.num}</b> ${p.title}</a>`).join('')||'<p>No matches.</p>'}
document.getElementById('searchbtn').onclick=openSearch;
si.oninput=()=>render(si.value);
sb.onclick=e=>{if(e.target===sb)sb.classList.remove('open')};
document.addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();openSearch()}if(e.key==='Escape')sb.classList.remove('open')});
document.getElementById('burger').onclick=()=>document.getElementById('side').classList.toggle('open');
// persistent checklists
document.querySelectorAll('.check input[type=checkbox]').forEach((c,i)=>{
 const key='fivestar:'+location.pathname+':'+i;
 c.checked=localStorage.getItem(key)==='1';
 c.onchange=()=>localStorage.setItem(key,c.checked?'1':'0');
});
