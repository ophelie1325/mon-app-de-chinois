/* =====================================================================
   page-histoire-exos.js — les exercices d’Histoire et société (hx-).
   Textes : histoire/exos/<id>-<partie>.js, produits par
   outils/histoire/exercices.py. Décisions d’Ophélie :
   claude/histoire/exercices-decisions-maquette.md (projet).

   On suit chaque POINT du cours, jamais une moyenne. Un point est acquis
   après deux réussites sous deux formes différentes, puis une troisième
   un autre jour ; une erreur le remet « à revoir ». Un point secondaire
   que les exercices n’interrogent que sous une forme (x.s) est acquis
   après une réussite, puis une autre un autre jour. Seule la première
   réponse compte : une question qui revient sert à s’entraîner.

   S.histex['qing-2'] = {p:{C1:{f:[formes réussies],j:jour,a:jour,ko}},
   fait:{s1:1}, s:{g,L,i} (séance en cours), vu:{q1:jour}, carte, fiche}
   ===================================================================== */
const HX_F={
  PLUS:['Juger une affirmation','Cochez tout ce qui est juste. Il peut y avoir une ou plusieurs bonnes réponses.'],
  DOC:['Lire un document','Cochez ce que le document et le cours permettent de dire. Il peut y avoir une ou plusieurs bonnes réponses.'],
  CLASSER:['Distinguer','Lisez l’élément, puis touchez la case où il va. Pour le reprendre, touchez-le dans sa case.'],
  RELIER:['Faire le lien','Touchez un élément à gauche, puis celui qui lui correspond à droite. Il y a des éléments en trop à droite.'],
  CHAINE:['Reconstruire un enchaînement','Touchez les étapes dans l’ordre, de la première à la dernière. Des phrases sont en trop. Pour en retirer une, touchez-la dans l’enchaînement.'],
  ERREUR:['Vérifier un raisonnement','Lisez toutes les étapes, puis touchez celle qui est fausse. Vous la corrigerez ensuite.'],
  CARTE:['Situer sur la carte','Choisissez une étiquette, puis touchez l’endroit sur la carte. Pour retirer une étiquette, touchez le même endroit.'],
  DATE:['Se repérer dans le temps','Choisissez un événement, déplacez le curseur, puis passez au suivant. Être dans la bonne période suffit.'],
  ANNEE:['Retenir les repères','Le siècle, puis la décennie\u00a0: cela suffit pour réussir. L’année exacte est un plus.'],
  TROUS:['Résumer la leçon','Touchez les mots dans l’ordre des trous. Pour en retirer un, touchez-le dans le texte. Il y a des mots en trop.'],
  MENTALE:['Relier causes et conséquences','']};
const HX_NIV={faire:['À faire','#EADFCB','#6B625A'],debut:['Commencé','#2F72A8','#1F4E9E'],revoir:['À revoir','#B8342E','#9A2620'],fragile:['Fragile','#D9912A','#7A520A'],solide:['Solide','#5E9A86','#2C5B4E'],maitre:['Maîtrisé','#2C5B4E','#1E4439']};
const HX_ST={vu:'Pas encore vu',ko:'À revoir',une:'Une réussite, encore une',conf:'À confirmer un autre jour',ok:'Acquis'};
const HX_COUL=['#7A520A','#8E2622','#1F4E9E','#2C5B4E','#5B3F8C','#A85A32'];
let HXS=null,HX=null,HXO=-1;

/* ---- L’état : les points ---- */
function hxJour(){const d=new Date();return Math.round(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/864e5);}
function hxE(k){
  const o=v=>v&&typeof v==='object'&&!Array.isArray(v)?v:{};
  if(!S.histex||typeof S.histex!=='object'||Array.isArray(S.histex))S.histex={};
  const e=S.histex[k]=o(S.histex[k]);['p','fait','vu'].forEach(c=>{e[c]=o(e[c]);});
  for(const c in e.p){const x=e.p[c]=o(e.p[c]);x.f=Array.isArray(x.f)?x.f.map(String):[];x.j=Number(x.j)||0;x.a=Number(x.a)||0;x.ko=x.ko?1:0;x.s=x.s?1:0;}
  if(e.s&&!(typeof e.s==='object'&&Array.isArray(e.s.L)))delete e.s;
  return e;
}
function hxStatut(x){return !x?'vu':x.a?'ok':x.f.length>(x.s?0:1)?'conf':x.f.length?'une':x.ko?'ko':'vu';}
const HX_UNE={};
function hxUneForme(k,pt){const D=hxD(k);if(!D)return 0;const F=HX_UNE[k]||(HX_UNE[k]={});if(!(pt in F))F[pt]=new Set(D.q.filter(q=>hxPtsQ(q).indexOf(pt)>=0).map(q=>q.f)).size<2?1:0;return F[pt];}
function hxNote(k,pt,forme,ok){
  const e=hxE(k),x=e.p[pt]||(e.p[pt]={f:[],j:0,a:0,ko:0}),j=hxJour();
  if(!ok){x.f=[];x.j=0;x.a=0;x.ko=1;return;}
  if(x.a)return;
  x.s=hxUneForme(k,pt);const N=x.s?1:2;
  if(x.f.length>=N&&x.j){if(j>x.j)x.a=j;return;}
  if(x.f.indexOf(forme)<0)x.f.push(forme);
  if(x.f.length>=N){x.j=j;x.ko=0;}
}
const HX_P={vu:0,ko:.08,une:.4,conf:.75,ok:1};
/* L : les statuts des points considérés. */
function hxNiveau(L){
  const n=c=>L.filter(s=>s===c).length,m=L.length?L.reduce((a,s)=>a+HX_P[s],0)/L.length:0,vus=L.length-n('vu');
  const c=!vus?'faire':n('ok')===L.length?'maitre':n('ok')+n('conf')===L.length?'solide':n('ko')*2>vus?'revoir':n('vu')?'debut':'fragile';
  return {c,m,t:HX_NIV[c][0],coul:HX_NIV[c][1],enc:HX_NIV[c][2]};
}
function hxNivCle(k,n){const p=hxE(k).p,L=Object.keys(p).map(c=>hxStatut(p[c]));while(L.length<n)L.push('vu');return hxNiveau(L);}
function hxAnneau(N){return `<svg class="hx-ann" viewBox="0 0 42 42" aria-hidden="true"><circle cx="21" cy="21" r="16" stroke="#EADFCB"/>${N.m?`<circle cx="21" cy="21" r="16" stroke="${N.coul}" stroke-dasharray="${(100.5*N.m).toFixed(1)} 101" transform="rotate(-90 21 21)"/>`:''}</svg>`;}
/* Un point demande du travail : jamais vu, raté, réussi une seule fois,
   ou à confirmer si le jour a changé. */
function hxManque(k,pts){const p=hxE(k).p,j=hxJour();return pts.filter(c=>{const s=hxStatut(p[c]);return s==='conf'?j>p[c].j:s!=='ok';});}

/* ---- Chargement ---- */
const hxD=k=>(window.HISTEXOS||{})[k];
function hxCle(id,n){const p=hsPret(id);return p&&p.exos&&p.exos[n]?id+'-'+n:'';}
function hxCharge(k){
  const id=k.replace(/-\d+$/,'');
  return hsCharge(id).then(()=>hxD(k)?0:new Promise((ok,ko)=>{const s=document.createElement('script');s.src='histoire/exos/'+k+'.js?v='+BUILD;
    s.onload=()=>ok();s.onerror=()=>{s.remove();ko(new Error('chargement'));};document.head.appendChild(s);}));
}
function hxOuvre(k){hxCharge(k).then(()=>{HXO=-1;go('hxh',{m:k.replace(/-\d+$/,''),k});}).catch(()=>toast('Exercices non chargés : vérifiez la connexion.'));}

/* ---- Entrées : le plan d’un module, la lecture, l’accueil ---- */
function hxPlan(id,n){
  const k=hxCle(id,n);if(!k)return '';
  const N=hxNivCle(k,hsPret(id).exos[n]);
  return `<div class="hx-entree">${N.c==='faire'?'':`<span class="hx-niv">${hxAnneau(N)}<b style="color:${N.enc}">${N.t}</b></span>`}<button class="hs-b1" onclick="hxOuvre('${k}')">${N.c==='faire'?'Vérifier ce que j’ai compris':'Mes exercices'}</button></div>`;
}
/* ---- Les pages de questions, intercalées dans la lecture ----
   Demande d’Ophélie (28 et 30 décembre 2026) : après chaque écran, une
   page pour vérifier la compréhension ; après le dernier de la partie,
   une page pour l’essentiel. Jamais en bas du texte. Le catalogue dit où :
   pauses = {écran:[[partie, sujet ou 'bilan']]}. */
