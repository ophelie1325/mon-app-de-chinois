/* =====================================================================
   page-lecon.js — moteur des leçons du parcours (parcours.html).
   Affichage identique aux maquettes validées le 11 décembre 2026 :
   claude/design-lecons-valide.md (projet) et la toile de maquettes.

   Une leçon vit dans lecons/<id>.js (chargé à la demande), produit par
   outils/lecons/<id>.py : jamais écrit à la main. Ses audios, générés
   par la tâche GitHub « Audios des leçons », dans audio/<id>/audio.js.

   Progression : S.lecons[id] = {acts:{<activité>:{…}}, cur:{p,a}, fin:{}}
   enregistrée item par item, pour reprendre au bon endroit.
   ===================================================================== */
window.LECONS=window.LECONS||{};
window.AUDIOS=window.AUDIOS||{};
window.IMAGES=window.IMAGES||{};

/* --- Icônes des maquettes ------------------------------------------- */
const LXI={
  fermer:'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#2C2723" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  retour:'<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#2C2723" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>',
  play:(w)=>`<svg viewBox="0 0 24 24" width="${w||26}" height="${w||26}" aria-hidden="true"><path d="M8 5v14l11-7z" fill="#fff"/></svg>`,
  pause:(w)=>`<svg viewBox="0 0 24 24" width="${w||26}" height="${w||26}" aria-hidden="true"><rect x="6" y="5" width="4" height="14" rx="1" fill="#fff"/><rect x="14" y="5" width="4" height="14" rx="1" fill="#fff"/></svg>`,
  moins10:'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#2C2723" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/><text x="12.5" y="15.5" text-anchor="middle" font-size="7.5" font-family="Quicksand" font-weight="700" fill="#2C2723" stroke="none">10</text></svg>',
  plus10:'<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#2C2723" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 12a8 8 0 1 1-3-6.2"/><path d="M20 4v4h-4"/><text x="11.5" y="15.5" text-anchor="middle" font-size="7.5" font-family="Quicksand" font-weight="700" fill="#2C2723" stroke="none">10</text></svg>',
  coche:(w,c)=>`<svg viewBox="0 0 24 24" width="${w||18}" height="${w||18}" fill="none" stroke="${c||'#fff'}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>`,
  croix:'<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#B8342E" stroke-width="3" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg>',
  cadenas:(w)=>`<svg viewBox="0 0 24 24" width="${w||16}" height="${w||16}" fill="none" stroke="#776E66" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>`,
  hp:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#B8342E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7"/></svg>',
  hpGros:'<svg viewBox="0 0 24 24" width="32" height="32" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4z"/><path d="M16.5 8.5a5 5 0 0 1 0 7M19 6a8.5 8.5 0 0 1 0 12"/></svg>',
  livre:'<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#1F4E9E" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 5h11a4 4 0 0 1 4 4v10H8a4 4 0 0 1-4-4z"/><path d="M8 9h7M8 13h5"/></svg>',
  rejouer:'<svg viewBox="0 0 24 24" width="15" height="15" fill="none" stroke="#1F4E9E" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v4h4"/></svg>',
  micro:'<svg viewBox="0 0 24 24" width="34" height="34" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>',
  chev:(c)=>`<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="${c||'#2C2723'}" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg>`
};
const LX_COMP_COUL={'Compréhension orale':'#B8342E','Compréhension écrite':'#B98526','Production écrite':'#3D7A69','Production orale':'#3C5375','Interaction':'#8A4260'};
const LX_COMPS=['Compréhension orale','Compréhension écrite','Production écrite','Production orale','Interaction'];
const LX_RES_COUL={ok:'#3D7A69',mi:'#B98526',ko:'#B8342E'};
const LX_RES_NOM={ok:'Réussie',mi:'Quelques erreurs',ko:'À revoir'};

function lxTab(){try{return matchMedia('(min-width:900px)').matches;}catch(e){return false;}}
let LX_TAB=lxTab();
try{matchMedia('(min-width:900px)').addEventListener('change',()=>{LX_TAB=lxTab();if(document.body.classList.contains('lx'))render();});}catch(e){}

/* --- Chargement à la demande ----------------------------------------- */
const LX_CHARGE={};
function lxScript(src){
  return new Promise(ok=>{
    const s=document.createElement('script');
    s.src=src+'?v='+BUILD;s.onload=()=>ok(true);s.onerror=()=>ok(false);
    document.head.appendChild(s);
  });
}
function lxCharger(id){
  if(LECONS[id])return Promise.resolve(LECONS[id]);
  if(!LX_CHARGE[id])LX_CHARGE[id]=Promise.all([lxScript('lecons/'+id+'.js'),lxScript('audio/'+id+'/audio.js')])
    .then(()=>LECONS[id]&&(LECONS[id].images||[]).length?lxScript('img/lecons/'+id+'/images.js'):null)
    .then(()=>{lxPrepare(id);if(document.getElementById('app'))render();return LECONS[id];});
  return LX_CHARGE[id];
}
/* Images générées (tâche GitHub « Images des leçons », Cloudflare) : tant
   qu’une image n’est pas prête, sa description s’affiche à la place. */
function lxImage(lid,iid,cls){
  const L=LECONS[lid],d=((L&&L.images)||[]).find(x=>x.id===iid)||{},m=(IMAGES[lid]||{})[iid];
  if(m&&m.src)return `<img class="${cls||'lx-img'}" src="${m.src}?v=${m.h}" alt="${esc(d.desc||'')}" width="${m.w}" height="${m.ht}" loading="lazy">`;
  return `<div class="${cls||'lx-img'} lx-img-attente" role="img" aria-label="${esc(d.desc||'')}"><span>Image en préparation</span><p>${esc(d.desc||'')}</p></div>`;
}
/* Index des activités, minutage estimé des documents. */
function lxPrepare(id){
  const L=LECONS[id];if(!L||L._pret)return;
  L._pret=true;L._acts={};
  L.parties.forEach((P,pi)=>{
    P._i=pi;
    (P.acts||[]).forEach((A,ai)=>{A._p=pi;A._i=ai;L._acts[A.id]=A;});
    if(P.doc)lxMinute(id,P);
  });
}
/* Minutage : celui de la tâche audio s’il existe, sinon une estimation
   (la synthèse du téléphone lit environ trois caractères par seconde). */
function lxMinute(id,P){
  const d=P.doc,au=(AUDIOS[id]||{}).docs||{},a=au[P.id];
  let t=0;
  d._t=d.lignes.map((l,i)=>{
    if(a&&a.lignes&&a.lignes[i])return a.lignes[i];
    const n=hanChars(l.hz).length,dur=.6+n*.3,r=[t,t+dur];t+=dur+.4;return r;
  });
  d._duree=a&&a.duree?a.duree:(d._t.length?d._t[d._t.length-1][1]:0);
  d._src=a&&a.src?('audio/'+id+'/'+a.src):'';
}
function lxMMSS(s){s=Math.max(0,Math.round(s));return Math.floor(s/60)+':'+String(s%60).padStart(2,'0');}
/* « {3} » : début de la réplique 3 ; « {3-5} » : de 3 à la fin de 5. */
function lxTemps(txt,P){
  if(!P||!P.doc||!P.doc._t)return txt;
  const T=P.doc._t;
  return String(txt).replace(/\{(\d+)(?:-(\d+))?\}/g,(m,a,b)=>{
    const A=T[a-1];if(!A)return m;
    if(!b)return lxMMSS(A[0]);
    const B=T[b-1];return B?lxMMSS(A[0])+' à '+lxMMSS(B[1]):lxMMSS(A[0]);
  });
}

/* --- Progression ------------------------------------------------------ */
function lxEtat(lid){
  S.lecons=S.lecons&&typeof S.lecons==='object'?S.lecons:{};
  const e=S.lecons[lid]=S.lecons[lid]||{};
  e.acts=e.acts||{};e.fin=e.fin||{};e.cur=e.cur||{p:0,a:0};e.vus=e.vus||{};
  return e;
}
function lxA(lid,aid){const e=lxEtat(lid);return e.acts[aid]=e.acts[aid]||{i:0,r:{},res:[],t:0};}
function lxFaite(lid,aid){return !!(((S.lecons||{})[lid]||{}).acts||{})[aid]&&!!S.lecons[lid].acts[aid].fini;}
function lxPartieFaite(lid,P){return (P.acts||[]).every(A=>lxFaite(lid,A.id));}
function lxScore(st){
  if(!st||!st.res||!st.res.length)return st&&st.fini?'ok':'';
  const ko=st.res.filter(r=>r==='ko').length,mi=st.res.filter(r=>r==='mi').length,n=st.res.length;
  if(ko/n>.3)return 'ko';
  return (ko||mi)?'mi':'ok';
}
/* Temps passé par activité, pour le bilan (part par compétence). */
let LX_T0=0;
function lxChrono(lid,aid){
  const now=Date.now();
  if(LX_T0&&lid&&aid){const st=lxA(lid,aid);st.t=(st.t||0)+Math.min(600,(now-LX_T0)/1000);}
  LX_T0=now;
}

/* --- Déblocage par partie -------------------------------------------- */
/* Un mot s’ouvre au début de la partie où il apparaît ; ses caractères
   suivent (carActif). La fiche de grammaire s’ouvre avec son atelier. */
function lxOuvrirPartie(lid,P){
  const e=lxEtat(lid);
  (P.ouvre&&P.ouvre.mots||[]).forEach(h=>{e.vus[h]=1;});
  save();
}
function lxOuvrirFiche(gid){
  S.gram=S.gram||{};S.gram[gid]=S.gram[gid]||{};
  if(!S.gram[gid].vu){S.gram[gid].vu=Date.now();save();}
}
function motVuEnLecon(w){
  const L=S.lecons||{};
  for(const k in L){if(L[k]&&L[k].vus&&L[k].vus[w.hz])return true;}
  return false;
}

/* --- Lecteur audio ----------------------------------------------------
   Il vit hors du DOM : changer de question ou d’écran dans la même
   compréhension ne le recharge pas et ne l’arrête pas. */
const LXP={cle:'',t:0,jeu:false,vit:1,el:null,tts:0,ligne:-1,tick:null,lid:'',pi:-1};
function lxP(){const L=LECONS[LXP.lid];return L&&L.parties[LXP.pi];}
function lxPArmer(lid,pi){
  const cle=lid+'/'+pi;
  if(LXP.cle===cle)return;
  lxPStop();
  Object.assign(LXP,{cle:cle,lid:lid,pi:pi,t:0,jeu:false,ligne:-1});
  const P=lxP();
  if(P&&P.doc&&P.doc._src){
    try{
      const a=new Audio(P.doc._src);a.preload='auto';
      a.addEventListener('ended',()=>{LXP.jeu=false;LXP.t=lxDuree();lxPDessine();});
      a.addEventListener('error',()=>{LXP.el=null;});
      LXP.el=a;
    }catch(e){LXP.el=null;}
  }
}
function lxDuree(){const P=lxP();return P&&P.doc?P.doc._duree:0;}
function lxLigneA(t){
  const P=lxP();if(!P)return -1;
  const T=P.doc._t;
  for(let i=T.length-1;i>=0;i--)if(t>=T[i][0]-.05)return i;
  return 0;
}
function lxPStop(){
  if(LXP.el)try{LXP.el.pause();}catch(e){}
  if(LXP.tts){LXP.tts=0;stopSpeech();}
  LXP.jeu=false;
  if(LXP.tick){clearInterval(LXP.tick);LXP.tick=null;}
}
function lxPJouer(fin){
  const P=lxP();if(!P)return;
  LXP.fin=fin||0;                       /* numéro de la dernière réplique du passage, 0 : jusqu’au bout */
  if(LXP.t>=lxDuree()-.1)LXP.t=0;
  LXP.jeu=true;
  if(LXP.el){
    try{LXP.el.playbackRate=LXP.vit;LXP.el.currentTime=LXP.t;
      const pr=LXP.el.play();if(pr&&pr.catch)pr.catch(()=>{LXP.el=null;lxPJouer(fin);});}catch(e){LXP.el=null;}
  }
  if(!LXP.el)lxTtsDepuis(lxLigneA(LXP.t));
  if(!LXP.tick)LXP.tick=setInterval(lxPTick,250);
  lxPDessine();
}
/* Secours tant que l’audio n’est pas généré : une réplique à la fois,
   le minutage estimé avance avec elle. */
