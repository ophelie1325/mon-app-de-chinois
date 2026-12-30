/* =====================================================================
   MODULE GRAMMAIRE

   Trois temps, dans cet ordre :
     découverte écran par écran → fiche complète → exercices.
   La découverte et la fiche complète lisent les mêmes données : une
   correction faite une fois vaut pour les deux rendus.
   ===================================================================== */


function gById(id){return GRAMMAR.find(g=>g.id===id);}
function famOf(k){return FAM.find(f=>f.k===k)||FAM[2];}
/* Progression propre à la grammaire. S.items[id] porte la boîte de
   Leitner (jamais affichée : seuls les quatre états se voient) ; S.gram[id] retient si la
   découverte a été faite et le meilleur score aux exercices. */
function gRec(id){
  S.gram=S.gram||{};
  S.gram[id]=Object.assign({vu:0,essais:0,best:0},S.gram[id]||{});
  return S.gram[id];
}

/* --- Assemblage de phrases à partir des jetons --- */
function segHz(seg){return seg.map(t=>t.h).join('');}
function segPy(seg){return seg.map(t=>t.p).filter(Boolean).join(' ');}
function segMots(seg){return seg.filter(t=>t.p);}   /* sans la ponctuation */

/* =====================================================================
   1. ACCUEIL DU MODULE — thème porcelaine bleu et blanc 青花
   (maquette « GrammairePorcelaine », validée le 18 novembre 2026)

   Carte du jour, recherche en français ou en chinois, pastilles
   rapides, panneau Filtres (famille, oral), et deux façons de parcourir
   les fiches : le chemin d’un niveau dans l’ordre du programme, ou les
   familles. Les boîtes de Leitner travaillent en coulisse : seuls les
   quatre états se voient.
   ===================================================================== */

/* ---- Les quatre états d’une fiche ---------------------------------
   Ceux des mots (etatMot, core.js), à une nuance près : une fiche dont
   la découverte est faite mais qu’on n’a pas encore exercée est déjà
   « en cours ». « À revoir » n’est pas un état : c’est une échéance,
   qui peut tomber sur une fiche sue comme sur une fiche fragile. */
function etatFiche(id){
  const r=S.items[id],vu=((S.gram||{})[id]||{}).vu;
  if(!r||!r.seen)return vu?'cours':'neuf';
  return etatMot(id);
}
function aRevoirFiche(id){const r=S.items[id];return !!(r&&r.seen&&due(id));}
/* Teintes de la maquette, propres au module. */
const GCOUL={su:'#3D8A46',cours:'#C9A23A',frag:'#C8553D',neuf:'#CFCBDB'};

/* L’ordre du programme : par niveau, les fiches numérotées dans l’ordre,
   puis la reprise orale du niveau. */
function ordreProg(){
  const pos=new Map(GRAMMAR.map((g,i)=>[g.id,i]));
  const oral=g=>/^gO/.test(g.id)?1:0;
  return GRAMMAR.slice().sort((a,b)=>a.hsk-b.hsk||oral(a)-oral(b)
    ||a.id.localeCompare(b.id,'fr',{numeric:true})||pos.get(a.id)-pos.get(b.id));
}
function niveauxGram(){return Array.from(new Set(GRAMMAR.map(g=>g.hsk))).sort((a,b)=>a-b);}
function prochaineFiche(){return ordreProg().find(g=>etatFiche(g.id)==='neuf')||null;}

/* Toutes les fiches ont un écran « À l’oral » : le filtre retient celles
   où l’oral occupe plusieurs écrans, et les reprises orales. */
function ficheOrale(g){return g.fam==='oral'||g.steps.filter(s=>s.reg==='oral').length>=2;}

/* Le nom court d’une fiche, pour la carte du jour : la partie du titre
   qui porte le chinois (« 了 : l’action accomplie » → 了). */
function nomCourt(g){
  const parts=g.title.split(/\s:\s/);
  const zh=parts.find(x=>HAN_RE.test(x));
  return (parts.length>1&&zh)?zh:g.title;
}

