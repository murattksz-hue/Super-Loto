'use strict';
const $=id=>document.getElementById(id), read=(k,v)=>JSON.parse(localStorage.getItem(k)||'null')||v;
const esc=v=>String(v).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const nums=Array.from({length:60},(_,i)=>i+1), pad=n=>String(n).padStart(2,'0');
const pages=['Kupon','Sayılar','Gökyüzü','Pano','Arşiv'], icons=['⊕','▥','☾','◫','☆'];
const tr=()=>new Date(Date.now()+10800000).toISOString(), az=(a,b)=>a-b;
const date=s=>new Date(s+'T12:00Z').toLocaleDateString('tr-TR',{day:'numeric',month:'long',weekday:'long',timeZone:'UTC'});
const btn=(key,label,cls='')=>'<button class="'+cls+'" data-do="'+esc(key)+'">'+esc(label)+'</button>';
const balls=(a,marks=[],picked=[])=>'<div class="balls">'+a.map(n=>'<span class="ball '+(marks.includes(n)?'hit':picked.includes(n)?'pin':'')+'">'+pad(n)+'</span>').join('')+'</div>';
const table=rows=>'<div class="scroll"><table>'+rows.map((r,i)=>'<tr>'+r.map(c=>i?'<td>'+esc(c)+'</td>':'<th>'+esc(String(c).replace(/_/g,' '))+'</th>').join('')+'</tr>').join('')+'</table></div>';
const options=(id,items,cur)=>'<select aria-label="'+id+'" id="'+id+'">'+items.map(k=>'<option '+(k===cur?'selected':'')+'>'+esc(k)+'</option>').join('')+'</select>';
let skyDate='',focus=47,data,day,last,tab=0,mode='Karma',count='50',kind='Çok çıkan',editing=false,onlyFav=false,timer,limit=20;
let pins=read('pins',[]),tickets=read('tickets',[]),lastSync=read('sync',''),active=false;
function note(msg){$('toast').textContent=msg;clearTimeout(timer);timer=setTimeout(()=>$('toast').textContent='',2400)}
function store(k,v){try{localStorage.setItem(k,JSON.stringify(v));return true}catch(e){note('Depolama dolu. Kayıt yapılamadı.');return false}}
function validate(d){
 if(!Number.isInteger(d.version)||d.schema!==1||!d.draws.length||!d.dates.length||!d.stats||!d.models)throw Error();
 for(const r of d.draws)if(r.length!==8||!r.slice(2).every(n=>nums.includes(n)))throw Error();
 for(const ks of Object.values(d.models)){
  if(ks.length!==10||ks.some(k=>k.length!==6||!k.every(n=>nums.includes(n))||new Set(k).size!==6))throw Error();
 }
 for(const x of d.dates)if(!/^\d{4}-\d\d-\d\d$/.test(x.date)||!x.sky||x.hours.length!==24)throw Error();
 return d;
}
function target(){
 const now=tr().slice(0,16);
 return data.dates.find(x=>now<x.date+'T21:00');
}
function sync(){
 if(active)return;
 if(!window.Loto)return note('APK içinde güncellenir');
 active=true;$('sync').textContent='Yenileniyor…';Loto.refresh();
}
window.updated=raw=>{
 active=false;$('sync').textContent='↻ Güncelle';
 try{
  const next=validate(JSON.parse(new TextDecoder().decode(Uint8Array.from(atob(raw),x=>x.charCodeAt(0)))));
  if(data&&next.draws.length<data.draws.length)throw Error();
  data=next;lastSync=tr().slice(0,16).replace('T',' ');
  store('cache',data);store('sync',lastSync);render();note('GitHub verileri güncellendi');
 }catch(e){note('Yerel veriler kullanılıyor')}
};
function ranks(){
 const rows=data.draws.slice(count==='Tümü'?0:-Number(count)).reverse();
 return nums.map(n=>{
  const delay=rows.findIndex(r=>r.slice(2).includes(n));
  return {n,f:rows.filter(r=>r.slice(2).includes(n)).length,d:delay<0?rows.length:delay};
 });
}
function order(type){
 return ranks().sort((a,b)=>(type==='Az çıkan'?a.f-b.f:type==='Geciken'?b.d-a.d:b.f-a.f)||a.n-b.n);
}
function shuffle(a){
 a=a.slice();for(let i=a.length-1;i>0;i--){let j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a;
}
function add(){
 if(!day||target()!==day){render();return note('Çekiliş değişti. Tarihi kontrol et.')}
 const old=tickets.filter(t=>t.date===day.date),used=new Set(old.map(t=>t.n.join(',')));
 const methods=Object.keys(data.models);
 const source=mode==='Karma'?shuffle(methods):methods.includes(mode)?[mode]:[];
 let n,method;
 if(pins.length===6){n=pins.slice().sort(az);method='Kendi seçimim'}
 if(!n)for(const name of source){
  const k=shuffle(data.models[name]).find(k=>pins.every(t=>k.includes(t))&&!used.has(k.join(',')));
  if(k){n=k.slice();method=name;break}
 }
 const ranked=['Çok çıkan','Az çıkan','Geciken'].includes(mode);
 const pool=ranked?order(mode).map(r=>r.n):nums;
 for(let i=0;!n&&i<150;i++){
  let base=pool;
  if(source.length&&i<100){
   const m=source[i%source.length],ks=shuffle(data.models[m]);
   base=ks[0].concat(ks[1]);method=m+' · harman';
  }else{base=pool.slice(0,ranked?Math.min(60,18+i):60);method=source.length?'Serbest · kalan seçenekler':mode+(ranked?' · '+count:'')}
  const cand=pins.concat(shuffle(base.filter(x=>!pins.includes(x))).slice(0,6-pins.length)).sort(az);
  if(cand.length===6&&!used.has(cand.join(',')))n=cand;
 }
 if(!n||used.has(n.join(',')))return note('Bu kolon zaten var. Sabit sayıları değiştir.');
 if(day!==target()){render();return note('Kapanış saati geçti')}
 if(source.length&&pins.length<6&&day!==data.dates[0])method+=' · eski veri';
 const t={n,method,date:day.date,at:tr().slice(0,16).replace('T',' '),pins:pins.slice(),fav:false,no:old.length+1};
 const next=[t,...tickets];if(!store('tickets',next))return;
 tickets=next;render();note('Kolon '+t.no+' eklendi');
}
function card(t){
 const r=data.draws.find(x=>x[1]===t.date),hit=r?r.slice(2):[];
 return '<section><div class="row"><div><b>Kolon '+t.no+'</b> · <small>'+esc(t.method)+'</small></div>'+
 btn('fav'+tickets.indexOf(t),t.fav?'★':'☆','star')+'</div>'+balls(t.n,hit,t.pins)+
 '<p class="tiny">'+esc(t.date)+' çekilişi · '+esc(t.at)+' TR</p>'+
 (r?'<strong class="light">'+t.n.filter(x=>hit.includes(x)).length+' eşleşme</strong>':'')+'</section>';
}
function hero(sky,dayOverride){
 if(!day)return '<section>Takvim bitti. GitHub verilerini güncelle.</section>';
 const d=(dayOverride||day).date;
 return '<section class="hero '+(sky?'astro':'')+'"><svg viewBox="0 0 130 115" aria-hidden="true"><circle cx="70" cy="49" r="45" fill="none" stroke="#ffffff30" stroke-dasharray="2 5"/><circle cx="70" cy="49" r="31" fill="'+(sky?'#f7d092':'#bef985')+'"/><ellipse cx="70" cy="50" rx="56" ry="12" transform="rotate(-32 70 50)" fill="none" stroke="#fbf5d7" stroke-width="2"/><path d="M23 14l2 7 7 2-7 2-2 7-2-7-7-2 7-2z" fill="white"/></svg>'+
 '<div class="label">'+(sky?'Ankara · Gökyüzü':'Sıradaki çekiliş')+'</div><h1 style="max-width:74%">'+esc(date(d))+'</h1><div class="tags"><span class="tag">Kapanış 21.00</span><span class="tag">Çekiliş 21.30</span><span class="tag">'+d.slice(0,4)+' · TR</span></div></section>';
}
function home(){
 const list=day?tickets.filter(t=>t.date===day.date):[];
 const modes=['Karma',...Object.keys(data.models),'Çok çıkan','Az çıkan','Geciken','Serbest'];
 if(!modes.includes(mode))mode='Karma';
 return hero(false)+(day!==data.dates[0]?'<p class="gold">Yeni analiz bekleniyor. Model kolonları #'+last[0]+' sonrası arşivden gelir.</p>':'')+
 '<div class="row"><b>Kolon yöntemi</b><small>Son veri #'+last[0]+'</small></div>'+options('method',modes,mode)+
 '<div class="row">'+btn('edit',(editing?'Kapat':'+ Sayı seç')+'  ·  '+pins.length+'/6','choice')+btn('reset','Seçimi sıfırla')+'</div>'+
 (editing?'<p>Seçilenler her kolonda sabit kalır. Altısını da kendin seçebilirsin.</p><div class="grid">'+nums.map(n=>btn('pin'+n,pad(n),pins.includes(n)?'on':'')).join('')+'</div>':pins.length?'<p class="gold">Sabit sayılar · '+pins.map(pad).join('  ')+'</p>':'')+
 (day?btn('add','＋  Kupon üret','primary'):'')+'<p class="center tiny">Her dokunuş bir kolon ekler · Satın alma yapılmaz</p>'+
 '<h2>Kolonlarım · '+list.length+'</h2>'+(list.length?list.slice(0,12).map(card).join('')+(list.length>12?btn('archive','Arşivde tümünü gör'):''):
 '<section><b>Son sonuç · #'+last[0]+'</b><p>'+last[1]+'</p>'+balls(last.slice(2))+'</section>')+
 '<p>Karma, farklı yöntemlerden seçer. Hazır kolonlar biterse veya sabit sayılarla uyuşmazsa model sayıları harmanlanır.</p>';
}
function detail(){
 const draws=data.draws.slice(count==='Tümü'?0:-Number(count));
 const hits=draws.filter(r=>r.slice(2).includes(focus)),pairs=Array(61).fill(0);
 hits.forEach(r=>r.slice(2).forEach(n=>pairs[n]++));
 const top=nums.filter(n=>n!==focus&&pairs[n]).sort((a,b)=>pairs[b]-pairs[a]).slice(0,5);
 const lastHit=hits[hits.length-1];
 return '<section><div class="row"><b>Sayı incele</b><div>'+options('number',nums.map(pad),pad(focus))+'</div>'+btn('pin'+focus,pins.includes(focus)?'✓ Sabit':'＋ Sabitle')+'</div>'+
 '<p>'+hits.length+' kez çıktı · Son görülme '+(lastHit?esc(lastHit[1]):'yok')+'</p>'+
 (top.length?'<small>En sık birlikte çıkanlar · adet</small><div class="tags">'+top.map(n=>'<span class="tag">'+pad(n)+' · '+pairs[n]+'</span>').join('')+'</div>':'')+'</section>';
}
function numbers(){
 const rr=order(kind),metric=kind==='Geciken'?'d':'f',max=Math.max(1,...rr.map(r=>r[metric]));
 return '<h1>Sayı analizi</h1><div class="row">'+options('period',['10','25','50','100','250','Tümü'],count)+options('rank',['Çok çıkan','Az çıkan','Geciken'],kind)+'</div>'+
 '<p>'+(count==='Tümü'?'Tüm': 'Son '+count)+' çekiliş · '+(metric==='d'?'Son görülmeden beri çekiliş sayısı, seçilen dönemle sınırlı':'Çıkış adedi')+'</p>'+detail()+'<p>＋ ile kuponuna sayı sabitle.</p>'+
 '<section>'+rr.map(r=>'<div class="row rank"><b class="num">'+pad(r.n)+'</b><span class="bar"><i style="width:'+100*r[metric]/max+'%"></i></span><b>'+r[metric]+'</b>'+btn('pin'+r.n,pins.includes(r.n)?'✓':'＋',pins.includes(r.n)?'on':'')+'</div>').join('')+'</section>';
}
function sky(){
 if(!day)return hero(true);
 const d=data.dates.find(x=>x.date===skyDate)||day,rows=d.hours;
 const slots=rows.filter((r,i)=>['Jüpiter','Venüs'].includes(r[2])&&r[0]<'21:00'&&(i===0||r[0]>=rows[0][0]));
 const groups=(data.astro||[]).filter(r=>d.sky[r[0]]===r[1]).map(r=>{
  const top=nums.slice().sort((a,b)=>Number(r[b+2])-Number(r[a+2])).slice(0,5);
  return [r[0]+' · '+r[1],r[2],top.map(pad).join(' ')];
 });
 return options('skyDate',data.dates.map(x=>x.date),d.date)+hero(true,d)+'<h2>Çekiliş anı · 21.30</h2><div class="split">'+Object.entries(d.sky).map(([k,v])=>'<div><small>'+esc(k)+'</small><strong>'+esc(v)+'</strong></div>').join('')+'</div>'+
 '<h2>Jüpiter ve Venüs</h2><section>'+slots.map(r=>'<p class="row"><b class="gold">'+(r[2]==='Jüpiter'?'♃ ':'♀ ')+esc(r[2])+'</b>'+esc(r[0])+' – '+esc(r[1]>'21:00'||r[1]<r[0]?'21:00':r[1])+'</p>').join('')+'</section>'+
 '<p>Gün doğumundan satış kapanışına kadar · Geleneksel yorumlar kazanma olasılığını artırmaz.</p>'+
 '<details><summary>Aynı gökyüzü koşullarında en sık çıkanlar</summary><p>Her satır tek bir özelliğe göre geçmişi özetler. Eşit sayıda çıkanlarda küçük sayı önce gösterilir.</p>'+table([['Özellik','Çekiliş','İlk 5 sayı'],...groups])+'</details>'+
 '<details><summary>24 gezegen saati</summary>'+table([['Başlangıç','Bitiş','Gezegen'],...rows])+'</details>';
}
function panel(){
 const fields=[['rules','Kural karnesi'],['cycles','Döngüler'],['windows','Pencere analizi'],['lists','Sayı listeleri'],['filters','Filtreler'],['differences','Yöntem karşılaştırması'],['monte','Monte Carlo']];
 const draw=data.draws.slice().reverse();
 return '<h1>Analiz panosu</h1><section><div class="label">Son çekiliş · #'+last[0]+'</div><p>'+esc(last[1])+'</p>'+balls(last.slice(2))+'</section>'+
 '<h2>Yöntem performansı</h2><p>En az bir kolonda 3+ ve 4+ isabet olan çekilişler. Vekil, yöntemin hızlı sürümüdür.</p>'+
 ['gecmis','ileri'].map(k=>'<section><h3>'+(k==='gecmis'?'Geçmiş simülasyonu':'Önceden kaydedilenler')+'</h3>'+
 (data.stats[k].length?table([['Yöntem','3+ %','4+ adet','Toplam'],...data.stats[k].map(r=>[r[0],(r[2]*100/r[1]).toFixed(2),r[3],r[1]])]):'<p>Henüz sonuç yok.</p>')+'</section>').join('')+
 fields.map(([k,title])=>'<details><summary>'+title+'</summary>'+table(data[k])+'</details>').join('')+
 '<details><summary>Çekiliş geçmişi · '+draw.length+'</summary>'+table([['No','Tarih','Sayılar'],...draw.map(r=>[r[0],r[1],r.slice(2).join(' · ')])])+'</details>'+
 '<h2>GitHub · Super-Loto</h2><p>Son eşitleme · '+esc(lastSync||'APK içindeki veri')+'</p>'+
 '<div class="row">'+btn('repo','Repoyu aç')+btn('apk',data.version>1?'Yeni APK indir':'APK · v1.0')+'</div>';
}
function archive(){
 const list=tickets.filter(t=>!onlyFav||t.fav);
 const results=new Map(data.draws.map(r=>[r[1],r.slice(2)]));
 const matches=list.filter(t=>results.has(t.date)).map(t=>t.n.filter(n=>results.get(t.date).includes(n)).length);
 return '<h1>Kolon arşivi</h1><div class="row">'+btn('all','Hepsi · '+tickets.length,onlyFav?'':'on')+btn('stars','★ Favoriler',onlyFav?'on':'')+'</div>'+
 (matches.length?'<section><b>Kişisel karne</b><p>'+matches.length+' sonuçlanan kolon · En iyi '+Math.max(...matches)+' · 3+ bilen '+matches.filter(n=>n>=3).length+'</p></section>':'')+
 '<p>Kolonlar bu cihazda saklanır. Sonuçlar geldiğinde eşleşmeler yeşil görünür.</p>'+
 (list.length?list.slice(0,limit).map(card).join(''):'<section>Henüz kayıt yok.</section>')+
 (list.length>limit?btn('more','Daha fazla göster'):'');
}
function render(){
 last=data.draws[data.draws.length-1];day=target();
 $('nav').innerHTML=pages.map((p,i)=>'<button data-do="tab'+i+'" class="'+(tab===i?'sel':'')+'"><b>'+icons[i]+'</b>'+p+'</button>').join('');
 $('page').innerHTML=(data.version>1?btn('apk','Yeni APK sürümü mevcut','gold'):'')+
 [home,numbers,sky,panel,archive][tab]()+'<p class="tiny center">18+ · Çekilişler bağımsızdır. Tahmin garantisi yoktur.</p>';
}
function go(i){tab=i;editing=false;render();window.scrollTo(0,0)}
document.addEventListener('click',e=>{
 const b=e.target.closest('button');if(!b)return;
 const k=b.dataset.do;
 if(k==='sync')return sync();
 if(!data)return;
 if(k.startsWith('tab'))return go(+k.slice(3));
 if(k==='add')return add();
 if(k==='edit')editing=!editing;
 if(k==='archive')return go(4);
 if(k==='reset'){pins=[];store('pins',pins)}
 if(k.startsWith('pin')){
  const n=+k.slice(3);
  if(pins.includes(n))pins=pins.filter(i=>i!==n);
  else if(pins.length<6)pins.push(n);
  else return note('En fazla 6 sayı seçebilirsin');
  pins.sort(az);store('pins',pins);
 }
 if(k.startsWith('fav')){
  const t=tickets[+k.slice(3)];t.fav=!t.fav;store('tickets',tickets);
 }
 if(k==='more')limit+=20;
 if(k==='stars'||k==='all'){onlyFav=k==='stars';limit=20}
 if(k==='repo'||k==='apk'){if(window.Loto)Loto.open(k==='apk');return}
 render();
});
document.addEventListener('change',e=>{
 if(e.target.id==='skyDate')skyDate=e.target.value;
 if(e.target.id==='number')focus=+e.target.value;
 if(e.target.id==='period')count=e.target.value;
 if(e.target.id==='rank')kind=e.target.value;
 if(e.target.id==='method')mode=e.target.value;
 render();
});
window.back=()=>{if(editing){editing=false;render();return true}if(tab){go(0);return true}return false};
window.wake=()=>{if(data&&target()!==day)render()};
setInterval(window.wake,10000);
(async()=>{
 try{data=validate(read('cache',null))}catch(e){data=validate(await (await fetch('data.json')).json())}
 render();if(window.Loto)sync();
})().catch(()=>{$('page').textContent='Veri okunamadı. Güncelle düğmesine dokun.'});