function lxTtsDepuis(i){
  const P=lxP();if(!P)return;
  const L=P.doc.lignes,T=P.doc._t;
  if(i>=L.length||(LXP.fin&&i>=LXP.fin)){LXP.jeu=false;LXP.t=LXP.fin?T[LXP.fin-1][1]:lxDuree();lxPDessine();return;}
  const my=++LXP.tts;
  LXP.t=T[i][0];LXP.ligne=i;
  const per=(P.doc.perso||[]).find(p=>p.id===L[i].w)||{};
  speakSeq([{hz:L[i].hz,who:per.voix||null}],{vitesse:LXP.vit,onend:()=>{
    if(my!==LXP.tts||!LXP.jeu)return;
    setTimeout(()=>{if(my===LXP.tts&&LXP.jeu)lxTtsDepuis(i+1);},300);
  }});
}
function lxPTick(){
  if(!LXP.jeu)return;
  if(LXP.el&&!LXP.el.paused){
    LXP.t=LXP.el.currentTime;
    const P=lxP();
    if(LXP.fin&&P&&LXP.t>=P.doc._t[LXP.fin-1][1]+.1){lxPPause();return;}
  }
  else if(!LXP.el){
    const P=lxP();if(!P)return;
    const T=P.doc._t[LXP.ligne];
    if(T)LXP.t=Math.min(T[1],LXP.t+.25*LXP.vit);
  }
  lxPDessine();
}
function lxPPause(){
  LXP.jeu=false;
  if(LXP.el)try{LXP.el.pause();}catch(e){}
  if(LXP.tts){LXP.tts++;stopSpeech();}
  lxPDessine();
}
function lxPBascule(){LXP.jeu?lxPPause():lxPJouer();}
function lxPAller(t){
  const d=lxDuree();t=Math.max(0,Math.min(d,t));
  const jouait=LXP.jeu;
  if(!LXP.el){t=(lxP().doc._t[lxLigneA(t)]||[0])[0];}
  LXP.t=t;
  if(LXP.el)try{LXP.el.currentTime=t;}catch(e){}
  if(jouait&&!LXP.el){lxTtsDepuis(lxLigneA(t));}
  lxPDessine();
}
function lxPVit(v){
  LXP.vit=v;
  if(LXP.el)try{LXP.el.playbackRate=v;}catch(e){}
  else if(LXP.jeu)lxTtsDepuis(lxLigneA(LXP.t));
  lxPDessine();
}
/* Le personnage caché se dévoile quand sa question est réussie ou corrigée. */
function lxConnu(lid,per){
  if(!per.cache)return true;
  const [aid,qi]=per.cache.split(':');
  const st=(((S.lecons||{})[lid]||{}).acts||{})[aid];
  return !!(st&&st.res&&st.res[+qi||0]);
}
function lxQuiParle(){
  const P=lxP();if(!P||!LXP.jeu)return '';
  const i=lxLigneA(LXP.t),l=P.doc.lignes[i];
  return l?l.w:'';
}
/* Le lecteur, grand ou compact. Il est redessiné en place à chaque tic. */
function lxLecteur(lid,pi,mini){
  lxPArmer(lid,pi);
  const P=LECONS[lid].parties[pi],ph=(P.doc||{}).photos;
  return `<section aria-label="Lecteur audio" class="lx-lec${mini?' mini':''}" id="lx-lec" data-mini="${mini?1:0}">${lxLecteurDedans(mini)}</section>${ph&&!mini?`<div class="lx-photo" id="lx-photo" data-img="${lxPhotoCour(P)}">${lxImage(lid,lxPhotoCour(P))}</div>`:''}`;
}
/* Photos que les personnages regardent : celle du passage en cours, sans légende. */
function lxPhotoCour(P){
  const n=lxLigneA(LXP.t)+1,ph=P.doc.photos;
  return (ph.slice().reverse().find(x=>n>=x.de)||ph[0]).img;
}
function lxLecteurDedans(mini){
  const P=lxP();if(!P)return '';
  const lid=LXP.lid,d=lxDuree(),t=LXP.t,pct=d?(t/d*100):0,qui=lxQuiParle();
  const pers=(P.doc.perso||[]).map(p=>{
    const k=lxConnu(lid,p),on=qui===p.id;
    const av=k?p.av:(p.cache_av||'?'),zh=k?p.hz:(p.cache_hz||'Deuxième voix'),fr=k?p.nom:(p.cache_fr||'à découvrir');
    return {p,k,on,av,zh,fr};
  });
  const piste=`<div class="lx-piste"><div class="rail"></div><div class="fait" style="width:${pct.toFixed(1)}%"></div>
    <div class="bou" style="left:${pct.toFixed(1)}%"></div>
    <input type="range" min="0" max="${d.toFixed(1)}" step="0.5" value="${t.toFixed(1)}" aria-label="Position dans l’enregistrement" oninput="lxPAller(+this.value)"></div>`;
  const tps=lxMMSS(t)+' / '+lxMMSS(d);
  if(mini){
    const p=pers.find(x=>x.on);
    return `<button class="lx-play" aria-label="${LXP.jeu?'Mettre en pause':'Lire'}" onclick="lxPBascule()">${LXP.jeu?LXI.pause(22):LXI.play(22)}</button>
      <div class="lx-mm"><div class="lx-mh">${p?`<span class="lx-parle" style="background:${p.p.fond};color:${p.p.fonce}"><span class="zh">${esc(p.zh)}</span> parle</span>`:''}<span class="lx-mt">${tps}</span></div>${piste}</div>
      <button class="lx-rond" aria-label="Reculer de 10 secondes" onclick="lxPAller(LXP.t-10)">${LXI.moins10}</button>
      <button class="lx-rond" aria-label="Avancer de 10 secondes" onclick="lxPAller(LXP.t+10)">${LXI.plus10}</button>`;
  }
  return `<div class="lx-pers">${pers.map(x=>`<span class="lx-per${(LXP.jeu&&!x.on)?' eteint':''}" style="${x.on?`background:${x.p.fond};border-color:${x.p.coul}`:''}">
      <span aria-hidden="true" class="lx-av${x.k?'':' q'}" style="background:${x.p.coul}">${esc(x.av)}</span>
      <span class="lx-pn"><b>${esc(x.zh)}</b><br>${esc(x.fr)}</span></span>`).join('')}</div>
    ${piste}
    <div class="lx-ctl"><span class="lx-tps">${tps}</span>
      <div class="lx-btns">
        <button class="lx-rond" aria-label="Reculer de 10 secondes" onclick="lxPAller(LXP.t-10)">${LXI.moins10}</button>
        <button class="lx-play" aria-label="${LXP.jeu?'Mettre en pause':'Lire'}" onclick="lxPBascule()">${LXP.jeu?LXI.pause():LXI.play()}</button>
        <button class="lx-rond" aria-label="Avancer de 10 secondes" onclick="lxPAller(LXP.t+10)">${LXI.plus10}</button>
      </div>
      <div role="group" aria-label="Vitesse" class="lx-vit"><button class="${LXP.vit<1?'on':''}" onclick="lxPVit(.75)">0,75</button><button class="${LXP.vit===1?'on':''}" onclick="lxPVit(1)">1</button></div>
    </div>
    ${ctx.cacheTexte?`<div class="lx-cache">${LXI.cadenas()}<span>Texte caché : on comprend à l’oreille.</span><button onclick="lxRecours()">Dernier recours</button></div>`:''}`;
}
function lxPDessine(){
  const ph=document.getElementById('lx-photo');
  if(ph&&lxP()){const c=lxPhotoCour(lxP());if(ph.getAttribute('data-img')!==c){ph.setAttribute('data-img',c);ph.innerHTML=lxImage(LXP.lid,c);}}
  const sg=document.getElementById('lx-seg');if(sg)sg.innerHTML=lxSegBouton();
  const el=document.getElementById('lx-lec');
  if(!el)return;
  /* Le curseur qu’on fait glisser au doigt ne doit pas être redessiné sous le doigt. */
  const r=el.querySelector('input[type=range]');
  if(r&&document.activeElement===r&&LXP.jeu===false){}
  el.innerHTML=lxLecteurDedans(el.getAttribute('data-mini')==='1');
}
/* Quitter la compréhension (autre partie, autre écran) arrête le lecteur. */
function lxPQuitter(){lxPStop();LXP.cle='';}

/* --- Phrase à écouter (exercices) -------------------------------------
   Audio généré s’il existe (AUDIOS[id].phr[texte]), sinon la synthèse. */
function lxDire(hz,vit){
  const L=LECONS[LX_CUR.lid],au=(AUDIOS[LX_CUR.lid]||{}).phr||{};
  const f=au[hz];
  if(f){try{const a=new Audio('audio/'+LX_CUR.lid+'/'+f);a.playbackRate=vit||1;a.play();return;}catch(e){}}
  speakSeq([{hz:hz}],{vitesse:vit||1});
}
const LX_CUR={lid:'',pi:0,ai:0};

/* --- Cadre commun ------------------------------------------------------ */
function lxLosanges(L,pi,fini){
  return `<div class="lx-los" aria-label="Partie ${pi+1} sur ${L.parties.length}">${L.parties.map((P,i)=>{
    const f=lxPartieFaite(L.id,P)||(fini&&i===pi);
    return `<span aria-hidden="true" class="lx-lo ${f?'f':i===pi?'c':'a'}"></span>`;}).join('')}</div>`;
}
function lxEntete(L,P,o){
  o=o||{};
  return `<div class="lx-top">
    <button class="lx-rond" aria-label="Quitter : votre progression est enregistrée" onclick="lxQuitter()">${LXI.fermer}</button>
    <div class="lx-tt"><div class="lx-tt1">${esc(L.cn)} · ${esc(L.titre)}</div><div class="lx-tt2">Partie ${P._i+1} · ${esc(P.titre)}</div></div>
    ${lxLosanges(L,P._i,o.fini)}
  </div>`;
}
function lxBarre(f){return `<div role="progressbar" aria-label="Avancée de l’activité" aria-valuenow="${Math.round(f*100)}" aria-valuemin="0" aria-valuemax="100" class="lx-prog"><div style="width:${(f*100).toFixed(0)}%"></div></div>`;}
function lxMeta(A){
  return `<div><div class="lx-tags"><span class="lx-tag1">${esc(A.sous)}</span><span class="lx-tag2">${esc(A.comp_aff||A.comp)}</span><span class="lx-dur">≈ ${A.min} min</span></div>
    <div class="lx-obj"><b>Objectif :</b> ${esc(A.obj)}</div></div>${A._at?lxEtapes(3):''}${A._titre?`<div class="lx-sst">${A._titre}</div>`:''}`;
}
function lxConsigne(A){
  const cid=A._cid||A.id,plie=!!(LX_PLIE[cid]);
  return `<section aria-label="Consigne" class="lx-cons${plie?' plie':''}">
    <div class="lx-cons-h"><h2>Ce qu’il faut faire</h2><button class="lx-repl" onclick="LX_PLIE['${cid}']=!LX_PLIE['${cid}'];render()">${plie?'Déplier':'Replier'}</button></div>
    ${plie?'':`<ol>${A.consigne.map((c,i)=>`<li><span aria-hidden="true" class="lx-num">${i+1}</span><span>${c}</span></li>`).join('')}</ol>
    ${A.exemple?`<div class="lx-exd"><b>Exemple déjà fait :</b> ${A.exemple}</div>`:''}`}
  </section>${A.arbre&&A.type!=='arbre'&&A.type!=='casse'?lxArbreVue(A.arbre):''}${A.img?`<div class="lx-photo">${lxImage(ctx.l,A.img)}</div>`:''}`;
}
const LX_PLIE={};
function lxFb(cl,titre,txt){return `<div role="status" class="lx-fb ${cl}"><div>${titre}</div><div>${txt}</div></div>`;}
function lxB1(lab,fn,dis){return `<button class="lx-b1" ${dis?'disabled':''} onclick="${fn}">${lab}</button>`;}

/* Écran d’une activité : en-tête, barre, puis le corps propre au type. */
/* Espace insécable devant ; : ? ! » et après «, dans le texte affiché seulement. */
function lxInsec(h){return String(h).replace(/>[^<]+/g,t=>t.replace(/ ([;:?!»])/g,'\u00a0$1').replace(/« /g,'«\u00a0'));}
function lxEcran(L,P,A,f,corps,o){
  o=o||{};
  if(A._nk)f=(A._k+f)/A._nk;
  return `<div class="lx${o.porc?' porc':''}">${o.porc?`<div class="lx-porc-top">${lxEntete(L,P)}</div>`:lxEntete(L,P)+lxBarre(f)}${lxInsec(corps)}</div>`;
}
/* Mise en page : une colonne sur téléphone ; sur tablette, le lecteur à
   gauche et l’exercice à droite (maquette A-Tablette). */
function lxMiseEnPage(A,lecteur,contenu,o){
  o=o||{};
  if(LX_TAB&&lecteur){
    return `<div class="lx-2col"><aside>${lxMeta(A)}${lecteur}
      ${ctx.cacheTexte?`<div class="lx-cachebox">${LXI.cadenas(28)}<div class="a">Le texte reste caché pendant la compréhension orale.</div>
        <div class="b">Il s’affichera à l’étape « Repérer ». Si vous êtes vraiment bloqué·e, vous pouvez l’ouvrir : ce sera noté dans le bilan.</div>
        <button onclick="lxRecours()">Dernier recours : afficher le texte</button></div>`:''}
      ${o.texte||''}</aside>
      <main>${LX_CONS_LONG[A.id]?lxConsigne(A):`<div class="lx-cons-court"><b>Ce qu’il faut faire :</b> ${A.court||A.consigne.map(c=>c.replace(/<[^>]+>/g,'')).join(' ')} <button onclick="LX_CONS_LONG['${A.id}']=1;render()">Consigne détaillée</button></div>`}${contenu}</main></div>`;
  }
  return `<div class="lx-corps">${lxMeta(A)}${o.avantCons||''}${lxConsigne(A)}${lecteur||''}${o.texte||''}${contenu}</div>`;
}
const LX_CONS_LONG={};

/* --- Navigation ------------------------------------------------------- */
function lxOuvrir(lid,pi,ai){
  return lxCharger(lid).then(L=>{
    if(!L)return toast('Cette leçon n’a pas pu se charger.');
    const P=L.parties[pi];
    if(!P)return;
    const e=lxEtat(lid);
    e.cur={p:pi,a:ai};S.lastLesson=lid;
    e.titre=L.titre;e.np=L.parties.length;e.ptitres=L.parties.map(x=>x.titre);
    lxOuvrirPartie(lid,P);
    save();
    if(!P.doc||LXP.cle!==lid+'/'+pi)lxPQuitter();
    LX_T0=Date.now();
    const v=view;
    if(v==='act'){view='act';ctx={l:lid,p:pi,a:ai};NAVDIR='in-r';render();scrollTo(0,0);}
    else go('act',{l:lid,p:pi,a:ai});
  });
}
function lxReprendre(lid){
  return lxCharger(lid).then(L=>{
    if(!L)return;
    const e=lxEtat(lid);
    for(let pi=0;pi<L.parties.length;pi++){
      const P=L.parties[pi];
      for(let ai=0;ai<P.acts.length;ai++){
        if(!lxFaite(lid,P.acts[ai].id))return lxOuvrir(lid,pi,ai);
      }
    }
    go('bilanl',{l:lid});
  });
}
function lxQuitter(){
  lxChrono(ctx.l,lxAidCour());
  lxPQuitter();save();
  stopSpeech();
  /* Retour au Parcours (ou au plan, s’il était ouvert avant). */
  while(stack.length&&['act','finp'].indexOf(stack[stack.length-1][0])>=0)stack.pop();
  back();
}
function lxAidCour(){const L=LECONS[ctx.l];if(!L||ctx.p==null)return '';const P=L.parties[ctx.p];const A=P&&P.acts[ctx.a];return A?A.id:'';}
function lxSuivante(){
  const L=LECONS[ctx.l],P=L.parties[ctx.p],A=P.acts[ctx.a];
  lxChrono(L.id,A.id);
  const st=lxA(L.id,A.id),E=lxEtapesDe(A,st);
  if((E&&(st.k||0)+1<E.length)||(A.type==='fiche'&&A.etapes&&!st.suite)){
    if(E)st.k=(st.k||0)+1;else{st.suite=1;st.k=0;}
    ctx={l:L.id,p:ctx.p,a:ctx.a};NAVDIR='in-r';save();LX_T0=Date.now();render();scrollTo(0,0);return;
  }
  if(E&&!st.fusion){Object.keys(st.subs||{}).forEach(k=>{st.res=(st.res||[]).concat(st.subs[k].res||[]);});st.fusion=1;}
  if(st.appl&&!st.applFusion){st.res=(st.res||[]).concat(st.appl.res);st.applFusion=1;}
  st.fini=true;st.score=lxScore(st);
  if(st.best){if(LX_RANG[st.best.score]>LX_RANG[st.score]){st.score=st.best.score;st.res=st.best.res;}delete st.best;}
  touchStreak();save();
  if(ctx.a+1<P.acts.length){
    /* Même document : le lecteur reste armé. */
    ctx={l:L.id,p:ctx.p,a:ctx.a+1};NAVDIR='in-r';
    lxEtat(L.id).cur={p:ctx.p,a:ctx.a};save();
    LX_T0=Date.now();render();scrollTo(0,0);return;
  }
  lxPQuitter();
  view='finp';ctx={l:L.id,p:P._i};NAVDIR='in-r';render();scrollTo(0,0);
}

