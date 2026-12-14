
// checker
const chips=[...document.querySelectorAll('.chip')],rt=document.getElementById('rt'),rp=document.getElementById('rp'),rb=document.getElementById('rb');
chips.forEach(c=>c.onclick=()=>{c.classList.toggle('on');upd()});
function upd(){const s=chips.filter(c=>c.classList.contains('on')).map(c=>c.textContent);
let t='Tap what\'s on your report',p='Most people have two or three of these. That\'s normal and it\'s fixable.';
const neg=s.filter(x=>!/Hard|Not sure/.test(x)).length;
if(s.includes('Not sure, never checked')&&s.length===1){t='Start with the Credit Analysis';p='We pull it apart together on your free call and show you exactly what\'s there.'}
else if(neg>=3){t='Complete Premium fits best';p=`${neg} kinds of negative items means a full strategy with debt validation letters. Your first 30 minutes are free.`}
else if(neg>=1||s.includes('Hard inquiries')){t='Fresh Start fits best';p='Up to 10 hard inquiries and 5 negative accounts challenged, each with its own letter.'}
rt.textContent=t;rp.textContent=p;
rb.href='sms:+16176397975?&body='+encodeURIComponent('CREDIT'+(s.length?' - on my report: '+s.join(', '):''))}
// report flips to Disputed as you scroll
const rows=[...document.querySelectorAll('.row')],rep=document.getElementById('report');
function flip(){const r=rep.getBoundingClientRect();let t=(innerHeight*.85-r.top)/(r.height+innerHeight*.3);t=Math.max(0,Math.min(1,t));
rows.forEach((row,i)=>{const on=t>(i+1)/(rows.length+1);row.classList.toggle('done',on);row.querySelector('.st').textContent=on?'Disputed':'Negative'})}
addEventListener('scroll',flip,{passive:true});flip();