const hxPauses=(id,e)=>((hsPret(id)||{}).pauses||{})[e]||[];
let HXKO='';
function hxPauseCharge(k){HXKO='';hxCharge(k).then(()=>{if(view==='lire'&&ctx.x)render();}).catch(()=>{HXKO=k;if(view==='lire'&&ctx.x)render();});}
function hxPause(M,x,[p,g],i,n,der){
  const k=ctx.m+'-'+p,D=hxD(k),e=hxE(k),bilan=g==='bilan',s=D&&!bilan?D.sujets.find(z=>z.n===g):null;
  let h,b1='',fait=false;
  if(!D){
    const ko=HXKO===k;if(!ko)hxPauseCharge(k);
    h=ko?'<p>Ces questions ne se sont pas chargées. Vérifiez la connexion, ou continuez la lecture.</p>':'<p role="status">Les questions arrivent…</p>';
    if(ko)b1=`<button class="hs-b1" onclick="hxPauseCharge('${k}');render()">Réessayer</button>`;
  }else if(bilan){
    fait=['syn','fin'].every(z=>e.fait[z]||!D.q.some(q=>q.g===z));
    h=`<p>La partie «\u00a0${esc(x.P.t)}\u00a0» est lue. Qu’avez-vous compris et retenu de l’essentiel\u00a0?</p><div class="hx-liste">${hxBlocs(k)}</div>`;
  }else{
    const N=hxNiveau(s.pts.map(c=>hxStatut(e.p[c]))),q=D.q.filter(z=>z.g===g).length,enc=e.s&&e.s.g===g&&e.s.i>0;fait=!!e.fait[g];
    h=`<p>${fait?'Vous avez déjà répondu aux questions sur cet écran.':enc?`Il vous reste ${e.s.L.length-e.s.i>1?(e.s.L.length-e.s.i)+' questions':'une question'} sur ce que vous venez de lire.`:`${q} questions sur ce que vous venez de lire. Environ ${s.min}\u00a0minutes.`}</p>
      <section class="hx-carte hx-ligne">${hxAnneau(N)}<div><b>${esc(s.t)}</b><i style="color:${N.enc}">${N.t}</i></div></section>${fait?hxListePts(k,s.pts):''}`;
    b1=`<button class="${fait?'hs-b2':'hs-b1'}" onclick="hxLance('${k}','${g}')">${enc?'Reprendre':fait?'Refaire':'Commencer'}</button>`;
  }
  const fin=der&&i===n-1,suite=`<button class="${fait?'hs-b1':'hs-b2'}" onclick="hsVa(1)">${fin?'Terminer le module':fait||bilan||!D?'Continuer':'Passer'}</button>`;
  return `${hsLTete(M,i,n,x.P.t)}<article class="hs-art hx hx-pause" id="hs-art"><h1><span class="ink">${bilan?'Retenir la partie':'Vérifier que j’ai compris'}${encre()}</span></h1>${h}${banban('lit','hs-bb3',1)}</article>
    <nav class="hs-bas hx-bas" aria-label="Questions"><button class="hs-prec" aria-label="Revenir à l’écran précédent" onclick="hsVa(-1)">${ico('back')}</button>${fait?b1+suite:suite+b1}</nav>`;
}
/* Une séance ouverte depuis la lecture y ramène. */
const hxLecture=()=>!!stack.length&&stack[stack.length-1][0]==='lire';
function hxLitSuite(){const p=stack.pop();view=p[0];ctx=p[1];hsVa(1);}
function hxCles(){const L=[];Object.keys(HC().prets).forEach(id=>{const x=HC().prets[id].exos||{};Object.keys(x).forEach(n=>L.push([id,+n,id+'-'+n,x[n]]));});return L.sort((a,b)=>a[0]===b[0]?(a[1]||99)-(b[1]||99):0);}
/* Clé <id>-0 : la synthèse du module entier. */
const hxNom=(id,n)=>n?hsPret(id).parties[n-1].t:'Tout le module';
function hxModule(id){
  if(!hxCle(id,0))return '';
  return `<section class="hx-carte hx-fp"><h2>Tout le module</h2><p>Une synthèse relie les parties entre elles\u00a0: les grandes causes, ce qui se ressemble, ce qui reste. À faire quand le module est lu.</p>${hxPlan(id,0)}</section>`;
}
function hxAccueil(){
  if(!hxCles().some(x=>Object.keys(hxE(x[2]).p).length))return '';
  return `<button class="hx-acc" onclick="go('hxr')"><span><b>Réviser</b><small>Vos exercices, sans relire le cours</small></span>${ico('back')}</button>`;
}
function hxTete(id,sous,fil,ferme){
  const m=id?hsMatiere(id):'papier',p=id&&hsPret(id);
  return `<header class="hs-ltete hs-t-${m}">${hsMat(m)}<span class="hs-fil" lang="zh" aria-hidden="true" style="right:6px;top:-8px;font-size:96px">${fil||p.zh}</span>
    <div><button class="hs-rond" aria-label="${ferme?'Fermer':'Retour'}" onclick="back()">${ico(ferme?'close':'back')}</button><div class="hs-lt"><b>${esc(p?p.titre:'Réviser')}</b><small>${esc(sous)}</small></div></div>${ferme?`<div class="hs-av" role="progressbar" aria-label="Avancée dans la séance" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(100*hxAv())}"><i style="width:${100*hxAv()}%"></i></div>`:''}</header>`;
}
function hxCorpsMode(){document.body.classList.add('hs','hs-lit');}
function vHxRev(){
  hxCorpsMode();
  const L=hxCles().map(x=>[x,hxNivCle(x[2],x[3])]).filter(x=>x[1].c!=='faire');
  return `${hxTete('','Sans relire le cours','习')}<article class="hs-art hx"><h1><span class="ink">Où j’en suis${encre()}</span></h1><p>Chaque anneau se remplit quand les points du cours sont compris et retenus.</p>
    <div class="hx-liste">${L.map(([x,N])=>`<section class="hx-carte hx-ligne">${hxAnneau(N)}<div><small>${esc(hsPret(x[0]).titre)}</small><b>${esc(hxNom(x[0],x[1]))}</b><i style="color:${N.enc}">${N.t}</i></div><button class="hs-b2" onclick="hxOuvre('${x[2]}')">Ouvrir</button></section>`).join('')}</div></article>`;
}

/* ---- Le tableau de bord d’une partie ---- */
function hxPts(k,g){const D=hxD(k),s=D.sujets.find(x=>x.n===g);if(s)return s.pts;return g==='tout'?Object.keys(D.pts):[...new Set([].concat(...D.q.filter(q=>q.g===g).map(hxPtsQ)))];}
/* Tous les points qu’une question vérifie. */
function hxPtsQ(q){
  const L=[].concat((q.o||[]).map(x=>q.f==='ERREUR'?[]:x[1]),(q.i||[]).map(x=>x[1]),(q.x||[]).map(x=>x[1]),(q.l||[]).map(x=>q.f==='TROUS'?[].concat(...x[0].filter(z=>typeof z!=='string').map(z=>z[1])):q.f==='RELIER'||q.f==='CARTE'?x[2]:x[1]));
  return [...new Set([].concat(...L))];
}
function hxBarre(t,L){const N=hxNiveau(L);return `<div class="hx-ind"><span>${t}</span><u><s style="width:${Math.round(100*N.m)}%;background:${N.coul}"></s></u></div>`;}
function hxListePts(k,pts){const D=hxD(k),p=hxE(k).p;
  return `<ul class="hx-pts">${pts.map(c=>{const s=hxStatut(p[c]);return `<li class="${s}"><span>${esc(D.pts[c][1])}</span><b>${HX_ST[s]}</b></li>`;}).join('')}</ul>`;}
