/* دروس — app */
(function(){
"use strict";
var ICONS={play:'<svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg>',pause:'<svg viewBox="0 0 24 24"><path d="M6 5h4v14H6zM14 5h4v14h-4z"/></svg>'};
var $=function(s,r){return (r||document).querySelector(s)};
var $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
var LS={
  get:function(k,d){try{var v=localStorage.getItem(DARSP+k);return v==null?d:JSON.parse(v)}catch(e){return d}},
  set:function(k,v){try{localStorage.setItem(DARSP+k,JSON.stringify(v))}catch(e){}}
};

/* ---------- theme ---------- */
function applyTheme(t){document.documentElement.setAttribute('data-theme',t==='night'?'night':'day');$('#themeBtn').setAttribute('aria-pressed',t==='night'?'true':'false')}
applyTheme(LS.get('theme','day'));
$('#themeBtn').addEventListener('click',function(){var t=document.documentElement.getAttribute('data-theme')==='night'?'day':'night';applyTheme(t);LS.set('theme',t)});

/* ---------- router ---------- */
var state={view:'home',mat:null};
function show(view,mat,scrollTo){
  state.view=view;state.mat=mat||null;
  $$('.view').forEach(function(v){v.classList.remove('on')});
  var el=view==='home'?$('#view-home'):$('#mat-'+mat);
  el.classList.add('on');
  if(scrollTo){var t=document.getElementById(scrollTo);if(t){setTimeout(function(){t.scrollIntoView({block:'start',behavior:'smooth'})},30)}}
  else{var head=el.querySelector('.mathead,.hero,.mat-hero')||el;setTimeout(function(){head.scrollIntoView({block:'start',behavior:'smooth'})},30)}
  if(view==='material'){startSpy(mat)} 
  location.hash=view==='home'?'':('m='+mat);
}
$$('[data-go]').forEach(function(b){b.addEventListener('click',function(){var g=b.getAttribute('data-go');if(g==='home')show('home');else show('material',g)})});
document.addEventListener('click',function(e){
  var s=e.target.closest?e.target.closest('[data-scroll]'):null;
  if(s){var t=document.getElementById(s.getAttribute('data-scroll'));if(t)t.scrollIntoView({block:'start',behavior:'smooth'})}
});

/* ---------- scroll spy + sheet ---------- */
var spyObs=null;
function startSpy(mat){
  if(spyObs)spyObs.disconnect();
  var bar=$('#mat-'+mat+' .secsheet-bar');if(!bar)return;
  var crumb=$('.crumb',bar),num=$('.num',bar);
  var secs=$$('#mat-'+mat+' section.sec, #mat-'+mat+' .cheat');
  spyObs=new IntersectionObserver(function(es){
    es.forEach(function(e){
      if(e.isIntersecting){
        var n=e.target.getAttribute('data-n')||'';var t=e.target.getAttribute('data-t')||'';
        num.textContent=n;crumb.textContent=t;
      }
    });
  },{rootMargin:'-30% 0px -55% 0px'});
  secs.forEach(function(s){spyObs.observe(s)});
  var st=$('#mat-'+mat+' .secsheet-bar');
  window.addEventListener('scroll',function(){st.classList.toggle('stuck',st.getBoundingClientRect().top<=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--top-h'))+1)},{passive:true});
}
/* sheet */
var scrim=$('#scrim'),sheet=$('#sheet');
function openSheet(mat){
  var list=$('#sheetList');list.innerHTML='';
  var secs=$$('#mat-'+mat+' [data-sheet]');
  secs.forEach(function(s){
    var b=document.createElement('button');b.className='shitem';
    b.innerHTML='<span class="n">'+s.getAttribute('data-n')+'</span><span class="t"></span>';
    $('.t',b).textContent=s.getAttribute('data-t');
    b.addEventListener('click',function(){closeOverlays();s.scrollIntoView({block:'start'})});
    list.appendChild(b);
  });
  scrim.classList.add('on');sheet.classList.add('on');
}
$$('.secsheet-bar button').forEach(function(b){b.addEventListener('click',function(){openSheet(b.getAttribute('data-mat'))})});
function closeOverlays(){scrim.classList.remove('on');sheet.classList.remove('on');drawer.classList.remove('on')}
scrim.addEventListener('click',closeOverlays);

/* ---------- french additions toggle ---------- */
var frT=LS.get('fradd',false);
function applyFr(){$$('#mat-fr section.sec[data-orig="1"]').forEach(function(s){s.style.display=frT?'none':''});var b=$('#frToggle');if(b){b.classList.toggle('on',frT);b.setAttribute('aria-pressed',frT?'true':'false')}}
var frB=$('#frToggle');if(frB){frB.addEventListener('click',function(){frT=!frT;LS.set('fradd',frT);applyFr()});applyFr()}

/* ---------- audio ---------- */
var STREAM=typeof SITE_STREAM!=='undefined'?SITE_STREAM:null;
var AU=window.AU={el:new Audio(),aid:null,btn:null,urls:{},speeds:[1,1.25,1.5,2],si:0,curFile:null};
AU.el.preload='none';
function urlFor(aid){if(!AU.urls[aid]){AU.urls[aid]='data:audio/ogg;base64,'+AUDX[aid]}return AU.urls[aid]}
function fmt(t){if(!isFinite(t))return'0:00';t=Math.max(0,Math.floor(t));var m=Math.floor(t/60),s=t%60;return m+':'+(s<10?'0':'')+s}
function paintBtns(){
  $$('.pl').forEach(function(b){b.classList.toggle('playing',b.getAttribute('data-aid')===AU.aid&&!AU.el.paused)});
  var p=$('#pToggle');if(p){p.innerHTML=AU.el.paused?ICONS.play:ICONS.pause}
}
function setTitle(){
  var info=AIDMAP[AU.aid]||{};
  $('#pTitle').textContent=info.t||'';
  $('#pSub').textContent=info.s||'';
}
function play(aid){
  var has=STREAM?!!(STREAM.map&&STREAM.map[aid]):!!AUDX[aid];
  if(!aid||!has)return;
  if(AU.aid===aid){if(AU.el.paused){AU.el.play()}else{AU.el.pause()}paintBtns();return}
  AU.aid=aid;
  if(STREAM){
    var m=STREAM.map[aid];
    if(AU.curFile!==m.f){
      AU.curFile=m.f;AU.el.src=STREAM.base+m.f;
      var h=function(){AU.el.removeEventListener('loadedmetadata',h);if(AU.aid===aid){AU.el.currentTime=m.off;AU.el.play()}};
      AU.el.addEventListener('loadedmetadata',h);
      AU.el.load();
    }else{AU.el.currentTime=m.off;AU.el.play()}
  }else{AU.el.src=urlFor(aid);AU.el.play()}
  setTitle();
  $('#pbar').classList.add('show');updDock();
  paintBtns();
}
document.addEventListener('click',function(e){
  var b=e.target.closest?e.target.closest('.pl'):null;
  if(b){e.preventDefault();play(b.getAttribute('data-aid'))}
});
AU.el.addEventListener('play',paintBtns);
AU.el.addEventListener('pause',paintBtns);
AU.el.addEventListener('ended',function(){paintBtns()});
AU.el.addEventListener('timeupdate',function(){
  var d=AU.el.duration,c=AU.el.currentTime;
  $('#pCur').textContent=fmt(c);$('#pDur').textContent=fmt(d);
  var r=d?c/d:0;$('#pFill').style.width=(r*100)+'%';$('#pKnob').style.insetInlineStart='calc('+(r*100)+'% - 7px)';
});
$('#pToggle').addEventListener('click',function(){if(AU.aid){AU.el.paused?AU.el.play():AU.el.pause()}});
$('#pBack').addEventListener('click',function(){AU.el.currentTime=Math.max(0,AU.el.currentTime-10)});
$('#pFwd').addEventListener('click',function(){AU.el.currentTime=Math.min(AU.el.duration||0,AU.el.currentTime+10)});
$('#pSpeed').addEventListener('click',function(){AU.si=(AU.si+1)%AU.speeds.length;AU.el.playbackRate=AU.speeds[AU.si];$('#pSpeed').textContent=AU.speeds[AU.si]+'x'});
$('#pClose').addEventListener('click',function(){AU.el.pause();AU.aid=null;$('#pbar').classList.remove('show');updDock();paintBtns()});
var seek=$('#pSeek'),dragging=false;
function seekTo(e){
  var r=$('.rail',seek).getBoundingClientRect();
  var x=(e.touches?e.touches[0].clientX:e.clientX);
  var ratio=Math.min(1,Math.max(0,(r.right-x)/r.width)); /* rtl */
  if(isFinite(AU.el.duration))AU.el.currentTime=ratio*AU.el.duration;
}
seek.addEventListener('pointerdown',function(e){dragging=true;seek.setPointerCapture(e.pointerId);seekTo(e)});
seek.addEventListener('pointermove',function(e){if(dragging)seekTo(e)});
seek.addEventListener('pointerup',function(){dragging=false});
function updDock(){
  var h=$('#pbar').classList.contains('show')?$('#pbar').offsetHeight:0;
  document.documentElement.style.setProperty('--dock-h',h+'px');
}
window.addEventListener('resize',updDock);

/* ---------- quiz ---------- */
var QZ={id:null,i:0,score:0,done:false};
function shuf(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t}return a}
function openQuiz(id){
  var q=QUIZZES[id];if(!q)return;
  QZ={id:id,i:0,score:0,done:false};
  QZ.items=q.q.map(function(item){
    var idx=shuf(item.o.map(function(_,i){return i}));
    var w={};idx.forEach(function(orig,j){if(item.w&&item.w[orig])w[j]=item.w[orig]});
    return {q:item.q,o:idx.map(function(i){return item.o[i]}),a:idx.indexOf(item.a),w:w};
  });
  $('#qTitle').textContent=q.title||'اختبار سريع';
  $('#qwrap').classList.add('on');document.body.style.overflow='hidden';
  renderQ();
}
function renderQ(){
  var q=QUIZZES[QZ.id],item=QZ.items[QZ.i];
  $('#qProg').textContent=(QZ.i+1)+' / '+q.q.length;
  var b=$('#qBody');b.innerHTML='';
  var p=document.createElement('p');p.className='qq';p.textContent=item.q;b.appendChild(p);
  item.o.forEach(function(opt,oi){
    var ob=document.createElement('button');ob.className='qopt';ob.type='button';ob.textContent=opt;
    ob.addEventListener('click',function(){
      if(ob.disabled)return;
      $$('.qopt',b).forEach(function(x){x.disabled=true});
      var ok=oi===item.a;
      if(ok)QZ.score++;
      ob.classList.add(ok?'ok':'bad');
      $$('.qopt',b)[item.a].classList.add('ok');
      /* explanations: selected + correct (deduped) */
      var seen={};
      [[oi,'اختيارك'],[item.a,'الصحيح']].forEach(function(pair){
        var idx=pair[0];if(idx==null||seen[idx])return;seen[idx]=1;
        var w=document.createElement('div');w.className='qwhy on';
        w.innerHTML='<b>'+pair[1]+':</b> '+(item.w&&item.w[idx]?item.w[idx]:'');
        ob.parentNode.insertBefore(w,$$('.qopt',b)[idx].nextSibling);
      });
      $('#qNext').textContent=QZ.i===q.q.length-1?'النتيجة':'التالي';
    });
    b.appendChild(ob);
  });
  $('#qNext').textContent='التالي';
}
$('#qNext').addEventListener('click',function(){
  var q=QUIZZES[QZ.id];if(!q)return;
  if(QZ.i>=q.q.length){openQuiz(QZ.id);return} /* score screen -> retry */
  if(QZ.i<q.q.length-1){QZ.i++;renderQ()}
  else{
    var b=$('#qBody');b.innerHTML='<div class="qscore"><div class="big">'+QZ.score+' / '+q.q.length+'</div><div class="cap">أعد المحاولة لتثبيت المعلومة</div></div>';
    $('#qProg').textContent='النتيجة';$('#qNext').textContent='إعادة';
    QZ.i=q.q.length; /* score screen */
  }
});
$('#qClose').addEventListener('click',function(){$('#qwrap').classList.remove('on');document.body.style.overflow=''});
$('#qwrap').addEventListener('click',function(e){if(e.target===this)this.classList.remove('on'),document.body.style.overflow=''});
document.addEventListener('click',function(e){
  var b=e.target.closest?e.target.closest('[data-qz]'):null;
  if(b)openQuiz(b.getAttribute('data-qz'));
});

/* ---------- live mode ---------- */
var LIVE={on:false,mat:null,i:0,anchor:null};
var liveEl=$('#live'),lvbody=$('#lvbody'),drawer=$('#drawer');
function deckOf(mat){return DECKS[mat]}
function posStore(){return LS.get('livepos',{})}
function savePos() {var p=posStore();p[LIVE.mat]=LIVE.i;LS.set('livepos',p)}
function moveIn(el){LIVE.anchor={p:el.parentNode,n:el.nextSibling};lvbody.appendChild(el)}
function moveOut(){if(LIVE.anchor&&LIVE.anchor.p){LIVE.anchor.p.insertBefore(lvbody.firstChild,LIVE.anchor.n);LIVE.anchor=null}}
var DECK_ORDER=window.DECK_ORDER=[]; /* filled at build: lesson ids in order */
function deckNext(mat){var i=DECK_ORDER.indexOf(mat);return i>=0&&i<DECK_ORDER.length-1?DECK_ORDER[i+1]:null}
function deckPrev(mat){var i=DECK_ORDER.indexOf(mat);return i>0?DECK_ORDER[i-1]:null}
function renderLive(){
  var d=deckOf(LIVE.mat),it=d.items[LIVE.i];
  $('#lvMat').textContent=d.name;$('#lvDot').style.background='';
  liveEl.className='live on acc-'+((DECKS[LIVE.mat]||{}).acc||DECK_ACC);
  $('#lvCount').textContent=(LIVE.i+1)+' / '+d.items.length;
  $('#lvTitle').textContent=it.title;
  var pb=$('#lvPlay');
  if(it.aid){pb.style.display='';pb.setAttribute('data-aid',it.aid)}else{pb.style.display='none';pb.removeAttribute('data-aid')}
  moveIn(document.getElementById(it.el));
  var card=lvbody.firstChild;if(card){card.classList.remove('lvgo');void card.offsetWidth;card.classList.add('lvgo')}
  lvbody.scrollTop=0;
  $('.nv-prev',liveEl).disabled=LIVE.i===0&&!deckPrev(LIVE.mat);
  $('.nv-next',liveEl).disabled=LIVE.i===d.items.length-1&&!deckNext(LIVE.mat);
  savePos();
}
function enterLive(mat,idx){
  LIVE.on=true;LIVE.mat=mat;LIVE.i=idx||0;
  document.body.style.overflow='hidden';
  renderLive();
  if(!LS.get('livehint',false)){toast('اضغط على مساحة فارغة لفتح قائمة الدروس');LS.set('livehint',true)}
}
function exitLive(toHome){
  moveOut();
  LIVE.on=false;liveEl.classList.remove('on');document.body.style.overflow='';
  closeOverlays();
  if(toHome){show('home')}
  else{
    var it=deckOf(LIVE.mat).items[LIVE.i];
    show('material',LIVE.mat);
    setTimeout(function(){var el=document.getElementById(it.el);if(el)el.scrollIntoView({block:'start'})},60);
  }
}
$('#liveToggle').addEventListener('click',function(){
  var mat=state.view==='material'?state.mat:FIRST_DECK,idx=0;
  if(state.view==='material'){
    var cur=$('#mat-'+mat+' .secsheet-bar .crumb');
    /* find current section index by spy anchor */
    var secs=$$('#mat-'+mat+' section.sec');
    var top=1e9,best=0;
    secs.forEach(function(s,i){var r=s.getBoundingClientRect();var d=Math.abs(r.top-120);if(d<top){top=d;best=i}});
    idx=best;
  }else{
    var p=posStore();mat=LS.get('livemat',FIRST_DECK);idx=p[mat]||0;
  }
  LS.set('livemat',mat);
  enterLive(mat,idx);
});
$('.nv-prev',liveEl).addEventListener('click',function(){
  if(LIVE.i>0){moveOut();LIVE.i--;renderLive()}
  else{var pv=deckPrev(LIVE.mat);if(pv){moveOut();LIVE.mat=pv;LIVE.i=DECKS[pv].items.length-1;LS.set('livemat',pv);renderLive();toast('الدرس السابق: '+DECKS[pv].name)}}
});
$('.nv-next',liveEl).addEventListener('click',function(){
  var d=deckOf(LIVE.mat);
  if(LIVE.i<d.items.length-1){moveOut();LIVE.i++;renderLive()}
  else{var nx=deckNext(LIVE.mat);if(nx){moveOut();LIVE.mat=nx;LIVE.i=0;LS.set('livemat',nx);renderLive();toast('الدرس التالي: '+DECKS[nx].name)}}
});
$('.nv-exit',liveEl).addEventListener('click',function(){exitLive(false)});
/* empty space taps -> drawer */
$('.stage',liveEl).addEventListener('click',function(e){if(e.target===this)openDrawer()});
$('.lvnav',liveEl).addEventListener('click',function(e){if(e.target===this)openDrawer()});
$('#lvMeta').addEventListener('click',function(e){if(e.target.id==='lvMeta'||e.target.id==='lvCount')openDrawer()});
/* drawer */
function openDrawer(){
  var list=$('#dList');list.innerHTML='';
  Object.keys(DECKS).forEach(function(mid){
    var d=DECKS[mid],p=posStore();
    var b=document.createElement('button');b.className='ditem acc-'+DECK_ACC+(mid===LIVE.mat?' cur':'');
    b.innerHTML='<span class="dot"></span><span class="dn"><b></b><small></small></span><span class="dpos">'+((mid===LIVE.mat?LIVE.i:(p[mid]||0))+1)+' / '+d.items.length+'</span>';
    $('.dn b',b).textContent=d.name;$('.dn small',b).textContent=d.teacher;
    b.addEventListener('click',function(){
      moveOut();LIVE.mat=mid;LS.set('livemat',mid);LIVE.i=posStore()[mid]||0;
      closeOverlays();renderLive();
    });
    list.appendChild(b);
  });
  scrim.classList.add('on');drawer.classList.add('on');
}
$('#dHome').addEventListener('click',function(){exitLive(true)});

/* ---------- toast ---------- */
var toastT=null;
function toast(msg){
  var t=$('#toast');$('span',t).textContent=msg;t.classList.add('on');
  clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove('on')},3400);
}

/* ---------- init from hash ---------- */
var h=location.hash||'';
var mm=h.match(/m=(\w+)/);
if(mm&&document.getElementById('mat-'+mm[1]))show('material',mm[1]);else show('home');
updDock();
})();
