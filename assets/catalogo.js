/* Edital no Ponto: busca, filtros e ordenação do catálogo (sem dependências) */
(function(){
 var grid=document.getElementById('grid');if(!grid)return;
 var cards=[].slice.call(grid.querySelectorAll('.card'));
 var F=['area','banca','uf','nivel'];var st={q:'',sort:'prova'};F.forEach(function(f){st[f]=[]});
 var hoje=new Date();hoje.setHours(0,0,0,0);
 function norm(s){return(s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9 ]/g,' ')}
 // contagem regressiva da prova
 cards.forEach(function(c){var d=c.dataset.prova,el=c.querySelector('.dt em');if(!d||!el)return;var p=new Date(d+'T00:00:00');var n=Math.round((p-hoje)/864e5);
  el.textContent=n>1?'faltam '+n+' dias':n===1?'· é amanhã':n===0?'· é hoje':'· prova realizada';});
 var qIn=[].slice.call(document.querySelectorAll('[data-busca]'));
 var cnt=document.getElementById('cnt'),vazio=document.getElementById('vazio'),sel=document.getElementById('ordem');
 function apply(push){
  var q=norm(st.q).split(' ').filter(Boolean),n=0;
  cards.forEach(function(c){var ok=F.every(function(f){return!st[f].length||st[f].indexOf(c.dataset[f])>-1});
   if(ok&&q.length){var t=norm(c.dataset.txt+' '+c.textContent);ok=q.every(function(w){return t.indexOf(w)>-1})}
   c.hidden=!ok;if(ok)n++;});
  var arr=cards.slice().sort(function(a,b){
   if(st.sort==='preco')return(+a.dataset.preco)-(+b.dataset.preco);
   if(st.sort==='az')return a.dataset.nome.localeCompare(b.dataset.nome,'pt');
   if(st.sort==='novos')return(b.dataset.add||'').localeCompare(a.dataset.add||'');
   return(a.dataset.prova||'9999').localeCompare(b.dataset.prova||'9999');});
  arr.forEach(function(c){grid.appendChild(c)});
  if(cnt)cnt.innerHTML='<b>'+n+'</b> '+(n===1?'material encontrado':'materiais encontrados');
  if(vazio)vazio.hidden=n>0;grid.hidden=n===0;
  if(push!==false){var u=new URLSearchParams();if(st.q)u.set('q',st.q);F.forEach(function(f){if(st[f].length)u.set(f,st[f].join(','))});if(st.sort!=='prova')u.set('ordem',st.sort);
   var s=u.toString();history.replaceState(null,'',location.pathname+(s?'?'+s:'')+location.hash);}
 }
 // estado inicial vindo da URL (?area=policia&uf=SP&q=pm)
 var p=new URLSearchParams(location.search);st.q=p.get('q')||'';st.sort=p.get('ordem')||'prova';
 F.forEach(function(f){st[f]=(p.get(f)||'').split(',').filter(Boolean)});
 qIn.forEach(function(i){i.value=st.q;i.addEventListener('input',function(){st.q=i.value;qIn.forEach(function(o){if(o!==i)o.value=i.value});apply()})});
 document.querySelectorAll('.flt input[type=checkbox]').forEach(function(b){b.checked=st[b.name].indexOf(b.value)>-1;
  b.addEventListener('change',function(){var a=st[b.name],i=a.indexOf(b.value);if(b.checked&&i<0)a.push(b.value);if(!b.checked&&i>-1)a.splice(i,1);apply()})});
 if(sel){sel.value=st.sort;sel.addEventListener('change',function(){st.sort=sel.value;apply()})}
 var clr=document.getElementById('limpar');if(clr)clr.addEventListener('click',function(){F.forEach(function(f){st[f]=[]});st.q='';qIn.forEach(function(i){i.value=''});document.querySelectorAll('.flt input').forEach(function(b){b.checked=false});apply()});
 var ft=document.getElementById('flt-t'),fl=document.getElementById('flt');if(ft)ft.addEventListener('click',function(){var o=fl.classList.toggle('open');ft.setAttribute('aria-expanded',o)});
 // busca do topo: rola até o catálogo
 var hf=document.getElementById('hero-busca');if(hf)hf.addEventListener('submit',function(e){e.preventDefault();document.getElementById('concursos').scrollIntoView()});
 // atalhos de área no topo
 document.querySelectorAll('[data-atalho]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var kv=a.dataset.atalho.split('=');F.forEach(function(f){st[f]=[]});st[kv[0]]=[kv[1]];
  document.querySelectorAll('.flt input').forEach(function(b){b.checked=st[b.name].indexOf(b.value)>-1});apply();document.getElementById('concursos').scrollIntoView()})});
 apply(false);
})();
/* menu no celular */
(function(){var t=document.getElementById('mn-t'),m=document.getElementById('mn');if(!t)return;t.addEventListener('click',function(){var o=m.classList.toggle('open');t.setAttribute('aria-expanded',o)});})();