function vHxHub(){
  hxCorpsMode();
  const k=ctx.k,D=hxD(k);if(!D)return nothing('Ces exercices ne sont pas chargés.');
  const e=hxE(k),st=c=>hxStatut(e.p[c]),manque=hxManque(k,Object.keys(e.p));
  const encours=g=>e.s&&e.s.g===g&&e.s.i>0;
  const lancer=(g,faire)=>`<button class="hs-b1" onclick="hxLance('${k}','${g}')">${encours(g)?'Reprendre':e.fait[g]?'Tout refaire':faire}</button>`;
  return `${hxTete(D.m,D.t)}<article class="hs-art hx"><h1><span class="ink">Ce que j’ai compris${encre()}</span></h1>
    <p>Un sujet à la fois. Un point est acquis quand vous le réussissez deux fois sous deux formes différentes, puis encore une fois un autre jour.</p>
    ${manque.length?`<button class="hs-b2 hx-large" onclick="hxLance('${k}','revoir')">Retravailler ce qui manque</button>`:''}
    <div class="hx-liste">${D.sujets.map((s,i)=>{const o=HXO===i,N=hxNiveau(s.pts.map(st)),F=s.pts.filter(c=>D.pts[c][0]==='f'),Q=s.pts.filter(c=>D.pts[c][0]!=='f');
      return `<section class="hx-carte hx-suj${o?' on':''}"><button aria-expanded="${o}" onclick="HXO=${o?-1:i};render()">${hxAnneau(N)}<span><b>${esc(s.t)}</b><small style="color:${N.enc}">${N.c==='faire'?`À faire, environ ${s.min}\u00a0minutes`:N.t}</small></span><svg class="hs-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>
      ${o?`<div>${F.length?hxBarre('Faits retenus',F.map(st)):''}${Q.length?hxBarre('Mécanismes compris',Q.map(st)):''}${N.c==='faire'?'':hxListePts(k,s.pts)}
        ${e.fait[s.n]&&hxManque(k,s.pts).length?`<button class="hs-b2" onclick="hxLance('${k}','${s.n}',1)">Retravailler ces points</button>`:''}${lancer(s.n,'Commencer')}</div>`:''}</section>`;}).join('')}
      ${hxBlocs(k)}</div></article>`;
}
/* L’essentiel d’une partie : le tableau de bord et la page de fin de partie. */
function hxBlocs(k){
  const D=hxD(k),e=hxE(k),aQ=g=>D.q.some(q=>q.g===g),tout=D.sujets.every(s=>e.fait[s.n]);
  const lancer=g=>`<button class="${e.fait[g]?'hs-b2':'hs-b1'}" onclick="hxLance('${k}','${g}')">${e.s&&e.s.g===g&&e.s.i>0?'Reprendre':e.fait[g]?'Tout refaire':'Commencer'}</button>`;
  return `${!aQ('syn')?'':`<section class="hx-carte hx-bloc"><b>Retenir l’essentiel</b><p>Les dates, les chiffres, qui a fait quoi, et une vue d’ensemble. Environ ${D.min.syn||10}\u00a0minutes.</p>${lancer('syn')}</section>`}
      ${!aQ('fin')?'':`<section class="hx-carte hx-bloc"><b>Exercice final</b><p>La carte mentale, puis la fiche de la leçon à compléter. Les deux se gardent ici.</p>${tout?lancer('fin'):`<p class="hx-att">Il s’ouvre quand ${D.sujets.length>1?'tous les sujets ont été travaillés':'le sujet a été travaillé'}.</p>`}
        ${e.carte?`<button class="hs-b2" onclick="hxGardee('${k}','MENTALE')">Voir ma carte mentale</button>`:''}${e.fiche?`<button class="hs-b2" onclick="hxGardee('${k}','TROUS')">Voir ma fiche</button>`:''}</section>`}`;
}

/* ---- Une séance ---- */
function hxMele(n){const L=[...Array(n).keys()];for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[L[i],L[j]]=[L[j],L[i]];}
  /* Jamais l’ordre d’origine : il donnerait la réponse des enchaînements. */
  if(n>2&&L.every((x,i)=>x===i))L.push(L.shift());return L;}
/* Les questions qui couvrent les points à retravailler : d’abord celles
   d’une forme pas encore réussie, puis les moins récentes. Huit au plus. */
function hxChoisir(k,pts){
  const D=hxD(k),e=hxE(k),prio={ko:0,vu:1,une:2,conf:3},reste=new Set(pts),L=[];
  [...pts].sort((a,b)=>prio[hxStatut(e.p[a])]-prio[hxStatut(e.p[b])]).forEach(c=>{
    if(!reste.has(c)||L.length>=8)return;
    const f=(e.p[c]||{f:[]}).f,C=D.q.filter(q=>q.g!=='fin'&&L.indexOf(q.id)<0&&hxPtsQ(q).indexOf(c)>=0);
    if(!C.length)return;
    const q=C.map(q=>[(f.indexOf(q.f)<0?100:0)-(e.vu[q.id]||0)/1e4*10+hxPtsQ(q).filter(x=>reste.has(x)).length+Math.random(),q]).sort((a,b)=>b[0]-a[0])[0][1];
    L.push(q.id);hxPtsQ(q).forEach(x=>reste.delete(x));});
  return L;
}
function hxLance(k,g,manque){
  const D=hxD(k),e=hxE(k);let L,i=0,cible=null;
  if(g==='revoir'||manque){cible=hxManque(k,g==='revoir'?Object.keys(e.p):hxPts(k,g));L=hxChoisir(k,cible);
    if(!L.length){toast('Rien à revoir aujourd’hui : ces points se confirment un autre jour.');return;}}
  else if(e.s&&e.s.g===g&&e.s.i>0&&e.s.L.every(x=>D.q.some(q=>q.id===x))&&e.s.i<e.s.L.length){L=e.s.L;i=e.s.i;}
  else L=D.q.filter(q=>q.g===g).map(q=>q.id);
  HXS={k,g:cible?'revoir':g,suj:g,L:L.map(x=>({q:x})),i,cible,touche:{},garde:0};
  hxQuestion();
  /* D’une séance ou d’un bilan, on remplace l’écran : « Retour » ramène au tableau de bord. */
  if(view==='hxo'||view==='hxb'){view='hxo';ctx={m:D.m,k};NAVDIR='in-r';render();scrollTo(0,0);}else go('hxo',{m:D.m,k});
}
function hxGardee(k,f){
  const D=hxD(k),q=D.q.find(x=>x.f===f);
  HXS={k,g:'garde',suj:'fin',L:[{q:q.id}],i:0,cible:null,touche:{},garde:1};hxQuestion();
  if(f==='MENTALE'){q.i.forEach((x,j)=>{HX.v.m[j]=x[2];});HX.fini=true;HX.faux=[];HX.garde=1;}
  else HX.garde=1;
  go('hxo',{m:D.m,k});
}
function hxAv(){return HXS?Math.min(1,(HXS.i+(HX&&HX.fini?1:.35))/HXS.L.length):0;}
function hxQuestion(){
  const x=HXS.L[HXS.i],q=hxD(HXS.k).q.find(z=>z.id===x.q),v={};HX={q,v,bis:!!x.bis,fini:false,R:{}};
  if(q.f==='PLUS'||q.f==='DOC'){HX.o=hxMele(q.o.length);v.c={};}
  if(q.f==='CLASSER'||q.f==='MENTALE'){HX.o=hxMele(q.i.length);v.m={};v.i=0;v.pris=null;v.der=null;}
  if(q.f==='RELIER'){HX.o=hxMele(q.l.length);HX.o2=hxMele(q.l.length+q.x.length);v.r={};v.sel=null;}
  if(q.f==='CHAINE'){HX.o=hxMele(q.l.length+q.x.length);v.s=[];}
  if(q.f==='ERREUR'){HX.o=hxMele(q.o.length);v.e=null;v.k=0;v.o=null;}
  if(q.f==='CARTE'){const w=[...new Set(q.l.map(z=>z[1]))];HX.gr=w.length<q.l.length;HX.lab=HX.gr?w.map(t=>({t,s:'',n:q.l.filter(z=>z[1]===t).length})):q.l.map(z=>({t:z[0],s:z[1],n:1}));v.p={};v.sel=0;}
  if(q.f==='DATE'){HX.o=hxMele(q.l.length);v.d={};v.sel=HX.o[0];v.cur=Math.round((q.b[0]+q.b[1])/2);}
  if(q.f==='ANNEE'){let L=[...q.l.keys()];if(HXS.cible)L=L.filter(j=>q.l[j][1].some(c=>HXS.cible.indexOf(c)>=0));v.L=hxMele(L.length).map(i=>({j:L[i],n:0}));v.tot=L;v.i=0;v.e=0;v.bon={};}
  if(q.f==='TROUS'){v.L=q.l.map((_,j)=>({j,n:0}));v.i=0;v.w={};v.ver=0;HX.o=q.l.map(p=>hxMele(p[0].filter(z=>typeof z!=='string').length+p[1].length));}
}
function hxMaj(){
  /* Tout l’écran est redessiné : on rend le foyer au même bouton. */
  const a=document.activeElement,c=a&&a.getAttribute&&a.getAttribute('data-c'),y=window.scrollY,i=document.querySelector('.hx-bra-l.act');
  render();if(window.scrollY!==y)scrollTo(0,y);
  if(c){const b=document.querySelector('[data-c="'+c+'"]');if(b&&!b.disabled)b.focus({preventScroll:true});}
}
/* Noter une question : seule la première réponse compte. */
function hxNoter(R,forme){
  const k=HXS.k;for(const c in R){HX.R[c]=HX.R[c]!==false&&R[c];}
  if(HX.bis)return;
  for(const c in R){hxNote(k,c,forme||HX.q.f,R[c]);HXS.touche[c]=1;}
  save();
}
function hxCorrige(){
  const q=HX.q,v=HX.v,R={},met=(L,ok)=>L.forEach(c=>{R[c]=R[c]!==false&&!!ok;});HX.faux=[];
  if(q.f==='PLUS'||q.f==='DOC')q.o.forEach((o,j)=>{const ok=!!v.c[j]===!!o[2];met(o[1],ok);if(!ok)HX.faux.push(j);});
  if(q.f==='CLASSER'||q.f==='MENTALE')q.i.forEach((x,j)=>{const ok=v.m[j]===x[2];met(x[1],ok);if(!ok)HX.faux.push(j);});
  if(q.f==='RELIER'){const n=q.l.length;q.l.forEach((x,j)=>{const ok=v.r[j]===j;met(x[2],ok);if(!ok)HX.faux.push(j);});q.x.forEach((x,j)=>met(x[1],!Object.values(v.r).includes(n+j)));}
  if(q.f==='CHAINE'){const n=q.l.length,s=v.s.filter(j=>j<n),L=s.map((x,i)=>1),P=s.map(()=>-1);let b=-1;
    /* Bien placées : la plus longue suite déjà dans le bon ordre. */
    s.forEach((x,i)=>{for(let j=0;j<i;j++)if(s[j]<x&&L[j]+1>L[i]){L[i]=L[j]+1;P[i]=j;}if(b<0||L[i]>L[b])b=i;});
    const bien={};for(let i=b;i>=0;i=P[i])bien[s[i]]=1;
    q.l.forEach((x,j)=>{met(x[1],bien[j]);if(!bien[j])HX.faux.push(j);});q.x.forEach((x,j)=>{const ok=!v.s.includes(n+j);met(x[1],ok);if(!ok)HX.faux.push(n+j);});}
  if(q.f==='ERREUR'){const a=v.e===q.k,b=a&&v.o!==null&&q.o[v.o][1];q.l.forEach((x,j)=>met(x[1],j===q.k?b:a||(v.e!==null&&j!==v.e)));if(!b)HX.faux.push(q.k);}
  if(q.f==='CARTE'){const n=q.l.length;q.l.forEach((x,j)=>{const ok=v.p[j]!==undefined&&(HX.gr?HX.lab[v.p[j]].t===x[1]:v.p[j]===j);met(x[2],ok);if(!ok)HX.faux.push(j);});q.x.forEach((x,j)=>{const ok=v.p[n+j]===undefined;met(x[1],ok);if(!ok)HX.faux.push(n+j);});}
  if(q.f==='DATE')q.l.forEach((x,j)=>{const ok=v.d[j]!==undefined&&Math.abs(v.d[j]-x[2])<=x[3];met(x[1],ok);if(!ok)HX.faux.push(j);});
  return R;
}
function hxVerif(nsp){
  const q=HX.q;
  if(q.f==='ERREUR'&&!nsp&&!HX.v.k){HX.v.k=1;hxMaj();hxVoir('.hx-corr');return;}
  if(nsp){HX.nsp=1;if(q.f==='PLUS'||q.f==='DOC')HX.v.c={};if(q.f==='ERREUR'&&!HX.v.k)HX.v.e=null;}
  const R=hxCorrige();if(nsp)hxPtsQ(q).forEach(c=>{R[c]=false;});
  HX.fini=true;hxNoter(R);hxTermine();
  if(q.f==='MENTALE'){HX.v.pris=HX.faux.length?HX.faux[0]:null;}
  hxMaj();hxVoir('.hx-ret');
}
/* La question est faite : on note la date, et on la fait revenir une
   fois en fin de séance si elle est ratée. */