function gsa(s){return String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
function gPlat(h){return String(h||'').replace(/<[^>]*>/g,'');}
/* Recherche : en chinois, dans les titres et les exemples ; en
   français, dans le titre, le résumé et les titres d’écrans. */
function gTrouve(g,q){
  q=String(q||'').trim();
  if(!q)return true;
  if(HAN_RE.test(q)){
    const zh=q.replace(/\s+/g,'');
    return [g.title].concat(g.steps.map(s=>s.t)).some(t=>String(t).replace(/\s+/g,'').indexOf(zh)>=0)
      ||g.steps.some(s=>(s.ex||[]).some(e=>String(e.hz).indexOf(zh)>=0));
  }
  const m=gsa(q);
  return [g.title,g.resume].concat(g.steps.map(s=>s.t)).some(t=>gsa(gPlat(t)).indexOf(m)>=0);
}

/* L’état de l’accueil vit le temps de la page. */
let GF={q:'',pill:'toutes',mode:'ordre',lvl:0,fam:'',oral:false,ouvert:false,anim:false};
function gNiveau(){
  const N=niveauxGram();
  if(N.indexOf(GF.lvl)>=0)return GF.lvl;
  const l=S.settings.level;
  if(N.indexOf(l)>=0)return l;
  return N.filter(x=>x<=l).pop()||N[0];
}
function gPasse(g){
  if(GF.fam&&g.fam!==GF.fam)return false;
  if(GF.oral&&!ficheOrale(g))return false;
  const e=etatFiche(g.id);
  if(GF.pill==='decouvrir'&&e!=='neuf')return false;
  if(GF.pill==='revoir'&&!aRevoirFiche(g.id))return false;
  if(GF.pill==='fragiles'&&e!=='frag')return false;
  return gTrouve(g,GF.q);
}

function pl2(n,s,p){return n+'\u00A0'+(n>1?(p||s+'s'):s);}
function listeEt2(l){return l.length>1?l.slice(0,-1).join(', ')+' et '+l[l.length-1]:(l[0]||'');}

/* ---- Fragments ---- */
const GR_C=119.4;   /* circonférence de l’anneau (r = 19) */
function gAnneau(frac,coul,label,fond){
  return `<span class="gr-ring"><svg viewBox="0 0 44 44" aria-hidden="true" focusable="false">
    <circle cx="22" cy="22" r="19" fill="none" stroke="${fond||'#E3E0EC'}" stroke-width="4"/>
    ${frac>0?`<circle cx="22" cy="22" r="19" fill="none" stroke="${coul}" stroke-width="4" stroke-linecap="round" stroke-dasharray="${(frac*GR_C).toFixed(1)} ${GR_C}"/>`:''}</svg><b>${label}</b></span>`;
}
function gEtiquette(g){
  const e=etatFiche(g.id),rv=aRevoirFiche(g.id);
  if(e==='frag')return `<span class="gr-etq e-frag">fragile${rv?' · à revoir':''}</span>`;
  if(rv)return `<span class="gr-etq e-due">à revoir</span>`;
  return `<span class="gr-etq e-${e==='neuf'?'pas':e}">${{su:'su',cours:'en cours',neuf:'pas encore vue'}[e]}</span>`;
}
function vague(id,h,op){
  return `<svg class="gr-motif" style="height:${h}px" viewBox="0 0 360 ${h}" preserveAspectRatio="xMinYMax slice" aria-hidden="true" focusable="false"><defs><pattern id="${id}" width="24" height="12" patternUnits="userSpaceOnUse"><path d="M0 12A12 12 0 0 1 24 12M4 12A8 8 0 0 1 20 12M8 12A4 4 0 0 1 16 12" fill="none" stroke="rgba(31,78,158,${op})" stroke-width="1.1"/></pattern></defs><rect width="360" height="${h}" fill="url(#${id})"/></svg>`;
}
function grChercherIco(){return `<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>`;}
function grFiltreIco(){return `<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M4 6h16M7 12h10M10 18h4"/></svg>`;}

/* ---- L’accueil ---- */
function vGramHome(){
  const tout=ordreProg();
  const trav=tout.filter(g=>etatFiche(g.id)!=='neuf').length;
  const R=tout.filter(g=>aRevoirFiche(g.id));
  const nx=prochaineFiche();
  const noms=R.slice(0,4).map(nomCourt);
  const titre=R.length?(R.length>1?pl2(R.length,'point')+' reviennent':'Un point revient'):'Tout est à jour';
  const dit=(R.length?esc(listeEt2(noms))+(R.length>4?'…':'')+'. ':'')
    +(nx?'Prochaine fiche à découvrir\u202F: '+esc(nx.title)+'.':'Toutes les fiches sont découvertes.');
  const nf=(GF.fam?1:0)+(GF.oral?1:0);
  return `${header('Grammaire',pl2(GRAMMAR.length,'fiche')+' · '+trav+' travaillée'+(trav>1?'s':''))}
  ${ribbon()}
  <section class="vb-card gr-today">
    ${vague('gr-vagc',30,.13)}
    <div class="vb-tod">
      <div class="gr-num"><b>${R.length}</b><small>à revoir</small></div>
      <div class="vb-tx"><h2>${titre}</h2><p>${dit}</p></div>
      ${banban('pinceau','vb-lit',1)}
    </div>
  </section>
  ${grFichesVues().length?`<button class="btn gr-go" onclick="reviserGrammaire()">Réviser ma grammaire</button>`:''}
  ${nx&&!R.length?`<button class="btn pale mt gr-go2" onclick="ouvrir('${nx.id}')">Découvrir la prochaine fiche</button>`:''}
  <div class="vb-search">
    <label class="vb-q">${grChercherIco()}<span class="vb-sr">Chercher une notion</span>
      <input type="search" value="${esc(GF.q)}" placeholder="把, 了, comparer, le temps…" oninput="grChercher(this.value)" autocomplete="off"></label>
    <button class="vb-fbtn gr-fbtn" onclick="grOuvrirFiltres()" aria-label="Filtres${nf?', '+nf+' actifs':''}">${grFiltreIco()}Filtres${nf?`<span class="vb-badge">${nf}</span>`:''}</button>
  </div>
  <div id="gr-res">${grResultats()}</div>
  ${GF.ouvert?grPanneau():''}
  ${GS.ouvert?grSeancePanneau():''}`;
}

function grResultats(){
  const q=GF.q.trim();
  const lv=gNiveau();
  /* Avec une recherche, on cherche dans tous les niveaux. */
  const base=q?ordreProg():ordreProg().filter(g=>g.hsk===lv);
  const cnt={toutes:base.length,
    decouvrir:base.filter(g=>etatFiche(g.id)==='neuf').length,
    revoir:base.filter(g=>aRevoirFiche(g.id)).length,
    fragiles:base.filter(g=>etatFiche(g.id)==='frag').length};
  const P=[['toutes','Toutes'],['decouvrir','À découvrir'],['revoir','À revoir'],['fragiles','Fragiles']];
  const pills=`<div class="vb-pills gr-pills">${P.map(([k,l])=>`<button class="pill ${GF.pill===k?'on':''}" onclick="grPastille('${k}')">${l} · ${cnt[k]}</button>`).join('')}</div>`;
  const seg=`<div class="gr-seg" role="tablist">${[['ordre','Dans l’ordre'],['famille','Par famille']].map(([k,l])=>
    `<button role="tab" aria-selected="${GF.mode===k}" class="${GF.mode===k?'on':''}" onclick="grMode('${k}')">${l}</button>`).join('')}</div>`;
  if(GF.mode==='famille'&&!q)return pills+seg+grFamilles();
  return pills+seg+grChemin(base,lv,!!q);
}

function grChemin(base,lv,tous){
  const N=niveauxGram();
  const num=new Map();
  N.forEach(l=>ordreProg().filter(g=>g.hsk===l).forEach((g,i)=>num.set(g.id,i+1)));
  const L=base.filter(gPasse);
  const nx=ordreProg().filter(g=>g.hsk===lv).find(g=>etatFiche(g.id)==='neuf');
  const lvls=tous?`<div class="gr-lvl"><small>${pl2(L.length,'fiche')} dans tous les niveaux</small></div>`
    :`<div class="gr-lvl">${N.map(l=>`<button class="pill ${l===lv?'on':''}" onclick="grNiveau(${l})">HSK ${l}</button>`).join('')}
      <small>dans l’ordre du programme</small></div>`;
  const chip=GF.fam?`<button class="gr-chipf" onclick="grFamille('')">${esc(famOf(GF.fam).n)} <span aria-hidden="true">✕</span><span class="vb-sr">retirer ce filtre</span></button>`:'';
  if(!L.length)return lvls+chip+`<div class="void"><span class="em">空</span><p><b>Aucune fiche ne correspond</b></p>
    <p class="sm">Essayez un autre mot, en français ou en chinois, ou retirez un filtre.</p></div>`;
  return lvls+chip+`<div class="gr-path">${L.map(g=>{
    const e=etatFiche(g.id);
    const next=nx&&g.id===nx.id;
    return `<button class="gr-st${next?' next':''}" onclick="ouvrir('${g.id}')">
      ${gAnneau(ETATS[e].f,GCOUL[e],(tous?g.hsk+'·':'')+num.get(g.id))}
      <span class="tx"><b>${esc(g.title)}</b><small>${esc(famOf(g.fam).n)}${gEtiquette(g)}</small></span>
    </button>`;}).join('')}</div>`;
}

function grFamilles(){
  return `<div class="gr-fams">${FAM.map(f=>{
    const l=GRAMMAR.filter(g=>g.fam===f.k);
    if(!l.length)return '';
    const su=l.filter(g=>etatFiche(g.id)==='su').length;
    const p=Math.round(su/l.length*100);
    return `<button class="gr-fam" onclick="grFamille('${f.k}')">
      ${vague('gr-vagf-'+f.k,24,.35)}
      <span class="em" aria-hidden="true">${f.em}</span>
      ${gAnneau(p/100,'#1F4E9E',p+'\u00A0%','#D6E1F2')}
      <b>${esc(f.n)}</b><small>${pl2(l.length,'fiche')} · ${su} ${su>1?'sues':'sue'}</small>
    </button>`;}).join('')}</div>
  <p class="sm gr-note">Toucher une famille montre ses fiches, toujours dans l’ordre du programme.</p>`;
}

function grPanneau(){
  const anim=GF.anim;GF.anim=false;
  const lv=gNiveau(),q=GF.q.trim();
  const base=q?ordreProg():ordreProg().filter(g=>g.hsk===lv);
  const res=base.filter(gPasse).length;
  return `<button class="vb-veil" onclick="grFermerFiltres()" aria-label="Fermer les filtres"></button>
  <div class="vb-panel ${anim?'anim':''}" role="dialog" aria-label="Filtres">
    <div class="vb-grab"></div>
    <div class="vb-phead"><b>Filtres</b></div>
    <div class="vb-fsec"><h4>Famille</h4><div class="vb-opts">${FAM.map(f=>
      `<button class="vb-opt ${GF.fam===f.k?'on':''}" onclick="grFamilleP('${f.k}')">${esc(f.n)}<small>${GRAMMAR.filter(g=>g.fam===f.k).length}</small></button>`).join('')}</div></div>
    <div class="vb-fsec"><h4>Registre</h4>
      <button class="gr-sw" onclick="grOral()" role="switch" aria-checked="${GF.oral}">
        <span><b>Seulement les fiches centrées sur l’oral</b><small>Les reprises orales et les fiches où l’oral occupe plusieurs écrans. Chaque fiche a déjà son écran «\u00A0À l’oral\u00A0».</small></span>
        <span class="gr-tog ${GF.oral?'on':''}"><i></i></span></button></div>
    <div class="vb-fbar"><button class="vb-clear" onclick="grEffacer()">Tout effacer</button>
      <button class="btn" onclick="grFermerFiltres()">Voir ${pl2(res,'fiche')}</button></div>
  </div>`;
}

/* ---- Actions ---- */
function grChercher(v){GF.q=v;const r=document.getElementById('gr-res');if(r)r.innerHTML=grResultats();}
function grPastille(k){GF.pill=k;render();}
function grMode(k){GF.mode=k;render();}
function grNiveau(l){GF.lvl=l;render();}
function grFamille(k){GF.fam=k;GF.mode='ordre';render();}
function grFamilleP(k){GF.fam=GF.fam===k?'':k;render();}
function grOral(){GF.oral=!GF.oral;render();}
function grEffacer(){GF.fam='';GF.oral=false;render();}
function grOuvrirFiltres(){GF.ouvert=true;GF.anim=true;render();}
function grFermerFiltres(){GF.ouvert=false;render();}
/* « Réviser ma grammaire » ouvre le panneau de séance (section 5). */
function reviserGrammaire(){grSeance();}

/* Une fiche s’ouvre toujours sur sa première carte. */
function ouvrir(id){go('fiche',{g:id,c:0});}

/* Anciennes vues, gardées pour les liens : elles ouvrent l’accueil
   dans le bon réglage. */
function vIndex(){GF.mode='famille';GF.q='';view='home';return vGramHome();}
function vRevoir(){GF.pill='revoir';GF.mode='ordre';GF.q='';view='home';return vGramHome();}

/* =====================================================================
   2. LA FICHE EN CARTES (lot 2, maquette « GrammairePorcelaine »)

   Un bandeau, puis une carte par emploi qu’on fait glisser de droite à
   gauche, la carte du piège, et un récapitulatif qui mène aux
   exercices. Tout est tiré des données de la fiche : aucun contenu
   nouveau, aucune lecture inventée. Les animations sont générées :
   - la phrase qui se transforme (une transformation de la fiche dont la
     phrase de départ ou d’arrivée est un exemple de la carte) ;
   - le moule qui tourne (le gabarit le plus proche des exemples de la
     carte ; les listes liées sont tirées au même rang) ;
   - le piège qui se corrige (la phrase fautive devient la bonne) ;
   - le mot clé allumé (les caractères du titre et ceux que la carte met
     en gras).
   ===================================================================== */

const REGN={oral:'oral',ecrit:'écrit',poli:'poli',fam:'familière'};
function badgeReg(r){return r?`<span class="reg">${esc(REGN[r]||r)}</span>`:'';}

/* ---- Découpage d’une phrase en mots --------------------------------
   Plus long mot connu d’abord : WORDS, puis les éléments des listes et
   des cadres de la fiche. Le pinyin vient de la phrase elle-même, une
   syllabe par caractère : si le compte ne tombe pas juste, on renonce
   au découpage plutôt que de risquer un ton faux. */
const PONCT=/^[，。？！、；：“”‘’（）《》…—,.?!;:\s]+$/;
let DICO_W=null;
function dicoMots(){
  if(DICO_W)return DICO_W;
  DICO_W=new Map();
  DATA('WORDS').forEach(w=>{if(w.hz&&!DICO_W.has(w.hz))DICO_W.set(w.hz,w.id);});
  return DICO_W;
}
function dicoFiche(g){
  if(g._dico)return g._dico;
  const s=new Set();
  (g.gabarits||[]).forEach(ga=>{
    ga.cadre.forEach(t=>{if(t.h&&HAN_RE.test(t.h))s.add(t.h);});
    Object.values(ga.listes).forEach(l=>l.forEach(x=>{if(x.h&&HAN_RE.test(x.h))s.add(x.h);}));
  });
  (g.transfo||[]).forEach(t=>t.vers.seg.forEach(x=>{if(HAN_RE.test(x.h))s.add(x.h);}));
  Object.defineProperty(g,'_dico',{value:s,enumerable:false});
  return s;
}
function sylls(py){
  return String(py||'').split(/[\s,，.。?？!！;；:：、“”"«»…—]+/).filter(x=>/[a-zA-Zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü]/.test(x));
}
function nbHan(s){return (String(s).match(/[\u3400-\u9fff]/g)||[]).length;}
/* hz + py → [{h,p,id}] ; null si le pinyin ne s’aligne pas. */
function decoupe(hz,py,g,prio){
  const sy=sylls(py);
  if(sy.length!==nbHan(hz))return null;
  const D=dicoMots(),F=g?dicoFiche(g):new Set(),P=prio||[];
  const out=[];let i=0,k=0;
  const chars=Array.from(hz);
  while(i<chars.length){
    const c=chars[i];
    if(!/[\u3400-\u9fff]/.test(c)){
      let j=i;while(j<chars.length&&!/[\u3400-\u9fff]/.test(chars[j]))j++;
      out.push({h:chars.slice(i,j).join(''),p:'',pon:1});i=j;continue;
    }
    let L=1;
    for(let n=Math.min(6,chars.length-i);n>1;n--){
      const m=chars.slice(i,i+n).join('');
      if(!/^[\u3400-\u9fff]+$/.test(m))continue;
      if(P.indexOf(m)>=0||D.has(m)||F.has(m)){L=n;break;}
    }
    const m=chars.slice(i,i+L).join('');
    out.push({h:m,p:sy.slice(k,k+L).join(' '),id:D.get(m)||''});
    i+=L;k+=L;
  }
  return out;
}

/* ---- Les mots clés ---- */
function hanRuns(s){return (String(s||'').match(/[\u3400-\u9fff]+/g)||[]);}
function clesFiche(g,st){
  const t=g.title.split(/\s:\s/);
  const zh=t.find(x=>HAN_RE.test(x))||'';
  const c=new Set(hanRuns(zh));
  if(st)(st.p||[]).forEach(p=>(p.match(/<b>([^<]*)<\/b>/g)||[]).forEach(b=>hanRuns(b).forEach(r=>c.add(r))));
  return c;
}
function estCle(tok,cles){
  if(!tok.h||tok.pon)return false;
  if(cles.has(tok.h))return true;
  for(const k of cles)if(k.length>1&&tok.h.indexOf(k)>=0)return true;
  return false;
}

/* ---- Un exemple : écouter, toucher un mot ---- */
const ICO_EAR='<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M4 9v6h4l5 4V5L8 9z"/><path d="M16.5 8.5a5 5 0 0 1 0 7"/></svg>';
const ICO_REJOUER='<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M4 12a8 8 0 1 0 3-6.2"/><path d="M4 4v5h5"/></svg>';
const ICO_TOURNE='<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M17 3l4 4-4 4"/><path d="M3 11V9a2 2 0 0 1 2-2h16"/><path d="M7 21l-4-4 4-4"/><path d="M21 13v2a2 2 0 0 1-2 2H3"/></svg>';
function motHtml(t,cles){
  if(t.pon)return `<span class="gr-w pon"><span class="h">${esc(t.h)}</span><span class="p">&nbsp;</span></span>`;
  const k=estCle(t,cles)?' k':'';
  const inner=`<span class="h">${esc(t.h)}</span><span class="p">${pinyin(t.p)}</span>`;
  return t.id
    ?`<button class="gr-w${k}" onclick="versMot('${jq(t.id)}')" aria-label="${esc(t.h)}\u202F: ouvrir sa fiche en Vocabulaire">${inner}</button>`
    :`<span class="gr-w${k}">${inner}</span>`;
}
function exCarte(e,g,cles){
  const toks=decoupe(e.hz,e.py,g);
  const corps=toks
    ?`<div class="gr-ws">${toks.map(t=>motHtml(t,cles)).join('')}</div>`
    :`<div class="hz">${esc(e.hz)}</div><div class="py">${pinyin(e.py)}</div>`;
  return `<div class="gr-ex">
    <button class="gr-ear" onclick="speak(${esc(JSON.stringify(e.hz))})" aria-label="Écouter">${ICO_EAR}</button>
    <div class="gr-exc">${corps}${badgeReg(e.reg)}
      <span class="fr">${esc(e.fr)}</span>${e.note?`<span class="nt">${esc(e.note)}</span>`:''}</div>
  </div>`;
}
/* Exemple en bloc simple (modèles des réemplois, dans les exercices). */
function exBloc(e){
  return `<div class="gex">
    <div class="hz">${esc(e.hz)}${badgeReg(e.reg)}</div>
    <div class="py">${pinyin(e.py)}</div>
    <div class="fr">${esc(e.fr)}</div>
    ${e.note?`<div class="note">${esc(e.note)}</div>`:''}
  </div>`;
}
function versMot(id){stopSpeech();location.href='vocabulaire.html?mot='+encodeURIComponent(id);}

/* ---- Animation 1 et 3 : une phrase qui devient une autre ----------
   A et B découpés en mots ; les mots communs (plus longue sous-suite
   commune) glissent de leur place dans A à leur place dans B ; ceux de
   A seulement sont barrés puis s’effacent ; ceux de B seulement
   apparaissent, allumés. Les positions sont mesurées au montage. */
function lcs(a,b){
  const n=a.length,m=b.length,T=Array.from({length:n+1},()=>new Array(m+1).fill(0));
  for(let i=n-1;i>=0;i--)for(let j=m-1;j>=0;j--)T[i][j]=a[i].h===b[j].h?T[i+1][j+1]+1:Math.max(T[i+1][j],T[i][j+1]);
  const pairs=[];let i=0,j=0;
  while(i<n&&j<m){if(a[i].h===b[j].h){pairs.push([i,j]);i++;j++;}else if(T[i+1][j]>=T[i][j+1])i++;else j++;}
  return pairs;
}
/* Appariement : d’abord la sous-suite commune, puis les mots restants
   identiques (un mot qui change de place, comme l’objet devant 把). */
/* Un mot ne voyage que s’il garde la même lecture (un 不 ou un 一 qui
   change de ton selon son voisin n’est pas « le même mot » à l’écran). */
function memeMot(t,u){return t.h===u.h&&String(t.p).replace(/\s+/g,' ')===String(u.p).replace(/\s+/g,' ');}
function apparier(A,B){
  const pa=new Map(),pb=new Map();
  lcs(A,B).forEach(([i,j])=>{if(memeMot(A[i],B[j])){pa.set(i,j);pb.set(j,i);}});
  A.forEach((t,i)=>{if(pa.has(i)||t.pon)return;
    const j=B.findIndex((u,k)=>!pb.has(k)&&memeMot(t,u));if(j>=0){pa.set(i,j);pb.set(j,i);}});
  return {pa:pa,pb:pb};
}
function morphHtml(A,B,cles,mode){
  const {pa,pb}=apparier(A,B);
  const toks=[];
  A.forEach((t,i)=>{
    if(t.pon)return;
    const j=pa.has(i)?pa.get(i):-1;
    toks.push({t:t,a:i,b:j,cls:j<0?(mode==='piege'?'bad gone':'gone'):(estCle(t,cles)?'key':'')});
  });
  B.forEach((t,j)=>{
    if(t.pon||pb.has(j))return;
    toks.push({t:t,a:-1,b:j,cls:'new'+(mode==='piege'||estCle(t,cles)?' key':'')});
  });
  if(!toks.some(x=>x.a<0||x.b<0||x.a!==x.b))return '';
  return `<div class="gr-morph" data-na="${A.length}" data-nb="${B.length}">${toks.map(x=>
    `<span class="gr-tk ${x.cls}" data-a="${x.a}" data-b="${x.b}"><span class="h">${esc(x.t.h)}</span><span class="p">${pinyin(x.t.p)}</span></span>`).join('')}</div>`;
}
function segDe(seg){return seg.map(x=>({h:x.h,p:x.p,pon:!x.p&&!HAN_RE.test(x.h)?1:0}));}

function animTransfo(g,st,cles){
  const hzs=(st.ex||[]).map(e=>e.hz.replace(/[，。？！\s]/g,''));
  const net=s=>String(s).replace(/[，。？！\s]/g,'');
  const tr=(g.transfo||[]).find(t=>hzs.indexOf(net(t.de.hz))>=0||hzs.indexOf(net(t.vers.seg.map(x=>x.h).join('')))>=0);
  if(!tr)return '';
  const B=segDe(tr.vers.seg);
  const prio=B.filter(x=>!x.pon).map(x=>x.h);
  const A=decoupe(tr.de.hz,tr.de.py,g,prio);
  if(!A)return '';
  const m=morphHtml(A,B,cles,'transfo');
  if(!m)return '';
  return `<div class="gr-stage" data-anim="transfo">
    <span class="cap">${esc(tr.consigne)}</span>
    ${m}
    <div class="say"><span class="sa">${esc(tr.de.fr)}</span><span class="sb">${esc(tr.vers.fr)}</span></div>
    <button class="gr-replay" onclick="grRejouer(this)">${ICO_REJOUER}Rejouer</button>
  </div>`;
}

/* ---- Animation 2 : le moule ---- */
/* Le moule d’une carte : un gabarit du même registre, dont tous les
   mots fixes figurent dans les exemples de la carte, et dont au moins un
   est un mot clé de la carte (titre de la fiche ou gras de la carte). */
function gabaritDeCarte(g,st,pris,cles){
  const hz=(st.ex||[]).map(e=>e.hz).join('|');
  const oral=st.reg==='oral';
  let best=-1,score=0;
  (g.gabarits||[]).forEach((ga,k)=>{
    if(pris.has(k)||(ga.reg==='oral')!==oral)return;
    const fixes=ga.cadre.filter(t=>t.h&&HAN_RE.test(t.h));
    if(!fixes.length||!fixes.every(t=>hz.indexOf(t.h)>=0))return;
    if(!fixes.some(t=>estCle(t,cles)))return;
    const sc=fixes.length;
    if(sc>score){score=sc;best=k;}
  });
  return best;
}
function tirageMoule(ga,graine){
  const L=ga.listes,out={};
  let x=graine*9301+49297;
  const rnd=n=>{x=(x*9301+49297)%233280;return Math.floor(x/233280*n);};
  (ga.lie||[]).forEach(grp=>{const n=Math.min(...grp.map(k=>L[k].length));const r=rnd(n);grp.forEach(k=>out[k]=L[k][r]);});
  Object.keys(L).forEach(k=>{if(!out[k])out[k]=L[k][rnd(L[k].length)];});
  return out;
}
function mouleHtml(g,k,graine){
  const ga=g.gabarits[k],tir=tirageMoule(ga,graine);
  const slots=ga.cadre.filter(t=>!(t.h&&!t.p&&!HAN_RE.test(t.h)));
  return `<div class="gr-mould">${slots.map(t=>t.s
    ?`<div class="gr-slot var"><div class="in2"><span class="h">${esc(tir[t.s].h)}</span><span class="p">${pinyin(tir[t.s].p)}</span></div></div>`
    :`<div class="gr-slot ba"><span class="h">${esc(t.h)}</span><span class="p">${esc(t.p)}</span></div>`).join('')}</div>`;
}
function animMoule(g,c,k){
  const ga=g.gabarits[k];
  const graine=(ctx.moule&&ctx.moule[c])||1;
  return `<div class="gr-stage" data-anim="moule">
    <span class="cap">Le moule${ga.reg==='oral'?' · oral':''}</span>
    <div id="gr-moule-${c}">${mouleHtml(g,k,graine)}</div>
    <div class="say">Les cases pleines ne bougent pas\u202F; les cases en pointillé changent à chaque tour.</div>
    <button class="gr-replay" onclick="grTourner(${c},${k})">${ICO_TOURNE}Une autre phrase</button>
  </div>`;
}
function grTourner(c,k){
  const g=gById(ctx.g);if(!g)return;
  ctx.moule=ctx.moule||{};ctx.moule[c]=((ctx.moule[c]||1)+1);
  const el=document.getElementById('gr-moule-'+c);
  if(el)el.innerHTML=mouleHtml(g,k,ctx.moule[c]);
  grHauteur();
}

/* ---- Animation 3 : le piège qui se corrige ---- */
function animPiege(g){
  const p=g.piege;if(!p)return '';
  const B=decoupe(p.good.hz,p.good.py,g);
  if(!B)return '';
  const A=decoupe(p.bad.hz,p.bad.py,g,B.filter(x=>!x.pon).map(x=>x.h));
  if(!A)return '';
  const m=morphHtml(A,B,new Set(),'piege');
  if(!m)return '';
  return `<div class="gr-stage" data-anim="piege">
    <span class="cap">Ce que le français fait dire</span>
    ${m}
    <div class="say"><span class="sa verd no">✗ ${esc(p.bad.hz)}</span><span class="sb verd ok">✓ ${esc(p.good.hz)}</span></div>
    <button class="gr-replay" onclick="grRejouer(this)">${ICO_REJOUER}Rejouer</button>
  </div>`;
}

/* ---- Le filigrane d’une carte ---- */
function filigrane(g,st){
  if(st&&st.fil)return st.fil;
  if(st){
    for(const p of st.p||[]){const b=(p.match(/<b>([^<]*)<\/b>/g)||[]).map(x=>hanRuns(x)).flat();if(b.length)return Array.from(b[0])[0];}
    const r=hanRuns(st.t);if(r.length)return Array.from(r[0])[0];
  }
  const t=hanRuns(g.title);return t.length?Array.from(t[0])[0]:'文';
}

/* ---- Les cartes d’une fiche ---- */
function cartesFiche(g){
  const pris=new Set(),C=[];
  const n=g.steps.length;
  g.steps.forEach((st,i)=>{
    const cles=clesFiche(g,st);
    let anim=animOrdre(st,cles)||animTransfo(g,st,cles);
    if(!anim){const k=gabaritDeCarte(g,st,pris,cles);if(k>=0){pris.add(k);anim=animMoule(g,i,k);}}
    C.push({lab:st.t,fil:filigrane(g,st),html:`
      <span class="n">Emploi ${i+1} sur ${n}</span>
      <h2>${esc(st.t)}${badgeReg(st.reg)}</h2>
      ${anim}
      ${st.p.map(p=>`<p>${p}</p>`).join('')}
      <div class="gr-exs">${(st.ex||[]).map(e=>exCarte(e,g,cles)).join('')}</div>
      ${st.check?checkCarte(st.check,i):''}`});
  });
  if(g.piege)C.push({lab:'Le piège',fil:'坑',html:`
      <span class="n">Le piège du francophone</span>
      <h2>Ce qu’il ne faut pas dire</h2>
      ${animPiege(g)}
      <div class="gpiege">
        <div class="ln no">${esc(g.piege.bad.hz)}</div><div class="gpy">${pinyin(g.piege.bad.py)}</div>
        <div class="ln oui">${esc(g.piege.good.hz)}</div><div class="gpy">${pinyin(g.piege.good.py)}</div>
        <div class="why">${esc(g.piege.why)}</div>
      </div>`});
  const r=gRec(g.id);
  C.push({lab:'Récapitulatif',fil:'总',html:`
      <span class="n">Pour finir</span>
      <h2>Récapitulatif</h2>
      <div class="gres">${esc(g.resume)}</div>
      ${g.tableau?`<table class="gtab"><tr>${g.tableau.cols.map(c=>`<th>${esc(c)}</th>`).join('')}</tr>
        ${g.tableau.rows.map(rw=>`<tr>${rw.map(c=>`<td><div class="gc">${esc(c)}</div></td>`).join('')}</tr>`).join('')}</table>`:''}
      ${etudieeDans(g)}
      ${(g.voir||[]).length?`<div class="gsec gr-voir"><h3>Voir aussi</h3><div class="gvoir">
        ${g.voir.map(v=>{const o=gById(v);return o?`<button class="pill" onclick="ouvrir('${o.id}')">${esc(o.title)}</button>`:'';}).join('')}
      </div></div>`:''}
      <button class="btn" onclick="grSeance(['${g.id}'])">M’entraîner sur cette fiche</button>
      ${r.essais?`<p class="sm mt">Déjà tentés ${r.essais} fois, meilleur score ${r.best}\u00A0%. Les phrases changent à chaque passage.</p>`:''}`});
  return C;
}

function checkCarte(c,i){
  const rep=(ctx.reps||{})[i];
  return `<div class="gchk">
    <div class="q">${esc(c.q)}</div>
    <div class="opts">${c.a.map((a,k)=>{
      let cl='';
      if(rep!=null)cl=k===c.ok?'ok':(k===rep?'no':'');
      return `<button class="opt ${HAN_RE.test(a)&&!/[a-zà-ÿ]{3}/i.test(a)?'han ':''}${cl}" ${rep!=null?'disabled':''} onclick="repCarte(${i},${k},${c.ok})">${esc(a)}</button>`;
    }).join('')}</div>
    ${rep!=null?`<div class="why">${esc(c.why)}</div>`:''}
  </div>`;
}
function repCarte(i,k,ok){ctx.reps=ctx.reps||{};ctx.reps[i]=k;beep(k===ok?'ok':'no');render();}

/* ---- Le bandeau ---- */
function bandeau(g,C){
  const lv=ordreProg().filter(x=>x.hsk===g.hsk);
  const rang=lv.findIndex(x=>x.id===g.id)+1;
  const L=leconsDeFiche(g).find(l=>l.id);
  return `<div class="gr-band">
    <svg class="gr-bvag" viewBox="0 0 200 130" aria-hidden="true" focusable="false"><defs><pattern id="gr-vagb" width="24" height="12" patternUnits="userSpaceOnUse"><path d="M0 12A12 12 0 0 1 24 12M4 12A8 8 0 0 1 20 12M8 12A4 4 0 0 1 16 12" fill="none" stroke="rgba(31,78,158,.16)" stroke-width="1.2"/></pattern><linearGradient id="gr-fdb" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="1"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient><mask id="gr-mkb"><rect width="200" height="130" fill="url(#gr-fdb)"/></mask></defs><rect width="200" height="130" fill="url(#gr-vagb)" mask="url(#gr-mkb)"/></svg>
    <svg class="gr-hui" viewBox="0 0 390 12" preserveAspectRatio="xMinYMid slice" aria-hidden="true" focusable="false"><defs><pattern id="gr-huip" width="12" height="12" patternUnits="userSpaceOnUse"><path d="M1 11V1H11V9H3V3H9V7H5" fill="none" stroke="#1F4E9E" stroke-width="1.4"/></pattern></defs><rect width="390" height="12" fill="url(#gr-huip)"/></svg>
    <span class="wm" id="gr-wm" aria-hidden="true">${esc(C[ctx.c||0].fil)}</span>
    <div class="top">
      <button class="x" aria-label="Fermer la fiche" onclick="back()"><svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
      <span class="kick">HSK ${g.hsk} · ${esc(famOf(g.fam).n)} · fiche ${rang} sur ${lv.length}</span>
    </div>
    <h1>${esc(g.title)}</h1>
    <div class="meta">${gEtiquette(g)}
      ${L?`<button class="lk" onclick="versLecon('${jq(L.id)}')">第${LXZH_G[L.n-1]}课 · ${esc(L.titre)} ›</button>`:''}</div>
  </div>`;
}

/* ---- La vue ---- */
function vFiche(){
  const g=gById(ctx.g); if(!g)return vGramHome();
  const C=cartesFiche(g);
  const c=Math.max(0,Math.min(C.length-1,ctx.c||0));ctx.c=c;
  if(c===C.length-1)marquerVue(g.id);
  return `${bandeau(g,C)}
  ${ribbon()}
  <div class="gr-nav">
    <button class="ar" aria-label="Carte précédente" onclick="grCarte(${c-1})" ${c===0?'disabled':''}><svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M15 5l-7 7 7 7"/></svg></button>
    <div><div class="gr-dots">${C.map((x,k)=>`<button class="${k===c?'on':''}" aria-label="${esc(x.lab)}" aria-current="${k===c}" onclick="grCarte(${k})"></button>`).join('')}</div>
      <span class="lab" id="gr-lab">${esc(C[c].lab)}</span></div>
    <button class="ar" aria-label="Carte suivante" onclick="grCarte(${c+1})" ${c===C.length-1?'disabled':''}><svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg></button>
  </div>
  <div class="gr-view" id="gr-view">
    <div class="gr-track" id="gr-track" style="transform:translateX(${-c*100}%)">
      ${C.map((x,k)=>`<section class="gr-slide${k===c?' on':''}" aria-hidden="${k!==c}"><div class="gr-kc">
        <span class="fil" aria-hidden="true">${esc(x.fil)}</span>${x.html}</div></section>`).join('')}
    </div>
  </div>
  ${GS.ouvert?grSeancePanneau():''}`;
}
function marquerVue(id){const r=gRec(id);if(!r.vu){r.vu=1;save();}}
/* Changer de carte sans tout redessiner : la piste glisse. */
function grCarte(k){
  const g=gById(ctx.g);if(!g)return;
  const C=cartesFiche(g);
  k=Math.max(0,Math.min(C.length-1,k));
  if(k===ctx.c)return;
  ctx.c=k;
  if(k===C.length-1)marquerVue(g.id);
  const tr=document.getElementById('gr-track');
  if(!tr){render();return;}
  tr.style.transform='translateX('+(-k*100)+'%)';
  document.querySelectorAll('.gr-slide').forEach((s,i)=>{s.classList.toggle('on',i===k);s.setAttribute('aria-hidden',String(i!==k));});
  document.querySelectorAll('.gr-dots button').forEach((b,i)=>{b.classList.toggle('on',i===k);b.setAttribute('aria-current',String(i===k));});
  const ars=document.querySelectorAll('.gr-nav .ar');
  if(ars[0])ars[0].disabled=k===0;
  if(ars[1])ars[1].disabled=k===C.length-1;
  const lab=document.getElementById('gr-lab');if(lab)lab.textContent=C[k].lab;
  const wm=document.getElementById('gr-wm');if(wm)wm.textContent=C[k].fil;
  stopSpeech();
  grHauteur();
  grMorphs();
  const v=document.getElementById('gr-view');
  if(v&&v.getBoundingClientRect().top<0)v.scrollIntoView({block:'start',behavior:'smooth'});
}

/* La piste a la hauteur de la carte visible. */
function grHauteur(){
  const v=document.getElementById('gr-view');if(!v)return;
  const s=v.querySelector('.gr-slide.on');if(!s)return;
  v.style.height=s.offsetHeight+'px';
}

/* Glisser du doigt ou de la souris : le geste doit être plus horizontal
   que vertical, et dépasser 50 px. */
function grGlisser(){
  const v=document.getElementById('gr-view');if(!v||v._gl)return;
  v._gl=1;
  let x0=null,y0=null;
  v.addEventListener('pointerdown',e=>{x0=e.clientX;y0=e.clientY;});
  v.addEventListener('pointerup',e=>{
    if(x0==null)return;
    const dx=e.clientX-x0,dy=e.clientY-y0;x0=null;
    if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.3)grCarte((ctx.c||0)+(dx<0?1:-1));
  });
  v.addEventListener('pointercancel',()=>{x0=null;});
}

/* ---- Les animations : placement mesuré, puis va-et-vient ---- */
const GR_MOINS=typeof matchMedia==='function'&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function grPlacer(m){
  const tk=Array.from(m.querySelectorAll('.gr-tk'));
  if(!tk.length)return;
  const gap=6,W=tk.map(t=>t.offsetWidth||t.textContent.length*14);
  const pos=(cle)=>{
    const ordre=tk.map((t,i)=>({i:i,r:+t.dataset[cle]})).filter(o=>o.r>=0).sort((a,b)=>a.r-b.r);
    let x=0;const P={};
    ordre.forEach(o=>{P[o.i]=x;x+=W[o.i]+gap;});
    return {P:P,L:Math.max(0,x-gap)};
  };
  const A=pos('a'),B=pos('b');
  const L=Math.max(A.L,B.L);
  tk.forEach((t,i)=>{
    const xa=A.P[i]!=null?A.P[i]:B.P[i],xb=B.P[i]!=null?B.P[i]:A.P[i];
    t.style.setProperty('--xa',(xa+(L-A.L)/2)+'px');
    t.style.setProperty('--xb',(xb+(L-B.L)/2)+'px');
  });
  const dispo=(m.parentNode&&m.parentNode.clientWidth)||300;
  const k=Math.min(1,(dispo-8)/Math.max(1,L));
  m.style.width=L+'px';
  m.style.transform=k<1?`scale(${k.toFixed(3)})`:'';
  m.style.marginBottom=k<1?(-(1-k)*m.offsetHeight)+'px':'';
  m.classList.add('pret');
}
function grMorphs(){
  document.querySelectorAll('.gr-morph').forEach(m=>{if(!m.classList.contains('pret'))grPlacer(m);});
}
function grRejouer(b){
  const st=b.closest('.gr-stage');if(!st)return;
  st.classList.remove('ph');void st.offsetWidth;
  setTimeout(()=>st.classList.add('ph'),700);
}
let GR_TIC=null;
function grTic(){
  if(GR_TIC)return;
  GR_TIC=setInterval(()=>{
    if(view!=='fiche'){clearInterval(GR_TIC);GR_TIC=null;return;}
    if(GR_MOINS)return;
    const s=document.querySelector('.gr-slide.on');if(!s)return;
    s.querySelectorAll('.gr-stage[data-anim="transfo"],.gr-stage[data-anim="piege"],.gr-stage[data-anim="ordre"]').forEach(st=>st.classList.toggle('ph'));
  },2600);
}
function grMonter(){
  if(view==='exos'){
    const q=ctx.q&&ctx.q[ctx.i];
    if(q&&q.t==='dic'&&ctx.dicJoue!==ctx.i&&ctx.res[ctx.i]==null){ctx.dicJoue=ctx.i;setTimeout(()=>speak(segHz(q.s.seg)),300);}
    return;
  }
  if(view!=='fiche')return;
  grGlisser();grMorphs();
  if(GR_MOINS)document.querySelectorAll('.gr-stage').forEach(st=>st.classList.add('ph'));
  grHauteur();
  setTimeout(grHauteur,400);
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{
    document.querySelectorAll('.gr-morph').forEach(m=>{m.classList.remove('pret');grPlacer(m);});grHauteur();});
  grTic();
}
addEventListener('resize',()=>{if(view==='fiche'){document.querySelectorAll('.gr-morph').forEach(m=>{m.classList.remove('pret');grPlacer(m);});grHauteur();}});

/* Ancienne découverte pas à pas : elle ouvre la fiche à la bonne carte. */
function vDecouv(){
  const g=gById(ctx.g);if(!g)return vGramHome();
  view='fiche';ctx.c=Math.min(ctx.i||0,g.steps.length);
  return vFiche();
}

/* « Étudiée dans… » : la leçon de chaque thème de la fiche, à son
   niveau. Tant que l’écran de leçon n’est pas refait, on la nomme
   « Leçon du thème X » ; si elle n’existe pas encore, on le dit. Une
   leçon qui appelle la fiche hors de ses thèmes s’ajoute à la liste. */
/* Les leçons du parcours (data-lecons.js) qui étudient la fiche : celles
   dont la case du programme la nomme, écrites ou non. */
const LXZH_G=['一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六','十七','十八','十九','二十'];
function leconsDeFiche(g){
  const N=(window.PARCOURS&&PARCOURS.niveaux)||{},out=[];
  for(const k in N)N[k].forEach(l=>{if((l.gids||[]).indexOf(g.id)>=0||(l.gram||[]).some(x=>x.id===g.id))out.push(l);});
  /* Fiche que le programme ne nomme pas : la leçon de ses thèmes, à son niveau.
     Le HSK 1 n’a pas de leçons : sa révision est intégrée aux leçons du HSK 2. */
  if(!out.length)(N[g.hsk]||(g.hsk<2&&N[2])||[]).forEach(l=>{if((g.th||[]).indexOf(l.etape)>=0)out.push(l);});
  return out;
}
function etudieeDans(g){
  const items=leconsDeFiche(g);
  if(!items.length)return '';
  return `<div class="gsec gr-etudiee"><h3>Étudiée dans…</h3>${items.map(l=>l.id
    ?`<button class="gr-lesson" onclick="versLecon('${jq(l.id)}')"><span class="sl" aria-hidden="true">课</span>
       <span><b>第${LXZH_G[l.n-1]}课 · ${esc(l.titre)}</b><small>HSK ${l.hsk}</small></span></button>`
    :`<div class="gr-lesson off"><span class="sl" aria-hidden="true">课</span>
       <span><b>第${LXZH_G[l.n-1]}课 · ${esc(l.titre)}</b><small>HSK ${l.hsk} · pas encore écrite</small></span></div>`).join('')}</div>`;
}
function versLecon(id){stopSpeech();location.href='parcours.html?l='+encodeURIComponent(id);}

/* =====================================================================
   4. EXERCICES DE SYSTÉMATISATION
   Six familles, du plus guidé au plus libre. Une session tire au sort
   dans les banques de la fiche : le fonctionnement ne change pas, les
   phrases si.
   ===================================================================== */
/* Un gabarit engendre une phrase en tirant un élément dans chacune de
   ses listes. Tant que les listes sont indépendantes — un verbe d'un
   côté, un adverbe de l'autre — le tirage libre produit tôt ou tard des
   phrases syntaxiquement justes mais absurdes (我汉字唱得不好).
   Le champ « lie » règle cela : il déclare des groupes de listes tirées
   au même index, donc appariées ligne à ligne. Les listes d'un même
   groupe doivent avoir la même longueur ; par sécurité on se cale sur la
   plus courte. Les listes hors groupe gardent le tirage libre. */
function fillGabarit(ga){
  const acc={}, lie={};
  (ga.lie||[]).forEach(grp=>{
    const n=Math.min.apply(null,grp.map(k=>(ga.listes[k]||[]).length));
    if(!n)return;
    const i=Math.floor(Math.random()*n);
    grp.forEach(k=>{acc[k]=ga.listes[k][i];lie[k]=1;});
  });
  Object.keys(ga.listes).forEach(k=>{if(!lie[k])acc[k]=shuffle(ga.listes[k])[0];});
  /* Le registre d’une phrase engendrée est celui du gabarit, ou celui
     du premier élément tiré qui en porte un : une liste peut mêler une
     forme orale à des formes neutres. */
  let reg=ga.reg||'';
  if(!reg)Object.keys(acc).forEach(k=>{if(!reg&&acc[k]&&acc[k].reg)reg=acc[k].reg;});
  return {seg:ga.cadre.map(t=>t.s?acc[t.s]:t),fr:ga.fr,reg:reg,
          mots:Object.keys(ga.listes).map(k=>acc[k].fr)};
}

function buildSession(g){
  const q=[], b=shuffle(g.banque);
  b.slice(0,2).forEach(s=>q.push({t:'rep',s}));
  shuffle(g.gabarits).slice(0,3).forEach(ga=>q.push({t:'sub',d:fillGabarit(ga)}));
  b.slice(2,4).forEach(s=>q.push({t:'comp',s,g:g}));
  shuffle(g.transfo).slice(0,2).forEach(t=>q.push({t:'tra',d:t}));
  shuffle(g.fixes).slice(0,2).forEach(f=>q.push({t:'fix',d:f}));
  q.push({t:'reu',d:shuffle(g.reemploi)[0]});
  return q;
}
function lancerExos(id){
  const g=gById(id);
  go('exos',{g:id,q:buildSession(g),i:0,res:[],pose:[],rep:null,from:ctx.from});
}

const NOMFAM={rep:'Repérage',sub:'Substitution',comp:'Complétion',
              tra:'Transformation',fix:'改错 — corriger la faute',reu:'Réemploi',
              dic:'Dictée',dire:'Dire',duo:'Choisir entre deux structures',tia:'Traduction corrigée'};

function vExos(){
  if(ctx.seance&&ctx.i>=ctx.q.length)return vFinSeance();
  const g0=gById(ctx.g); if(!g0)return vGramHome();
  if(ctx.i>=ctx.q.length)return vBilanExos(g0);
  const q=ctx.q[ctx.i];
  const g=gById(q.g)||g0;
  const corps={rep:exRep,sub:exSub,comp:exComp,tra:exTra,fix:exFix,reu:exReu,dic:exDic,dire:exDire,duo:exDuo,tia:exTia}[q.t];
  return `${ctx.seance?header('Réviser ma grammaire','Exercice '+(ctx.i+1)+' sur '+ctx.q.length)
                     :header(g.title,'Exercices — '+(ctx.i+1)+' sur '+ctx.q.length)}
  ${ctx.seance&&ctx.seance.ids.length>1?`<div class="gr-fchip">${esc(g.title)}</div>`:''}
  <div class="gr-qbar" role="progressbar" aria-valuemin="0" aria-valuemax="${ctx.q.length}" aria-valuenow="${ctx.i}"><i style="width:${Math.round(ctx.i/ctx.q.length*100)}%"></i></div>
  <div class="gconsigne">${esc(NOMFAM[q.t])}</div>
  ${corps(q,g)}`;
}

function suite(){
  ctx.i++; ctx.rep=null; ctx.pose=[]; render(); scrollTo(0,0);
}
function noter(bon){
  ctx.res[ctx.i]=bon?1:0; beep(bon?'ok':'no'); render();
}
function boutonSuite(){
  return `<button class="btn mt" onclick="suite()">${ctx.i+1<ctx.q.length?'Question suivante':'Voir le bilan'}</button>`;
}

/* --- Repérage : toucher le mot qui porte la structure --- */
function exRep(q){
  const fait=ctx.res[ctx.i]!=null;
  return `<p>Touchez l’élément qui porte la structure étudiée.</p>
  <div class="tiles">${q.s.seg.map((t,k)=>{
    let cl='';
    if(fait)cl=k===q.s.cle?'bon':(k===ctx.rep?'mauvais':'');
    return t.p?`<button class="tile tok ${cl}" ${fait?'disabled':''} onclick="repRep(${k},${q.s.cle})">${esc(t.h)}</button>`
              :`<span class="u-bc-transparent u-bs-none tile">${esc(t.h)}</span>`;
  }).join('')}</div>
  <p class="sm mt">${esc(q.s.fr)}${badgeReg(q.s.reg)}</p>
  ${fait?`<div class="verdict ${ctx.res[ctx.i]?'ok':'no'}">
    ${ctx.res[ctx.i]?'Bien vu.':'L’élément attendu était '+esc(q.s.seg[q.s.cle].h)+'.'}
    <div class="gpy mt">${pinyin(segPy(q.s.seg))}</div></div>${boutonSuite()}`:''}`;
}
function repRep(k,cle){ctx.rep=k;noter(k===cle);}

/* --- Substitution : reconstruire la phrase engendrée par le gabarit --- */
function exSub(q){
  return assemblage(segMots(q.d.seg),q.d.seg,
    `Construisez la phrase : <b>${esc(q.d.fr)}</b>${badgeReg(q.d.reg)}${q.d.mots.length?' <span class="sm">('+q.d.mots.map(esc).join(', ')+')</span>':''}`);
}

/* --- Transformation : réécrire la phrase selon la consigne --- */
function exTra(q){
  return `<div class="gex"><div class="hz">${esc(q.d.de.hz)}</div>
    <div class="py">${pinyin(q.d.de.py)}</div><div class="fr">${esc(q.d.de.fr)}</div></div>
  ${assemblage(segMots(q.d.vers.seg),q.d.vers.seg,esc(q.d.consigne))}`;
}

/* Moteur commun aux deux : on pose des étiquettes dans l’ordre. */
function assemblage(mots,seg,consigne){
  const fait=ctx.res[ctx.i]!=null;
  ctx.melange=ctx.melange||{};
  if(!ctx.melange[ctx.i])ctx.melange[ctx.i]=shuffle(mots.map((m,k)=>({m,k})));
  const bac=ctx.pose||[];
  const reste=ctx.melange[ctx.i].filter(x=>!bac.some(y=>y.k===x.k));
  return `<p>${consigne}</p>
  <div class="drop">${bac.length?bac.map((x,p)=>
    `<button class="tile" ${fait?'disabled':''} onclick="retirer(${p})">${esc(x.m.h)}</button>`).join(''):
    '<span class="u-c-line2 sm">Touchez les étiquettes ci-dessous</span>'}</div>
  <div class="tiles mt">${reste.map(x=>
    `<button class="tile" ${fait?'disabled':''} onclick="poser(${x.k})">${esc(x.m.h)}</button>`).join('')}</div>
  ${!fait&&bac.length===mots.length?`<button class="btn mt" onclick="verifAssemblage()">Vérifier</button>`:''}
  ${fait?`<div class="verdict ${ctx.res[ctx.i]?'ok':'no'}">
    ${ctx.res[ctx.i]?'Exact.':'La phrase attendue était :'}
    <div class="u-tx2 hz mt">${esc(segHz(seg))}</div>
    <div class="gpy">${pinyin(segPy(seg))}</div></div>${boutonSuite()}`:''}`;
}
function poser(k){
  const src=ctx.melange[ctx.i].find(x=>x.k===k);
  ctx.pose=(ctx.pose||[]).concat([src]); render();
}
function retirer(p){ctx.pose.splice(p,1);render();}
function verifAssemblage(){
  const q=ctx.q[ctx.i];
  const seg=q.t==='sub'?q.d.seg:q.d.vers.seg;
  const attendu=segMots(seg).map(t=>t.h).join('');
  noter(ctx.pose.map(x=>x.m.h).join('')===attendu);
}

/* Deux formes de registres différents ne s’opposent pas : 什么 et 啥
   conviennent tous deux, 很好 et 挺好的 aussi. Proposer l’une comme
   leurre de l’autre reviendrait à compter fausse une réponse juste. Le
   champ « equiv » d’une fiche déclare ces classes, et l’on retire de la
   liste des leurres toute forme de la même classe que la bonne réponse.
   Sans « equiv », la classe se réduit à la bonne réponse elle-même et le
   comportement reste celui d’avant. */
function classeEquiv(g,x){
  const c=(g.equiv||[]).find(a=>a.indexOf(x)>=0);
  return c?c.slice():[x];
}

/* --- Complétion : replacer l’outil manquant --- */
function exComp(q,g){
  const fait=ctx.res[ctx.i]!=null;
  const bon=q.s.seg[q.s.cle].h;
  ctx.choix=ctx.choix||{};
  if(!ctx.choix[ctx.i]){
    const exclus=classeEquiv(g,bon);
    const autres=shuffle((g.leurres||[]).filter(x=>exclus.indexOf(x)<0)).slice(0,3);
    ctx.choix[ctx.i]=shuffle(autres.concat([bon]));
  }
  const opts=ctx.choix[ctx.i];
  return `<p>Complétez la phrase.</p>
  <div class="u-tx3 u-fw-700 u-lh-16 sentence">
    ${q.s.seg.map((t,k)=>k===q.s.cle
      ?`<span class="u-bb-3-solid-gold u-ph4">${fait?esc(bon):'&nbsp;'}</span>`
      :esc(t.h)).join('')}
  </div>
  <p class="sm">${esc(q.s.fr)}${badgeReg(q.s.reg)}</p>
  <div class="opts mt">${opts.map(o=>{
    let cl='';
    if(fait)cl=o===bon?'ok':(o===ctx.rep?'no':'');
    return `<button class="opt han ${cl}" ${fait?'disabled':''} onclick="repComp('${jq(o)}','${jq(bon)}')">${esc(o)}</button>`;
  }).join('')}</div>
  ${fait?`<div class="verdict ${ctx.res[ctx.i]?'ok':'no'}">
    <div class="gpy">${pinyin(segPy(q.s.seg))}</div></div>${boutonSuite()}`:''}`;
}
function repComp(o,bon){ctx.rep=o;noter(o===bon);}

/* --- 改错 : repérer puis corriger --- */
function exFix(q){
  const fait=ctx.res[ctx.i]!=null;
  return `<p>Cette phrase contient une faute. Touchez l’élément fautif.</p>
  <div class="tiles">${q.d.seg.map((t,k)=>{
    let cl='';
    if(fait&&k===q.d.bad)cl='mauvais';
    return t.p?`<button class="tile tok ${cl}" ${fait?'disabled':''} onclick="repFix(${k},${q.d.bad})">${esc(t.h)}</button>`
              :`<span class="u-bc-transparent u-bs-none tile">${esc(t.h)}</span>`;
  }).join('')}</div>
  ${fait?`<div class="verdict ${ctx.res[ctx.i]?'ok':'no'}">
    ${ctx.res[ctx.i]?'C’est bien là que ça coince.':'La faute portait sur '+esc(q.d.seg[q.d.bad].h)+'.'}
    <div class="u-tx2 u-c-jade-d hz mt">${esc(q.d.bon)}</div>
    <div class="sm mt">${esc(q.d.why)}</div></div>${boutonSuite()}`:''}`;
}
function repFix(k,bad){ctx.rep=k;noter(k===bad);}

/* --- Réemploi : réponse libre, contrôle de la structure --- */
function exReu(q){
  const fait=ctx.res[ctx.i]!=null;
  const r=q.d;
  return `<p>${esc(r.q)}</p>
  <textarea class="gta" id="reu" ${fait?'disabled':''} placeholder="Écrivez en caractères…">${esc(ctx.txt||'')}</textarea>
  ${!fait?`<button class="btn mt" onclick="verifReu()">Vérifier</button>`:''}
  ${fait?blocReu(r):''}`;
}
function verifReu(){
  const el=document.getElementById('reu');
  const txt=(el&&el.value||'').trim();
  ctx.txt=txt;
  const r=ctx.q[ctx.i].d;
  const t=normZh(txt);
  const manques=[];
  (r.verif||[]).forEach(v=>{
    if(v.type==='contient'&&t.indexOf(normZh(v.v))<0)manques.push(v.msg);
    if(v.type==='absent'&&t.indexOf(normZh(v.v))>=0)manques.push(v.msg);
    if(v.type==='finit'&&!new RegExp(normZh(v.v)+'$').test(t))manques.push(v.msg);
    if(v.type==='un_parmi'&&!v.v.some(x=>t.indexOf(normZh(x))>=0))manques.push(v.msg);
  });
  ctx.manques=manques;
  noter(txt.length>0&&!manques.length);
}
function blocReu(r){
  const m=ctx.manques||[];
  return `<div class="verdict ${m.length?'no':'ok'}">
    ${m.length?'<b>La structure n’y est pas encore :</b><br>'+m.map(esc).join('<br>')
              :'La structure étudiée est bien employée.'}
  </div>
  <div class="gsec">
    <h3>Réponses possibles</h3>
    <p class="sm">Il existe presque toujours plusieurs façons de dire la même chose. Ces modèles ne sont pas <i>la</i> réponse : comparez la vôtre point par point avec les critères qui suivent.</p>
    ${r.modeles.map(exBloc).join('')}
    <h3 class="u-mt4">À vérifier dans votre phrase</h3>
    <ul class="gcrit">${r.criteres.map(c=>`<li>${esc(c)}</li>`).join('')}</ul>
  </div>
  ${boutonSuite()}`;
}

/* =====================================================================
   5. LA SÉANCE « RÉVISER MA GRAMMAIRE » (lot 3)

   Un panneau règle la séance : les notions (tout ce qui est à revoir,
   ou un choix de fiches), la durée (5, 10, 15 ou 20 minutes, environ
   30 secondes par exercice) et « Je peux parler ». La séance mêle les
   fiches choisies : les six familles d’exercices habituelles, plus la
   dictée (on entend la phrase, on la remet en ordre) et, si l’on peut
   parler, « Dire » (on dit la phrase dont on lit le sens). Aucune
   phrase nouvelle : tout vient des banques des fiches.
   À la fin, chaque fiche est notée sur ses exercices écrits.
   ===================================================================== */

const GR_SEC=30;   /* secondes par exercice, pour l’estimation (à recaler) */
let GS={ouvert:false,anim:false,mode:'revoir',choix:{},dur:0,parler:false};

function grFichesVues(){return ordreProg().filter(g=>etatFiche(g.id)!=='neuf');}
function grNotions(){
  if(GS.mode==='revoir')return ordreProg().filter(g=>aRevoirFiche(g.id));
  return ordreProg().filter(g=>GS.choix[g.id]);
}
function grNbExos(){return Math.round(GS.dur*60/GR_SEC);}

/* Ouvrir le panneau. ids : fiches cochées d’avance (bouton « M’entraîner »). */
function grSeance(ids){
  GS.ouvert=true;GS.anim=true;
  GS.dur=GS.dur||S.settings.grDur||10;
  GS.parler=S.settings.grParler!=null?!!S.settings.grParler:false;
  if(ids&&ids.length){GS.mode='choix';GS.choix={};ids.forEach(id=>GS.choix[id]=1);}
  else{
    GS.mode=ordreProg().some(g=>aRevoirFiche(g.id))?'revoir':'choix';
    if(GS.mode==='choix'&&!Object.keys(GS.choix).length){
      const p=grFichesVues().filter(g=>etatFiche(g.id)!=='su').slice(0,4);
      (p.length?p:grFichesVues().slice(0,4)).forEach(g=>GS.choix[g.id]=1);
    }
  }
  render();
}
function grSeanceFermer(){GS.ouvert=false;render();}
function grSeanceMode(m){
  GS.mode=m;
  /* Passer à « Choisir » coche d’avance ce qui est à revoir. */
  if(m==='choix'&&!Object.keys(GS.choix).length)ordreProg().filter(g=>aRevoirFiche(g.id)).forEach(g=>GS.choix[g.id]=1);
  render();
}
function grSeanceCocher(id){if(GS.choix[id])delete GS.choix[id];else GS.choix[id]=1;render();}
function grSeanceDuree(m){GS.dur=m;S.settings.grDur=m;save();render();}
function grSeanceParler(){GS.parler=!GS.parler;S.settings.grParler=GS.parler;save();render();}

const ICO_COCHE='<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><path d="M5 12l5 5 9-10"/></svg>';
function grSeancePanneau(){
  const anim=GS.anim;GS.anim=false;
  const R=ordreProg().filter(g=>aRevoirFiche(g.id));
  const V=grFichesVues();
  /* En mode « choix », toutes les fiches déjà ouvertes, et celles qu’on
     a cochées d’avance même si elles ne le sont pas encore. */
  const liste=GS.mode==='revoir'?R:ordreProg().filter(g=>V.indexOf(g)>=0||GS.choix[g.id]);
  const N=grNotions(),n=grNbExos();
  const micro=peutEcouter();
  const resume=N.length
    ?`Environ ${n} exercices, ${N.length>1?pl2(N.length,'notion')+' mêlées':'une notion'}${GS.parler&&micro?', dont quelques-uns à dire':''}.`
    :(GS.mode==='revoir'?'Rien n’est à revoir pour l’instant : choisissez des notions.':'Cochez au moins une notion.');
  return `<button class="vb-veil" onclick="grSeanceFermer()" aria-label="Fermer"></button>
  <div class="vb-panel gr-sheet ${anim?'anim':''}" role="dialog" aria-label="Réglages de la séance">
    <div class="vb-grab"></div>
    <div class="vb-phead"><b>Réviser ma grammaire</b></div>
    <div class="vb-fsec"><h4>Quelles notions</h4>
      <div class="gr-seg gr-seg-s" role="tablist">${[['revoir','Tout ce qui est à revoir'],['choix','Choisir']].map(([k,l])=>
        `<button role="tab" aria-selected="${GS.mode===k}" class="${GS.mode===k?'on':''}" onclick="grSeanceMode('${k}')">${l}</button>`).join('')}</div>
      <div class="gr-chks">${liste.length?liste.map(g=>{
        const on=GS.mode==='revoir'||GS.choix[g.id];
        return `<button class="gr-chk ${on?'on':''}" ${GS.mode==='revoir'?'disabled':''} role="checkbox" aria-checked="${!!on}" onclick="grSeanceCocher('${g.id}')">
          <span class="bx">${ICO_COCHE}</span><span class="t">${esc(g.title)}</span>${gEtiquette(g)}</button>`;}).join('')
        :`<p class="sm">${GS.mode==='revoir'?'Aucune fiche à revoir aujourd’hui.':'Aucune fiche découverte pour l’instant.'}</p>`}</div>
    </div>
    <div class="vb-fsec"><h4>Combien de temps</h4>
      <div class="gr-durs">${[5,10,15,20].map(m=>`<button class="${GS.dur===m?'on':''}" aria-pressed="${GS.dur===m}" onclick="grSeanceDuree(${m})">${m}<small>min</small></button>`).join('')}</div>
    </div>
    <div class="vb-fsec"><h4>L’oral</h4>
      <button class="gr-sw" onclick="grSeanceParler()" role="switch" aria-checked="${GS.parler}" ${micro?'':'disabled'}>
        <span><b>Je peux parler</b><small>${micro?'Ajoute les exercices où l’on dit la phrase au micro.':'Ce navigateur ne propose pas le micro. Essayez avec Chrome.'}</small></span>
        <span class="gr-tog ${GS.parler&&micro?'on':''}"><i></i></span></button>
    </div>
    <div class="gr-sum">${resume}</div>
    <div class="vb-fbar"><button class="vb-clear" onclick="grSeanceFermer()">Annuler</button>
      <button class="btn" ${N.length?'':'disabled'} onclick="grSeanceLancer()">Commencer</button></div>
  </div>`;
}

/* ---- Composer la séance ----
   Chaque fiche fournit sa file : une session habituelle de douze
   exercices, plus une dictée et, si l’on parle, un « Dire ». Les files
   sont mêlées à tour de rôle jusqu’au nombre voulu. Le réemploi (écrire
   sa propre phrase, plus long) ne vient que dans une séance d’une seule
   fiche. */
function fileFiche(g,parler,seule){
  const q=buildSession(g).filter(x=>seule||x.t!=='reu');
  const b=shuffle(g.banque||[]);
  if(b[0])q.push({t:'dic',s:b[0]});
  if(parler&&b[1])q.push({t:'dire',s:b[1]});
  const D=shuffle(paireItems(g.id));
  if(D[0])q.push(D[0]);
  if(iaPrete()&&b[2])q.push({t:'tia',s:b[2]});
  return shuffle(q).map(x=>Object.assign(x,{g:g.id}));
}
function composerSeance(ids,n,parler){
  const F=ids.map(gById).filter(Boolean);
  if(!F.length)return [];
  const files=F.map(g=>fileFiche(g,parler,F.length===1));
  const out=[];let k=0,garde=0;
  while(out.length<n&&garde<n*20){
    garde++;
    const i=k%F.length;k++;
    if(!files[i].length)files[i]=fileFiche(F[i],parler,F.length===1);
    out.push(files[i].shift());
  }
  /* Au moins une dictée, et un « Dire » quand on peut parler. */
  const garantir=(t,pos)=>{
    if(out.length<4||out.some(x=>x.t===t))return;
    const k=Math.min(pos,out.length-1),g=gById(out[k].g),b=shuffle(g.banque||[]);
    if(b[0])out[k]={t:t,s:b[0],g:g.id};
  };
  garantir('dic',2);
  if(parler)garantir('dire',Math.floor(out.length/2));
  /* S’il le faut, les « Dire » sont répartis entre les autres exercices,
     dans l’ordre : jamais en tête, jamais deux de suite. */
  const mal=out.length&&(out[0].t==='dire'||out.some((x,m)=>m>0&&x.t==='dire'&&out[m-1].t==='dire'));
  if(mal){
    const D=out.filter(x=>x.t==='dire'),A=out.filter(x=>x.t!=='dire');
    if(D.length<=A.length){
      out.length=0;let mis=0;
      A.forEach((x,m)=>{out.push(x);if(Math.floor((m+1)*D.length/A.length)>mis)out.push(D[mis++]);});
    }
  }
  return out;
}
function grSeanceLancer(){
  const N=grNotions();if(!N.length)return;
  const parler=GS.parler&&peutEcouter();
  const q=composerSeance(N.map(g=>g.id),grNbExos(),parler);
  GS.ouvert=false;
  stopSpeech();
  go('exos',{g:N[0].id,q:q,i:0,res:[],pose:[],rep:null,seance:{ids:N.map(g=>g.id),dur:GS.dur,parler:parler},from:ctx.from});
}

/* ---- Dictée : on entend la phrase, on remet les étiquettes en ordre ---- */
function exDic(q){
  const hz=segHz(q.s.seg);
  return `<div class="gr-dic">
    <button class="btn pale gr-ecoute" onclick="speak(${esc(JSON.stringify(hz))})">${ICO_EAR}Écouter la phrase</button>
  </div>
  ${assemblage(segMots(q.s.seg),q.s.seg,'Écoutez, puis remettez les mots dans l’ordre.')}
  ${ctx.res[ctx.i]!=null?`<p class="sm mt">${esc(q.s.fr)}</p>`:''}`;
}

/* ---- Dire : on lit le sens, on dit la phrase ---- */
let GD={i:-1,etat:'',res:null,err:'',vu:false};
function exDire(q){
  if(GD.i!==ctx.i)GD={i:ctx.i,etat:'',res:null,err:'',vu:false};
  const hz=segHz(q.s.seg),py=segPy(q.s.seg);
  const fait=ctx.res[ctx.i]!=null;
  const on=GD.etat==='ecoute';
  let retour='';
  if(GD.etat==='err')retour=`<div class="dire-res v-err" aria-live="polite"><p>${esc(ecouteErreur(GD.err))}</p></div>`;
  if(GD.etat==='fini'&&GD.res){
    const r=GD.res;
    if(r.v==='ok'||r.v==='son')retour=`<div class="dire-res v-ok" aria-live="polite"><p>${r.v==='ok'?'Compris tel quel !':'Compris : même son, c’est bon.'}</p></div>`;
    else{const dz=diffZh(r.hz,hz);
      retour=`<div class="dire-res v-${r.v}" aria-live="polite"><div class="dire-l">Chrome a entendu</div><div class="dire-h diff">${dz.you||'—'}</div>
        <div class="dire-l">Attendu</div><div class="dire-h diff">${dz.exp}</div>
        <p>${r.v==='ton'?'Les syllabes y sont, mais un ton au moins diffère.':'Ce n’est pas encore la phrase attendue.'} Écoutez le modèle, puis réessayez.</p></div>`;}
  }
  return `<p>Dites cette phrase en chinois.</p>
  <div class="gr-dire-fr">${esc(q.s.fr)}${badgeReg(q.s.reg)}</div>
  ${GD.vu||fait?`<div class="gex"><div class="hz">${esc(hz)}</div><div class="py">${pinyin(py)}</div></div>`
    :`<button class="btn pale sm" onclick="GD.vu=true;render()">Voir la phrase en chinois</button>`}
  ${!fait?`<div class="dire-sess"><button class="btn sm dire${on?' ecoute':''}" onclick="grDireGo()" aria-pressed="${on}">${micIcoG()}${on?'J’écoute…':'Dire'}</button>
    <button class="btn pale sm" onclick="speak(${esc(JSON.stringify(hz))})">Écouter le modèle</button></div>`:''}
  ${on?`<div class="dire-res v-ecoute" aria-live="polite"><p>Parlez maintenant. Touchez « J’écoute… » pour arrêter.</p></div>`:retour}
  ${!fait&&(GD.etat==='fini'||GD.etat==='err')?`<button class="btn pale mt" onclick="grDirePasser()">Je passe</button>`:''}
  ${fait?boutonSuite():''}
  ${!S.settings.direVu&&GD.etat==='fini'?(S.settings.direVu=true,save(),`<p class="dire-note">Le son passe par Google pour être transcrit. L’appli ne garde ni le son ni le résultat.</p>`):''}`;
}
function micIcoG(){return `<svg viewBox="0 0 24 24" class="ico" aria-hidden="true"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3"/></svg>`;}
function grDireGo(){
  const q=ctx.q[ctx.i];if(!q||q.t!=='dire')return;
  if(GD.etat==='ecoute'){ecouteStop();return;}
  const i=ctx.i,hz=segHz(q.s.seg),py=segPy(q.s.seg);
  GD.etat='ecoute';GD.res=null;GD.err='';render();
  ecouterMoi({duree:12000,
    onresult:alts=>{if(GD.i!==i||ctx.i!==i)return;
      GD.res=jugeOral({hz:hz,py:py},alts);GD.etat='fini';
      if(GD.res.v==='ok'||GD.res.v==='son'){GD.vu=true;noter(true);}else render();},
    onerror:code=>{if(GD.i!==i||ctx.i!==i)return;GD.err=code;GD.etat='err';render();}});
}
/* Passer sans être compris : l’exercice compte comme raté, sans plus. */
function grDirePasser(){GD.vu=true;ecouteAnnule();noter(false);}

/* ---- Fin de séance ---- */
function vFinSeance(){
  const Z=ctx.seance,Q=ctx.q;
  const ecrits=Q.map((q,k)=>({q,k})).filter(x=>x.q.t!=='dire');
  const oraux=Q.map((q,k)=>({q,k})).filter(x=>x.q.t==='dire');
  const notes=ecrits.filter(x=>ctx.res[x.k]!==-1);
  const ok=notes.filter(x=>ctx.res[x.k]===1).length,n=notes.length;
  const okO=oraux.filter(x=>ctx.res[x.k]===1).length;
  const pct=n?Math.round(ok/n*100):0;
  /* Chaque fiche est notée sur ses propres exercices écrits (deux au
     moins, sinon elle garde son échéance). */
  const parFiche=Z.ids.map(id=>{
    const L=notes.filter(x=>x.q.g===id);
    const k=L.filter(x=>ctx.res[x.k]===1).length;
    return {g:gById(id),n:L.length,k:k,p:L.length?Math.round(k/L.length*100):0};
  });
  if(!ctx.note){
    ctx.note=1;
    parFiche.forEach(f=>{
      if(f.n<2)return;
      const r=gRec(f.g.id);r.essais++;r.best=Math.max(r.best,f.p);r.vu=1;
      grade(f.g.id,f.p>=75?2:0);
    });
    touchStreak();save();
  }
  const bien=pct>=75;
  const rates=parFiche.filter(f=>f.n>=2&&f.p<75);
  return `${header('Séance terminée',pl2(Z.ids.length,'notion'))}
  <div class="box vb-fin">
    <div class="score"><div class="n">${ok}<small> sur ${n}</small></div><div class="lbl">du premier coup</div></div>
    <div class="u-mv44 bar"><i class="${bien?'ok':pct>=50?'mi':'no'}" style="width:${pct}%"></i></div>
    ${oraux.length?`<p class="sm mt">À l’oral : ${okO} sur ${oraux.length} compris.</p>`:''}
  </div>
  ${coach(bien?'saut':'encourage',bien?'Belle séance ! Ce qui tient revient de moins en moins souvent.'
    :(rates.length?'Les notions fragiles reviendront bientôt, jusqu’à ce qu’elles tiennent.':'On continue : ça s’installe.'))}
  ${rates.length?`<h2 class="sec">À retravailler</h2><div class="gr-path gr-fin">${rates.map(f=>{const e=etatFiche(f.g.id);
    return `<button class="gr-st" onclick="ouvrir('${f.g.id}')">${gAnneau(ETATS[e].f,GCOUL[e],f.p+' %')}
      <span class="tx"><b>${esc(f.g.title)}</b><small>${f.k} sur ${f.n}${gEtiquette(f.g)}</small></span></button>`;}).join('')}</div>`:''}
  <button class="btn mt" onclick="grSeanceRelancer()">Nouvelle séance</button>
  <button class="btn pale mt" onclick="tab('home')">Retour à la grammaire</button>`;
}
function grSeanceRelancer(){
  const Z=ctx.seance;
  view='home';ctx={};stack=[];
  grSeance(GS.mode==='choix'?Z.ids:null);
}

/* =====================================================================
   6. LOT 4 — choisir entre deux structures, traduction corrigée par
   l’IA, et l’ordre français → l’ordre chinois.
   Données : data-gram-plus.js (GRAM_PAIRES, GRAM_ORDRE).
   ===================================================================== */

/* ---- De l’ordre français à l’ordre chinois ----
   Les morceaux arrivent dans l’ordre français, en français ; puis ils
   glissent à leur place chinoise et deviennent du chinois. Le pinyin de
   chaque morceau est découpé dans celui de l’exemple. */
function ordreDe(e){
  const O=(typeof GRAM_ORDRE!=='undefined'&&GRAM_ORDRE[e.hz])||null;
  if(!O)return null;
  const han=hanChars(e.hz).join('');
  const zh=O.slice().sort((x,y)=>x[2]-y[2]);
  if(zh.map(x=>x[1].replace(/…/g,'')).join('')!==han)return null;
  const sy=sylls(e.py);
  if(sy.length!==han.length)return null;
  let k=0;const py={};
  zh.forEach(x=>{const n=hanChars(x[1]).length;py[x[2]]=sy.slice(k,k+n).join(' ');k+=n;});
  return O.map((x,i)=>({fr:x[0],h:x[1],p:py[x[2]],a:i,b:x[2]}));
}
function animOrdre(st,cles){
  const e=(st.ex||[]).find(x=>ordreDe(x));
  if(!e)return '';
  const T=ordreDe(e);
  return `<div class="gr-stage gr-ordre" data-anim="ordre">
    <span class="cap">De l’ordre français à l’ordre chinois</span>
    <div class="gr-morph ordre">${T.map(t=>`<span class="gr-tk${estCle({h:t.h},cles)?' key':''}" data-a="${t.a}" data-b="${t.b}">
      <span class="o-fr">${esc(t.fr)}</span><span class="o-zh"><span class="h">${esc(t.h)}</span><span class="p">${pinyin(t.p)}</span></span></span>`).join('')}</div>
    <div class="say"><span class="sa">${esc(e.fr)}</span><span class="sb">${esc(e.hz)}</span></div>
    <button class="gr-replay" onclick="grRejouer(this)">${ICO_REJOUER}Rejouer</button>
  </div>`;
}

/* ---- Choisir entre deux structures ---- */
function paireItems(gid){
  if(typeof GRAM_PAIRES==='undefined')return [];
  const out=[];
  GRAM_PAIRES.forEach(P=>{
    [[P.a,P.b],[P.b,P.a]].forEach(([x,y])=>{
      if(x.g!==gid&&y.g!==gid)return;
      const g=gById(x.g);if(!g||!gById(y.g))return;
      (g.banque||[]).forEach(s=>{
        const c=s.seg[s.cle];
        if(!c||c.h!==x.t||(P.exclu||[]).indexOf(s.fr)>=0)return;
        out.push({t:'duo',s:s,bon:x.t,autre:y.t,gb:x.g,ga:y.g});
      });
    });
  });
  return out;
}
function exDuo(q){
  const fait=ctx.res[ctx.i]!=null;
  if(!ctx.duo||ctx.duo.i!==ctx.i)ctx.duo={i:ctx.i,o:shuffle([q.bon,q.autre])};
  const s=q.s;
  const trou=`<span class="gr-trou">${fait?esc(q.bon):'？'}</span>`;
  return `<p>Quel mot convient ?</p>
  <div class="gr-dire-fr">${esc(s.fr)}${badgeReg(s.reg)}</div>
  <div class="gex"><div class="hz">${s.seg.map((t,k)=>k===s.cle?trou:esc(t.h)).join('')}</div>
    ${fait?`<div class="py">${pinyin(segPy(s.seg))}</div>`:''}</div>
  <div class="opts gr-duo">${ctx.duo.o.map(o=>{
    let cl='';
    if(fait)cl=o===q.bon?'ok':(o===ctx.rep?'no':'');
    return `<button class="opt han ${cl}" ${fait?'disabled':''} onclick="repDuo('${jq(o)}')">${esc(o)}</button>`;}).join('')}</div>
  ${fait?`<div class="verdict ${ctx.res[ctx.i]?'ok':'no'}">${ctx.res[ctx.i]?'Exact.':'Ici, c’est '+esc(q.bon)+'.'}
    <p class="sm mt">${q.ga===q.gb?`Fiche\u202F: ${esc(gById(q.gb).title)}`
      :`<b>${esc(q.bon)}</b>\u202F: ${esc(gById(q.gb).title)}<br><b>${esc(q.autre)}</b>\u202F: ${esc(gById(q.ga).title)}`}</p></div>${boutonSuite()}`:''}`;
}
function repDuo(o){const q=ctx.q[ctx.i];ctx.rep=o;noter(o===q.bon);}

/* ---- Traduction libre corrigée par l’IA ----
   Seulement si une clé d’IA est réglée. La correction juge le sens, la
   langue et l’emploi de la structure de la fiche ; la phrase de la
   banque est donnée comme une traduction possible parmi d’autres.
   Le pinyin affiché est toujours celui de la fiche, jamais celui de
   l’IA : une erreur de ton mémorisée coûte trop cher. */
function iaPrete(){return S.settings.provider!=='none'&&!!(S.settings.apikey||'').trim();}
const TIA_SCHEMA={type:'object',properties:{
  juste:{type:'boolean'},structure:{type:'boolean'},
  corrige:{type:'string'},remarque:{type:'string'}},
  required:['juste','structure','corrige','remarque']};
function tiaSys(){return 'Tu es professeur de chinois mandarin pour une apprenante francophone. Tu corriges avec exactitude et bienveillance, en français, sans jamais inventer de règle.';}
function tiaPrompt(q,txt){
  const g=gById(q.g);
  return `Niveau de l’apprenante : HSK ${S.settings.level}.
Notion travaillée : « ${g.title} ».
Phrase française à traduire : « ${q.s.fr} »
Une traduction possible (il peut y en avoir d’autres, tout aussi justes) : ${segHz(q.s.seg)}
Traduction de l’apprenante : ${txt}

Réponds par un objet JSON :
- juste : true si sa phrase est du chinois correct et naturel et rend le sens de la phrase française (une autre formulation correcte est juste) ;
- structure : true si elle emploie la notion travaillée ;
- corrige : sa phrase corrigée en caractères chinois (identique si elle est juste), sans pinyin ;
- remarque : une ou deux phrases en français, l’erreur principale et la règle, ou ce qui est réussi. Pas de pinyin.`;
}
function exTia(q){
  const fait=ctx.res[ctx.i]!=null;
  const T=ctx.tia&&ctx.tia.i===ctx.i?ctx.tia:(ctx.tia={i:ctx.i,etat:'',r:null,err:'',txt:''});
  let retour='';
  if(T.etat==='attente')retour=`<p class="sm mt" aria-live="polite">Correction en cours…</p>`;
  if(T.etat==='err')retour=`<div class="verdict no" aria-live="polite">La correction n’a pas abouti (${esc(T.err)}).</div>
    <button class="btn pale mt" onclick="tiaPasser()">Je passe</button>`;
  if(T.r){
    const r=T.r;
    retour=`<div class="verdict ${r.juste&&r.structure?'ok':'no'}" aria-live="polite">
      ${r.juste?(r.structure?'Juste, et la structure y est.':'Juste, mais sans la structure travaillée.'):'Pas encore.'}
      ${!r.juste&&r.corrige?`<div class="hz mt">${esc(r.corrige)}</div>`:''}
      <p class="sm mt">${esc(r.remarque)}</p></div>
    <div class="gex"><div class="note">Une traduction possible</div><div class="hz">${esc(segHz(q.s.seg))}</div><div class="py">${pinyin(segPy(q.s.seg))}</div></div>`;
  }
  return `<p>Traduisez en chinois, avec la structure de la fiche.</p>
  <div class="gr-dire-fr">${esc(q.s.fr)}</div>
  <textarea class="gta" id="tia" ${fait||T.etat==='attente'?'disabled':''} placeholder="Écrivez en caractères…">${esc(T.txt)}</textarea>
  ${!fait&&T.etat!=='attente'?`<button class="btn mt" onclick="tiaCorriger()">Faire corriger</button>`:''}
  ${retour}
  ${fait?boutonSuite():''}`;
}
async function tiaCorriger(){
  const el=document.getElementById('tia'),txt=(el&&el.value||'').trim();
  if(!txt)return toast('Écrivez d’abord votre phrase.');
  const i=ctx.i,q=ctx.q[i],T=ctx.tia;
  T.txt=txt;T.etat='attente';T.err='';render();
  try{
    const r=await askJSON(tiaSys(),tiaPrompt(q,txt),TIA_SCHEMA,.2,'medium');
    if(ctx.i!==i||ctx.tia!==T)return;
    T.r={juste:!!r.juste,structure:!!r.structure,corrige:String(r.corrige||''),remarque:String(r.remarque||'')};
    T.etat='fini';
    noter(T.r.juste&&T.r.structure);
  }catch(e){
    if(ctx.i!==i||ctx.tia!==T)return;
    T.etat='err';T.err=String(e&&e.message||e).slice(0,120);render();
  }
}
/* Sans correction, l’exercice ne compte pas. */
function tiaPasser(){ctx.res[ctx.i]=-1;render();}

/* --- Bilan de session : c’est lui qui note la fiche --- */
function vBilanExos(g){
  const n=ctx.q.length, ok=ctx.res.filter(x=>x===1).length;
  const pct=Math.round(ok/n*100);
  const reussi=pct>=75;
  if(!ctx.note){
    ctx.note=1;
    const r=gRec(g.id); r.essais++; r.best=Math.max(r.best,pct); r.vu=1;
    grade(g.id,reussi?2:0);
    save();
  }
  return `${header('Bilan',g.title)}
  <div class="score"><b>${pct} %</b><span>${ok} sur ${n}</span></div>
  <div class="verdict ${reussi?'ok':'no'}">
    ${reussi?`Fiche validée. Elle reviendra le moment venu, pour vérifier qu’elle tient.`
            :'Sous 75\u00A0%\u202F: la fiche reviendra bientôt, avec la pastille «\u00A0À revoir\u00A0».'}
  </div>
  <button class="btn" onclick="lancerExos('${g.id}')">Refaire, avec d’autres phrases</button>
  <button class="btn pale mt" onclick="go('fiche',{g:'${g.id}'})">Retourner à la fiche</button>
  <button class="btn pale mt" onclick="tab('home')">Revenir à l’accueil</button>`;
}