/* --- Vue d’une activité ---------------------------------------------- */
function vAct(){
  const L=LECONS[ctx.l];
  if(!L){lxCharger(ctx.l);return `<div class="lx"><div class="lx-corps"><p class="lx-gris">Chargement de la leçon…</p></div></div>`;}
  const P=L.parties[ctx.p],A=P&&P.acts[ctx.a];
  if(!A)return vParcours();
  LX_CUR.lid=L.id;LX_CUR.pi=P._i;LX_CUR.ai=A._i;
  const st0=lxA(L.id,A.id),E=lxEtapesDe(A,st0);
  if(E){const [B,s]=lxSous(A,st0,E);return LX_TYPES[B.type](L,P,B,s);}
  const T=LX_TYPES[A.type];
  if(!T)return lxEcran(L,P,A,0,`<div class="lx-corps"><p>Type d’activité inconnu : ${esc(A.type)}</p></div>`);
  return T(L,P,A,lxA(L.id,A.id));
}
const LX_TYPES={};

/* --- Introduction du document (maquette A-Intro) ---------------------- */
LX_TYPES.intro=function(L,P,A,st){
  const d=P.doc||{},ecrit=d.nature==='ecrit';
  const pers=(d.perso||[]).map(p=>{
    const k=lxConnu(L.id,p);
    return `<div class="lx-pcarte"><span aria-hidden="true" class="lx-av${k?'':' q'}" style="background:${p.coul}">${esc(k?p.av:'?')}</span>
      <span>${k?`<b class="zh">${esc(p.hz)}</b> · ${esc(p.nom)}`:`<b>${esc(p.cache_hz||'Deuxième voix')}</b>`}<br><span class="lx-gris">${esc(k?p.desc:(p.cache_desc||p.desc))}</span></span></div>`;
  }).join('');
  const Q=(A.questions||[]);
  return lxEcran(L,P,A,0,`<div class="lx-intro">
    <div style="display:flex;align-items:flex-end;gap:10px">
      <div style="flex:1;min-width:0"><div class="lx-sur">${ecrit?'Avant de lire':'Avant d’écouter'}</div>
      <h1 class="lx-h1">Document ${P._i+1} · ${esc(P.titre)}</h1></div>
      <img src="img/banban-${ecrit?'lit':'pense'}.webp" alt="" style="width:76px;height:auto;flex:none">
    </div>
    <section class="lx-sec"><h2>${ecrit?'Ce que vous allez lire':'Ce que vous allez entendre'}</h2><p>${lxTemps(A.entendre,P).replace('{duree}',lxDureeTxt(d._duree))}</p>${pers}</section>
    <section class="lx-sec" style="gap:6px"><h2>À quoi il va servir</h2><p>${A.sert}</p></section>
    ${Q.length?`<section class="lx-sec"><h2>${ecrit?'Les questions de la première lecture':'Les questions de la première écoute'}</h2>
      <p style="font-size:14px;line-height:1.45;color:#5B534C">Ce sont celles de l’exercice qui suit. Lisez-les maintenant : vous saurez quoi chercher en ${ecrit?'lisant':'écoutant'}.</p>
      <ol class="lx-qlist">${Q.map(q=>`<li>${esc(q)}</li>`).join('')}</ol>
      <p style="font-size:13px;color:#776E66">Elles restent affichées pendant l’exercice.</p></section>`:''}
    <button class="lx-b1" style="margin-top:6px" onclick="lxSuivante()">${ecrit?'Lire le document':LXI.play(22)+' Écouter le document'}</button>
  </div>`);
};
function lxDureeTxt(s){s=Math.round(s||0);const m=Math.floor(s/60),r=s%60;return m?(m+' min'+(r?' '+String(r).padStart(2,'0'):'')):(r+' s');}

/* --- Dernier recours : le texte, noté dans le bilan -------------------- */
function lxRecours(){
  const A=LECONS[ctx.l]._acts[lxAidCour()];
  const st=lxA(ctx.l,A.id);st.recours=1;save();
  ctx.texteVu=1;render();
}
function lxTexteDoc(L,P,o){
  o=o||{};
  const d=P.doc;
  return `<div class="lx-texte">${o.titre===false?'':'<div class="lx-texte-h">Texte affiché en dernier recours : ce sera noté dans le bilan.</div>'}
    ${d.lignes.map(l=>{const p=(d.perso||[]).find(x=>x.id===l.w)||{};const k=lxConnu(L.id,p);
      return `<div class="lx-rl"><span aria-hidden="true" class="lx-av" style="background:${p.coul||'#776E66'}">${esc(k?p.av||'':'?')}</span>
      <div><div class="lx-rhz">${esc(l.hz)}</div><div class="lx-rpy">${esc(l.py)}</div></div></div>`;}).join('')}</div>`;
}

/* --- Document écrit (profils, messages) ------------------------------- */
function lxEcrit(L,P,o){
  const d=P.doc;o=o||{};
  if(d.forme==='pyq')return lxPyq(L,P);
  return `<div class="lx-fiches2">${(d.blocs||[]).map(b=>`<section class="lx-fiche" style="padding:12px">
    <h3><span aria-hidden="true" class="lx-av" style="background:${b.coul||'#3D7A69'}">${esc(b.av||'')}</span><span class="zh">${esc(b.titre)}</span></h3>
    ${b.meta?`<div class="lx-pet" style="margin:2px 0 6px">${esc(b.meta)}</div>`:''}
    ${b.lignes.map(l=>`<div style="margin-top:4px">${l.auteur?`<div class="lx-avis"><span class="zh">${esc(l.auteur)}</span> <span class="et" role="img" aria-label="${l.etoiles} étoiles sur cinq">${'★'.repeat(l.etoiles)}<i>${'★'.repeat(5-l.etoiles)}</i></span></div>`:''}<div class="lx-rhz">${esc(l.hz)}</div>${o.py!==false?`<div class="lx-rpy">${esc(l.py)}</div>`:''}</div>`).join('')}
    <button class="lx-b3" style="height:36px;font-size:13px" onclick="lxDire('${jq(b.lignes.map(l=>l.hz).join(''))}')">Écouter</button>
  </section>`).join('')}</div>`;
}

/* --- QCM, vrai / faux, écouter puis choisir, chasse aux erreurs -------
   Maquette A-Ecoute : une question à la fois, première erreur signalée
   avec un indice de réécoute, puis correction expliquée. */
LX_TYPES.qcm=function(L,P,A,st){
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i];
  const r=st.r[i]||{sel:-1,st:'idle'};
  /* Vrai / faux avec correction (11 décembre 2026) : une affirmation fausse,
     ou une phrase fautive, se corrige ensuite en choisissant parmi trois. */
  const ph2=!!(it.corr&&r.ph===2);
  const done=r.st==='correct'||r.st==='revealed';
  const audio=A.ecoute&&P.doc&&P.doc.nature!=='ecrit';
  if(audio)ctx.cacheTexte=!A.texte;else ctx.cacheTexte=false;
  const bouton=(lab,k,cl,ico,dis,fn,py)=>it.oi&&fn==='lxQPick'?`<button class="lx-optimg ${cl}" ${dis?'disabled':''} onclick="${fn}(${k})">${lxImage(ctx.l,it.oi[k])}<span><span aria-hidden="true" class="lx-dot">${ico}</span>${esc(lab)}</span></button>`:`<button class="lx-opt ${cl}" ${dis?'disabled':''} onclick="${fn}(${k})"><span aria-hidden="true" class="lx-dot">${ico}</span><span${it.zh||py!=null?' class="zh"':''}>${esc(lab)}${py?`<span class="lx-py" style="display:block">${esc(py)}</span>`:''}</span></button>`;
  const opts=it.o.map((lab,k)=>{
    const isSel=k===r.sel,isAns=k===it.a;let cl='',ico='';
    if(ph2){
      if(isAns){cl='ok';ico=LXI.coche(18);}else if(isSel){cl='ko';ico=LXI.croix;}else cl='gris';
    }else{
      if(!done&&isSel){cl='sel';if(r.st==='wrong1')ico=LXI.croix;}
      if(done&&isAns){cl='ok';ico=LXI.coche(18);}
      if(done&&isSel&&!isAns){cl='ko';ico=LXI.croix;}
      if(done&&!isAns&&!isSel)cl='gris';
    }
    return bouton(lab,k,cl,ico,done||ph2,'lxQPick');
  }).join('');
  let fb='',corr='';
  if(ph2){
    const C=it.corr,cdone=done;
    const copts=C.o.map((lab,k)=>{
      const isSel=k===r.csel,isAns=k===C.a;let cl='',ico='';
      if(!cdone&&isSel){cl='sel';if(r.st==='wrong1')ico=LXI.croix;}
      if(cdone&&isAns){cl='ok';ico=LXI.coche(18);}
      if(cdone&&isSel&&!isAns){cl='ko';ico=LXI.croix;}
      if(cdone&&!isAns&&!isSel)cl='gris';
      return bouton(lab,k,cl,ico,cdone,'lxCPick',C.py?C.py[k]:null);
    }).join('');
    const avant=r.faux?lxFb('mi','Non : '+(A.vf?'cette phrase est fautive.':'cette affirmation est fausse.'),'Choisissez maintenant ce qu’il faut dire à la place.')
                      :lxFb('ok',A.vf?'Oui, elle est fautive.':'Oui, c’est faux.','Choisissez maintenant ce qu’il faut dire à la place.');
    if(r.st==='wrong1')fb=lxFb('mi','Pas tout à fait.',lxTemps(it.hint||'Relisez la question.',P)+' Puis choisissez une autre correction.');
    else if(r.st==='correct')fb=lxFb('ok','C’est juste.',lxTemps(it.why,P));
    else if(r.st==='revealed')fb=lxFb('ko','La bonne correction : '+esc(C.o[C.a])+'.',lxTemps(it.why,P));
    corr=`${avant}<h3 class="lx-q">${A.vf?'Quelle est la phrase corrigée ?':'Que faut-il dire à la place ?'}</h3>
    <div class="lx-opts${LX_SECOUE?' lx-shake':''}">${copts}</div>`;
  }else{
    if(r.st==='wrong1')fb=lxFb('mi','Pas tout à fait.',lxTemps(it.hint||'Relisez la question.',P)+' Puis choisissez une autre réponse.');
    else if(r.st==='correct')fb=lxFb('ok','C’est juste.',lxTemps(it.why,P));
    else if(r.st==='revealed')fb=lxFb('ko','La bonne réponse : '+esc(it.o[it.a])+'.',lxTemps(it.why,P));
  }
  const fin=i===N-1;
  const pret=ph2?(r.csel!=null&&r.csel>=0):r.sel>=0;
  const q=`<section aria-label="Question" style="display:flex;flex-direction:column;gap:10px">
    ${it.img?`<div class="lx-photo">${lxImage(ctx.l,it.img)}</div>`:''}
    ${it.voc?lxVocal(it,done):it.hz?`<div class="lx-carte lx-qo"><button class="lx-ecou" aria-label="Écouter" onclick="lxDire('${jq(it.hz)}')">${LXI.hp}</button>
      <div style="min-width:0">${it.sur?`<div class="lx-pet">${esc(it.sur)}</div>`:''}${it.cache&&!done?'':`<div class="lx-hz18">${esc(it.hz)}</div>${it.py?`<div class="lx-py">${esc(it.py)}</div>`:''}`}${it.fr?`<div class="lx-fr">${esc(it.fr)}</div>`:''}</div></div>`:''}
    <h3 class="lx-q">${it.q}</h3>
    <div class="lx-opts${it.oi?' img':''}${LX_SECOUE&&!ph2?' lx-shake':''}">${opts}</div>
    ${corr}${fb}
    ${done?lxB1(fin?'Terminer':'Question suivante','lxQSuite()'):lxB1('Vérifier','lxQVerif()',!pret)}
  </section>`;
  LX_SECOUE=false;
  const lecteur=audio?lxLecteur(L.id,P._i):'';
  const texte=(audio&&ctx.texteVu)?lxTexteDoc(L,P):(A.doc_ecrit?lxEcrit(L,P,{py:A.py!==false}):'');
  const f=(i+(done?1:0))/N;
  return lxEcran(L,P,A,f,lxMiseEnPage(A,lecteur,q,{texte:texte,avantCons:A._etapes!=null?lxEtapes(A._etapes):''}));
};
LX_TYPES.vf=LX_TYPES.qcm;
LX_TYPES.choisir=LX_TYPES.qcm;
let LX_SECOUE=false;
/* Activités en plusieurs étapes (16 décembre 2026) : « serie », l’étape
   « Appliquer » d’un atelier, la suite d’une fiche. Chaque étape a son type
   et son propre état (st.subs[k]) ; les fonctions d’action passent toutes
   par lxCtxSt et travaillent donc sur l’étape en cours. */