function hxTermine(){
  const e=hxE(HXS.k),q=HX.q,rate=Object.values(HX.R).some(x=>!x);HX.rate=rate;
  if(!HX.bis)e.vu[q.id]=hxJour();
  if(rate&&!HX.bis&&['ANNEE','TROUS','MENTALE'].indexOf(q.f)<0)HXS.L.push({q:q.id,bis:1});
  if(HXS.g!=='revoir'&&HXS.g!=='garde'&&!HX.bis)e.s={g:HXS.g,L:HXS.L.filter(x=>!x.bis).map(x=>x.q),i:HXS.i+1};
  if(q.f==='TROUS')e.fiche=1;
  touchStreak();save();
}
function hxVoir(s){const el=document.querySelector(s);if(el&&el.scrollIntoView)el.scrollIntoView({block:'nearest',behavior:'smooth'});}
function hxSuite(){
  if(HXS.i+1<HXS.L.length){HXS.i++;hxQuestion();NAVDIR='in-r';render();scrollTo(0,0);return;}
  const e=hxE(HXS.k);if(HXS.g!=='revoir'){e.fait[HXS.g]=1;}if(e.s&&e.s.g===HXS.g)delete e.s;save();
  view='hxb';NAVDIR='in-r';render();scrollTo(0,0);
}

/* ---- Le texte : mots chinois et termes définis au toucher ---- */
function hxT(t){
  const M=hsMod(),D=hxD(ctx.k);let h=esc(t);
  h=h.replace(/[\u4e00-\u9fff]+/g,z=>M&&M.mots[z]?`<button class="hs-mot" lang="zh" onclick="event.stopPropagation();hsMot('${z}')">${z}</button>`:`<span lang="zh">${z}</span>`);
  for(const w in D.termes)h=h.replace(new RegExp('(^|[^a-zà-ÿ>])('+w+')(?![a-zà-ÿ])','i'),(m,a,b)=>`${a}<button class="hs-mot" onclick="event.stopPropagation();hxTerme('${esc(w)}')">${b}</button>`);
  return h;
}
/* Dans un bouton de réponse, pas de mot à toucher : un bouton n’en contient pas un autre. */
const hxN=t=>esc(t).replace(/[\u4e00-\u9fff]+/g,z=>`<span lang="zh">${z}</span>`);
function hxTerme(w){
  hsFerme();const d=document.createElement('div');d.className='hs-voile';d.id='hs-voile';d.onclick=e=>{if(e.target===d)hsFerme();};
  d.innerHTML=`<section class="hs-feuille" role="dialog" aria-modal="true" aria-label="${esc(w)}"><div class="h"><b style="font-size:24px">${esc(w)}</b><button class="hs-rond" aria-label="Fermer" onclick="hsFerme()">${ico('close')}</button></div><p>${esc(hxD(ctx.k).termes[w])}</p></section>`;
  HS_FOCUS=document.activeElement;document.body.appendChild(d);const b=d.querySelector('.hs-rond');if(b&&b.focus)b.focus({preventScroll:true});
}

/* ---- L’écran d’une question ---- */
function hxRetour(){
  const q=HX.q,bon=!HX.rate;
  const t=bon?'C’est ça':HX.nsp?'Voici la réponse':HX.bis?'À relire dans le cours':['ANNEE','TROUS'].indexOf(q.f)>=0?'Terminé, avec des points à revoir':'Pas tout à fait\u00a0: la question reviendra';
  return `<div class="hx-ret${bon?'':' non'}" role="status"><b>${t}</b><p>${hxT(q.r)}</p></div>`;
}
function vHxo(){
  hxCorpsMode();
  if(!HXS||!HX||HXS.k!==ctx.k)return nothing('Cette séance est terminée.');
  const q=HX.q,D=hxD(HXS.k),v=HX.v;
  if(q.f==='MENTALE')return hxMentale(D);
  const F=HX_F[q.f],C=window['hx_'+q.f]();
  const pret=HX.fini||C.pret,b1=HX.fini?HX.garde?'Revenir':HXS.i+1<HXS.L.length?'Continuer':'Voir où j’en suis':C.b||'Vérifier';
  const act=HX.fini?(HX.garde?'back()':'hxSuite()'):C.f||'hxVerif()';
  return `${hxTete(D.m,D.t,'',1)}<article class="hs-art hx hx-q">
    <span class="hx-obj">${HX.bis?'On y revient':F[0]}</span><h1>${hxT(q.t)}</h1>${HX.fini||C.sans?'':`<p class="hx-cons">${C.cons||F[1]}</p>`}
    ${C.h}${HX.fini&&!HX.garde?hxRetour():''}</article>
    <nav class="hs-bas hx-bas" aria-label="Répondre">${HX.fini||C.nonsp?'':`<button class="hs-b2" onclick="${C.nsp||'hxVerif(1)'}">Je ne sais pas</button>`}${C.cache?'':`<button class="hs-b1" ${pret?'':'disabled'} onclick="${act}">${b1}</button>`}</nav>`;
}
const hxSig=t=>`<span class="hx-sig">${t}</span>`;

/* PLUS et DOC */
function hx_PLUS(){
  const q=HX.q,v=HX.v,f=HX.fini;
  let doc='';
  if(q.fig){const x=hsPlat(hsMod()).find(z=>z.e.id===q.fig[0]).e.blocs.filter(b=>b.k==='fig'&&b.f.type===q.fig[1])[q.fig[2]||0];doc=hsFig(x.f,0);}
  return {pret:Object.keys(v.c).length>0,h:`${doc}<div class="hx-col">${HX.o.map(j=>{const o=q.o[j],c=!!v.c[j],bon=c===!!o[2];
    return `<button class="hx-opt hx-coche${f?o[2]?bon?' juste':' manque':c?' faux':' pale':c?' on':''}" data-c="o${j}" role="checkbox" aria-checked="${c}" ${f?'disabled':''} onclick="hxCoche(${j})"><i aria-hidden="true"></i><span>${hxN(o[0])}${f&&o[3]?`<small>${hxN(o[3])}</small>`:''}</span>${f?hxSig(o[2]?bon?'Juste':'À cocher':c?'Faux':''):''}</button>`;}).join('')}</div>`};
}
function hx_DOC(){return hx_PLUS();}
function hxCoche(j){const c=HX.v.c;if(c[j])delete c[j];else c[j]=1;hxMaj();}

/* CLASSER : un élément à la fois, on touche la case. */
function hxReste(){return HX.o.filter(j=>HX.v.m[j]===undefined);}
function hxCourant(){const v=HX.v,r=hxReste();return v.pris!==null?v.pris:r.length?r[v.i%r.length]:null;}
function hxPlace(c){
  const v=HX.v,j=hxCourant();if(HX.fini||j===null)return;
  if(v.pris!==null){v.pris=null;v.der=null;}else v.der=j;
  v.m[j]=c;const n=hxReste().length;v.i=n?v.i%n:0;hxMaj();
}
function hxPrend(j){const v=HX.v;if(HX.fini){v.pris=v.pris===j?null:j;hxMaj();return;}
  if(HX.q.f==='CLASSER'){delete v.m[j];v.i=hxReste().indexOf(j);}else v.pris=v.pris===j?null:j;hxMaj();}
function hx_CLASSER(){
  const q=HX.q,v=HX.v,f=HX.fini,j=hxCourant();
  return {pret:j===null,h:`${f?'':`<div class="hx-main" role="status">${j===null?'Tout est placé. Relisez, puis vérifiez.':hxT(q.i[j][0])}</div>`}
    <div class="hx-cases">${q.c.map((t,c)=>{const L=HX.o.filter(x=>f?q.i[x][2]===c:v.m[x]===c),k=HX_COUL[[2,1,3,0][c]];
      return `<section class="hx-case" style="--k:${k}"><button data-c="k${c}" ${f||j===null?'disabled':''} onclick="hxPlace(${c})">${hxN(t)}</button>${L.length?`<div>${L.map(x=>{const faux=f&&HX.faux.includes(x);
        return `<button class="${f?faux?'faux':'juste':''}" ${f?'disabled':''} aria-label="${f?'':'Reprendre\u00a0: '}${esc(q.i[x][0])}" onclick="hxPrend(${x})"><span>${esc(q.i[x][0])}</span>${f?hxSig(faux?'Déplacé':'Juste'):''}</button>`;}).join('')}</div>`:''}</section>`;}).join('')}</div>`};
}

/* RELIER : un trait entre les deux moitiés. */
function hx_RELIER(){
  const q=HX.q,v=HX.v,f=HX.fini,n=q.l.length,pris=Object.values(v.r);
  const cl=i=>f?HX.faux.includes(i)?' corrige':' juste':v.sel===i?' on':v.r[i]!==undefined?' lie':'';
  const D=j=>j<n?q.l[j][1]:q.x[j-n][0];
  return {pret:Object.keys(v.r).length===n,h:`<div class="hx-rel" id="hx-rel"><svg aria-hidden="true"></svg><div>${HX.o.map(i=>`<button class="hx-opt${cl(i)}" data-c="a${i}" data-a="${i}" ${f?'disabled':''} aria-pressed="${v.sel===i}" onclick="hxGauche(${i})"><span>${hxN(q.l[i][0])}${f?`<em>${HX.faux.includes(i)?'Corrigé':'Juste'}</em>`:''}</span></button>`).join('')}</div>
    <div>${HX.o2.map(j=>`<button class="hx-opt${f?j<n?cl(j):' pale':pris.includes(j)?' lie':''}" data-c="b${j}" data-b="${j}" ${f?'disabled':''} onclick="hxDroite(${j})"><span>${hxN(D(j))}${f&&j>=n?'<em>En trop</em>':''}</span></button>`).join('')}</div></div>`};
}
function hxGauche(i){const v=HX.v;if(v.r[i]!==undefined)delete v.r[i];v.sel=v.sel===i?null:i;hxMaj();}
function hxDroite(j){const v=HX.v,a=Object.keys(v.r).find(i=>v.r[i]===j);if(v.sel===null){if(a!==undefined){delete v.r[a];v.sel=+a;hxMaj();}else toast('Touchez d’abord un élément à gauche.');return;}
  if(a!==undefined)delete v.r[a];v.r[v.sel]=j;v.sel=null;hxMaj();}
function hxTraits(){
  const el=document.getElementById('hx-rel');if(!el||!HX||HX.q.f!=='RELIER')return;
  const Z=el.getBoundingClientRect(),s=el.querySelector('svg'),q=HX.q;
  const L=HX.fini?q.l.map((_,i)=>[i,i]):Object.keys(HX.v.r).map(i=>[+i,HX.v.r[i]]);
  s.setAttribute('viewBox',`0 0 ${Z.width||1} ${Z.height||1}`);
  s.innerHTML=L.map(([i,j])=>{const a=el.querySelector(`[data-a="${i}"]`).getBoundingClientRect(),b=el.querySelector(`[data-b="${j}"]`).getBoundingClientRect(),x=a.right-Z.left,y=a.top-Z.top+a.height/2,X=b.left-Z.left,Y=b.top-Z.top+b.height/2,c=HX.fini?HX.faux.includes(i)?'#B8342E':'#2C5B4E':HX_COUL[i%6],m=(x+X)/2;
    return `<path d="M${x} ${y}C${m} ${y} ${m} ${Y} ${X} ${Y}" stroke="${c}"/><circle cx="${x}" cy="${y}" r="5" fill="${c}"/><circle cx="${X}" cy="${Y}" r="5" fill="${c}"/>`;}).join('');
}

/* CHAINE */
function hx_CHAINE(){
  const q=HX.q,v=HX.v,f=HX.fini,n=q.l.length,T=j=>j<n?q.l[j][0]:q.x[j-n][0];
  if(f)return {h:`<ol class="hx-chaine">${q.l.map((x,j)=>{const faux=HX.faux.includes(j);return `<li><div class="hx-opt ${faux?'faux':'juste'}"><span>${hxT(x[0])}</span>${hxSig(faux?v.s.includes(j)?'Déplacé':'Oublié':'Juste')}</div></li>`;}).join('')}</ol>
    <div class="hx-col"><b class="hx-st">En trop</b>${q.x.map((x,j)=>`<div class="hx-opt ${HX.faux.includes(n+j)?'faux':'pale'}"><span>${hxT(x[0])}<small>${hxT(x[2])}</small></span></div>`).join('')}</div>`};
  return {pret:v.s.length===n,h:`<ol class="hx-chaine">${Array.from({length:n},(_,i)=>i<v.s.length?`<li><button class="hx-opt lie" data-c="s${i}" aria-label="Retirer\u00a0: ${esc(T(v.s[i]))}" onclick="hxOte(${i})"><span>${esc(T(v.s[i]))}</span></button></li>`:i===v.s.length?'<li><div class="hx-vide">Que vient-il ici\u00a0?</div></li>':'').join('')}</ol>
    <div class="hx-col">${v.s.length<n?HX.o.filter(j=>!v.s.includes(j)).map(j=>`<button class="hx-opt" data-c="r${j}" onclick="hxAjoute(${j})"><span>${esc(T(j))}</span></button>`).join(''):''}</div>`};
}
function hxAjoute(j){if(HX.v.s.length<HX.q.l.length)HX.v.s.push(j);hxMaj();}
function hxOte(i){HX.v.s.splice(i,1);hxMaj();}