function lxEtapesDe(A,st){
  if(!A.etapes)return null;
  if(A.type==='serie')return A.etapes;
  if(A.type==='atelier')return st.e>=3?A.etapes:null;
  if(A.type==='fiche')return st.suite?A.etapes:null;
  return null;
}
function lxSous(A,st,E){
  const k=Math.min(st.k||0,E.length-1),e=E[k];
  st.subs=st.subs||{};
  const s=st.subs[k]=st.subs[k]||{i:0,r:{},res:[]};
  return [Object.assign({id:A.id,nom:A.nom,sous:A.sous,comp:A.comp,comp_aff:A.comp_aff,min:A.min,obj:A.obj},e,
    {_k:k,_nk:E.length,_titre:e.nom,_at:A.type==='atelier',_cid:A.id+'.'+k}),s];
}
function lxCtxSt(){
  const A=LECONS[ctx.l].parties[ctx.p].acts[ctx.a],st=lxA(ctx.l,A.id),E=lxEtapesDe(A,st);
  if(E)return lxSous(A,st,E);
  if(A.type==='atelier'&&st.e>=3){st.appl=st.appl||{i:0,r:{},res:[]};return [lxApplA(A),st.appl];}
  return [A,st];
}
function lxApplA(A){return Object.assign({},A,{items:A.appl,consigne:A.consigne_appl||A.consigne,exemple:A.exemple_appl,_etapes:3,ecoute:false});}
function lxQPick(k){
  const [A,st]=lxCtxSt(),i=st.i,r=st.r[i]=st.r[i]||{sel:-1,st:'idle'};
  r.sel=k;if(r.st!=='wrong1')r.st='idle';save();render();
}
function lxCPick(k){
  const [A,st]=lxCtxSt(),r=st.r[st.i];if(!r||r.ph!==2)return;
  r.csel=k;if(r.st!=='wrong1')r.st='idle';save();render();
}
function lxQVerif(){
  const [A,st]=lxCtxSt(),i=st.i,it=A.items[i],r=st.r[i];
  if(!r||r.sel<0)return;
  if(it.corr&&r.ph===2){
    if(r.csel==null||r.csel<0)return;
    if(r.csel===it.corr.a){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');}
    else if(r.st==='wrong1'){r.st='revealed';st.res[i]='ko';beep('no');}
    else{r.st='wrong1';r.deja=1;LX_SECOUE=true;beep('no');}
    save();render();return;
  }
  if(it.corr){
    /* Affirmation fausse : la bonne réponse ouvre le choix de la correction ;
       « Vrai » est signalé comme une erreur, puis on corrige aussi. */
    r.ph=2;r.csel=-1;r.st='idle';
    if(r.sel===it.a)beep('ok');else{r.faux=1;r.deja=1;beep('no');}
    save();render();return;
  }
  if(r.sel===it.a){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');}
  else if(r.st==='wrong1'){r.st='revealed';st.res[i]='ko';beep('no');}
  else{r.st='wrong1';r.deja=1;LX_SECOUE=true;beep('no');}
  save();render();
}
function lxQSuite(){
  const [A,st]=lxCtxSt();
  if(st.i+1>=A.items.length)return lxSuivante();
  st.i++;save();render();
  const q=document.querySelector('.lx-q');if(q&&q.scrollIntoView)q.scrollIntoView({block:'center'});
}

/* --- Fiche à compléter (maquette A-Fiche) ------------------------------ */
LX_TYPES.fiche=function(L,P,A,st){
  const audio=P.doc&&P.doc.nature!=='ecrit';
  ctx.cacheTexte=audio;
  const verif=!!st.verif;
  const tout=A.cartes.reduce((n,c)=>n+c.lignes.length,0);
  let rempli=0;
  const cartes=A.cartes.map((c,ci)=>{
    const lig=c.lignes.map((l,li)=>{
      const k=ci+'.'+li,v=st.r[k];
      if(v!=null)rempli++;
      if(!verif&&ctx.ouverte===k){
        return `<div class="lx-ouverte"><div class="h"><span>${esc(l.lab)}</span><span>Choisissez</span></div>
          <div class="lx-trois">${l.o.map((o,oi)=>`<button class="${v===oi?'sel':''}" onclick="lxFPick('${k}',${oi})">${esc(o)}</button>`).join('')}</div></div>`;
      }
      let rep;
      if(v==null)rep=`<span class="lx-choisir">Choisir</span>`;
      else if(verif){const ok=st.ok&&st.ok[k];rep=`<span class="lx-rep ${ok?'ok':'ko'}">${esc(l.o[v])}</span>${ok?'':` <span class="lx-rep ok">${esc(l.o[l.a])}</span>`}`;}
      else rep=`<span class="lx-rep">${esc(l.o[v])}</span>`;
      const ex=verif&&!(st.ok&&st.ok[k])?`<div class="lx-expl">${lxTemps(l.why,P)}</div>`:'';
      return `<button class="lx-ligne" ${verif?'disabled':''} onclick="ctx.ouverte='${k}';render()"><span>${esc(l.lab)}</span><span style="display:flex;gap:6px;align-items:center">${rep}</span></button>${ex}`;
    }).join('');
    return `<section class="lx-fiche"><h3><span aria-hidden="true" class="lx-av" style="background:${c.coul}">${esc(c.av)}</span>${esc(c.titre)}</h3>${lig}</section>`;
  }).join('');
  let bas;
  if(!verif)bas=`${rempli<tout?'<p class="lx-note">Remplissez toutes les lignes pour pouvoir vérifier.</p>':''}${lxB1('Vérifier','lxFVerif()',rempli<tout)}`;
  else{
    const n=Object.values(st.ok||{}).filter(Boolean).length;
    bas=(n===tout?lxFb('ok','Tout est juste.',A.bravo||'Toutes les lignes sont justes.')
      :lxFb('mi',`${n===tout-1?'Presque tout est juste.':'Quelques lignes à revoir.'}`,'Les bonnes réponses sont en vert, avec l’explication sous chaque ligne fausse.'))+lxB1('Continuer','lxSuivante()');
  }
  const lecteur=audio?lxLecteur(L.id,P._i,true):'';
  const texte=audio?(ctx.texteVu?lxTexteDoc(L,P):''):lxEcrit(L,P,{py:A.py!==false});
  return lxEcran(L,P,A,rempli/tout*(verif?1:.95),lxMiseEnPage(A,lecteur,`<div class="lx-fiches2">${cartes}</div>${bas}`,{texte:texte}));
};
function lxFPick(k,oi){const [A,st]=lxCtxSt();st.r[k]=oi;ctx.ouverte=null;save();render();}
function lxFVerif(){
  const [A,st]=lxCtxSt();st.ok={};st.res=[];
  A.cartes.forEach((c,ci)=>c.lignes.forEach((l,li)=>{const k=ci+'.'+li,ok=st.r[k]===l.a;st.ok[k]=ok;st.res.push(ok?'ok':'ko');}));
  st.verif=1;beep(st.res.every(r=>r==='ok')?'ok':'no');save();render();
}

/* --- Repérer en surlignant (maquette A-Reperer) ----------------------
   Le texte s’affiche une fois la compréhension validée. Les morceaux à
   classer sont soulignés en pointillés ; un surligneur, puis un morceau. */
LX_TYPES.reperer=function(L,P,A,st){
  ctx.cacheTexte=false;
  const verif=!!st.verif,sur=A.surligneurs,choisi=st.sur||sur[0].k;
  const d=P.doc,lignes=A.lignes||d.lignes.map((l,i)=>({n:i+1}));
  let total=0,faits=0;
  const corps=lignes.map(x=>{
    const l=d.lignes[x.n-1],p=(d.perso||[]).find(q=>q.id===l.w)||{};
    const cible=!!x.segs;
    if(!cible)return `<div class="lx-rl autre"><span aria-hidden="true" class="lx-av" style="background:${p.coul}">${esc(p.av||'')}</span><div><div class="lx-rhz">${esc(l.hz)}</div><div class="lx-rpy">${esc(l.py)}</div></div></div>`;
    const segs=x.segs.map((s,si)=>{
      const k=x.n+'.'+si;
      if(s.ex){const h=sur.find(q=>q.k===s.k);return `<button class="lx-seg pris" style="background:${h.coul}" disabled>${esc(s.t)}<span class="et">${esc(h.lab)} · exemple</span></button>`;}
      if(s.k==null)return `<span class="lx-rhz">${esc(s.t)}</span>`;
      total++;
      const v=st.r[k];if(v)faits++;
      const h=v&&sur.find(q=>q.k===v);
      const faux=verif&&v!==s.k;
      return `<button class="lx-seg${h?' pris':''}${faux?' faux':''}" ${verif?'disabled':''} style="${h?'background:'+h.coul:''}" onclick="lxRSeg('${k}')">${esc(s.t)}${h?`<span class="et">${esc(h.lab)}</span>`:''}</button>`;
    }).join(' ');
    return `<div class="lx-rl cible"><span aria-hidden="true" class="lx-av" style="background:${p.coul}">${esc(p.av||'')}</span>
      <div class="lx-rcad" style="border-color:${p.bord||'#DCEBE6'}"><div class="lx-segs">${segs}</div><div class="lx-rpy">${esc(l.py)}</div></div></div>`;
  }).join('');
  let fb='',bouton;
  if(verif){
    const ex=A.corrige.map(c=>`<li style="margin:4px 0">${c}</li>`).join('');
    const nok=st.res.filter(r=>r==='ok').length;
    fb=(nok===st.res.length?lxFb('ok','Tout est juste.',''):lxFb('mi','Quelques morceaux à revoir.','Les morceaux entourés de rouge pointillé n’ont pas la bonne couleur.'))
      +`<div class="lx-carte" style="font-size:14px;line-height:1.5"><b>La correction</b><ul style="margin:6px 0 0;padding-left:18px">${ex}</ul>${A.note?`<p style="margin:8px 0 0;color:#5B534C">${A.note}</p>`:''}</div>`;
    bouton=lxB1('Continuer','lxSuivante()');
  }else bouton=lxB1('Vérifier','lxRVerif()',faits<total);
  const h=sur.find(q=>q.k===choisi);
  const barre=`<div class="lx-surl"><div class="ch">Surligneur choisi : <b>${esc(h.lab)}</b></div>
    <div class="row3">${sur.map(q=>`<button aria-pressed="${q.k===choisi}" class="${q.k===choisi?'on':''}" style="background:${q.coul}" onclick="lxRSur('${q.k}')">${esc(q.lab)}</button>`).join('')}</div>${bouton}</div>`;
  return lxEcran(L,P,A,total?faits/total:0,`<div class="lx-corps" style="padding-bottom:0">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-rliste">${corps}</div>${fb}${verif?bouton:''}${verif?'':barre}</div>`);
};
function lxRSur(k){const [A,st]=lxCtxSt();st.sur=k;save();render();}
function lxRSeg(k){const [A,st]=lxCtxSt();const s=st.sur||A.surligneurs[0].k;st.r[k]=st.r[k]===s?undefined:s;save();render();}
function lxRVerif(){
  const [A,st]=lxCtxSt();st.res=[];
  (A.lignes||[]).forEach(x=>(x.segs||[]).forEach((s,si)=>{if(s.ex||s.k==null)return;st.res.push(st.r[x.n+'.'+si]===s.k?'ok':'ko');}));
  st.verif=1;save();render();
}

/* --- Caractère, pinyin, sens (maquette A-Relier) ----------------------
   Trois colonnes, de vrais traits entre les éléments reliés. Plusieurs
   écrans de cinq mots : 10 items au moins. */
LX_TYPES.relier=function(L,P,A,st){
  const N=A.groupes.length,gi=Math.min(st.i,N-1),G=A.groupes[gi];
  const r=st.r[gi]=st.r[gi]||{A:{},B:{},ord:null};
  if(!r.ord){r.ord=[shuffle(G.map((x,i)=>i)),shuffle(G.map((x,i)=>i)),shuffle(G.map((x,i)=>i))];save();}
  const col=[r.ord[0].map(i=>G[i].hz),r.ord[1].map(i=>G[i].py),r.ord[2].map(i=>G[i].fr)];
  const W=Math.min(LX_TAB?620:(innerWidth||390)-28,620),RH=70,X=[0,W*.343,W*.657],LW=[W*.238,W*.254,W*.343],H=G.length*RH-12;
  const sel=ctx.rsel,verif=!!r.verif;
  const okA=(i,j)=>col[0][i]&&G.some(g=>g.hz===col[0][i]&&g.py===col[1][j]);
  const okB=(j,k)=>G.some(g=>g.py===col[1][j]&&g.fr===col[2][k]);
  const items=[];
  col.forEach((c,ci)=>c.forEach((lab,i)=>{
    const on=!!(sel&&sel.c===ci&&sel.i===i);
    const lie=ci===0?r.A[i]!=null:ci===1?(Object.values(r.A).includes(i)||r.B[i]!=null):Object.values(r.B).includes(i);
    items.push(`<button class="lx-ri c${ci}${on?' on':lie?' lie':''}" aria-pressed="${on}" style="left:${X[ci]}px;top:${i*RH}px;width:${LW[ci]}px" onclick="lxLTap(${ci},${i})" ${ci===0?`ondblclick="lxDire('${jq(lab)}')"`:''}>${esc(lab)}</button>`);
  }));
  const cy=i=>i*RH+29;let bad=0;
  const traits=[];
  Object.entries(r.A).forEach(([i,j])=>{const ok=okA(+i,j);if(!ok)bad++;const c=verif?(ok?'#3D7A69':'#B8342E'):'#B8342E';
    traits.push(`<line x1="${X[0]+LW[0]}" y1="${cy(+i)}" x2="${X[1]}" y2="${cy(j)}" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="${verif&&!ok?'6 5':'none'}"/><circle cx="${X[0]+LW[0]}" cy="${cy(+i)}" r="5" fill="${c}"/><circle cx="${X[1]}" cy="${cy(j)}" r="5" fill="${c}"/>`);});
  Object.entries(r.B).forEach(([j,k])=>{const ok=okB(+j,k);if(!ok)bad++;const c=verif?(ok?'#3D7A69':'#B8342E'):'#B8342E';
    traits.push(`<line x1="${X[1]+LW[1]}" y1="${cy(+j)}" x2="${X[2]}" y2="${cy(k)}" stroke="${c}" stroke-width="3.5" stroke-linecap="round" stroke-dasharray="${verif&&!ok?'6 5':'none'}"/><circle cx="${X[1]+LW[1]}" cy="${cy(+j)}" r="5" fill="${c}"/><circle cx="${X[2]}" cy="${cy(k)}" r="5" fill="${c}"/>`);});
  const complet=Object.keys(r.A).length===G.length&&Object.keys(r.B).length===G.length;
  let fb='',btn;
  if(verif&&!complet){fb=lxFb('mi','Il manque des traits.','Reliez chaque caractère à un pinyin, puis chaque pinyin à un sens.');}
  else if(verif&&bad){fb=lxFb('mi','Pas tout à fait.',A.indice||'Les traits en pointillés rouges sont à revoir. Touchez deux fois un caractère pour l’entendre, et regardez le ton.');}
  else if(verif){fb=lxFb('ok','Tout est juste.',G.explication||A.bravo||'');}
  if(verif&&complet&&!bad)btn=lxB1(gi+1<N?'Mots suivants':'Terminer','lxLSuite()');
  else if(verif&&r.essais>=2)btn=`${lxB1(gi+1<N?'Mots suivants':'Terminer','lxLSuite()')}<button class="lx-b2" onclick="lxLMontrer()">Voir la correction</button>`;
  else btn=lxB1('Vérifier','lxLVerif()');
  return lxEcran(L,P,A,(gi+(verif&&!bad&&complet?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-rcols"><span>Caractère</span><span>Pinyin</span><span>Sens</span></div>
    <div class="lx-relier" style="height:${H}px"><svg aria-hidden="true" width="${W}" height="${H}">${traits.join('')}</svg>${items.join('')}</div>
    ${fb}${btn}</div>`);
};
function lxLTap(c,i){
  const [A,st]=lxCtxSt(),r=st.r[st.i],sel=ctx.rsel;
  if(r.verif){r.verif=0;}
  if(c===0){const L=LECONS[ctx.l];const G=A.groupes[st.i];lxDire(G[r.ord[0][i]].hz);}
  if(sel&&Math.abs(sel.c-c)===1){
    const [l,rr]=sel.c<c?[sel,{c,i}]:[{c,i},sel];
    const T=l.c===0?r.A:r.B;
    Object.keys(T).forEach(k=>{if(T[k]===rr.i)delete T[k];});
    if(T[l.i]===rr.i)delete T[l.i];else T[l.i]=rr.i;
    ctx.rsel=null;
  }else ctx.rsel=(sel&&sel.c===c&&sel.i===i)?null:{c,i};
  save();render();
}
function lxLVerif(){
  const [A,st]=lxCtxSt(),r=st.r[st.i],G=A.groupes[st.i];
  r.verif=1;r.essais=(r.essais||0)+1;
  const col=[r.ord[0].map(i=>G[i].hz),r.ord[1].map(i=>G[i].py),r.ord[2].map(i=>G[i].fr)];
  const ok=Object.keys(r.A).length===G.length&&Object.keys(r.B).length===G.length&&
    Object.entries(r.A).every(([i,j])=>G.some(g=>g.hz===col[0][i]&&g.py===col[1][j]))&&
    Object.entries(r.B).every(([j,k])=>G.some(g=>g.py===col[1][j]&&g.fr===col[2][k]));
  if(ok)st.res[st.i]=r.essais>1?'mi':'ok';else if(r.essais>=2)st.res[st.i]='ko';
  beep(ok?'ok':'no');save();render();
}
function lxLMontrer(){
  const [A,st]=lxCtxSt(),r=st.r[st.i],G=A.groupes[st.i];
  r.A={};r.B={};
  r.ord[0].forEach((gi,i)=>{r.A[i]=r.ord[1].indexOf(gi);r.B[r.ord[1].indexOf(gi)]=r.ord[2].indexOf(gi);});
  r.verif=1;st.res[st.i]='ko';save();render();
}
function lxLSuite(){const [A,st]=lxCtxSt();if(st.i+1>=A.groupes.length)return lxSuivante();st.i++;ctx.rsel=null;save();render();}

/* --- Ordre des mots en étiquettes (maquette B-Ordre) ------------------ */
LX_TYPES.ordre=function(L,P,A,st){
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i];
  const r=st.r[i]=st.r[i]||{pose:[],ord:null,st:'idle'};
  const toks=it.toks.concat(it.extra||[]);
  if(!r.ord){r.ord=shuffle(toks.map((t,k)=>k));save();}
  const done=r.st==='correct'||r.st==='revealed';
  const pose=r.pose.map((k,pi)=>`<button class="lx-et pose${done&&r.st==='correct'?' ok':''}" ${done?'disabled':''} onclick="lxOOte(${pi})"><span class="h">${esc(toks[k][0])}</span><span class="p">${esc(toks[k][1])}</span></button>`).join('')
    +(done?'':'<span class="lx-curseur" aria-hidden="true"></span>');
  const sac=r.ord.map(k=>{const u=r.pose.indexOf(k)>=0;
    return `<button class="lx-et${u?' use':''}" ${u||done?'disabled':''} onclick="lxOPose(${k})"><span class="h">${esc(toks[k][0])}</span><span class="p">${esc(toks[k][1])}</span></button>`;}).join('');
  let fb='';
  if(r.st==='wrong1')fb=lxFb('mi','Pas tout à fait.',(it.hint||'Regardez la place de chaque mot.')+' Touchez une étiquette de la ligne du haut pour la retirer.');
  else if(r.st==='correct')fb=lxFb('ok','C’est juste.',it.why);
  else if(r.st==='revealed')fb=lxFb('ko','La bonne phrase : <span class="zh">'+esc(it.toks.map(t=>t[0]).join(''))+'</span>',it.why);
  return lxEcran(L,P,A,(i+(done?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-afr"><div class="l">${esc(it.sur||A.sur||'Écrivez en chinois')}</div>${it.base?`<div class="lx-hz18">${esc(it.base[0])}</div>${it.base[1]?`<div class="lx-py">${esc(it.base[1])}</div>`:''}`:''}${it.fr?`<div class="f"${it.base?' style="font-size:15px;font-weight:600"':''}>« ${esc(it.fr)} »</div>`:''}</div>
    <div aria-label="Votre phrase" class="lx-ligne-rep${LX_SECOUE?' lx-shake':''}">${pose}</div>
    ${done?`<button class="lx-b2" onclick="lxDire('${jq(it.toks.map(t=>t[0]).join(''))}')">Écouter la phrase</button>`:`<div class="lx-sac">${sac}</div>`}
    ${it.note||A.note?`<p class="lx-petit">${esc(it.note||A.note)}</p>`:''}
    ${fb}
    ${done?lxB1(i+1<N?'Phrase suivante':'Terminer','lxQSuite2()'):lxB1('Vérifier','lxOVerif()',!r.pose.length)}</div>`);
};
LX_SECOUE=false;
function lxOPose(k){const [A,st]=lxCtxSt(),r=st.r[st.i];if(r.pose.indexOf(k)<0)r.pose.push(k);save();render();}
function lxOOte(pi){const [A,st]=lxCtxSt(),r=st.r[st.i];r.pose.splice(pi,1);save();render();}
function lxOVerif(){
  const [A,st]=lxCtxSt(),i=st.i,it=A.items[i],r=st.r[i];
  const toks=it.toks.concat(it.extra||[]);
  const dit=r.pose.map(k=>toks[k][0]).join('');
  const bons=[it.toks.map(t=>t[0]).join('')].concat(it.alt||[]);
  if(bons.indexOf(dit)>=0){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');}
  else if(r.st==='wrong1'){r.st='revealed';st.res[i]='ko';r.pose=it.toks.map((t,k)=>k);beep('no');}
  else{r.st='wrong1';r.deja=1;LX_SECOUE=true;beep('no');}
  save();render();
}
function lxQSuite2(){lxQSuite();}

/* --- Dictée (maquette B-Dictee) --------------------------------------- */
LX_TYPES.dictee=function(L,P,A,st){
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i];
  const r=st.r[i]=st.r[i]||{v:'',st:'idle'};
  const done=r.st==='correct'||r.st==='revealed';
  const vit=ctx.dvit||.75;
  const cible=hanChars(it.hz);
  let cases='',fb='';
  if(r.st!=='idle'){
    const d=hanChars(r.v);
    cases=`<div class="lx-cases">${cible.map((c,k)=>{const ok=d[k]===c||(r.st==='revealed');const aff=r.st==='revealed'?c:(d[k]||'？');
      return `<span class="lx-case ${ok?'ok':'ko'}${(!ok&&LX_SECOUE)?' lx-shake':''}">${esc(aff)}</span>`;}).join('')}</div>`;
  }
  if(r.st==='wrong1')fb=lxFb('mi',r.nfaux===1?'Presque : un caractère à corriger.':'Pas tout à fait.',(it.why||'Réécoutez, puis corrigez les caractères soulignés.')+' Corrigez, puis vérifiez de nouveau.');
  else if(r.st==='correct')fb=lxFb('ok','C’est juste.',`<span class="zh">${esc(it.hz)}</span> ${esc(it.py)} : ${esc(it.fr)}.`);
  else if(r.st==='revealed')fb=lxFb('ko','La bonne réponse : <span class="zh">'+esc(it.hz)+'</span> ('+esc(it.py)+').',it.why||esc(it.fr));
  LX_SECOUE=false;
  return lxEcran(L,P,A,(i+(done?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-dic">
      <button class="lx-gros" aria-label="Écouter le mot" onclick="lxDire('${jq(it.hz)}',${vit})">${LXI.hpGros}</button>
      <div class="lx-vit"><button class="${vit<1?'on':''}" onclick="ctx.dvit=.75;render()">0,75</button><button class="${vit===1?'on':''}" onclick="ctx.dvit=1;render()">1</button></div>
      ${cases}
      <label>Votre réponse<input id="lx-dic" lang="zh-CN" autocomplete="off" value="${esc(r.v)}" ${done?'disabled':''} onkeydown="if(event.key==='Enter')lxDVerif()"></label>
    </div>
    ${fb}
    ${done?lxB1(i+1<N?'Mot suivant':'Terminer','lxQSuite()'):lxB1('Vérifier','lxDVerif()')}</div>`);
};
function lxDVerif(){
  const [A,st]=lxCtxSt(),i=st.i,it=A.items[i],r=st.r[i];
  const el=document.getElementById('lx-dic');r.v=el?el.value.trim():r.v;
  if(!r.v)return toast('Écrivez d’abord le mot.');
  const d=hanChars(r.v),c=hanChars(it.hz);
  const nfaux=c.filter((x,k)=>d[k]!==x).length+Math.max(0,d.length-c.length);
  r.nfaux=nfaux;
  if(!nfaux){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');}
  else if(r.st==='wrong1'){r.st='revealed';st.res[i]='ko';beep('no');}
  else{r.st='wrong1';r.deja=1;LX_SECOUE=true;beep('no');}
  save();render();
}

/* --- Atelier de grammaire (maquettes B-Atelier et B-Fiche) ------------
   Observer (les phrases surlignées) · Déduire (questions guidées, une à la
   fois) · La règle (étiquettes, puis la vraie fiche) · Appliquer. */
function lxMarque(s){
  return esc(s).replace(/\[b:([^\]]+)\]/g,'<span class="lx-bleu">$1</span>').replace(/\[o:([^\]]+)\]/g,'<span class="lx-ocre">$1</span>');
}
function lxNu(s){return String(s).replace(/\[[bo]:([^\]]+)\]/g,'$1');}
function lxEtapes(n){
  const E=['Observer','Déduire','La règle','Appliquer'];
  return `<div aria-label="Étapes de l’atelier" class="lx-etapes">${E.map((e,i)=>`<div class="${i<n?'fait':i===n?'cour':''}"><span class="n">${i+1}</span><span class="l">${e}</span></div>`).join('')}</div>`;
}
LX_TYPES.atelier=function(L,P,A,st){
  st.e=st.e||0;
  if(st.e>=3)return lxAppliquer(L,P,A,st);
  if(st.e===2&&st.regleOk)return lxFicheG(L,P,A,st);
  const D=A.ded,di=st.di||0;
  const obs=A.obs.map(o=>`<div class="lx-obs"><button class="lx-ecou" aria-label="Écouter" onclick="lxDire('${jq(lxNu(o.hz))}')">${LXI.hp}</button>
    <div style="min-width:0"><span class="qui">${esc(o.qui)}</span><div class="hz">${lxMarque(o.hz)}</div><div class="lx-py">${esc(o.py)}</div><div class="lx-fr">${esc(o.fr)}</div></div></div>`).join('');
  const ded=D.map((q,k)=>{
    if(k<di)return `<div class="lx-dfait"><span class="c">${LXI.coche(14)}</span><div><b>${k+1}. ${q.q}</b><br><span>${q.rep}</span></div></div>`;
    if(k>di||st.e<1)return `<div class="lx-dvenir"><span class="n">${k+1}</span>${q.q}</div>`;
    return lxDedCour(q,k,st);
  }).join('');
  const regleZone=st.e>=2||di>=D.length?lxRegle(A,st):`<div class="lx-dvenir"><span class="n">✎</span>Pour finir : complétez la règle avec des étiquettes</div>`;
  const f=(st.e===0?0:(1+di)/(D.length+3));
  return lxEcran(L,P,A,f,`<div class="lx-corps">${lxMeta(A)}${lxEtapes(Math.min(st.e<1?0:di>=D.length?2:1,2))}${lxConsigne(A)}
    <div class="lx-h2r"><h2>1 · Observer</h2><span>vos surlignages</span></div>${obs}
    ${st.e<1?lxB1('J’ai observé : passer aux questions','lxAtE(1)'):`<div class="lx-h2r" style="margin-top:8px"><h2>2 · Déduire</h2><span>une question à la fois</span></div>${ded}${regleZone}`}</div>`);
};
function lxAtE(n){const [A,st]=lxCtxSt();st.e=n;save();render();}
function lxDedCour(q,k,st){
  const r=st.r['d'+k]=st.r['d'+k]||{};
  let corps='',fb='',btn;
  if(q.type==='ranger'){
    const pl=r.pl||{};
    const libres=q.morceaux.map((m,mi)=>pl[mi]==null?`<button class="lx-morc${r.on===mi?' on':''}" onclick="lxRgOn(${k},${mi})">${esc(m.h)}</button>`:'').join('');
    corps=`<div class="aide">Touchez un morceau, puis la case où il va.</div>
      <div style="display:flex;flex-wrap:wrap;gap:6px">${libres}</div>
      <div class="lx-boites">${q.boites.map((b,bi)=>`<button class="lx-boite" onclick="lxRgBoite(${k},${bi})"><span class="t">${esc(b)}</span>
        ${q.morceaux.map((m,mi)=>pl[mi]===bi?`<span class="lx-morc range${r.verif&&m.b!==bi?' ko':''}" onclick="event.stopPropagation();lxRgOte(${k},${mi})">${esc(m.h)}</span>`:'').join('')}</button>`).join('')}</div>`;
    const plein=q.morceaux.every((m,mi)=>pl[mi]!=null);
    if(r.verif==='mi')fb=lxFb('mi','Pas tout à fait.',q.hint||'Les morceaux entourés de rouge ne sont pas dans la bonne case.');
    btn=lxB1('Vérifier',`lxRgVerif(${k})`,!plein);
  }else{
    corps=`<div class="lx-opts${LX_SECOUE?' lx-shake':''}">${q.o.map((o,oi)=>`<button class="lx-opt${r.sel===oi?' sel':''}" onclick="lxDPick(${k},${oi})"><span aria-hidden="true" class="lx-dot">${r.sel===oi&&r.faux?LXI.croix:''}</span><span>${o}</span></button>`).join('')}</div>`;
    if(r.faux)fb=lxFb('mi','Pas tout à fait.',q.hint);
    btn=lxB1('Vérifier',`lxDVer(${k})`,r.sel==null);
  }
  LX_SECOUE=false;
  return `<section class="lx-dcour"><div class="q">${k+1}. ${q.q}</div>${corps}${fb}${btn}</section>`;
}
function lxDPick(k,oi){const [A,st]=lxCtxSt();const r=st.r['d'+k];r.sel=oi;save();render();}
function lxDVer(k){
  const [A,st]=lxCtxSt(),q=A.ded[k],r=st.r['d'+k];
  if(r.sel===q.a){st.di=k+1;st.res.push(r.faux?'mi':'ok');beep('ok');}
  else if(r.faux){st.di=k+1;st.res.push('ko');beep('no');}
  else{r.faux=1;LX_SECOUE=true;beep('no');}
  save();render();
}
function lxRgOn(k,mi){const [A,st]=lxCtxSt();const r=st.r['d'+k];r.on=r.on===mi?null:mi;save();render();}
function lxRgBoite(k,bi){const [A,st]=lxCtxSt();const r=st.r['d'+k];if(r.on==null)return;r.pl=r.pl||{};r.pl[r.on]=bi;r.on=null;r.verif=null;save();render();}
function lxRgOte(k,mi){const [A,st]=lxCtxSt();const r=st.r['d'+k];delete r.pl[mi];r.verif=null;save();render();}
function lxRgVerif(k){
  const [A,st]=lxCtxSt(),q=A.ded[k],r=st.r['d'+k];
  const ok=q.morceaux.every((m,mi)=>r.pl[mi]===m.b);
  if(ok||r.essai){st.di=k+1;st.res.push(ok?(r.essai?'mi':'ok'):'ko');beep(ok?'ok':'no');}
  else{r.verif='mi';r.essai=1;beep('no');}
  save();render();
}
/* La règle à compléter avec des étiquettes. */
function lxRegle(A,st){
  const R=A.regle,r=st.r.regle=st.r.regle||{v:{}};
  const txt=R.txt.replace(/\{(\d+)\}/g,(m,n)=>{
    const v=r.v[n],c=v!=null?R.chips[v]:null;const cl=r.verif?(c===R.ok[n]?' ok':' ko'):'';
    return `<button class="lx-trou${v!=null?' plein':''}${cl}" onclick="lxTrou(${n})">${v!=null?esc(c):'…'}</button>`;
  });
  const prises=Object.values(r.v);
  const chips=R.chips.map((c,ci)=>`<button class="lx-morc${r.on===ci?' on':''}" ${prises.indexOf(ci)>=0?'disabled style="opacity:.35"':''} onclick="lxChip(${ci})">${esc(c)}</button>`).join('');
  const plein=R.ok.every((x,n)=>r.v[n]!=null);
  let fb='';
  if(r.verif==='mi')fb=lxFb('mi','Pas tout à fait.',R.hint||'Une étiquette n’est pas à sa place : touchez-la pour la retirer.');
  return `<section class="lx-dcour"><div class="q">Complétez la règle avec les étiquettes</div><div class="aide">Touchez une étiquette, puis le trou où elle va.</div>
    <div class="lx-trous">${txt}</div><div style="display:flex;flex-wrap:wrap;gap:6px">${chips}</div>${fb}${lxB1('Vérifier','lxRegleVerif()',!plein)}</section>`;
}
function lxChip(ci){const [A,st]=lxCtxSt();const r=st.r.regle;r.on=r.on===ci?null:ci;save();render();}
function lxTrou(n){const [A,st]=lxCtxSt();const r=st.r.regle;r.verif=null;if(r.v[n]!=null&&r.on==null){delete r.v[n];}else if(r.on!=null){r.v[n]=r.on;r.on=null;}save();render();}
function lxRegleVerif(){
  const [A,st]=lxCtxSt(),R=A.regle,r=st.r.regle;
  const ok=R.ok.every((x,n)=>R.chips[r.v[n]]===x);
  if(ok||r.essai){
    if(!ok){const pris=[];R.ok.forEach((x,n)=>{const k=R.chips.findIndex((c,ci)=>c===x&&pris.indexOf(ci)<0);pris.push(k);r.v[n]=k;});}
    st.res.push(ok?(r.essai?'mi':'ok'):'ko');st.e=2;st.regleOk=1;st.carte=0;
    (A.fiche&&A.fiche.gid?[A.fiche.gid]:[]).forEach(lxOuvrirFiche);
    beep(ok?'ok':'no');
  }else{r.verif='mi';r.essai=1;beep('no');}
  save();render();scrollTo(0,0);
}
/* La vraie fiche de l’onglet Grammaire, avec son animation. */
let LX_ANIM={ph:0,iv:null};
function lxFicheG(L,P,A,st){
  const F=A.fiche,N=F.cartes.length,ci=Math.min(st.carte||0,N-1),C=F.cartes[ci];
  const pts=F.cartes.map((c,i)=>`<span class="${i===ci?'on':''}"></span>`).join('');
  const anim=C.anim?`<div class="lx-anim"><span class="t">Regardez la phrase se construire</span>
    <div class="lx-toks" id="lx-toks">${lxToks(C.anim,LX_ANIM.ph)}</div>
    <div aria-live="polite" class="lx-say" id="lx-say">${esc(C.anim.say[Math.min(LX_ANIM.ph,C.anim.say.length-1)])}</div>
    <button class="lx-rejouer" onclick="lxAnim()">${LXI.rejouer}Rejouer</button></div>`:'';
  const ex=(C.ex||[]).map(e=>`<div><div style="display:flex;gap:8px;align-items:center"><button class="lx-ecou" aria-label="Écouter" style="width:32px;height:32px" onclick="lxDire('${jq(e.hz)}')">${LXI.hp}</button><span class="lx-hz18">${esc(e.hz)}</span></div><div class="lx-py">${esc(e.py)}</div><div class="lx-fr">${esc(e.fr)}</div></div>`).join('');
  const fin=ci===N-1;
  setTimeout(()=>{if(C.anim&&!LX_ANIM.iv&&LX_ANIM.ph===0)lxAnim();},60);
  return lxEcran(L,P,A,.7,`<div class="lx-corps" style="padding-top:12px">${lxEtapes(2)}
    <div class="lx-ouv">${LXI.livre}Nouvelle fiche ouverte : vous la retrouvez dans l’onglet Grammaire.</div>
    <div class="lx-cnav"><button aria-label="Carte précédente" ${ci===0?'disabled':''} onclick="lxCarte(-1)">${LXI.chev('#1F4E9E')}</button>
      <div style="text-align:center"><div class="lx-cpts">${pts}</div><span class="lx-cnom">${esc(C.nom)}</span></div>
      <button aria-label="Carte suivante" ${fin?'disabled':''} style="transform:scaleX(-1)" onclick="lxCarte(1)">${LXI.chev('#1F4E9E')}</button></div>
    <section class="lx-gcarte" ontouchstart="LX_SW=event.touches[0].clientX" ontouchend="lxSwipe(event)">
      <span aria-hidden="true" class="fil">${esc(C.fil||'的')}</span>
      <div class="sur">${C.sur}</div><h2>${esc(C.titre)}</h2><p>${C.html}</p>${anim}
      ${ex?`<div class="lx-gex">${ex}</div>`:''}
      ${C.piege?`<div class="lx-piege"><b>Le piège du francophone</b> : ${C.piege}</div>`:''}</section>
    ${fin?'':'<p class="lx-note">Glissez la carte vers la gauche pour la suite'+(F.suite?' : '+esc(F.suite):'')+'.</p>'}
    ${lxB1('J’ai compris : appliquer','lxAtE(3)',!fin&&!st.vuToutes)}
    <a class="lx-b3" style="display:block;text-align:center;line-height:44px" href="grammaire.html?g=${encodeURIComponent(F.gid)}">Ouvrir la fiche dans l’onglet Grammaire</a></div>`,{porc:true});
}
let LX_SW=0;
function lxSwipe(e){const x=e.changedTouches[0].clientX;if(Math.abs(x-LX_SW)>50)lxCarte(x<LX_SW?1:-1);}
function lxCarte(d){
  const [A,st]=lxCtxSt();const N=A.fiche.cartes.length;
  st.carte=Math.max(0,Math.min(N-1,(st.carte||0)+d));if(st.carte===N-1)st.vuToutes=1;
  lxAnimStop();LX_ANIM.ph=0;save();render();
}
function lxToks(an,ph){
  return an.toks.map(([h,p,r])=>{
    const shown=r==='n'||r==='v'||(r==='c'&&ph>=1)||ph>=2;
    let bg='#fff',fg='#2C2723',sh='#C9D7EE';
    if(r==='c'&&ph>=2){bg='#E2B04A';sh='#B5862A';}
    if((r==='de'||r==='shi')&&ph>=2){bg='#1F4E9E';fg='#fff';sh='#133672';}
    const gone=r==='shi'&&an.oral&&ph>=4;
    return `<span class="lx-tok" style="max-width:${gone||!shown?0:160}px;opacity:${shown&&!gone?1:0};transform:translateY(${shown?0:14}px) scale(${gone?.3:1})">
      <span class="h" style="background:${bg};color:${fg};box-shadow:0 4px 0 ${sh}">${esc(h)}</span><span class="p">${esc(p)}</span></span>`;
  }).join('');
}
function lxAnimStop(){if(LX_ANIM.iv){clearInterval(LX_ANIM.iv);LX_ANIM.iv=null;}}
function lxAnim(){
  lxAnimStop();LX_ANIM.ph=0;
  const maj=()=>{
    const t0=document.getElementById('lx-toks');if(!t0||view!=='act'||!LECONS[ctx.l]||ctx.p==null){lxAnimStop();return;}
    const [A,st]=lxCtxSt();const C=A.fiche&&A.fiche.cartes[st.carte||0];if(!C||!C.anim){lxAnimStop();return;}
    const t=document.getElementById('lx-toks'),s=document.getElementById('lx-say');
    if(!t){lxAnimStop();return;}
    t.innerHTML=lxToks(C.anim,LX_ANIM.ph);s.textContent=C.anim.say[Math.min(LX_ANIM.ph,C.anim.say.length-1)];
  };
  maj();
  const red=matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches;
  if(red){LX_ANIM.ph=4;maj();return;}
  LX_ANIM.iv=setInterval(()=>{if(LX_ANIM.ph>=4){lxAnimStop();return;}LX_ANIM.ph++;maj();},1500);
}
/* Appliquer : des items de QCM (transformation, choix de la forme). */
function lxAppliquer(L,P,A,st){
  const sub=st.appl=st.appl||{i:0,r:{},res:[]};
  return LX_TYPES.qcm(L,P,lxApplA(A),sub);
}

/* =====================================================================
   Production. Ce que le code peut vérifier, c’est le code qui le vérifie
   (listes de réponses acceptées par catégorie, structures, longueur) ;
   l’IA ne juge que le sens libre, ne donne jamais d’échec sec, et porte
   l’avertissement « Le correcteur est une IA : il peut se tromper ».
   ===================================================================== */
function lxIA(){return S.settings.provider!=='none'&&!!(S.settings.apikey||'').trim();}
const LX_AV_IA='Le correcteur est une IA : il peut se tromper.';
function lxCat(L,cat,v){
  const C=(L.cats||{})[cat];if(!C)return false;
  const n=normZh(v);if(!n)return false;
  if((C.mots||[]).some(m=>n.indexOf(normZh(m))>=0))return true;
  if(C.re)try{return new RegExp(C.re).test(n);}catch(e){}
  return false;
}
async function lxIATexte(sys,txt,niveau){
  return iaTexte(S.settings.provider,S.settings.apikey.trim(),sys,[{role:'user',text:txt}],niveau||'low',false);
}

/* --- Écrit guidé : fiche de profil (non notée), puis phrases à compléter */
LX_TYPES.ecrit=function(L,P,A,st){
  const prof=A.profil||[];
  if(prof.length&&!st.profilFait){
    const v=st.r.profil=st.r.profil||{};
    return lxEcran(L,P,A,0,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
      <section class="lx-fiche" style="padding:12px"><h3>${esc(A.profil_titre||'Votre profil')}</h3>
      ${prof.map((f,k)=>`<label style="display:flex;flex-direction:column;gap:4px;font-size:13.5px;color:#5B534C;margin-top:8px">${esc(f.lab)}
        ${f.long?`<textarea class="lx-ta" id="lx-pf${k}" placeholder="${esc(f.ph||'')}">${esc(v[k]||'')}</textarea>`:`<input class="lx-champ" id="lx-pf${k}" lang="zh-CN" placeholder="${esc(f.ph||'')}" value="${esc(v[k]||'')}">`}</label>`).join('')}
      <p class="lx-note" style="margin-top:8px">Cette fiche n’est pas notée : elle vous sert à préparer la suite.</p></section>
      ${lxB1('Continuer','lxProfil()')}</div>`);
  }
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i];
  const r=st.r[i]=st.r[i]||{v:'',st:'idle'};
  const done=['correct','revealed','conteste'].indexOf(r.st)>=0;
  let fb='';
  if(r.st==='wrong1')fb=lxFb('mi','Pas tout à fait.',(it.hint||'Relisez la phrase.')+' Corrigez, puis vérifiez de nouveau.');
  else if(r.st==='ia')fb=lxFb('mi','Réponse imprévue.',esc(r.ia||'')+`<br><span style="font-size:12.5px;color:#5B534C">${LX_AV_IA}</span>`);
  else if(r.st==='correct')fb=lxFb('ok','C’est juste.',it.why||'');
  else if(r.st==='revealed')fb=lxFb('ko','Une réponse possible : <span class="zh">'+esc(it.exemple)+'</span>',it.why||'');
  else if(r.st==='conteste')fb=lxFb('mi','Gardé à revoir.','Votre réponse est acceptée et marquée à revoir dans le bilan.');
  return lxEcran(L,P,A,(i+(done?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-afr"><div class="l">${esc(it.sur||'Complétez la phrase')}</div><div class="f">${esc(it.fr)}</div></div>
    ${it.base?`<div class="lx-carte lx-qo"><button class="lx-ecou" aria-label="Écouter" onclick="lxDire('${jq(it.base[0])}')">${LXI.hp}</button><div><div class="lx-hz18">${esc(it.base[0])}</div><div class="lx-py">${esc(it.base[1])}</div></div></div>`:''}
    <div class="lx-carte" style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;font-family:'Noto Sans SC',sans-serif;font-size:20px">
      <span>${esc(it.avant)}</span><input id="lx-ec" class="lx-champ" lang="zh-CN" style="width:150px;font-size:20px;height:48px" value="${esc(r.v)}" ${done?'disabled':''} onkeydown="if(event.key==='Enter')lxEVerif()"><span>${esc(it.apres)}</span></div>
    ${fb}
    ${done?lxB1(i+1<N?'Phrase suivante':'Terminer','lxQSuite()'):lxB1('Vérifier','lxEVerif()')}
    ${((r.st==='wrong1'&&!it.ok)||r.st==='ia')?'<button class="lx-b3" onclick="lxConteste()">Je pense que c’est juste</button>':''}</div>`);
};
function lxProfil(){
  const [A,st]=lxCtxSt();const v=st.r.profil=st.r.profil||{};
  (A.profil||[]).forEach((f,k)=>{const e=document.getElementById('lx-pf'+k);if(e)v[k]=e.value;});
  st.profilFait=1;save();render();scrollTo(0,0);
}
async function lxEVerif(){
  const [A,st]=lxCtxSt(),L=LECONS[ctx.l],i=st.i,it=A.items[i],r=st.r[i];
  const e=document.getElementById('lx-ec');r.v=e?e.value.trim():r.v;
  if(!r.v)return toast('Écrivez d’abord votre réponse.');
  if(it.ok){
    /* Réponses fermées : le code tranche seul, sans IA. */
    if(it.ok.some(x=>normZh(x)===normZh(r.v))){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');}
    else if(r.st==='wrong1'){r.st='revealed';st.res[i]='ko';beep('no');}
    else{r.st='wrong1';r.deja=1;beep('no');}
    save();render();return;
  }
  if(lxCat(L,it.cat,r.v)&&(!it.re||new RegExp(it.re).test(normZh(r.v)))){r.st='correct';st.res[i]=r.deja?'mi':'ok';beep('ok');save();render();return;}
  if(lxIA()&&r.st!=='ia'){
    r.st='ia';r.ia='Vérification en cours…';save();render();
    try{
      const rep=await lxIATexte('Tu vérifies une réponse d’apprenante francophone en chinois (HSK 2). Réponds en français, en une ou deux phrases, sans échec sec : dis si la réponse convient dans la phrase, et propose une correction si besoin. Commence par OUI ou NON.',
        `Phrase : ${it.avant}____${it.apres}\nCe qui est attendu : ${it.attendu||it.cat}\nRéponse : ${r.v}`);
      if(/^\s*OUI/i.test(rep)){r.st='correct';r.ia='';st.res[i]=r.deja?'mi':'ok';beep('ok');}
      else{r.ia=rep.replace(/^\s*NON[ ,.:]*/i,'');r.deja=1;}
    }catch(err){r.st='wrong1';r.deja=1;}
    save();render();return;
  }
  if(r.st==='wrong1'||r.st==='ia'){r.st='revealed';st.res[i]='ko';beep('no');}
  else{r.st='wrong1';r.deja=1;beep('no');}
  save();render();
}
function lxConteste(){const [A,st]=lxCtxSt(),r=st.r[st.i];r.st='conteste';st.res[st.i]='mi';st.conteste=(st.conteste||0)+1;save();render();}

/* --- Oral au micro (maquette B-Oral) ----------------------------------- */
LX_TYPES.oral=function(L,P,A,st){
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i];
  const r=st.r[i]=st.r[i]||{};
  const ecoute=ctx.ecoute===i;
  const ctrl=r.ctrl?`<div class="lx-ctrl">${r.ctrl.map(c=>`<span><span class="lx-pas ${c.ok?'ok':'ko'}">${c.ok?LXI.coche(12):''}</span>${c.txt}</span>`).join('')}</div>`:'';
  const compris=r.trans?`<section class="lx-carte lx-compris"><div class="lx-pet">Ce que la machine a compris</div>
    <div class="zh" style="font-size:19px">${esc(r.trans)}</div>${ctrl}</section>`:'';
  const ia=r.ia?`<section class="lx-ia"><div>Le retour du correcteur</div><p>${esc(r.ia)}</p><p class="av">${LX_AV_IA}</p></section>`:'';
  const err=r.err?lxFb('mi','Le micro n’a rien donné.',esc(r.err)):'';
  return lxEcran(L,P,A,(i+(r.fait?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-carte lx-qo"><button class="lx-ecou" aria-label="Écouter" onclick="lxDire('${jq(it.hz)}')">${LXI.hp}</button>
      <div><div class="lx-pet">${esc(it.sur||'La question')}</div>${it.cache_hz?'':`<div class="lx-hz18">${esc(it.hz)}</div><div class="lx-py">${esc(it.py)}</div>`}${it.fr&&it.montrer_fr?`<div class="lx-fr">${esc(it.fr)}</div>`:''}</div></div>
    ${it.img?`<div class="lx-photo">${lxImage(ctx.l,it.img)}</div>`:''}
    ${it.aide?`<p class="lx-note" style="text-align:left">${it.aide}</p>`:''}
    <div class="lx-micz"><button aria-label="Parler" class="lx-mic${ecoute?' on':' lx-pulse'}" onclick="lxMic()">${LXI.micro}</button><span style="font-size:13px;color:#776E66">${ecoute?'Je vous écoute… touchez pour arrêter':'Touchez pour parler'}</span></div>
    ${err}${compris}${ia}
    ${r.trans?`<div class="lx-duo"><button class="lx-b2" onclick="lxMic()">Réessayer</button>${lxB1(i+1<N?'Question suivante':'Terminer','lxOralSuite()')}</div>
      ${r.ok?'':'<button class="lx-b3" onclick="lxOralConteste()">Je pense que c’est juste (si le correcteur s’est trompé)</button>'}`:
      `<button class="lx-b3" onclick="lxOralPasser()">Je ne peux pas parler maintenant : passer</button>`}</div>`);
};
LX_TYPES.oral_libre=LX_TYPES.oral;
function lxMic(){
  if(ctx.ecoute!=null){ecouteStop();return;}
  const [A,st]=lxCtxSt(),i=st.i;
  ctx.ecoute=i;render();
  ecouterMoi({duree:A.duree_s?A.duree_s*1000:9000,onresult:alts=>{ctx.ecoute=null;lxOralJuge(alts);},
    onerror:code=>{ctx.ecoute=null;const r=lxCtxSt()[1].r[i];r.err=ecouteErreur(code);save();render();}});
}
async function lxOralJuge(alts){
  const [A,st]=lxCtxSt(),L=LECONS[ctx.l],i=st.i,it=A.items[i],r=st.r[i]=st.r[i]||{};
  const t=alts[0];r.trans=t;r.err='';r.ia='';
  const n=normZh(t);
  const ctrl=[];
  const esquive=it.esquive&&lxCat(L,'esquive',t);
  (it.attend||[]).forEach(a=>ctrl.push({ok:lxCat(L,a.cat,t)||esquive,txt:esquive?'Vous esquivez : c’est une réponse acceptée':a.lab}));
  (it.struct||[]).forEach(s=>{let ok=false;try{ok=new RegExp(s.re).test(n);}catch(e){}ctrl.push({ok:ok||esquive,txt:s.lab});});
  r.ctrl=ctrl;r.ok=ctrl.every(c=>c.ok);
  r.fait=1;st.res[i]=r.ok?'ok':'mi';
  save();render();
  if(lxIA()){
    r.ia='Le correcteur lit votre réponse…';render();
    try{
      r.ia=await lxIATexte(`Tu es un professeur de chinois bienveillant. ${A.type==='repondre'?'L’apprenante (francophone, HSK 2) répond par écrit à un message dans une messagerie. Si elle utilise un mot de parenté qui n’est pas le bon, dis-le et donne le bon. Ne pénalise jamais l’absence de 了.':'L’apprenante (francophone, HSK 2) répond à l’oral à une question ; tu lis la transcription automatique de sa voix.'} Réponds en français, en deux ou trois phrases : dis ce que tu as compris, si c’est clair et naturel, et propose une formulation plus naturelle seulement si elle existe (en chinois, sans pinyin). Pas d’échec sec, pas de préambule.${it.consigne_ia?' '+it.consigne_ia:''}`,
        `Question : ${it.hz}\nCe qui est attendu : ${it.attendu||''}\nTranscription : ${t}`,'low');
    }catch(e){r.ia='';}
    save();render();
  }
}
function lxOralSuite(){ecouteAnnule();ctx.ecoute=null;lxQSuite();}
function lxOralConteste(){const [A,st]=lxCtxSt();const r=st.r[st.i];r.ok=1;st.res[st.i]='mi';st.conteste=(st.conteste||0)+1;save();render();}
function lxOralPasser(){const [A,st]=lxCtxSt();const r=st.r[st.i]=st.r[st.i]||{};r.fait=1;st.res[st.i]='ko';st.passe=(st.passe||0)+1;save();lxOralSuite();}

/* --- Conversation avec l’IA (à l’oral ou à l’écrit) ------------------- */
LX_TYPES.conv=function(L,P,A,st){
  const m=st.r.msgs=st.r.msgs||[{role:'assistant',text:A.ouverture.hz}];
  const tours=m.filter(x=>x.role==='user').length;
  const ecoute=ctx.ecoute==='conv';
  const bulles=m.map(x=>`<div class="lx-bul ${x.role==='user'?'moi':'elle'} zh">${esc(x.text)}${x.role==='assistant'?` <button class="lx-ecou" style="display:inline-flex;width:30px;height:30px;vertical-align:middle" aria-label="Écouter" onclick="lxDire('${jq(x.text)}')">${LXI.hp}</button>`:''}</div>`).join('');
  if(!lxIA())return lxEcran(L,P,A,0,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    ${lxFb('mi','Il faut une clé d’IA.','La conversation se fait avec l’IA : ajoutez votre clé dans Réglages, puis revenez. Vous pouvez passer cette activité en attendant.')}
    <a class="lx-b2" style="display:flex;align-items:center;justify-content:center" href="reglages.html">Ouvrir les Réglages</a>
    <button class="lx-b3" onclick="lxConvPasser()">Passer pour l’instant</button></div>`);
  const fini=!!st.r.retour;
  return lxEcran(L,P,A,Math.min(1,tours/(A.tours||6)),`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-chat">${bulles}${st.r.attente?'<div class="lx-bul elle">…</div>':''}</div>
    ${fini?`<section class="lx-ia"><div>Le retour du correcteur</div><p>${esc(st.r.retour)}</p><p class="av">${LX_AV_IA}</p></section>${lxB1('Continuer','lxSuivante()')}`:`
    <div class="lx-micz"><button aria-label="Parler" class="lx-mic${ecoute?' on':''}" onclick="lxConvMic()">${LXI.micro}</button><span style="font-size:13px;color:#776E66">${ecoute?'Je vous écoute… touchez pour arrêter':'Touchez pour parler, ou écrivez'}</span></div>
    <div style="display:flex;gap:8px"><input id="lx-cv" class="lx-champ" lang="zh-CN" style="font-size:18px" onkeydown="if(event.key==='Enter')lxConvEnvoie()"><button class="lx-b2" style="width:auto;padding:0 16px" onclick="lxConvEnvoie()">Envoyer</button></div>
    ${tours>=(A.tours_min||4)?lxB1('Terminer la conversation','lxConvFin()'):`<p class="lx-note">Échangez au moins ${A.tours_min||4} fois, puis vous pourrez terminer.</p>`}`}</div>`);
};
function lxConvMic(){
  if(ctx.ecoute==='conv'){ecouteStop();return;}
  ctx.ecoute='conv';render();
  ecouterMoi({duree:12000,onresult:alts=>{ctx.ecoute=null;lxConvEnvoie(alts[0]);},onerror:c=>{ctx.ecoute=null;toast(ecouteErreur(c));render();}});
}
async function lxConvEnvoie(t){
  const [A,st]=lxCtxSt();
  if(t==null){const e=document.getElementById('lx-cv');t=e?e.value.trim():'';}
  if(!t)return;
  st.r.msgs.push({role:'user',text:t});st.r.attente=1;save();render();
  try{
    const rep=await iaTexte(S.settings.provider,S.settings.apikey.trim(),A.role+lxConvAvec(A),st.r.msgs.map(x=>({role:x.role,text:x.text})),'low',false);
    st.r.msgs.push({role:'assistant',text:rep.trim()});lxDire(rep.trim());
  }catch(e){toast('L’IA ne répond pas : '+e.message);}
  st.r.attente=0;save();render();
}
/* Conversation qui part d’un texte écrit plus tôt par l’apprenante (tâche finale). */
function lxConvAvec(A){
  if(!A.avec)return '';
  const t=((lxA(ctx.l,A.avec).r||{}).v||'').trim();
  return t?'\n她写的内容：「'+t+'」':'';
}
async function lxConvFin(){
  const [A,st]=lxCtxSt();
  st.r.retour='Le correcteur relit la conversation…';render();
  try{
    st.r.retour=await lxIATexte('Tu es professeur de chinois. Voici une conversation entre une apprenante francophone (HSK 2) et un personnage. Réponds en français, brièvement : ce qu’elle a bien su dire, puis deux ou trois corrections au plus (écrit → mieux), puis une formule naturelle à retenir. Pas de note, pas d’échec sec.',
      st.r.msgs.map(x=>(x.role==='user'?'Apprenante : ':'Personnage : ')+x.text).join('\n'),'medium');
  }catch(e){st.r.retour='Le retour n’a pas pu être fait ('+e.message+'). Votre conversation est gardée.';}
  st.res=['ok'];save();render();
}
function lxConvPasser(){const [A,st]=lxCtxSt();st.res=['ko'];st.passe=1;save();lxSuivante();}

/* --- Tâche finale -------------------------------------------------------- */
LX_TYPES.tache=function(L,P,A,st){
  const r=st.r;
  const ctl=r.ctl?`<section class="lx-carte"><div class="lx-pet">Vérifications automatiques</div><div class="lx-ctrl" style="border-top:none;padding-top:4px">${r.ctl.map(c=>`<span><span class="lx-pas ${c.ok?'ok':'ko'}">${c.ok?LXI.coche(12):''}</span>${c.txt}</span>`).join('')}</div></section>`:'';
  const ia=r.ia?`<section class="lx-ia"><div>Le retour du correcteur</div><p>${esc(r.ia)}</p><p class="av">${LX_AV_IA}</p></section>`:'';
  return lxEcran(L,P,A,r.fini?1:(r.v?.5:0),`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-carte"><div class="lx-pet">${esc(A.de)}</div><div class="lx-hz18">${esc(A.message.hz)}</div><div class="lx-py">${esc(A.message.py)}</div>
      <button class="lx-b3" style="height:36px;font-size:13px" onclick="lxDire('${jq(A.message.hz)}')">Écouter</button></div>
    <label style="display:flex;flex-direction:column;gap:4px;font-size:13px;color:#776E66">Votre message (${A.min_car} à ${A.max_car} caractères)
      <textarea id="lx-ta" class="lx-ta" lang="zh-CN" oninput="document.getElementById('lx-nb').textContent=hanChars(this.value).length">${esc(r.v||'')}</textarea></label>
    <p class="lx-note" style="text-align:right"><span id="lx-nb">${hanChars(r.v||'').length}</span> caractères</p>
    ${ctl}${ia}
    ${r.fini?lxB1((P.acts[ctx.a+1]||{}).type==='bilan'?'Voir le bilan de la leçon':'Continuer','lxSuivante()'):lxB1('Vérifier mon message','lxTache()')}</div>`);
};
async function lxTache(){
  const [A,st]=lxCtxSt(),r=st.r;
  const e=document.getElementById('lx-ta');r.v=e?e.value.trim():r.v||'';
  if(!r.v)return toast('Écrivez d’abord votre message.');
  const n=hanChars(r.v).length,z=normZh(r.v);
  r.ctl=[{ok:n>=A.min_car,txt:`Au moins ${A.min_car} caractères (${n})`}].concat((A.controles||[]).map(c=>{
    let k=0;try{k=(z.match(new RegExp(c.re,'g'))||[]).length;}catch(x){}
    return {ok:k>=(c.min||1),txt:c.lab};
  }));
  const ok=r.ctl.every(c=>c.ok);
  st.res=[ok?'ok':'mi'];r.fini=1;save();render();
  if(lxIA()){
    r.ia='Le correcteur lit votre message…';render();
    try{r.ia=await correct(r.v,A.consigne_ia);}catch(x){r.ia='';}
    save();render();
  }
}

/* --- Bilan : dernière activité du plan, ouvre l’écran de bilan -------- */
LX_TYPES.bilan=function(L,P,A,st){
  if(!st.fini){st.fini=1;st.res=['ok'];st.score='ok';lxEtat(L.id).fin[P.id]=1;save();}
  setTimeout(()=>go('bilanl',{l:L.id}),0);
  return '';
};

/* --- Fin de partie (maquette B-FinPartie) ------------------------------- */
function vFinPartie(){
  const L=LECONS[ctx.l];if(!L){lxCharger(ctx.l);return '';}
  const P=L.parties[ctx.p];
  lxEtat(L.id).fin[P.id]=1;save();
  const acts=P.acts.filter(A=>A.type!=='intro');
  const lignes=acts.map((A,k)=>{
    const st=lxA(L.id,A.id),sc=st.score||lxScore(st)||'ok';
    const det=sc==='ko'&&A.revoir?' · '+A.revoir:'';
    return `<div class="lx-act"><span aria-hidden="true" class="pt" style="background:${LX_RES_COUL[sc]}"></span>
      <div style="flex:1;min-width:0"><div class="nm">${k+1}. ${esc(A.nom)}</div><div class="et" style="color:${LX_RES_COUL[sc]}">${LX_RES_NOM[sc]}${esc(det)}</div></div>
      ${sc!=='ok'?`<button onclick="lxRefaire('${A.id}',${sc==='ko'?1:0})">${sc==='ko'?'Refaire':'Revoir'}</button>`:''}</div>`;
  }).join('');
  const o=P.ouvre||{};
  const mots=(o.mots_aff||[]).map(m=>`<span class="lx-chip"><span class="zh">${esc(m.hz)}</span> <span class="s">${esc(m.fr)}</span></span>`).join('');
  const cars=(o.chars||[]).map(c=>`<span class="lx-chip"><span class="zh">${esc(c)}</span> <span class="s"></span></span>`).join('');
  const gram=(o.gram_aff||[]).map(g=>`<span class="lx-chip"><span class="zh">${esc(g.nom)}</span> <span class="s">${esc(g.fr||'')}</span></span>`).join('');
  const suiv=L.parties[P._i+1];
  const glos=L.parties.map((Q,i)=>i===P._i?'<span class="n"></span>':`<span class="${lxPartieFaite(L.id,Q)?'f':'a'}"></span>`).join('');
  return `<div class="lx">
    <div class="lx-top"><button class="lx-rond" aria-label="Quitter : votre progression est enregistrée" onclick="lxQuitter()">${LXI.fermer}</button>
      <div class="lx-tt"><div class="lx-tt1">${esc(L.cn)} · ${esc(L.titre)}</div><div class="lx-tt2">Partie ${P._i+1} · ${esc(P.titre)}</div></div>${lxLosanges(L,P._i,true)}</div>
    <div class="lx-fin">
      <div class="lx-finh"><div class="lx-glos" aria-label="Partie ${P._i+1} terminée">${glos}</div>
        <h1>Partie ${P._i+1} terminée</h1><p>${esc(P.fin)}</p></div>
      <section class="lx-bloc"><h2>Vos activités</h2>${lignes}</section>
      ${(mots||cars||gram)?`<section class="lx-ouvre"><h2>Ce que cette partie a ouvert</h2>
        ${mots?`<div style="display:flex;flex-direction:column;gap:6px"><div class="gh"><span style="color:#B8342E">Vocabulaire</span><a style="color:#B8342E" href="vocabulaire.html">Ouvrir</a></div><div class="lx-chips">${mots}</div></div>`:''}
        ${cars?`<div style="display:flex;flex-direction:column;gap:6px"><div class="gh"><span style="color:#3B3633">Caractères</span><a style="color:#3B3633" href="caracteres.html">Ouvrir</a></div><div class="lx-chips">${cars}</div></div>`:''}
        ${gram?`<div style="display:flex;flex-direction:column;gap:6px"><div class="gh"><span style="color:#1F4E9E">Grammaire</span><a style="color:#1F4E9E" href="grammaire.html?g=${encodeURIComponent((o.gram||[])[0]||'')}">Ouvrir</a></div><div class="lx-chips">${gram}</div></div>`:''}
      </section>`:''}
      <div class="lx-duo"><button class="lx-b2" onclick="lxVersPlan()">Plan de la leçon</button>
        ${suiv?`<button class="lx-b1" onclick="lxOuvrir('${L.id}',${P._i+1},0)">Partie ${P._i+2} : ${esc(suiv.titre)}</button>`:`<button class="lx-b1" onclick="go('bilanl',{l:'${L.id}'})">Voir le bilan</button>`}</div>
    </div></div>`;
}
/* Refaire n’efface jamais rien (décision du 11 décembre 2026) : on rejoue,
   et le nouveau résultat ne remplace l’ancien que s’il est meilleur. */
const LX_RANG={ko:0,mi:1,ok:2};
function lxRejouer(st){
  st=st||{};
  const n={i:0,r:{},res:[],t:st.t||0};
  if(st.fini){n.fini=true;n.score=st.score||lxScore(st);n.best={score:n.score,res:(st.res||[]).slice()};}
  return n;
}
function lxRefaireLecon(lid){
  return lxCharger(lid).then(L=>{
    if(!L)return;
    const e=lxEtat(lid);
    L.parties.forEach(P=>P.acts.forEach(A=>{if(e.acts[A.id])e.acts[A.id]=lxRejouer(e.acts[A.id]);}));
    save();lxOuvrir(lid,0,0);
  });
}
function lxRefaire(aid,tout){
  const L=LECONS[ctx.l],A=L._acts[aid],e=lxEtat(L.id);
  if(tout){e.acts[aid]=lxRejouer(e.acts[aid]);save();}
  else{const st=e.acts[aid];if(st){st.i=0;st.revue=1;st.k=0;st.suite=0;Object.keys(st.subs||{}).forEach(k=>{st.subs[k].i=0;});}}
  lxOuvrir(L.id,A._p,A._i);
}
function lxVersPlan(){
  const lid=ctx.l;
  while(stack.length&&['act','finp'].indexOf(stack[stack.length-1][0])>=0)stack.pop();
  if(stack.length&&stack[stack.length-1][0]==='plan'){back();return;}
  view='plan';ctx={l:lid};NAVDIR='in-l';render();scrollTo(0,0);
}

/* --- Bilan de la leçon (maquette B-Bilan) ------------------------------- */
function vBilanL(){
  const L=LECONS[ctx.l];if(!L){lxCharger(ctx.l);return '';}
  const e=lxEtat(L.id);
  const tout=L.parties.every(P=>lxPartieFaite(L.id,P));
  if(tout&&!e.appris){e.appris=Date.now();save();}
  const parts=L.parties.map(P=>`<div style="display:flex;flex-direction:column;gap:5px"><span style="font-size:13.5px;font-weight:700">Partie ${P._i+1} · ${esc(P.titre)}</span>
    <div class="lx-carres">${P.acts.filter(A=>A.type!=='intro').map(A=>{const st=e.acts[A.id];const sc=st&&st.fini?(st.score||lxScore(st)||'ok'):'';
      return `<button title="${esc(A.nom)}" aria-label="${esc(A.nom)} : ${sc?LX_RES_NOM[sc]:'à faire'}" style="background:${sc?LX_RES_COUL[sc]:'#EEE4D6'}" onclick="lxOuvrir('${L.id}',${P._i},${A._i})"></button>`;}).join('')}</div></div>`).join('');
  const rec=[];
  L.parties.forEach(P=>P.acts.forEach(A=>{const st=e.acts[A.id];if(st&&st.recours)rec.push('partie '+(P._i+1)+', '+A.sous.toLowerCase());}));
  const tc={};let tt=0;
  L.parties.forEach(P=>P.acts.forEach(A=>{const st=e.acts[A.id];const t=st&&st.t||0;if(!t)return;tc[A.comp]=(tc[A.comp]||0)+t;tt+=t;}));
  const comps=LX_COMPS.filter(c=>tc[c]).map(c=>{const p=Math.round(tc[c]/tt*100);
    return `<div class="lx-barre"><div><span>${c}</span><span>${p} %</span></div><div class="r"><div style="width:${Math.min(100,p*2)}%;background:${LX_COMP_COUL[c]}"></div></div></div>`;}).join('');
  const h=Math.floor(tt/3600),m=Math.round((tt%3600)/60);
  return `<div class="lx">
    <div class="lx-top"><button class="lx-rond" aria-label="Retour au parcours" onclick="lxAuParcours()">${LXI.retour}</button><span style="font-size:14px;font-weight:700;color:#8E2622">${esc(L.cn)} · ${esc(L.titre)}</span></div>
    <div class="lx-fin">
      <div class="lx-ban"><div aria-hidden="true" class="q"></div>
        <div class="s1">${tout?'Leçon terminée':'Bilan en cours'}</div><h1>${esc(L.titre)}</h1><p>${esc(L.bilan)}</p>
        ${tout?'<span class="lx-sceau" aria-label="Sceau : leçon apprise">已<br>学</span><img src="img/banban-saut.webp" alt="Bànbàn saute de joie">':''}</div>
      <section class="lx-bloc" style="padding:12px;display:flex;flex-direction:column;gap:10px">
        <div style="display:flex;justify-content:space-between;align-items:center"><h2 style="margin:0">Vos activités</h2>
          <span class="lx-leg"><span><i style="background:#3D7A69"></i> réussie</span><span><i style="background:#B98526"></i> erreurs</span><span><i style="background:#B8342E"></i> à revoir</span></span></div>
        ${parts}
        <p style="margin:0;font-size:12.5px;color:#776E66">Touchez un carré pour refaire l’activité ou revoir sa correction. ${rec.length?`Texte affiché en dernier recours : ${rec.length===1?'une fois':rec.length+' fois'} (${rec.join(' ; ')}).`:'Texte affiché en dernier recours : jamais.'}</p></section>
      ${comps?`<section class="lx-bloc" style="padding:12px;display:flex;flex-direction:column;gap:9px"><h2 style="margin:0">Ce que vous avez travaillé</h2>${comps}
        <p style="margin:0;font-size:12px;color:#776E66">Part du temps passé, sur ${h?h+' h '+String(m).padStart(2,'0'):m+' min'}.</p></section>`:''}
      <section class="lx-ouvre" style="gap:8px"><h2>Les fiches ouvertes par la leçon</h2>
        <div class="lx-tri">
          <a href="vocabulaire.html" style="background:#FBEDEA"><div class="g" style="color:#B8342E">词</div><div class="n">Vocabulaire</div><div class="s">les mots de la leçon</div></a>
          <a href="caracteres.html" style="background:#F1ECE4"><div class="g" style="color:#3B3633">字</div><div class="n">Caractères</div><div class="s">leurs caractères</div></a>
          <a href="grammaire.html?g=${encodeURIComponent(L.gram[0].id)}" style="background:#E8EFF9"><div class="g" style="color:#1F4E9E">法</div><div class="n">Grammaire</div><div class="s"><span class="zh">${esc(L.gram[0].nom)}</span></div></a>
        </div></section>
      ${lxB1('Retour au parcours','lxAuParcours()')}
    </div></div>`;
}
function lxAuParcours(){stack=[];view='parcours';ctx={};NAVDIR='in-l';render();scrollTo(0,0);}