/* ERREUR : l’étape d’abord, la correction seulement ensuite. */
function hx_ERREUR(){
  const q=HX.q,v=HX.v,f=HX.fini,vu=v.k||f;
  return {pret:v.k?v.o!==null:v.e!==null,b:v.k?'Vérifier':'C’est cette étape',cons:v.k?'Choisissez la phrase juste pour la remplacer.':'',h:`<ol class="hx-chaine">${q.l.map((x,j)=>`<li><button class="hx-opt${vu?j===q.k?' faux':v.e===j?' pris':' pale':v.e===j?' on':''}" data-c="e${j}" ${vu?'disabled':''} aria-pressed="${v.e===j}" onclick="HX.v.e=${j};hxMaj()"><span>${hxN(x[0])}</span>${vu?j===q.k?hxSig('Étape fausse'):v.e===j?hxSig('Votre choix'):'':''}</button></li>`).join('')}</ol>
    ${vu?`<div class="hx-col hx-corr"><b class="hx-st">${f?'La bonne version':v.e===q.k?'Oui, c’est celle-ci. Quelle phrase est juste\u00a0?':'C’est une autre étape, marquée en rouge. Quelle phrase est juste\u00a0?'}</b>${HX.o.map(j=>{const o=q.o[j],c=v.o===j;return `<button class="hx-opt${f?o[1]?' juste':c?' faux':' pale':c?' on':''}" data-c="c${j}" ${f?'disabled':''} aria-pressed="${c}" onclick="HX.v.o=${j};hxMaj()"><span>${hxN(o[0])}</span>${f?hxSig(o[1]?'Juste':c?'Votre choix':''):''}</button>`;}).join('')}</div>`:''}`};
}

/* CARTE : des points sans nom ; on touche le plus proche du doigt. */
function hx_CARTE(){
  const q=HX.q,v=HX.v,f=HX.fini,B=q.fd.vb,z=B[2]/358,I=q.fd.im,n=q.l.length,N=j=>j<n?q.l[j][0]:q.x[j-n][0];
  const mis=k=>Object.values(v.p).filter(x=>x===k).length,plein=HX.lab.every((l,k)=>mis(k)>=l.n);
  const pts=q.p.map((p,j)=>{const k=v.p[j],r=(p[5]||7)*z,faux=f&&HX.faux.includes(j),c=f?j<n?faux?'#B8342E':'#2C5B4E':faux?'#B8342E':'#8A7F72':k!==undefined?HX_COUL[(k+1)%6]:p[5]?'rgba(255,255,255,.55)':'#fff';
    return `<g role="button" ${f?'':'tabindex="0"'} data-c="p${j}" aria-label="${f?esc(N(j)):'Lieu sans nom'+(k!==undefined?', '+esc(HX.lab[k].t):'')}" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();hxTouche(${j})}"><circle cx="${p[0]}" cy="${p[1]}" r="${r}" fill="${c}" ${p[5]&&(k!==undefined||f)?'fill-opacity=".6"':''} stroke="${f||k!==undefined?'#fff':'#5A2320'}" stroke-width="${2*z}" ${p[5]&&k===undefined&&!f?`stroke-dasharray="${4*z} ${3*z}"`:''}/></g>${f?`<text x="${p[0]+p[2]}" y="${p[1]+p[3]}" text-anchor="${p[4]}" style="font-size:${12*z}px;stroke-width:${3*z}px">${esc(N(j).replace(/^île de /,'').replace(/^Île de /,''))}</text>`:''}`;}).join('');
  return {pret:plein,h:`<div class="hx-deux"><div class="hx-carte hx-map">${f?'':`<div class="hx-lab">${HX.lab.map((l,k)=>`<button class="${v.sel===k?'on':''}${mis(k)>=l.n?' mis':''}" style="--k:${HX_COUL[(k+1)%6]}" data-c="l${k}" aria-pressed="${v.sel===k}" onclick="HX.v.sel=${k};hxMaj()"><b>${esc(l.t.charAt(0).toUpperCase()+l.t.slice(1))}</b>${l.s?`<small>${esc(l.s)}</small>`:''}</button>`).join('')}</div>`}
    <svg id="hx-map" viewBox="${B.join(' ')}" role="group" aria-label="Carte sans noms" onclick="hxDoigt(event)"><image href="${q.fd.img}?v=${BUILD}" x="${I[0]}" y="${I[1]}" width="${I[2]}" height="${I[3]}" preserveAspectRatio="none"/><path d="${q.fd.cote}" fill="none" stroke="#7B8C8E" stroke-width="${.6*z}"/><path d="${q.fd.eau}" fill="none" stroke="#2F7DB3" stroke-width="${1.5*z}" stroke-linejoin="round"/>${pts}</svg><p class="hx-leg">${q.p.some(p=>p[5])?'Petit rond\u00a0: une ville ou une île. Grand cercle\u00a0: une région, placée à peu près. ':''}${q.fd.src?esc(q.fd.src):'Relief, côtes et fleuves\u00a0: Natural Earth.'}</p></div>
    ${f?`<div class="hx-col">${q.l.map((x,j)=>`<div class="hx-opt ${HX.faux.includes(j)?'faux':'juste'}"><span>${esc(x[0])}<small>${esc(x[1])}</small></span>${hxSig(HX.faux.includes(j)?'À revoir':'Juste')}</div>`).join('')}</div>`:''}</div>`};
}
function hxDoigt(ev){
  if(HX.fini)return;const s=document.getElementById('hx-map'),Z=s.getBoundingClientRect(),B=HX.q.fd.vb,k=B[2]/Z.width,x=B[0]+(ev.clientX-Z.left)*k,y=B[1]+(ev.clientY-Z.top)*k;
  let b=-1,d=1e9;HX.q.p.forEach((p,j)=>{const e=Math.hypot(p[0]-x,p[1]-y);if(e<d){d=e;b=j;}});
  if(d<=30*k)hxTouche(b);
}
function hxTouche(j){
  const v=HX.v,s=v.sel;if(HX.fini)return;
  if(v.p[j]===s){delete v.p[j];hxMaj();return;}
  const deja=Object.keys(v.p).filter(i=>v.p[i]===s);
  if(deja.length>=HX.lab[s].n){if(HX.lab[s].n>1){toast('Tous ces lieux sont déjà choisis. Retirez-en un d’abord.');return;}delete v.p[deja[0]];}
  v.p[j]=s;
  const mis=k=>Object.values(v.p).filter(x=>x===k).length;
  if(mis(s)>=HX.lab[s].n){const n=HX.lab.findIndex((l,k)=>mis(k)<l.n);if(n>=0)v.sel=n;}
  hxMaj();
}

/* DATE : une frise vide et un curseur. */
const hxAn=y=>y<0?`${-y}\u00a0av.\u00a0J.\u2011C.`:String(y);
function hx_DATE(){
  const q=HX.q,v=HX.v,f=HX.fini,b=q.b,pc=y=>100*(y-b[0])/(b[1]-b[0]),O=f?q.l.map((_,j)=>j).sort((x,y)=>q.l[x][2]-q.l[y][2]):HX.o,L=j=>'ABCDEFGH'[O.indexOf(j)];
  const pas=[1000,500,200,100,50,20,10].find(p=>(b[1]-b[0])/p>=2)||10,G=[];for(let y=Math.ceil(b[0]/pas)*pas;y<=b[1];y+=pas)G.push(y);
  const M=(j,y,c)=>`<i class="${c}" style="left:${pc(y)}%">${L(j)}</i>`;
  return {pret:O.every(j=>v.d[j]!==undefined),h:`<div class="hx-carte hx-frise">${f?'':`<output id="hx-an">${hxAn(v.sel===null?v.cur:v.d[v.sel]!==undefined?v.d[v.sel]:v.cur)}</output>`}
    <div class="hx-fz"><div class="hx-rep">${O.filter(j=>f||v.d[j]!==undefined).map(j=>f?M(j,q.l[j][2],HX.faux.includes(j)?'faux':'juste'):M(j,v.d[j],v.sel===j?'on':'')).join('')}</div>${f?'<u></u>':`<input type="range" min="${b[0]}" max="${b[1]}" value="${v.sel!==null&&v.d[v.sel]!==undefined?v.d[v.sel]:v.cur}" data-c="cur" aria-label="Date de l’événement choisi" oninput="hxCurseur(+this.value)" onchange="hxCurseur(+this.value,1)">`}<div class="hx-gra">${G.map(y=>`<span style="left:${pc(y)}%">${hxAn(y)}</span>`).join('')}</div></div></div>
    <div class="hx-col">${O.map(j=>`<button class="hx-opt${f?HX.faux.includes(j)?' faux':' juste':v.sel===j?' on':''}" data-c="d${j}" ${f?'disabled':''} aria-pressed="${v.sel===j}" onclick="HX.v.sel=${j};hxMaj()"><b class="hx-let">${L(j)}</b><span>${hxN(q.l[j][0])}${f&&HX.faux.includes(j)&&v.d[j]!==undefined?`<small>Vous aviez mis ${hxAn(v.d[j])}.</small>`:''}</span>${f?hxSig(hxAn(q.l[j][2])):v.d[j]!==undefined?`<span class="hx-sig" id="hx-d${j}">${hxAn(v.d[j])}</span>`:hxSig('À placer')}</button>`).join('')}</div>`,
    b:O.every(j=>v.d[j]!==undefined)?'Vérifier':''};
}
/* Le curseur ne redessine l’écran qu’une fois relâché. */
function hxCurseur(y,fin){const v=HX.v;if(v.sel===null)return;v.cur=y;v.d[v.sel]=y;const o=document.getElementById('hx-an');if(o)o.textContent=hxAn(y);if(fin)hxMaj();}

/* ANNEE : siècle, décennie, puis année en plus. */
const hxSie=y=>(y<0?-1:1)*(Math.floor(Math.abs(y)/100)+1);
const hxRom=n=>{let r='';[[10,'X'],[9,'IX'],[5,'V'],[4,'IV'],[1,'I']].forEach(([v,s])=>{while(n>=v){r+=s;n-=v;}});return r;};
const hxSieT=(s,h)=>{const a=Math.abs(s),e=a===1?'er':'e';return `${hxRom(a)}${h?`<sup>${e}</sup>`:e}\u00a0siècle${s<0?'\u00a0av.\u00a0J.\u2011C.':''}`;};
function hxSieBon(s,y){return s===hxSie(y)||(Math.abs(y)%100===0&&Math.abs(s)===Math.abs(y)/100&&(s<0)===(y<0));}
/* La décennie voisine est acceptée à deux ans près. */
function hxDecBon(d,y){const a=Math.abs(y),x=Math.abs(d);return a>=x&&a<x+10||a<x&&x-a<=2||a>=x+10&&a-(x+9)<=2;}
function hxSiecles(y){const T=HX.q.l.map(x=>hxSie(x[2])),A=[];for(let s=Math.min(...T)-1;s<=Math.max(...T)+1;s++)if(s&&s<22)A.push(s);
  if(A.length<=6)return A;const i=Math.max(0,Math.min(A.length-6,A.indexOf(hxSie(y))-(Math.abs(y)%5)));return A.slice(i,i+6);}
function hx_ANNEE(){
  const q=HX.q,v=HX.v;
  if(HX.fini)return {h:`<ol class="hs-fr hx-carte hx-reperes">${v.tot.slice().sort((a,b)=>q.l[a][2]-q.l[b][2]).map(j=>`<li style="--d:0ms"><b>${hxAn(q.l[j][2])}</b><span>${hxT(q.l[j][0])}</span></li>`).join('')}</ol>`};
  const x=v.L[v.i],l=q.l[x.j],y=l[2],s=hxSie(y),ab=Math.abs(y);
  const pas=(t,ok)=>`<div class="hx-acq ${ok?'juste':'faux'}">${t}</div>`;let h=`<div class="hx-main">${hxT(l[0].replace(/\.$/,''))}</div>`;
  if(v.e===0)h+=`<b class="hx-st">Quel siècle\u00a0?</b><div class="hx-gr2">${hxSiecles(y).map(c=>`<button class="hx-opt" data-c="s${c}" onclick="hxAnSie(${c})">${hxSieT(c,1)}</button>`).join('')}</div>`;
  if(v.e===1)h+=pas(hxSieT(s,1),1)+`<b class="hx-st">Quelle décennie\u00a0?</b><div class="hx-gr5">${[0,1,2,3,4,5,6,7,8,9].map(i=>{const d=(Math.abs(s)-1)*100+10*(y<0?9-i:i);return `<button class="hx-opt" data-c="d${d}" aria-label="Années ${d}" onclick="hxAnDec(${d})">${d}</button>`;}).join('')}</div>`;
  if(v.e===2){const d=Math.floor(ab/10)*10;h+=pas(`Siècle et décennie justes\u00a0: les années ${d}`,1)+`<b class="hx-st">Et l’année\u00a0? C’est un plus.</b><div class="hx-gr5">${[0,1,2,3,4,5,6,7,8,9].map(i=>`<button class="hx-opt" data-c="a${d+i}" onclick="hxAnAn(${d+i})">${d+i}</button>`).join('')}</div>`;}
  if(v.e===3)h+=`<div class="hx-ret${v.ok?'':' non'}" role="status"><b>${v.ok?v.an===ab?'L’année exacte, bravo':'Le repère est bon':'Pas tout à fait\u00a0: la date reviendra'}</b><p><strong>${hxAn(y)}</strong>, ${hxSieT(s,1)}. ${hxT(l[3])}</p></div>`;
  return {h,pret:v.e===3,cache:v.e!==3&&v.e!==2,b:v.e===2?'Passer l’année':'Continuer',f:v.e===2?'hxAnAn(0)':'hxAnSuite()',nonsp:v.e>1,nsp:'hxAnRate()',...(v.e===2?{pret:true}:{}),sans:v.i>0||v.e>0};
}
function hxAnFin(ok){const v=HX.v,x=v.L[v.i],l=HX.q.l[x.j];
  if(!x.n){const R={};l[1].forEach(c=>{R[c]=ok;});hxNoter(R);}
  v.ok=ok;if(!ok&&x.n<2)v.L.splice(Math.min(v.L.length,v.i+3),0,{j:x.j,n:x.n+1});}
function hxAnRate(){hxAnFin(false);HX.v.e=3;hxMaj();}
function hxAnSie(c){if(!hxSieBon(c,HX.q.l[HX.v.L[HX.v.i].j][2])){hxAnRate();return;}HX.v.e=1;hxMaj();}
function hxAnDec(d){const y=HX.q.l[HX.v.L[HX.v.i].j][2];if(!hxDecBon(d,y)){hxAnRate();return;}hxAnFin(true);HX.v.e=2;hxMaj();}
function hxAnAn(a){HX.v.an=a;HX.v.e=3;hxMaj();}
function hxAnSuite(){const v=HX.v;v.i++;v.e=0;v.an=0;if(v.i>=v.L.length){HX.fini=true;hxTermine();}hxMaj();scrollTo(0,0);}

/* TROUS : un paragraphe à la fois, puis la fiche entière se garde. */
const hxTrous=p=>p[0].filter(z=>typeof z!=='string');
function hxFiche(q){return `<div class="hx-carte hx-fiche">${q.l.map(p=>{let deb=1;return `<p>${p[0].map(z=>{if(typeof z!=='string')return `<b>${esc(z[0])}</b>`;const t=esc(z);if(!deb)return t;deb=0;return t.replace(/^([^.]+\.)/,'<strong>$1</strong>');}).join('')}</p>`;}).join('')}</div>`;}
function hx_TROUS(){
  const q=HX.q,v=HX.v;
  if(HX.fini||HX.garde){HX.fini=true;return {h:hxFiche(q)};}
  const x=v.L[v.i],p=q.l[x.j],T=hxTrous(p),W=T.map(z=>z[0]).concat(p[1]),w=v.w,pris=Object.values(w);let n=-1,deb=1;
  const vide=T.findIndex((_,i)=>w[i]===undefined);
  const txt=p[0].map(z=>{if(typeof z==='string'){const t=hxT(z);if(!deb)return t;deb=0;return t.replace(/^([^.]+\.)/,'<strong>$1</strong>');}
    n++;const i=n,m=w[i];if(v.ver)return `<span class="hx-trou ${W[m]===z[0]?'juste':'faux'}">${esc(z[0])}</span>`;
    return m===undefined?`<span class="hx-trou vide${i===vide?' ici':''}" role="img" aria-label="${i===vide?'trou à remplir':'trou'}"></span>`:`<button class="hx-trou" data-c="t${i}" aria-label="Retirer\u00a0: ${esc(W[m])}" onclick="hxTrouOte(${i})">${esc(W[m])}</button>`;}).join('');
  const lie=txt.replace(/([^\s>]*[’(«]\u00a0?)?(<(span|button) class="hx-trou.*?<\/\3>)([.,;)\u2026]*)/g,'<span class="hs-np">$1$2$4</span>');
  const bon=T.every((z,i)=>W[w[i]]===z[0]);
  return {pret:vide<0||v.ver,b:v.ver?'Continuer':'Vérifier',f:v.ver?'hxTrouSuite()':'hxTrouVerif()',nsp:'hxTrouVerif(1)',nonsp:v.ver,sans:v.i>0||v.ver,h:`<div class="hx-carte hx-fiche"><p>${lie}</p></div>${v.ver?`<div class="hx-ret${bon?'':' non'}" role="status"><b>${bon?'C’est ça':x.n?'Voici le paragraphe juste':'Voici le paragraphe juste\u00a0: il reviendra'}</b></div>`:
    `<div class="hx-mots">${HX.o[x.j].map(m=>`<button class="hx-opt" data-c="m${m}" ${pris.includes(m)||vide<0?'disabled':''} onclick="hxTrouMet(${m})">${esc(W[m])}</button>`).join('')}</div>`}`};
}
function hxTrouMet(m){const T=hxTrous(HX.q.l[HX.v.L[HX.v.i].j]),i=T.findIndex((_,k)=>HX.v.w[k]===undefined);if(i>=0)HX.v.w[i]=m;hxMaj();}
function hxTrouOte(i){delete HX.v.w[i];hxMaj();}
function hxTrouVerif(nsp){
  const v=HX.v,x=v.L[v.i],p=HX.q.l[x.j],T=hxTrous(p),W=T.map(z=>z[0]).concat(p[1]),R={};if(nsp)v.w={};
  T.forEach((z,i)=>z[1].forEach(c=>{R[c]=R[c]!==false&&W[v.w[i]]===z[0];}));
  if(!x.n)hxNoter(R);if(!x.n&&Object.values(R).includes(false))v.L.push({j:x.j,n:1});
  v.ver=1;hxMaj();hxVoir('.hx-ret');
}
function hxTrouSuite(){const v=HX.v;v.i++;v.w={};v.ver=0;if(v.i>=v.L.length){HX.fini=true;hxTermine();}hxMaj();scrollTo(0,0);}

/* MENTALE : la carte mentale, un seul écran, sans défiler. Maquette
   validée le 26 décembre 2026 : à garder à l’identique. */
function hxMentale(D){
  const q=HX.q,v=HX.v,f=HX.fini,j=f?v.pris:hxCourant(),x=j===null?null:q.i[j],r=hxReste().length;
  let haut='À placer',txt=x?x[0]:'',aide='Touchez la bonne branche.';const B=[],b=(c,t,o)=>B.push(`<button class="${c}" onclick="${o}">${t}</button>`);
  if(!f){
    if(v.pris!==null){haut='Déjà placé';aide='Touchez une autre branche pour le déplacer.';b('hs-b2','Laisser ici','HX.v.pris=null;hxMaj()');}
    else{if(x&&v.der!==null)b('hs-b2','Annuler','hxAnnule()');if(r>1)b('hs-b2','Voir un autre','HX.v.i++;hxMaj()');}
    if(!x){haut='Tout est placé';txt='Relisez votre carte. Vous pouvez encore déplacer un élément en le touchant.';aide='';b('hs-b1','Vérifier','hxVerif()');}
  }else{
    if(x){haut=HX.faux.includes(j)?`Déplacé vers «\u00a0${q.c[x[2]][0]}\u00a0»`:q.c[x[2]][0];aide=x[4];}
    else{haut=HX.garde?'Votre carte est gardée':HX.faux.length?'Voici la carte juste':'La carte est juste';txt=q.r;aide='Touchez un mot-clé pour relire la phrase.';}
    if(HXS.garde){b('hs-b2','Refaire la carte',`hxQuestion();HXS.garde=0;hxMaj()`);b('hs-b1','Revenir','back()');}
    else if(HX.garde)b('hs-b1',HXS.i+1<HXS.L.length?'Continuer':'Terminer','hxSuite()');
    else b('hs-b1','Garder ma carte','hxGarde()');
  }
  const bra=q.c.map((c,k)=>`<section class="hx-bra ${['hg','hd','bg','bd'][k]}" style="--k:${HX_COUL[k]}"><button class="plac${!f&&x?' act':''}" data-c="k${k}" aria-label="${esc(c[0])}, placer ici" ${f||!x?'disabled':''} onclick="hxPlace(${k})"></button><div class="bt">${esc(c[0])}<small>${esc(c[1]||'')}</small></div><div class="fl">${HX.o.filter(i=>f?q.i[i][2]===k:v.m[i]===k).map(i=>`<button class="feu${v.pris===i?' ici':''}${f&&HX.faux.includes(i)?' depl':''}" aria-label="${esc(q.i[i][0])}" onclick="${f||!x||v.pris!==null?v.pris!==null&&!f&&v.pris!==i?`hxPlace(${k})`:`hxPrend(${i})`:`hxPlace(${k})`}">${esc(q.i[i][3])}</button>`).join('')}</div></section>`).join('');
  return `<div class="hx-plein">${hxTete(D.m,D.t,'',1)}<div class="hx-tpl"><div class="hx-gau"><h1>${esc(q.t)}</h1>${HX.garde?'<span class="hs-sceau hx-sc" lang="zh" aria-hidden="true">已学</span>':''}<div class="hx-cm"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M44 50C28 50 22 47 20 38" stroke="${HX_COUL[0]}"/><path d="M56 50C72 50 78 47 80 38" stroke="${HX_COUL[1]}"/><path d="M44 50C28 50 22 53 20 62" stroke="${HX_COUL[2]}"/><path d="M56 50C72 50 78 53 80 62" stroke="${HX_COUL[3]}"/></svg>${bra}<div class="hx-ctr"><span>${esc(q.m[0])}</span>${q.m[1]?`<span>${esc(q.m[1])}</span>`:''}</div></div></div>
    <div class="hx-dock" role="status"><div class="hh">${haut}</div><div class="gr">${esc(txt)}</div>${aide?`<div class="pt">${esc(aide)}</div>`:''}<div class="bb">${B.join('')}</div></div></div></div>`;
}
function hxAnnule(){const v=HX.v;delete v.m[v.der];v.i=Math.max(0,hxReste().indexOf(v.der));v.der=null;hxMaj();}
function hxGarde(){HX.garde=1;HX.v.pris=null;HX.faux=[];hxE(HXS.k).carte=1;save();hxMaj();}

/* ---- Le bilan d’une séance ---- */
function vHxBilan(){
  hxCorpsMode();
  const D=hxD(ctx.k);if(!HXS||!D)return nothing('Cette séance est terminée.');
  const k=HXS.k,e=hxE(k),pts=Object.keys(D.pts).filter(c=>HXS.touche[c]),st=c=>hxStatut(e.p[c]),rev=pts.filter(c=>st(c)==='ko'),bien=pts.filter(c=>st(c)!=='ko');
  const i=D.sujets.findIndex(s=>s.n===HXS.g),suj=D.sujets[i],suiv=i>=0?D.sujets[i+1]:null,meca=rev.filter(c=>D.pts[c][0]!=='f');
  const v=!pts.length?'Séance terminée':!rev.length?'Vous avez compris l’essentiel':meca.length?'Des mécanismes sont encore à consolider':'Les mécanismes sont compris, il reste des faits à retenir';
  const ec=D.sujets.find(s=>rev.some(c=>s.pts.includes(c)));
  return `${hxTete(D.m,D.t)}<article class="hs-art hx"><h1><span class="ink">Où j’en suis${encre()}</span></h1>
    <div class="hx-ret${rev.length?' non':''}"><b>${v}</b><p>${rev.length?'Les points ci-dessous ont été manqués, ou pas encore confirmés après une erreur. Ils reviendront dans vos révisions.':'Revenez un autre jour pour confirmer ces points\u00a0: ils seront alors acquis.'}</p></div>
    ${rev.length?`<h2 class="hx-st">À revoir</h2>${hxListePts(k,rev)}<div class="hx-duo"><button class="hs-b2" onclick="hxLance('${k}','revoir')">Retravailler ces points</button><button class="hs-b2" onclick="hxCours('${ec.e}')">Relire le passage du cours</button></div>`:''}
    ${bien.length?`<h2 class="hx-st">Sur la bonne voie</h2>${hxListePts(k,bien)}`:''}</article>
    <nav class="hs-bas hx-bas">${hxLecture()?`<button class="hs-b2" onclick="hxCours('${suj?suj.e:D.sujets[D.sujets.length-1].e}')">Relire l’écran</button>${HXS.g==='syn'&&!e.fait.fin&&D.sujets.every(s=>e.fait[s.n])&&D.q.some(q=>q.g==='fin')?`<button class="hs-b1" onclick="hxLance('${k}','fin')">Exercice final</button>`:'<button class="hs-b1" onclick="hxLitSuite()">Continuer la lecture</button>'}`:`<button class="hs-b2" onclick="back()">Mes exercices</button>${suiv&&!e.fait[suiv.n]?`<button class="hs-b1" onclick="hxLance('${k}','${suiv.n}')">Sujet suivant</button>`:suj&&!e.fait.syn&&!suiv&&D.q.some(q=>q.g==='syn')?`<button class="hs-b1" onclick="hxLance('${k}','syn')">Retenir l’essentiel</button>`:''}`}</nav>`;
}
function hxCours(id){const M=hsMod(),i=hsPlat(M).findIndex(x=>x.e.id===id);
  /* Venu de la lecture, on y retourne au lieu d’en ouvrir une seconde. */
  if(hxLecture()){stack.pop();view='lire';ctx={m:M.id,i:Math.max(0,i)};NAVDIR='in-l';render();scrollTo(0,0);return;}
  go('lire',{m:M.id,i:Math.max(0,i)});}

/* ---- Après chaque dessin ---- */
function hxMonte(){hsMonte();if(/^hx/.test(view)){document.body.classList.add('hs-lit');hxTraits();}}
window.addEventListener('resize',()=>{if(view==='hxo')hxTraits();});
if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{if(view==='hxo')hxTraits();});
