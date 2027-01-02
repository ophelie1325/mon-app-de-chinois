/* =====================================================================
   page-histoire.js — Histoire et société.
   Trois vues : l’entrée (frise des époques, familles de Société), le
   plan d’un module, la lecture. Les textes et les figures viennent de
   histoire/<id>.js, chargé à la demande ; le catalogue, de
   data-histoire.js. Maquette validée le 23 décembre 2026 :
   claude/histoire/maquette-histoire-societe.md (projet).
   ===================================================================== */
const HS_DEFS=`<svg width="0" height="0" aria-hidden="true" style="position: absolute"><defs><linearGradient id="hs-g-bronze" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#587F6E"/><stop offset="0.50" stop-color="#3B6152"/><stop offset="1.00" stop-color="#2F5145"/></linearGradient><linearGradient id="hs-g-laque" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#352320"/><stop offset="0.50" stop-color="#1D1311"/><stop offset="1.00" stop-color="#120B0A"/></linearGradient><linearGradient id="hs-g-celadon" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#C9DED0"/><stop offset="0.50" stop-color="#B0CBBA"/><stop offset="1.00" stop-color="#9BBBA8"/></linearGradient><linearGradient id="hs-g-soie" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#EFC657"/><stop offset="0.50" stop-color="#DDAA32"/><stop offset="1.00" stop-color="#C8921F"/></linearGradient><linearGradient id="hs-g-papier" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#F1E8D5"/><stop offset="0.50" stop-color="#E6DAC0"/><stop offset="1.00" stop-color="#D8C8A8"/></linearGradient><linearGradient id="hs-g-verre" x1="0" y1="0" x2=".55" y2="1"><stop offset="0.00" stop-color="#28527A"/><stop offset="0.50" stop-color="#17344F"/><stop offset="1.00" stop-color="#0F2438"/></linearGradient><radialGradient id="hs-lustre" cx=".18" cy="0" r=".9"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".34"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient><pattern id="hs-m-bronze" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M3 26V3H25V21H8V8H20V16H13V12H16" fill="none" stroke="#21392F" stroke-width="1.8" opacity=".55"/><path d="M2 25V2H24V20H7V7H19V15H12V11H15" fill="none" stroke="#D3BD78" stroke-width="1.4" opacity=".7"/></pattern><pattern id="hs-m-laque" width="52" height="30" patternUnits="userSpaceOnUse"><path d="M0 22c9 0 12-16 24-16 8 0 11 10 4 12-5 1-6-6-1-6M26 22c9 0 12-16 24-16M52 22c-7 0-10-2-12-6" fill="none" stroke="#D8493A" stroke-width="2" stroke-linecap="round" opacity=".9"/><path d="M4 27c6-1 10-3 14-7M33 27c5-1 8-3 11-6" fill="none" stroke="#D9A83E" stroke-width="1" opacity=".75"/></pattern><pattern id="hs-m-celadon" width="70" height="56" patternUnits="userSpaceOnUse"><path d="M0 12L22 20L34 0M22 20L18 42L0 48M18 42L40 56M22 20L48 26L70 12M48 26L54 44L40 56M54 44L70 48M48 26L52 0" fill="none" stroke="#3F6A58" stroke-width="1.1" opacity=".55"/><path d="M22 20L30 34L18 42M48 26L58 18M54 44L62 36M34 0L40 12L48 26" fill="none" stroke="#6E5A34" stroke-width=".6" opacity=".5"/></pattern><pattern id="hs-m-soie" width="44" height="44" patternUnits="userSpaceOnUse"><path d="M22 0L44 22L22 44L0 22Z" fill="none" stroke="#8A5A06" stroke-width="1" opacity=".5"/><path d="M22 4L40 22L22 40L4 22Z" fill="none" stroke="#FFF0BE" stroke-width=".8" opacity=".6"/><g fill="#8A5A06" opacity=".5"><path d="M22 13c4 3 4 6 0 9c-4-3-4-6 0-9M22 31c4-3 4-6 0-9c-4 3-4 6 0 9M13 22c3-4 6-4 9 0c-3 4-6 4-9 0M31 22c-3-4-6-4-9 0c3 4 6 4 9 0"/></g><circle cx="22" cy="22" r="2" fill="#FFF0BE"/></pattern><pattern id="hs-m-papier" width="96" height="40" patternUnits="userSpaceOnUse"><g fill="#4A3E2D" opacity=".3"><rect x="6" y="6" width="38" height="2"/><rect x="6" y="12" width="34" height="2"/><rect x="6" y="18" width="38" height="2"/><rect x="6" y="24" width="22" height="2"/><rect x="54" y="6" width="36" height="15"/><rect x="54" y="26" width="36" height="2"/><rect x="54" y="32" width="28" height="2"/><rect x="6" y="32" width="38" height="2"/></g><path d="M49 2V38" stroke="#4A3E2D" stroke-width=".8" opacity=".35"/></pattern><pattern id="hs-m-verre" width="44" height="60" patternUnits="userSpaceOnUse"><path d="M0 60V22H12V60M14 60V8H28V60M31 60V30H42V60" fill="#0B1C2D" fill-opacity=".45" stroke="#86B8DE" stroke-width=".8" stroke-opacity=".5"/><g fill="#FFD98A"><rect x="17" y="13" width="3" height="4" opacity=".9"/><rect x="22" y="21" width="3" height="4" opacity=".6"/><rect x="17" y="29" width="3" height="4" opacity=".8"/><rect x="3" y="28" width="3" height="4" opacity=".7"/><rect x="34" y="36" width="3" height="4" opacity=".9"/><rect x="22" y="40" width="3" height="4" opacity=".7"/><rect x="7" y="43" width="3" height="4" opacity=".5"/></g></pattern><linearGradient id="hs-etoffe" x1="0" y1="0" x2="1" y2=".22"><stop offset="0" stop-color="#A81E17"/><stop offset=".12" stop-color="#C5281F"/><stop offset=".24" stop-color="#98170F"/><stop offset=".38" stop-color="#BE251C"/><stop offset=".5" stop-color="#C92E23"/><stop offset=".62" stop-color="#90150E"/><stop offset=".76" stop-color="#B7221A"/><stop offset=".88" stop-color="#8A130D"/><stop offset="1" stop-color="#A51C15"/></linearGradient><linearGradient id="hs-ombre-bas" x1="0" y1="0" x2="0" y2="1"><stop offset=".3" stop-color="#4A0805" stop-opacity="0"/><stop offset="1" stop-color="#4A0805" stop-opacity=".62"/></linearGradient><linearGradient id="hs-or" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#FFEBA6"/><stop offset=".5" stop-color="#F1C24B"/><stop offset="1" stop-color="#C98E1E"/></linearGradient><pattern id="hs-trame" width="3" height="3" patternUnits="userSpaceOnUse"><path d="M0 0H3M0 0V3" stroke="#FFFFFF" stroke-width=".5" opacity=".1"/></pattern><pattern id="hs-ecailles" width="22" height="12" patternUnits="userSpaceOnUse"><path d="M0 12a11 11 0 0 1 22 0M4 12a7 7 0 0 1 14 0" fill="none" stroke="#F0D08A" stroke-width="1.2" opacity=".6"/></pattern><filter id="hs-pli" x="-4%" y="-6%" width="108%" height="112%"><feTurbulence type="fractalNoise" baseFrequency=".012 .02" numOctaves="1" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="11" xChannelSelector="R" yChannelSelector="G"/></filter><symbol id="hs-etoile" viewBox="-10.5 -10.5 21 21"><path d="M0-10L2.245-3.09L9.511-3.09L3.633 1.18L5.878 8.09L0 3.82L-5.878 8.09L-3.633 1.18L-9.511-3.09L-2.245-3.09Z"/></symbol><symbol id="hs-brodee" viewBox="-12 -12 24 24"><path d="M0-10L2.245-3.09L9.511-3.09L3.633 1.18L5.878 8.09L0 3.82L-5.878 8.09L-3.633 1.18L-9.511-3.09L-2.245-3.09Z" transform="translate(.7 1.1)" fill="#4A0805" opacity=".45"/><path d="M0-10L2.245-3.09L9.511-3.09L3.633 1.18L5.878 8.09L0 3.82L-5.878 8.09L-3.633 1.18L-9.511-3.09L-2.245-3.09Z" fill="url(#hs-or)" stroke="#8A5A06" stroke-width=".35"/><path d="M0 0V-10M0 0L9.511-3.09M0 0L5.878 8.09M0 0L-5.878 8.09M0 0L-9.511-3.09" stroke="#FFF6D6" stroke-width=".55" opacity=".75"/><path d="M0 0L2.245-3.09M0 0L3.633 1.18M0 0V3.82M0 0L-3.633 1.18M0 0L-2.245-3.09" stroke="#8A5A06" stroke-width=".5" opacity=".55"/></symbol></defs></svg>`;
const HS_TAB=!!(window.matchMedia&&matchMedia('(min-width:900px)').matches);
/* ep et fa : l’époque et la famille dépliées ; -1, tout est replié (choix d’Ophélie, 25 déc.). */
const HSUI={onglet:'h',ep:-1,fa:-1,sel:'',selS:''};

/* ---- Décor ---- */
function hsMat(m){return m==='etoffe'?HS_ETOFFE:`<svg class="hs-fond" aria-hidden="true"><rect width="100%" height="100%" fill="url(#hs-g-${m})"/><rect width="100%" height="100%" fill="url(#hs-m-${m})"/><rect width="100%" height="100%" fill="url(#hs-lustre)"/></svg>`;}
function hsDrapeau(w,h,s){
  const E=[[62,64,82,0],[123,26,26,23],[148,51,26,46],[148,86,26,70],[123,110,26,21]];
  return `<svg class="hs-fond" viewBox="0 0 ${w} ${h}" preserveAspectRatio="xMinYMid slice" aria-hidden="true"><g filter="url(#hs-pli)"><rect x="-20" y="-20" width="${w+40}" height="${h+40}" fill="url(#hs-etoffe)"/>${
    E.map(e=>`<use href="#hs-brodee" x="${-e[2]*s/2}" y="${-e[2]*s/2}" width="${e[2]*s}" height="${e[2]*s}" transform="translate(${e[0]*s} ${e[1]*s}) rotate(${e[3]})"/>`).join('')
  }</g><rect width="${w}" height="${h}" fill="url(#hs-trame)"/><rect width="${w}" height="${h}" fill="url(#hs-ombre-bas)"/><rect y="${h-12}" width="${w}" height="12" fill="url(#hs-ecailles)"/></svg>`;
}
const HS_ETOFFE='<svg class="hs-fond" aria-hidden="true"><rect width="100%" height="100%" fill="url(#hs-etoffe)"/><rect width="100%" height="100%" fill="url(#hs-trame)"/></svg>';

/* ---- Catalogue et progression ---- */
const HC=()=>window.HISTOIRE||{epoques:[],familles:[],prets:{}};
function hsPret(id){return HC().prets[id]||null;}
function hsEcrans(id){const p=hsPret(id);return p?[].concat(...p.parties.map(x=>x.ecrans)):[];}
function hsProg(id){
  const h=S.hist&&S.hist[id];
  return h&&typeof h==='object'?{i:Math.max(0,Number(h.i)||0),lus:h.lus&&typeof h.lus==='object'?h.lus:{},fini:Number(h.fini)||0}:{i:0,lus:{},fini:0};
}
function hsEtat(id){
  if(!hsPret(id))return 'bientot';
  const h=hsProg(id);
  return h.fini?'lu':(h.i||Object.keys(h.lus).length)?'cours':'lire';
}
const HS_ETAT={bientot:'Bientôt',lire:'À lire',cours:'En cours',lu:'Lu'};
function hsNote(id,f){
  if(!S.hist||typeof S.hist!=='object')S.hist={};
  const h=hsProg(id);f(h);S.hist[id]=h;save();
}
/* Le module proposé en haut : celui qui est commencé, sinon le premier
   qui n’est pas lu, sinon le premier. */
function hsCourant(){
  const L=[].concat(...HC().epoques.map(e=>e.mods.map(m=>m[0]))).filter(hsPret);
  return L.find(i=>hsEtat(i)==='cours')||L.find(i=>hsEtat(i)==='lire')||L[0]||'';
}
function hsEpoque(id){return HC().epoques.findIndex(e=>e.mods.some(m=>m[0]===id));}
function hsMatiere(id){const k=hsEpoque(id);return k<0?'etoffe':HC().epoques[k].m;}
function hsFamille(id){return HC().familles.find(f=>f.mods.some(m=>m[0]===id));}
function hsInfos(id){const k=hsEpoque(id);return k<0?null:HC().epoques[k].mods.find(m=>m[0]===id);}
/* Société, sur tablette : le module choisi, sinon le premier qui est prêt. */
function hsSelS(){return HSUI.selS&&hsPret(HSUI.selS)?HSUI.selS:([].concat(...HC().familles.map(f=>f.mods.map(m=>m[0]))).find(hsPret)||'');}

/* ---- L’entrée ---- */
function hsTete(){
  return `<header class="hs-tete"><button class="hs-rond" aria-label="Retour à l’accueil" onclick="nav('home')">${ico('back')}</button>
    <h1><span class="ink">Histoire et société${encre()}</span></h1><span class="hs-xw" aria-hidden="true">${HSUI.onglet==='h'?'史':'国'}</span></header>
  <div class="hs-ong"><button aria-pressed="${HSUI.onglet==='h'}" onclick="hsOnglet('h')">Histoire</button><button class="s" aria-pressed="${HSUI.onglet==='s'}" onclick="hsOnglet('s')">Société</button></div>`;
}
function hsOnglet(o){HSUI.onglet=o;render();}
function hsReprendre(){
  const id=hsCourant();if(!id)return '';
  const e=hsEtat(id),L=hsEcrans(id),i=Math.min(hsProg(id).i,L.length-1),m=hsMatiere(id);
  return `<section class="hs-rep hs-t-${m}">${hsMat(m)}<span class="hs-fil" lang="zh" aria-hidden="true" style="left:116px;top:-20px;font-size:170px">${hsPret(id).zh}</span>
    <div class="hs-rep-b">${banban('lit','hs-bb',1)}</div>
    <div class="hs-rep-t"><small>${esc(hsPret(id).titre)}</small><b>${esc(e==='cours'?L[i][1]:hsPret(id).sous)}</b>
    <button class="hs-go" onclick="hsLire('${id}',${e==='cours'?i:0})">${e==='cours'?'Reprendre':e==='lu'?'Relire':'Commencer'}</button></div></section>`;
}
function hsFrise(){
  const E=HC().epoques;
  return hsToile()+E.map((e,i)=>{const o=HSUI.ep===i;
    return `<section class="hs-ep hs-t-${e.m}"><button class="hs-ep-b" aria-expanded="${o}" onclick="hsEp(${i})">${hsMat(e.m)}<span class="hs-ep-z" lang="zh" aria-hidden="true">${e.z}</span><span class="hs-ep-t"><b>${esc(e.n)}</b><small>${esc(e.d)}</small></span></button>
    ${o?`<div class="hs-mods">${e.mods.map(m=>hsCarteMod(m)).join('')}</div>`:''}</section>`;}).join('');
}
function hsEp(i){HSUI.ep=HSUI.ep===i?-1:i;render();}
/* La peinture qui ouvre le rouleau du temps (page-frise.js). */
function hsToile(){
  const id=hsCourant(),im=[['ding',2,40,84,84,'sepia(.2) brightness(1.5)'],['sogdien-chameau',22,34,120,80,'sepia(.3) brightness(1.4)'],['cite-interdite-ming',52,14,74,112,'brightness(1.75)'],['shenzhen-2021',69,46,110,76,'sepia(.3) brightness(1.15)']],
    seg=[['encre',3,22,'−2000'],['or',27,19,'−221'],['encre',47.5,17,'581'],['rouge',66,16,'1368'],['encre',83.5,13.5,'1911']];
  return `<button class="hs-toile hs-soie" onclick="hsRouleau()" aria-label="Toute l’histoire : ouvrir la grande frise"><span class="hs-monts"></span>${im.map(x=>`<img src="img/histoire/frise/${x[0]}.webp?v=${BUILD}" alt="" style="left:${x[1]}%;top:${x[2]}px;width:${x[3]}px;height:${x[4]}px;filter:${x[5]}">`).join('')}${seg.map(x=>`<span class="enc ${x[0]}" style="left:${x[1]}%;width:${x[2]}%"></span><span class="dt" style="left:${x[1]}%">${x[3]}</span>`).join('')}<b class="hs-halo">Toute l’histoire</b>${id?`<em>${esc(hsPret(id).titre)}</em>`:''}</button>`;
}
function hsCarteMod(m){
  const s=hsEtat(m[0]),h=hsProg(m[0]);
  const sous=s==='cours'?'En cours\u00a0: '+(hsEcrans(m[0])[h.i]||['',''])[1]:HS_ETAT[s];
  const c=`<span class="hs-los" aria-hidden="true"></span><span class="tx"><small>${esc(m[2]||'')}</small><b>${esc(m[1])}</b>${s==='lu'?'':`<i>${esc(sous)}</i>`}</span>${s==='lu'?'<span class="hs-sceau" lang="zh" role="img" aria-label="Module lu">已学</span>':''}`;
  return s==='bientot'?`<div class="hs-mod bientot">${c}</div>`:`<button class="hs-mod ${s}${HS_TAB&&hsSel()===m[0]?' sel':''}" onclick="hsOuvre('${m[0]}')">${c}</button>`;
}
function hsSel(){return HSUI.sel&&hsPret(HSUI.sel)?HSUI.sel:hsCourant();}
function hsOuvre(id){if(HS_TAB){HSUI[hsEpoque(id)<0?'selS':'sel']=id;render();}else go('plan',{m:id});}
function hsSociete(){
  const libre=HC().familles.some(f=>f.mods.some(m=>hsPret(m[0])));
  return `<section class="hs-drap">${hsDrapeau(358,222,.86)}${banban('lanterne','hs-bb2',1)}<div><b>${libre?'Comprendre la société':'Les premiers modules arrivent'}</b></div></section>
  ${HC().familles.map((f,i)=>{const o=HSUI.fa===i;
    return `<section class="hs-fam${o?' on':''}"><button aria-expanded="${o}" onclick="HSUI.fa=${o?-1:i};render()">${o?HS_ETOFFE:''}<svg class="hs-et" aria-hidden="true"><use href="#hs-brodee" width="34" height="34"/></svg><b>${esc(f.n)}</b><span class="hs-fam-z" lang="zh" aria-hidden="true">${f.z}</span><svg class="hs-chev" viewBox="0 0 24 24" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg></button>
    ${o?`<div class="hs-fam-l">${f.mods.map(m=>{const s=hsEtat(m[0]);const c=`<svg class="hs-pe ${s}" aria-hidden="true"><use href="#hs-etoile" width="20" height="20"/></svg><b>${esc(m[1])}</b><small>${HS_ETAT[s]}</small>`;
      return s==='bientot'?`<div class="bientot">${c}</div>`:`<button onclick="hsOuvre('${m[0]}')">${c}</button>`;}).join('')}</div>`:''}</section>`;}).join('')}`;
}
function vHist(){
  document.body.classList.add('hs');document.body.classList.remove('hs-lit');
  const corps=HSUI.onglet==='h'?hsFrise():hsSociete();
  if(!HS_TAB)return hsTete()+`<div class="hs-col">${HSUI.onglet==='h'?hsReprendre():''}${hxAccueil()}${corps}</div>`;
  const id=HSUI.onglet==='h'?hsSel():hsSelS();
  return `<div class="hs-deux"><aside>${hsTete()}<div class="hs-col">${hxAccueil()}${corps}</div></aside><main>${id?hsDetail(id):`<div class="hs-det">${banban('lanterne','hs-bb3',1)}<h2>Société</h2><p>Ces modules sont en cours d’écriture.</p></div>`}</main></div>`;
}
function hsDetail(id){
  const p=hsPret(id),I=hsInfos(id),e=hsEtat(id),L=hsEcrans(id),i=Math.min(hsProg(id).i,L.length-1),m=hsMatiere(id);
  return `<div class="hs-det"><span class="hs-fil" lang="zh" aria-hidden="true" style="right:-8px;top:-16px;font-size:230px">${p.zh}</span>
    <div class="hs-det-h"><div class="hs-emb hs-t-${m}">${hsMat(m)}<span lang="zh">${p.zh}</span></div><div><small>${esc((HC().epoques[hsEpoque(id)]||hsFamille(id)).n)}</small><h2><span class="ink">${esc(p.titre)}${encre()}</span></h2><p>${esc(I?I[2]+'. ':'')}${esc(p.sous)}</p>
    <div class="hs-det-b"><button class="hs-b1" onclick="hsLire('${id}',${e==='cours'?i:0})">${e==='cours'?'Reprendre la lecture':e==='lu'?'Relire':'Commencer'}</button><button class="hs-b2" onclick="hsLire('${id}',${L.length})">Voir les sources</button></div></div></div>
    ${hsPlanListe(id)}${banban('lit','hs-bb3',1)}</div>`;
}

/* ---- Le plan ---- */
function hsPlanListe(id){
  const p=hsPret(id),h=hsProg(id);let n=0;
  const ici=hsEtat(id)==='cours'?h.i:-1,deb=p.parties.map(P=>{const d=n;n+=P.ecrans.length;return d;});
  if(ctx.o===undefined){ctx.o=Math.max(0,deb.reduce((a,d,k)=>d<=Math.max(0,ici)?k:a,0));}
  return `<div class="hs-parts">${p.parties.map((P,k)=>{const o=ctx.o===k;
    return `<section${o?' class="on"':''}><button aria-expanded="${o}" onclick="ctx.o=${o?-1:k};render()"><b>${esc(P.t)}</b><small>${P.min}\u00a0min</small></button>
    ${o?`<div>${P.ecrans.map((e,j)=>`<button class="${h.lus[e[0]]?'lu':''}${deb[k]+j===ici?' ici':''}" onclick="hsLire('${id}',${deb[k]+j})"><span class="hs-los" aria-hidden="true"></span><span>${esc(e[1])}</span></button>`).join('')}${hxPlan(id,k+1)}</div>`:''}</section>`;}).join('')}</div>${hxModule(id)}`;
}
function vHsPlan(){
  document.body.classList.add('hs');document.body.classList.remove('hs-lit');
  const id=ctx.m,p=hsPret(id);if(!p)return nothing('Ce module n’est pas encore prêt.');
  const I=hsInfos(id),e=hsEtat(id),m=hsMatiere(id),i=hsProg(id).i;
  return `<header class="hs-ptete hs-t-${m}">${hsMat(m)}<span class="hs-fil" lang="zh" aria-hidden="true" style="right:-20px;top:-26px;font-size:190px">${p.zh}</span>${banban('lit','hs-bb4',1)}
    <button class="hs-rond" aria-label="Retour à la liste des modules" onclick="back()">${ico('back')}</button>
    <div class="hs-pt"><h1>${esc(p.titre)}</h1><b>${esc(I?I[2]:'')}</b><b>${esc(p.sous)}</b></div></header>
    ${hsPlanListe(id)}
    <div class="hs-bas"><button class="hs-b1" onclick="hsLire('${id}',${e==='cours'?i:0})">${e==='cours'?'Reprendre la lecture':e==='lu'?'Relire':'Commencer'}</button></div>`;
}

/* ---- Chargement d’un module ---- */
function hsCharge(id){
  if((window.HISTMODS||{})[id])return Promise.resolve();
  return new Promise((ok,ko)=>{const s=document.createElement('script');s.src='histoire/'+id+'.js?v='+BUILD;
    s.onload=()=>ok();s.onerror=()=>{s.remove();ko(new Error('chargement'));};document.head.appendChild(s);});
}
/* La frise et les fiches : données d’abord, puis la page du rouleau à la demande. */
let HS_FRP=null;
function hsScript(src){return new Promise((ok,ko)=>{const s=document.createElement('script');s.src=src+'?v='+BUILD;s.onload=()=>ok();s.onerror=()=>{s.remove();ko(new Error('chargement'));};document.head.appendChild(s);});}
function hsFrDonnees(){
  if(window.FRISE)return Promise.resolve();
  if(!HS_FRP)HS_FRP=hsScript('data-frise.js').then(()=>{HC().epoques.length&&hsFrCss();}).catch(e=>{HS_FRP=null;throw e;});
  return HS_FRP;
}
let HS_FRC=null;
function hsFrCss(){if(HS_FRC)return HS_FRC;const l=document.createElement('link');l.id='hs-fr-css';l.rel='stylesheet';l.href='frise.css?v='+BUILD;document.head.appendChild(l);
  HS_FRC=new Promise(ok=>{l.onload=l.onerror=()=>ok();setTimeout(ok,4000);});return HS_FRC;}
function hsRouleau(sel){
  hsFermeFiche();
  Promise.all([hsFrDonnees().then(()=>hsFrCss()),typeof vHsRouleau==='function'?0:hsScript('page-frise.js')]).then(()=>{
    if(sel!==undefined){const x=window.FRISE.S[sel];HRS.m='s';HRS.s=sel;HRS.e=-1;HRS.z=0;const e=HR_ERES.findIndex(q=>q[2].some(y=>y[0]===x[0]));if(e>=0)HRS.act[e]=x[0];}
    go('rouleau');if(sel!==undefined&&HR)HR.choisir(sel);
  }).catch(()=>toast('Frise non chargée : vérifiez la connexion.'));
}
function hsLire(id,i){
  hsCharge(id).then(()=>go('lire',{m:id,i:i||0})).catch(()=>toast('Module non chargé : vérifiez la connexion.'));
}

/* ---- La lecture ----
   Les écrans du module, puis un dernier écran avec ses sources. Entre
   deux écrans s’intercalent les pages de questions (hxPause) : ctx.x est
   le rang de la page qui suit l’écran ctx.i, 0 pour l’écran lui-même. */
function hsMod(){return (window.HISTMODS||{})[ctx.m];}
function hsPlat(M){return [].concat(...M.parties.map((P,k)=>P.ecrans.map(e=>({e,P,k}))));}
function hsLTete(M,i,n,sous){
  const m=hsMatiere(ctx.m),p=hsPret(ctx.m),a=100*(i+1+(ctx.x?.5:0))/(n+1);
  const ru=hsRuban();
  return `${ru?'<div class="hs-haut">':''}<header class="hs-ltete hs-t-${m}">${hsMat(m)}<span class="hs-fil" lang="zh" aria-hidden="true" style="right:6px;top:-8px;font-size:96px">${p.zh}</span>
      <div><button class="hs-rond" aria-label="Fermer" onclick="back()">${ico('close')}</button><div class="hs-lt"><b>${esc(M.titre)}</b><small>${esc(sous)}</small></div></div>
      <div class="hs-av" role="progressbar" aria-label="Avancée dans le module" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${Math.round(a)}"><i style="width:${a}%"></i></div></header>${ru?ru+'</div>':''}`;
}
function vHsLire(){
  document.body.classList.add('hs','hs-lit');
  const M=hsMod();if(!M)return nothing('Ce module n’est pas chargé.');
  const L=hsPlat(M),n=L.length,i=ctx.i=Math.min(Math.max(0,ctx.i|0),n),x=L[i],H=x?hxPauses(ctx.m,x.e.id):[];
  ctx.x=Math.min(Math.max(0,ctx.x|0),H.length);
  if(ctx.x)return hxPause(M,x,H[ctx.x-1],i,n,ctx.x===H.length);
  /* Les questions qui suivent se chargent pendant la lecture. */
  if(H.length)hxCharge(ctx.m+'-'+H[0][0]).catch(()=>{});
  if(x)hsNote(ctx.m,h=>{h.i=i;});
  const B=x?x.e.blocs.map((b,k)=>[b,hsBloc(b,k)]):[];
  const deux=HS_TAB&&B.some(b=>b[0].k==='fig')&&B.some(b=>b[0].k!=='fig');
  const corps=!x?hsFin(M):deux
    ?`<div class="hs-lire2"><div>${B.filter(b=>b[0].k!=='fig').map(b=>b[1]).join('')}</div><div>${B.filter(b=>b[0].k==='fig').map(b=>b[1]).join('')}</div></div>`
    :B.map(b=>b[1]).join('');
  /* Module sans sources par passage : un seul bouton, en bas de l’écran. */
  const bas=x&&M.sources.length&&!L.some(q=>q.e.blocs.some(b=>b.s))?`<button class="hs-so mot bas" onclick="hsSources()">${HS_LIVRE}<span>Sources du module</span></button>`:'';
  return `${hsLTete(M,i,n,x?x.P.t:'Sources')}
    <article class="hs-art" id="hs-art"><span class="hs-fil" lang="zh" aria-hidden="true" style="right:-26px;top:20px;font-size:190px">${x?x.e.fil:'源'}</span>
      <h1><span class="ink">${esc(x?x.e.t:'Sources du module')}${encre()}</span></h1>${corps}${bas}</article>
    <nav class="hs-bas deux" aria-label="Changer d’écran"><button class="hs-prec" aria-label="Écran précédent" ${i?'':'disabled'} onclick="hsVa(-1)">${ico('back')}</button><button class="hs-b1" onclick="hsVa(1)">${i<n-1||H.length?'Continuer':i===n-1?'Terminer le module':'Revenir au plan'}</button></nav>`;
}
function hsVa(d){
  const M=hsMod(),L=hsPlat(M),i=ctx.i,z=ctx.x|0,P=j=>L[j]?hxPauses(ctx.m,L[j].e.id).length:0;
  if(d>0&&i<L.length&&!z){
    hsNote(ctx.m,h=>{h.lus[L[i].e.id]=1;if(i===L.length-1&&!h.fini)h.fini=Date.now();if(i===L.length-1)h.i=0;});
    touchStreak();
  }
  if(d>0&&i>=L.length){back();return;}
  if(d<0&&!i&&!z)return;
  stopSpeech();
  /* La page de questions vient après son écran, à l’aller comme au retour. */
  if(d>0?z<P(i):z>0)ctx.x=z+d;
  else{ctx.i=i+d;ctx.x=d>0?0:P(i-1);}
  hsTourne(d);
}
/* Avec la petite frise, l’en-tête reste en place : seul le texte tourne. */
function hsTourne(d){
  hsFermeFiche();const av=!!document.getElementById('hs-ru');
  if(!av||!hsRubanD()){NAVDIR=d>0?'in-r':'in-l';render();scrollTo(0,0);return;}
  HS_TOURNE=d>0?'va-r':'va-l';render();scrollTo(0,0);
}
let HS_TOURNE='';
/* Une liste ; numérotée (nb) quand l’ordre compte. */
function hsListe(b,fin){const e=b.nb?'ol':'ul',n=b.li.length-1;return `<${e} class="hs-ul">${b.li.map((x,i)=>`<li>${hsColle(x,i===n?fin:'')}</li>`).join('')}</${e}>`;}
/* Le bouton « Sources » d’un passage : le mot sur le premier de l’écran, le livre seul ensuite. */
const HS_LIVRE='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 7c-2-1.7-5-2-8-1.7v12.5c3-.3 6 0 8 1.7 2-1.7 5-2 8-1.7V5.3c-3-.3-6 0-8 1.7zM12 7v12.5"/></svg>';
function hsSo(k){const x=hsPlat(hsMod())[ctx.i],un=x.e.blocs.findIndex(b=>b.s)===k;return `<button class="hs-so${un?' mot':''}" aria-label="Sources de ce passage" onclick="hsSources(${k})">${HS_LIVRE}${un?'<span>Sources</span>':''}</button>`;}
/* Le bouton reste collé au dernier mot : jamais seul au début d’une ligne. */
function hsColle(h,so){return so?h.replace(/([^\s<>]*)$/,(m)=>`<span class="hs-np">${m}${so}</span>`):h;}
/* Modules de Société : sources numérotées, avec leur note de fiabilité (maquette « Institutions »). */
const HS_FIAB=['','À prendre avec prudence','Correcte','Solide','Très solide'];
function hsLienN(s){const q=s[2];return `<li class="n"><a href="${esc(s[1][0][1])}" target="_blank" rel="noopener">[${q.n}] ${esc(s[0])}</a>${q.zh?`<span class="z" lang="zh">${esc(q.zh)}</span>`:''}<span class="o">${esc(q.o)}</span><span class="f"><span role="img" aria-label="Fiabilité\u00a0: ${q.f} sur 4">${[1,2,3,4].map(j=>`<i${j<=q.f?' class="p"':''}></i>`).join('')}</span>${HS_FIAB[q.f]}</span><span class="r">${esc(q.r)}</span>${s[1].slice(1).map(u=>`<a class="x" href="${esc(u[1])}" target="_blank" rel="noopener">${esc(u[0])} — ${esc(hsSite(u[1]))}</a>`).join('')}</li>`;}
function hsLiens(L){return (L[0]&&L[0][2]?'<p class="hs-src-p">La note juge la source pour ce qu’on lui fait dire ici. «\u00a0Extrait lu\u00a0»\u00a0: page vue seulement dans un résultat de recherche.</p>':'')+`<ul class="hs-src">${L.map(s=>s[2]?hsLienN(s):`<li><b>${esc(s[0])}</b>${s[1].map(u=>`<a href="${esc(u[1])}" target="_blank" rel="noopener">${esc(u[0]?u[0]+' — '+hsSite(u[1]):hsSite(u[1]))}</a>`).join('')}</li>`).join('')}</ul>`;}
/* k : le rang du passage ; sans rang, toutes les sources du module. */
function hsSources(k){
  const M=hsMod();if(!M)return;const b=k===undefined?null:hsPlat(M)[ctx.i].e.blocs[k],
    L=b?b.s.map(([i,n])=>[M.sources[i][0],n.length?n.map(j=>M.sources[i][1][j]):M.sources[i][1],M.sources[i][2]]):M.sources;
  hsFerme();const d=document.createElement('div'),t=b?'Sources de ce passage':'Sources du module';d.className='hs-voile';d.id='hs-voile';d.onclick=e=>{if(e.target===d)hsFerme();};
  d.innerHTML=`<section class="hs-feuille hs-fso" role="dialog" aria-modal="true" aria-label="${t}"><div class="h"><b>${t}</b><button class="hs-rond" aria-label="Fermer" onclick="hsFerme()">${ico('close')}</button></div>${hsLiens(L)}${b?`<button class="hs-tout" onclick="hsSources()">Toutes les sources du module</button>`:''}</section>`;
  const f=HS_FOCUS||document.activeElement;document.body.appendChild(d);HS_FOCUS=f;const c=d.querySelector('.hs-rond');if(c.focus)c.focus({preventScroll:true});
}
function hsBloc(b,k){
  const so=b.s?hsSo(k):'';
  if(b.k==='p')return `<p>${hsColle(b.h,so)}</p>`;
  if(b.k==='cit')return `<blockquote class="hs-cit">${b.h}</blockquote>`;
  if(b.k==='ul')return hsListe(b,so);
  if(b.k==='enc')return `<section class="hs-enc e-${b.e}"><h2>${HS_ICO[b.e]||''}${esc(b.t)}</h2>${b.h?`<p>${hsColle(b.h,b.li?'':so)}</p>`:''}${b.li?hsListe(b,so):''}</section>`;
  if(b.k==='car')return `<section class="hs-car"><div><button class="hs-car-c" lang="zh" onclick="hsMot('${b.c}')">${b.c}</button><div><b>${pinyin(b.py)}</b><span>${esc(b.sens)}</span></div></div>
    ${b.comp.length?`<div class="hs-comp">${b.comp.map(c=>`<span><b lang="zh">${c[0]}</b><i>${esc(c[2])}</i><small>${esc(c[3])}</small></span>`).join('')}</div>`:''}<p>${b.h}${b.auj?'':so}</p>${b.ol?`<ol class="hs-ul">${b.ol}</ol>`:''}${b.auj?`<p class="hs-auj"><b>Aujourd’hui</b> ${b.auj}${so}</p>`:''}</section>`;
  if(b.k==='fig')return hsFig(b.f,k,so);
  return '';
}
const hsI=d=>`<svg viewBox="0 0 24 24" class="hs-i" aria-hidden="true">${d}</svg>`;
const HS_ICO={debat:hsI('<path d="M4 5h11v8H9l-3 3v-3H4zM9 16h6l3 3v-3h2V9h-2"/>'),juste:hsI('<path d="M4 20l4-1L19 8l-3-3L5 16z"/>'),
  regle:hsI('<path d="M6 3h9l4 4v14H6zM9 11h7M9 15h7"/>'),prat:hsI('<circle cx="12" cy="8" r="4"/><path d="M4 21c1-5 4-7 8-7s7 2 8 7"/>'),
  sait:hsI('<path d="M8.5 9a3.5 3.5 0 1 1 5 3.2c-1 .5-1.5 1-1.5 2.3M12 18.5v.1"/>'),retenir:hsI('<path d="M7 3h10v18l-5-4-5 4z"/>')};

/* ---- Les figures ---- */
const HS_CARTES=['carte','glisse','tibets'];
function hsFig(f,k,so){
  const pied=so?`<p class="hs-sol">${so}</p>`:'';
  const cap=(f.n||f.lien)?`<figcaption>${esc(f.n||'')}${f.lien?` <a href="${f.lien[1]}" target="_blank" rel="noopener">${esc(f.lien[0])}</a>, <a href="${f.lien[3]}" target="_blank" rel="noopener">${esc(f.lien[2])}</a>.`:''}</figcaption>`:'';
  if(f.nu)return hsFigC(f,k)+pied;
  return `<figure class="hs-fig"><div class="hs-fig-t">${esc(f.t)}${HS_CARTES.includes(f.type)?`<button class="hs-rond hs-loupe" aria-label="Agrandir la carte" onclick="hsZoom(this)">${hsI('<path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/>')}</button>`:''}</div>${hsFigC(f,k)}${cap}${pied}</figure>`;
}
function hsFigC(f,k){
  if(f.type==='frise')return `<ol class="hs-fr${f.nu?' nu':''}">${f.pts.map((p,j)=>`<li style="--d:${j*90}ms"><b>${esc(p[0])}</b><span>${f.nu?p[1]:esc(p[1])}</span></li>`).join('')}</ol>`;
  if(f.type==='barres')return `<div class="hs-ba">${f.l.map((x,j)=>`<div><span><b>${esc(x[0])}</b><i>${esc(x[1])}</i></span><u><s style="width:${Math.max(2,100*x[2]/f.max)}%;--d:${j*160}ms"></s></u></div>`).join('')}</div>`;
  if(f.type==='foule')return `<div class="hs-fo${f.gros?' gros':''}${f.gens?' gens':''}">${f.l.map(x=>`<div><span><b>${esc(x[0])}</b><i>${esc(x[1])}</i></span><div aria-hidden="true">${Array.from({length:x[2]},(_,j)=>`<u class="${j<x[3]?'f':''}" style="--d:${Math.min(j*18,900)}ms"></u>`).join('')}</div></div>`).join('')}</div>`;
  if(f.type==='duo')return `<div class="hs-duo"><div style="grid-template-columns:${f.a[0]}fr ${f.b[0]}fr"><b>${f.a[0]}</b><b>${f.b[0]}</b></div><p><span>${esc(f.a[1])}</span><span>${esc(f.b[1])}</span></p></div>`;
  if(f.type==='chiffres')return `<div class="hs-ch">${f.l.map(x=>`<div><b>${esc(x[0]).replace(/ /g,'\u00a0')}</b><span>${esc(x[1])}</span></div>`).join('')}</div>`;
  if(f.type==='chaine')return `<ol class="hs-cn">${f.l.map((x,j)=>`<li style="--d:${j*260}ms">${esc(x)}</li>`).join('')}</ol>`;
  /* Œuvres : [fichier, largeur, hauteur, description, légende, crédit, adresse de la fiche, licence, adresse de la licence]. */
  if(f.type==='photo')return `<div class="hs-ph n${f.l.length}">${f.l.map(x=>`<div><img src="img/histoire/oeuvres/${x[0]}.webp?v=${BUILD}" width="${x[1]}" height="${x[2]}" alt="${esc(x[3])}"><p>${esc(x[4])}</p><small><a href="${esc(x[6])}" target="_blank" rel="noopener">${esc(x[5])}</a>, ${x[8]?`<a href="${esc(x[8])}" target="_blank" rel="noopener">${esc(x[7])}</a>`:esc(x[7])}</small></div>`).join('')}</div>`;
  /* Durées : une barre par culture ou par personne, du début à la fin, sur la même échelle. */
  if(f.type==='durees')return `<div class="hs-du">${f.l.map((x,j)=>`<div><span><b>${esc(x[0])}</b><i>${esc(x[1])}</i></span><u><s style="margin-left:${100*(x[2]-f.de)/(f.a-f.de)}%;width:${100*(x[3]-x[2])/(f.a-f.de)}%;--d:${j*160}ms"></s></u></div>`).join('')}<p aria-hidden="true"><span>${esc(f.bornes[0])}</span><span>${esc(f.bornes[1])}</span></p></div>`;
  /* Deux histoires en même temps, année par année ; une ligne sans colonne les réunit. */
  if(f.type==='voies')return `<div class="hs-vo"><b>${esc(f.c[0])}</b><b>${esc(f.c[1])}</b>${f.l.map((x,j)=>`<div class="${x[2]===2?'tous':x[2]?'d':'g'}" style="--d:${j*110}ms"><i>${esc(x[0])}</i><span>${esc(x[1])}</span></div>`).join('')}</div>`;
  /* Les formes d’un caractère, dans l’ordre du temps. */
  if(f.type==='formes')return `<div class="hs-fm">${f.l.map(x=>`<div><b lang="zh">${x[0]}</b><span>${esc(x[1])}</span></div>`).join('')}</div>`;
  /* Deux colonnes comparées, question par question. */
  if(f.type==='compare')return `<div class="hs-co"><b>${esc(f.c[0])}</b><b>${esc(f.c[1])}</b>${f.l.map(x=>`<i>${esc(x[0])}</i><span>${esc(x[1])}</span><span>${esc(x[2])}</span>`).join('')}</div>`;
  /* Un tableau du texte (modules de Société) : deux colonnes, ou trois dont la première passe en titre de ligne. */
  if(f.type==='tableau'){const t3=f.c.length===3;return `<table class="hs-ta${t3?' t3':''}"><thead><tr>${f.c.slice(t3?1:0).map(c=>`<th scope="col">${esc(c)}</th>`).join('')}</tr></thead><tbody>${f.l.map(x=>t3?`<tr><th scope="rowgroup" colspan="2">${x[0]}</th></tr><tr><td>${x[1]}</td><td>${x[2]}</td></tr>`:`<tr><td>${x[0]}</td><td>${x[1]}</td></tr>`).join('')}</tbody></table>`;}
  /* Un dessin fait pour le cours (plan, ferme…) : svg écrit par le script du module, jamais par une page du web. */
  if(f.type==='dessin')return `<div class="hs-dessin" role="img" aria-label="${esc(f.alt)}">${f.svg}</div>`;
  if(f.type==='tibets')return hsTibets(f);
  if(f.type==='carte'||f.type==='glisse')return hsCarte(f,k);
  return '';
}
/* ---- « Les deux Tibet » : une carte, trois boutons ----
   Région autonome, trois pays, les deux superposés ; on touche une zone
   pour lire son nom. Maquette validée le 30 décembre 2026. En grand, les
   noms des préfectures apparaissent quand on s’approche. */
function hsTibets(f){
  return `<div class="hs-tb-o" role="group" aria-label="Choisir la carte">${f.b.map((b,i)=>`<button aria-pressed="${!i}" onclick="hsTb(${i})">${esc(b)}</button>`).join('')}</div>
  <div class="hs-carte hs-tb" data-v="0" style="aspect-ratio:${f.vb.split(' ')[2]}/${f.vb.split(' ')[3]}"><img src="${f.img}?v=${BUILD}" alt=""><svg viewBox="${f.vb}" role="group" aria-label="Carte\u00a0: ${esc(f.t)}"><defs><pattern id="hs-hach" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V9" stroke="#6E6458" stroke-width="2.5"/></pattern></defs><path class="fond" d="${f.bord}"/><g>${f.z.map((z,i)=>`<path class="zn ${z[4]}" d="${z[5]}" tabindex="0" role="button" aria-label="${esc(z[1])}" onclick="hsTbZ(${i})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();hsTbZ(${i})}"/>`).join('')}</g><g class="pvs">${f.prov.map(d=>`<path d="${d}"/>`).join('')}</g><path class="rev" d="${f.claim}"/><path class="bord" d="${f.bord}"/>${f.z.filter(z=>z[1]!=='Lhassa').map(z=>`<text class="detail" data-p="${z[6]} ${z[7]}" x="${z[6]}" y="${z[7]}" text-anchor="middle">${esc(z[1])}</text>`).join('')}<g class="nms">${hsTbNoms(f,0)}</g></svg></div>
  <p class="hs-tb-n" aria-live="polite">Touchez une zone de la carte pour lire son nom.</p><div class="hs-tb-l">${f.l[0]}</div>`;
}
const hsTbNoms=(f,v)=>f.noms.filter(n=>n[0].includes(String(v))).map(n=>`${n[1]==='v'?`<circle data-p="${n[2]} ${n[3]}" cx="${n[2]}" cy="${n[3]}" r="6"/>`:''}<text data-p="${n[2]} ${n[3]}" class="${n[1]}" x="${n[2]+(n[5]||0)}" y="${n[3]+(n[6]||0)}" text-anchor="${n[7]||'middle'}">${esc(n[4])}</text>`).join('');
function hsTbFig(){const M=hsMod(),x=M&&view==='lire'&&hsPlat(M)[ctx.i],b=x&&x.e.blocs.find(b=>b.k==='fig'&&b.f.type==='tibets');return b?b.f:null;}
function hsTb(v){
  const f=hsTbFig(),C=document.querySelector('.hs-tb');if(!f||!C)return;C.dataset.v=v;
  document.querySelectorAll('.hs-tb-o button').forEach((b,i)=>b.setAttribute('aria-pressed',i===v));
  C.querySelector('.nms').innerHTML=hsTbNoms(f,v);document.querySelector('.hs-tb-l').innerHTML=f.l[v];if(HS_Z)hsZTaille(C,HS_Z.k);
}
function hsTbZ(i){
  const f=hsTbFig(),z=f&&f.z[i];if(!z)return;
  document.querySelectorAll('.hs-tb .zn').forEach((p,j)=>p.classList.toggle('sel',+i===j));
  document.querySelector('.hs-tb-n').innerHTML=`<b>${esc(z[1])}</b> (<span lang="zh">${z[0]}</span>, ${esc(z[2])})\u00a0: ${esc(f.ou[z[3]])}. Pays tibétain\u00a0: ${esc(f.pays[z[4]])}.`;
}
function hsCarte(f,k){
  const z=f.z||1,v=f.vb.split(' '),g=f.type==='glisse',N=g?f.ans.length-1:0;
  const nom=n=>`<text data-p="${n[1]} ${n[2]}" x="${n[1]}" y="${n[2]}" class="${n[0]==='e'?'eau':'lieu'}" style="font-size:${(n[0]==='e'?10.5:10)*z}px;stroke-width:${2.6*z}px" text-anchor="middle">${esc(n[3])}</text>`;
  const ville=(c,j)=>{
    const w=(c[2].length*6.6+6)*z; /* largeur approchée du nom : on peut aussi toucher le nom */
    const t=`<text x="${c[0]+c[3]}" y="${c[1]+c[4]}" class="ville" style="font-size:${11.5*z}px;stroke-width:${3*z}px" text-anchor="${c[5]}">${esc(c[2])}</text>`;
    const r=c[8]==='c'?`<rect x="${c[0]-2.4}" y="${c[1]-2.4}" width="4.8" height="4.8" class="cedee"/>`:`<circle cx="${c[0]}" cy="${c[1]}" r="${(c[6]||c[8]==='p'?4.2:3)*z}" class="${c[6]||c[8]==='p'?'vive':''}"/>`;
    /* Une ville ne réagit que si le cours en parle : elle porte alors un halo. */
    return c[6]?`<g class="hs-ville" data-p="${c[0]} ${c[1]}" role="button" tabindex="0" aria-label="${esc(c[2])}" onclick="hsVille(${k},${j})" onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();hsVille(${k},${j})}"><circle cx="${c[0]}" cy="${c[1]}" r="${8*z}" class="halo"/><circle cx="${c[0]}" cy="${c[1]}" r="${14*z}" class="cible"/><rect x="${c[5]==='end'?c[0]+c[3]-w:c[5]==='middle'?c[0]+c[3]-w/2:c[0]+c[3]}" y="${c[1]+c[4]-17*z}" width="${w}" height="${28*z}" class="cible"/>${r}${t}</g>`:`<g data-p="${c[0]} ${c[1]}">${r}${t}</g>`;};
  const terr=c=>`<g class="${c}"><path class="terr"/></g>`;
  return `<div class="hs-carte" ${g?`id="hs-gl"`:''} style="aspect-ratio:${v[2]}/${v[3]}"><img src="${f.img}?v=${BUILD}" alt=""${f.im?` style="inset:auto;left:${(f.im[0]-v[0])/v[2]*100}%;top:${(f.im[1]-v[1])/v[3]*100}%;width:${f.im[2]/v[2]*100}%;height:${f.im[3]/v[3]*100}%;max-width:none"`:''}><svg viewBox="${f.vb}" role="group" aria-label="Carte : ${esc(f.t)}">${(f.zones||[]).map(q=>`<path d="${q[1]}" class="zone z-${q[0]}"/>`).join('')}<path d="${f.cote}" class="cote" style="stroke-width:${.6*z}px"/>${g?terr('a')+terr('b'):''}<path d="${f.eau}" class="fleuve" style="stroke-width:${1.5*z}px"/>${f.route?`<path d="${f.route}" class="route"/>`:''}${f.trait?`<path d="${f.trait}" class="trait"/>`:''}${(f.det||[]).map(n=>`<text data-p="${n[0]} ${n[1]}" x="${n[0]}" y="${n[1]}" class="detail" style="font-size:${7.5*z}px;stroke-width:${2*z}px" text-anchor="middle">${esc(n[2])}</text>`).join('')}${f.noms.map(nom).join('')}${f.villes.map(ville).join('')}</svg>${g?`<output aria-live="polite"${f.haut?' class="haut"':''}></output>`:''}</div>
  ${f.cle?`<p class="hs-cle">${f.cle.map(q=>`<span><i class="z-${q[0]}"></i>${esc(q[1])}</span>`).join('')}</p>`:''}
  ${f.villes.some(c=>c[6])?`<p class="hs-aide">${esc(f.aide||'Les villes entourées se touchent.')}</p>`:''}
  ${g?`<div class="hs-gliss"><input type="range" min="0" max="${N*100}" step="1" value="${N*100}" aria-label="Date de la carte" oninput="hsGl(+this.value)" onchange="hsGlCale()" onkeydown="hsGlTouche(event)"><div${f.ans.some(a=>/ /.test(a))?' class="mois"':''}>${f.ans.map((a,j)=>`<button onclick="hsGlVa(${j})">${a}</button>`).join('')}</div><p></p><button class="hs-b2" onclick="hsGlJoue()">${hsI('<path d="M8 5l11 7-11 7z"/>')}${esc(f.jouer||'Voir l’empire grandir')}</button></div>`:''}`;
}
/* La carte qui glisse : on ne connaît les contours qu’aux dates de la
   base ; entre deux, c’est un fondu, jamais un contour inventé. Tout se
   fait dans le DOM : redessiner l’écran ferait sauter le curseur. */
let HS_GL=null,HS_GLP=0;
function hsGlFig(){const M=hsMod();if(!M||view!=='lire')return null;const x=hsPlat(M)[ctx.i];const b=x&&x.e.blocs.find(b=>b.k==='fig'&&b.f.type==='glisse');return b?b.f:null;}
function hsGlStop(){if(HS_GL){clearInterval(HS_GL);HS_GL=null;}}
function hsGlPose(p){
  const f=hsGlFig(),el=document.getElementById('hs-gl');if(!f||!el){hsGlStop();return;}
  const N=f.ans.length-1;HS_GLP=p=Math.max(0,Math.min(N*100,p));
  const k=Math.min(N,Math.floor(p/100)),x=(p-100*k)/100,d=Math.round(p/100);
  const A=el.querySelector('.a'),B=el.querySelector('.b'),C=document.querySelector('.hs-gliss');
  if(A.dataset.k!==String(k)){A.dataset.k=k;A.firstChild.setAttribute('d',f.tr[k]);B.firstChild.setAttribute('d',f.tr[Math.min(N,k+1)]);}
  A.style.opacity=x<.5?1:2-2*x;B.style.opacity=x<.5?2*x:1;if(k===N)B.style.opacity=0;
  const i=C.querySelector('input');if(+i.value!==p)i.value=p;i.setAttribute('aria-valuetext',f.ans[d]);
  if(C.dataset.d!==String(d)){C.dataset.d=d;el.querySelector('output').textContent=f.ans[d];C.querySelector('p').textContent=f.leg[d];
    C.querySelectorAll('div button').forEach((b,j)=>b.setAttribute('aria-pressed',j===d));}
}
function hsGl(p){hsGlStop();hsGlPose(p);}
function hsGlCale(){hsGlVa(Math.round(HS_GLP/100));}
function hsGlVa(j){hsGlStop();hsGlPose(j*100);}
function hsGlTouche(e){const s={ArrowRight:1,ArrowUp:1,ArrowLeft:-1,ArrowDown:-1}[e.key];if(!s)return;e.preventDefault();hsGlVa(Math.round(HS_GLP/100)+s);}
function hsGlJoue(){
  hsGlStop();const f=hsGlFig();if(!f)return;const N=(f.ans.length-1)*100;
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches){hsGlPose(N);return;}
  let p=0,pause=25;hsGlPose(0);
  HS_GL=setInterval(()=>{if(pause>0){pause--;return;}p+=4;if(p%100===0)pause=32;if(p>=N)hsGlStop();hsGlPose(p);},40);
}

/* ---- Fin et sources ---- */
const HS_SITES={'en.wikipedia.org':'Wikipédia, en anglais','www.aisixiang.com':'Aisixiang, en chinois','www.thepaper.cn':'The Paper, en chinois','visualizingcultures.mit.edu':'MIT, en anglais','china.usc.edu':'USC, en anglais','en.wiktionary.org':'Wiktionnaire, en anglais','www.zdic.net':'Dictionnaire Zdic, en chinois','www.stats.gov.cn':'Bureau national des statistiques, en chinois','www.mfa.gov.cn':'Ministère chinois des Affaires étrangères','m.thepaper.cn':'The Paper, en chinois','cssn.cn':'Académie chinoise des sciences sociales, en chinois','www.cssn.cn':'Académie chinoise des sciences sociales, en chinois','www.news.cn':'Agence Xinhua, en chinois','www.chinanews.com.cn':'China News, en chinois','cn.chinadaily.com.cn':'China Daily, en chinois','pmc.ncbi.nlm.nih.gov':'PubMed Central, article scientifique en anglais','archaeology.pku.edu.cn':'Université de Pékin, archéologie, en chinois','news.ifeng.com':'Ifeng, en chinois','www.sohu.com':'Sohu, en chinois','plato.stanford.edu':'Stanford, en anglais','whc.unesco.org':'UNESCO','zh.wikisource.org':'Wikisource, en chinois','m.gmw.cn':'Guangming Daily, en chinois','www.scmp.com':'South China Morning Post, en anglais'};
function hsSite(u){const h=(u.match(/^https?:\/\/([^/]+)/)||[])[1]||u;return HS_SITES[h]||h.replace(/^www\./,'');}
function hsFin(M){
  const lu=hsProg(ctx.m).fini;
  return `${lu?`<div class="hs-fin">${banban('saut','hs-saut',1)}<p>Module lu.${(S.fav||[]).some(f=>f.src==='histoire')?' Les mots que vous avez gardés vous attendent dans le Vocabulaire.':''}</p></div>`:''}${hxModule(M.id)}
    ${hsLiens(M.sources)}`;
}

/* ---- La feuille : un mot, ou une ville ---- */
function hsMotVoc(hz){const w=DATA('WORDS').find(x=>x.hz===hz);return w&&motActif(w)?w:null;}
function hsFeuille(hz,texte,titre){
  const M=hsMod(),L=M&&M.mots[hz];if(!L)return;
  hsFerme();
  const voc=hsMotVoc(hz),fav=favMemeHz(hz);
  const garde=L[2]!=='m'?'':voc?`<a class="hs-b1" href="vocabulaire.html?mot=${encodeURIComponent(voc.id)}">Voir dans Vocabulaire</a>`:`<button class="hs-b1" ${fav?'disabled':''} onclick="hsGarde('${hz}')">${fav?'Mot gardé':'Garder ce mot'}</button>`;
  const d=document.createElement('div');d.className='hs-voile';d.id='hs-voile';
  d.onclick=e=>{if(e.target===d)hsFerme();};
  d.innerHTML=`<section class="hs-feuille" role="dialog" aria-modal="true" aria-label="${esc(titre||'Mot chinois')}"><div class="h"><span lang="zh">${esc(hz)}</span><button class="hs-rond" aria-label="Fermer" onclick="hsFerme()">${ico('close')}</button></div>
    <div class="py">${pinyin(L[3])}</div>${titre?`<b>${esc(titre)}</b>`:''}<p>${esc(texte||L[1])}</p><div class="b"><button class="hs-b2" onclick="speak('${hz}')">${ico('sound')}Écouter</button>${garde}</div></section>`;
  HS_FOCUS=document.activeElement;document.body.appendChild(d);
  const b=d.querySelector('.hs-rond');if(b&&b.focus)b.focus({preventScroll:true});
}
let HS_FOCUS=null;
function hsFerme(){const d=document.getElementById('hs-voile');if(!d)return;d.remove();if(HS_FOCUS&&HS_FOCUS.focus)HS_FOCUS.focus({preventScroll:true});HS_FOCUS=null;}
function hsMot(hz){if(hsFiDe(hz))hsFiche(hz);else hsFeuille(hz);}
function hsVille(k,j){const x=hsPlat(hsMod())[ctx.i],c=x.e.blocs[k].f.villes[j];hsFeuille(c[6],c[7],c[2]);}
function favMemeHz(hz){return (S.fav||[]).some(f=>f.hz===hz);}
/* Même forme que les mots gardés depuis le Traducteur. */
function hsGarde(hz){
  const L=hsMod().mots[hz];if(!L||favMemeHz(hz))return;
  S.fav.unshift({id:'f'+Date.now().toString(36)+Math.random().toString(36).slice(2,5),hz:hz,py:L[3],fr:L[1],type:'mot',seg:null,exs:[],syn:[],vois:[],faute:null,decomp:[],note:'',src:'histoire',t:Date.now()});
  save();const b=document.querySelector('#hs-voile .b .hs-b1');if(b){b.disabled=true;b.textContent='Mot gardé';}
  toast('Au carnet — révisable dès maintenant.');
}

/* ---- La carte en grand ----
   La vraie carte passe dans une page qui couvre l’écran, avec son curseur,
   puis reprend sa place. Le zoom change sa largeur, jamais une image
   étirée : les traits et les noms restent nets, et le défilement du
   téléphone sert à se déplacer. Au-delà de 1,8 fois, les petits noms de
   la carte (champ det) apparaissent. */
let HS_Z=null;
function hsZoom(b){
  const F=b.closest('.hs-fig'),C=F&&F.querySelector('.hs-carte');if(!C||HS_Z)return;
  hsGlStop();
  const G=[...F.querySelectorAll('.hs-gliss,.hs-tb-o,.hs-tb-n')].map(e=>[e,document.createComment('')]),d=document.createElement('div'),t=F.querySelector('.hs-fig-t').firstChild.textContent,r=C.style.aspectRatio.split('/').map(Number);
  d.className='hs-zoom';d.setAttribute('role','dialog');d.setAttribute('aria-modal','true');d.setAttribute('aria-label',t);
  d.innerHTML=`<div class="hz-t"><b>${esc(t)}</b><button class="hs-rond" aria-label="Fermer la carte" onclick="hsDezoom()">${ico('close')}</button></div><div class="hz-s"></div><div class="hz-b"><button class="hs-rond" aria-label="Réduire" onclick="hsZ(1/1.5)">${hsI('<path d="M5 12h14"/>')}</button><button class="hs-rond" aria-label="Agrandir" onclick="hsZ(1.5)">${hsI('<path d="M5 12h14M12 5v14"/>')}</button></div>`;
  const s=d.querySelector('.hz-s'),mC=document.createComment('');
  C.before(mC);G.forEach(([e,m])=>e.before(m));document.body.appendChild(d);s.appendChild(C);G.forEach(([e])=>d.appendChild(e));
  HS_Z={d,s,C,G,mC,b,k:1,q:(r[0]/r[1])||1.3,p:null};
  document.body.classList.add('hs-grand');history.pushState({hsZoom:1},'');hsZPose(1);
  s.addEventListener('touchstart',e=>{if(e.touches.length===2)HS_Z.p=[hsEcart(e),HS_Z.k];},{passive:true});
  s.addEventListener('touchmove',e=>{if(e.touches.length!==2||!HS_Z.p)return;e.preventDefault();
    const a=e.touches[0],c=e.touches[1];hsZPose(HS_Z.p[1]*hsEcart(e)/HS_Z.p[0],(a.clientX+c.clientX)/2,(a.clientY+c.clientY)/2);},{passive:false});
  s.addEventListener('touchend',e=>{if(e.touches.length<2&&HS_Z)HS_Z.p=null;},{passive:true});
  s.addEventListener('wheel',e=>{if(!e.ctrlKey)return;e.preventDefault();hsZPose(HS_Z.k*Math.exp(-e.deltaY/200),e.clientX,e.clientY);},{passive:false});
  d.querySelector('.hs-rond').focus({preventScroll:true});
}
function hsEcart(e){const a=e.touches[0],b=e.touches[1];return Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY)||1;}
function hsZ(f){if(HS_Z)hsZPose(HS_Z.k*f);}
/* Les noms, les points et les traits grossissent moins vite que la carte. */
function hsZTaille(C,k){
  const m=Math.pow(k,-.55);
  C.querySelectorAll('[data-p]').forEach(e=>{const [x,y]=e.dataset.p.split(' ');if(k===1)e.removeAttribute('transform');else e.setAttribute('transform',`translate(${x} ${y}) scale(${m.toFixed(3)}) translate(${-x} ${-y})`);});
  C.querySelectorAll('svg>path,svg>g>.terr').forEach(e=>{if(!e.dataset.s)e.dataset.s=parseFloat(getComputedStyle(e).strokeWidth)||1;e.style.strokeWidth=(e.dataset.s*m).toFixed(2)+'px';});
}
/* x, y : le point de l’écran qui ne doit pas bouger ; à défaut, le centre. */
function hsZPose(k,x,y){
  const Z=HS_Z;if(!Z)return;const s=Z.s,R=s.getBoundingClientRect();
  if(x===undefined){x=R.left+R.width/2;y=R.top+R.height/2;}
  const a=Z.C.getBoundingClientRect(),u=a.width?(x-a.left)/a.width:.5,v=a.height?(y-a.top)/a.height:.5;
  Z.k=Math.max(1,Math.min(8,k));
  Z.C.style.width=Math.round(Math.min(R.width,R.height*Z.q)*Z.k)+'px';Z.C.classList.toggle('pres',Z.k>=1.8);hsZTaille(Z.C,Z.k);
  const n=Z.C.getBoundingClientRect();s.scrollLeft+=n.left+u*n.width-x;s.scrollTop+=n.top+v*n.height-y;
  const B=Z.d.querySelectorAll('.hz-b button');B[0].disabled=Z.k<=1;B[1].disabled=Z.k>=8;
}
function hsDezoom(){if(HS_Z&&history.state&&history.state.hsZoom)history.back();else hsRange();}
function hsRange(){
  const Z=HS_Z;if(!Z)return;HS_Z=null;hsFerme();hsGlStop();
  hsZTaille(Z.C,1);Z.C.style.width='';Z.C.classList.remove('pres');Z.mC.replaceWith(Z.C);Z.G.forEach(([e,m])=>m.replaceWith(e));
  Z.d.remove();document.body.classList.remove('hs-grand');if(Z.b.isConnected)Z.b.focus({preventScroll:true});
}
window.addEventListener('popstate',hsRange);
window.addEventListener('resize',()=>{if(HS_Z)hsZPose(HS_Z.k);});

/* ---- La petite frise ----
   Une bande par partie : un trait de pinceau par écran daté (champ per du
   catalogue). Elle reste en place quand on change d’écran : l’ancien trait
   passe au gris, le nouveau au rouge, et la bande se recentre. */
const HS_RU={cle:'',p:0,on:0,open:false,el:null,an:0};
function hsRubanD(){
  const p=hsPret(ctx.m),per=p&&p.per;if(!per)return null;
  let n=0;const k=p.parties.findIndex(P=>{const o=ctx.i>=n&&ctx.i<n+P.ecrans.length;if(!o)n+=P.ecrans.length;return o;});if(k<0)return null;
  const L=p.parties[k].ecrans.map((e,j)=>({k:n+j,t:e[1].replace(/\s*\([^)]*\d{3,4}[^)]*\)$/,''),r:per[e[0]]})).filter(e=>e.r).map(e=>({k:e.k,t:e.t,a:e.r[0],b:e.r.length>1?e.r[1]:e.r[0]}));
  return L.length<2?null:{cle:ctx.m+'/'+k,L,i:L.findIndex(e=>e.k===ctx.i)};
}
const hsAnn=y=>y<0?'−'+(-y):String(y);
const hsDates=e=>hsAnn(e.a)+(e.b===e.a?'':' à '+hsAnn(e.b));
function hsPas(px,l){return [1,2,5,10,20,50,100,200,500,1000,2000].find(p=>p*px>=(l||62))||5000;}
/* Place des traits : on étire l’échelle jusqu’à ce que deux lignes suffisent. */
function hsRuPlan(L){
  const A=Math.min(...L.map(e=>e.a)),Z=Math.max(...L.map(e=>e.b)),S=Math.max(1,Z-A);let px=560/S,R,m=[A,Z];
  for(let essai=0;essai<9;essai++,px*=1.35){
    const fin=[-1e9,-1e9];let ok=true;
    R=L.slice().sort((x,y)=>x.a-y.a||x.b-y.b).map(e=>{const w=Math.max(26,(e.b-e.a)*px),c=((e.a+e.b)/2-A)*px,l=Math.max(w,e.a===e.b?38:84),x=c-l/2;
      let r=fin[0]<=x?0:fin[1]<=x?1:-1;if(r<0){ok=false;r=fin[0]<=fin[1]?0:1;}fin[r]=x+l+6;return {e,w,c,r};});
    if(ok)break;
  }
  return {A:m[0],Z:m[1],px,R};
}
function hsRuban(){
  const D=hsRubanD();if(!D)return '';
  const P=hsRuPlan(D.L),pas=hsPas(P.px),p2=pas/(pas>=10?10:pas>1?pas:1)||1,X=y=>(y-P.A)*P.px;let g='';
  const d0=Math.floor((P.A-400/P.px)/pas)*pas,d1=P.Z+400/P.px;
  for(let y=d0,n=0;y<=d1&&n<600;y+=p2,n++){const M=Math.round(y)%pas===0;if(!M&&p2*P.px<4)continue;g+=`<i class="k" style="left:${X(y).toFixed(1)}px;bottom:${M?21:23}px;width:${M?2:1}px;height:${M?8:5}px;opacity:${M?1:.4}"></i>`+(M?`<span class="dt" style="left:${X(y).toFixed(1)}px;bottom:9px;transform:translateX(-50%);font-size:12.5px">${hsAnn(y)}</span>`:'');}
  return `<button class="hs-ru hs-soie" id="hs-ru" aria-expanded="${HS_RU.open}" aria-label="Frise de la partie : voir ce qui se passe en même temps" onclick="hsRuOuvre()"><span class="hs-monts"></span><span class="hs-ru-b">${g}${P.R.map(q=>`<span class="o" data-c="${q.c.toFixed(1)}" data-k="${q.e.k}" style="left:${(q.c-q.w/2).toFixed(1)}px;top:${12+q.r*32}px;width:${q.w.toFixed(1)}px"><span class="enc gris"></span><span class="enc rouge"></span>${q.w>88&&q.e.a!==q.e.b?`<span class="dt" style="left:0">${hsAnn(q.e.a)}</span><span class="dt" style="right:0">${hsAnn(q.e.b)}</span>`:`<span class="dt" style="left:50%;transform:translateX(-50%)">${hsDates(q.e)}</span>`}</span>`).join('')}</span></button>${HS_RU.open?hsRuPanneau(D):''}`;
}
function hsRuPanneau(D){
  const W=Math.min(innerWidth,1180),m=26,A0=Math.min(...D.L.map(e=>e.a)),Z0=Math.max(...D.L.map(e=>e.b)),px0=(W-2*m)/Math.max(1,Z0-A0),pas=hsPas(px0,Z0<1000?52:44),A=Math.floor(A0/pas)*pas,Z=Math.max(Math.ceil(Z0/pas)*pas,A+pas),f=(W-2*m)/(Z-A),X=y=>m+(y-A)*f,c=D.L[D.i];
  let t='';const sp=pas/(pas>=10?5:pas>1?pas:1);if(sp<pas)for(let y=A;y<Z;y+=sp)if((y-A)%pas)t+=`<i class="p" style="left:${X(y).toFixed(1)}px"></i>`;for(let y=A;y<=Z;y+=pas)t+=`<i style="left:${X(y).toFixed(1)}px;width:2px;height:10px"></i><span class="dt" style="left:${X(y).toFixed(1)}px">${hsAnn(y)}</span>`;
  const E=c?D.L.filter(e=>e!==c&&e.a<=c.b&&e.b>=c.a&&(e.a<c.b||e.a===e.b||c.a===c.b)&&(e.b>c.a||e.a===e.b||c.a===c.b)):[];
  return `<div class="hs-ru-o hs-soie"><div class="hs-monts"></div><div class="hs-ru-h"><b>En même temps</b><button class="hs-rond" aria-label="Refermer la frise" onclick="hsRuOuvre()">${hsI('<path d="M6 15l6-6 6 6"/>')}</button></div>
    <div class="hs-ru-g">${c?`<div class="hs-ru-c" style="left:${(X(c.a)-(c.a===c.b?4:0)).toFixed(1)}px;width:${Math.max(8,(c.b-c.a)*f).toFixed(1)}px"></div>`:''}${D.L.map(e=>{const w=Math.max(14,(e.b-e.a)*f),x=Math.min((X(e.a)+X(e.b))/2-w/2,W-w-4),dw=e.a===e.b?40:Math.max(w,92),l=Math.min(Math.max(x+w/2-dw/2,8),W-dw-8),b=`border-width:0 ${Math.round(Math.min(30,w*.35))}px 0 ${Math.round(Math.min(18,w*.3))}px`;
      return `<button class="hs-ru-l" ${e===c?'aria-current="true"':''} onclick="hsRuSaute(${e.k})"><b class="hs-halo">${esc(e.t)}</b><span class="enc ${e===c?'rouge':'encre'}" style="left:${x.toFixed(1)}px;width:${w.toFixed(1)}px;${b}"></span><span class="dt hs-halo" style="left:${l.toFixed(1)}px;width:${dw.toFixed(1)}px;${w>=92&&e.a!==e.b?'':'justify-content:center'}">${w>=92&&e.a!==e.b?`<span>${hsAnn(e.a)}</span><span>${hsAnn(e.b)}</span>`:hsDates(e)}</span></button>`;}).join('')}
    <div class="hs-ru-t">${t}</div></div>
    ${c?`<p>${E.length?'Pendant ces années-là\u00a0: '+E.map(e=>esc(e.t)+' ('+hsDates(e)+')').join(', ')+'.':'Aucun autre écran de cette partie ne raconte ces années.'}</p>`:''}</div>`;
}
function hsRuOuvre(){HS_RU.open=!HS_RU.open;const y=scrollY;render();scrollTo(0,y);}
function hsRuSaute(k){HS_RU.open=false;const d=k>=ctx.i?1:-1;if(k===ctx.i&&!ctx.x){render();return;}stopSpeech();ctx.i=k;ctx.x=0;hsTourne(d);}
function hsRubanMonte(){
  const R=HS_RU,D=view==='lire'?hsRubanD():null,el=document.getElementById('hs-ru');cancelAnimationFrame(R.an);
  if(!D||!el){R.el=null;R.cle='';R.open=false;return;}
  R.el=el;R.b=el.querySelector('.hs-ru-b');R.mo=el.querySelector('.hs-monts');
  R.C=D.L.map(e=>{const o=R.b.querySelector(`[data-k="${e.k}"]`);return {x:+o.dataset.c,r:o.querySelector('.rouge')};});
  R.i=D.i;if(R.cle!==D.cle){R.cle=D.cle;let v=D.i;if(v<0){v=D.L.findIndex(e=>e.k>ctx.i);if(v<0)v=D.L.length-1;}R.p=v;R.on=D.i<0?0:1;hsRuPose();return;}
  hsRuPose();hsRuVa();
}
function hsRuPose(p){
  const R=HS_RU,n=R.C.length-1,q=Math.max(-.15,Math.min(n+.15,p===undefined?R.p:p)),a=Math.max(0,Math.min(n,Math.floor(q))),b=Math.min(n,a+1),f=Math.max(-.15,Math.min(1.15,q-a)),x=R.C[a].x+((b>a?R.C[b].x:R.C[a].x+300)-R.C[a].x)*f;
  R.b.style.transform=`translateX(${(R.el.offsetWidth/2-x).toFixed(1)}px)`;R.mo.style.backgroundPositionX=(-x*.5).toFixed(1)+'px';
  R.C.forEach((c,i)=>{c.r.style.opacity=(R.on*Math.max(0,1-Math.abs(i-q))).toFixed(3);});
}
/* Si le pas suivant est une page de questions, on reste sur le même écran : la frise ne bouge pas. */
function hsRuTire(d){if(!HS_RU.el)return;const x=hsPlat(hsMod())[ctx.i],z=ctx.x|0,meme=!d||!x||(d>0?z<hxPauses(ctx.m,x.e.id).length:z>0);hsRuPose(meme?undefined:HS_RU.p+Math.max(-1,Math.min(1,d*1.2)));}
function hsRuVa(){
  const R=HS_RU;if(!R.el)return;const p0=R.p,o0=R.on,p1=R.i<0?p0:R.i,o1=R.i<0?0:1,t0=performance.now(),D=window.matchMedia&&matchMedia('(prefers-reduced-motion:reduce)').matches?1:620;cancelAnimationFrame(R.an);
  if(p0===p1&&o0===o1){hsRuPose();return;}
  const f=t=>{if(!R.el||!R.el.isConnected)return;let q=Math.max(0,Math.min(1,(t-t0)/D));q=1-Math.pow(1-q,3);R.p=p0+(p1-p0)*q;R.on=o0+(o1-o0)*q;hsRuPose();if(t-t0<D)R.an=requestAnimationFrame(f);else{R.p=p1;R.on=o1;hsRuPose();}};R.an=requestAnimationFrame(f);
}

/* ---- Les fiches de personnes et de peuples ----
   Un mot chinois du cours ouvre une fiche s’il est relié dans data-frise.js
   (A) : à un souverain (numéro) ou à une fiche rédigée (« f » + numéro). Le
   nom en français, juste avant la parenthèse, est souligné au pinceau. */
function hsFiDe(hz){const F=window.FRISE,a=F&&F.A[hz];return a===undefined||a===null||a===false?null:typeof a==='number'?{s:F.S[a],k:a}:{f:F.F[+a.slice(1)]};}
function hsNoms(){
  if(!window.FRISE){const m=ctx.m,i=ctx.i;hsFrDonnees().then(()=>{if(view==='lire'&&ctx.m===m&&ctx.i===i&&!ctx.x)hsNoms();}).catch(()=>{});return;}
  document.querySelectorAll('#hs-art .hs-mot').forEach(b=>{
    const hz=b.textContent,x=hsFiDe(hz),np=b.closest('.hs-np');if(!x||!np)return;
    const p=np.previousSibling;if(!p||!/^[(（]/.test(np.textContent))return;
    const cl=x.f&&x.f.ty==='peu'?'hs-peu':'hs-per',tr=`<span class="enc ${cl==='hs-peu'?'jade':'rouge'}"></span>`;
    const bt=t=>{const e=document.createElement('button');e.className=cl;e.innerHTML=esc(t)+tr;e.setAttribute('aria-label',t+', ouvrir la fiche');e.onclick=()=>hsFiche(hz);return e;};
    if(p.nodeType===3){const m=p.data.match(/(?<![\p{L}’'-])(?:(?:Les|Des|Le|La|Un|Une|En|Chez|Sous|[LD]’empereur|[LD]’impératrice) )?(\p{Lu}[\p{L}’'\-]*(?:[ \u00a0]\p{Lu}[\p{L}’'\-]*)*)(\s*)$/u);if(!m||m[1].length<2||/^(Le|La|Les|Un|Une|En|Il|Elle)$/.test(m[1]))return;
      p.data=p.data.slice(0,p.data.length-m[1].length-m[2].length);np.before(bt(m[1]),document.createTextNode(m[2]||' '));}
    else if(p.nodeType===1&&/^(B|STRONG)$/.test(p.tagName)&&p.textContent.length<40)p.replaceWith(bt(p.textContent));
    else if(p.nodeType===1)return;
  });
  /* Un nom en gras est suivi d’une espace : le texte entre les deux est vide. */
  document.querySelectorAll('#hs-art .hs-np').forEach(np=>{const b=np.querySelector('.hs-mot'),t=np.previousSibling,g=t&&t.nodeType===3&&!t.data.trim()&&t.previousSibling;if(!b||!g||g.nodeType!==1||!/^(B|STRONG)$/.test(g.tagName)||g.className||!/^[(（]/.test(np.textContent))return;
    const hz=b.textContent,x=hsFiDe(hz);if(!x)return;const e=document.createElement('button'),peu=x.f&&x.f.ty==='peu';e.className=peu?'hs-peu':'hs-per';e.innerHTML=esc(g.textContent)+`<span class="enc ${peu?'jade':'rouge'}"></span>`;e.setAttribute('aria-label',g.textContent+', ouvrir la fiche');e.onclick=()=>hsFiche(hz);g.replaceWith(e);});
  /* Un nom sans mot chinois à côté : le texte du module dit lui-même quelle fiche il ouvre. */
  document.querySelectorAll('#hs-art .hs-fi').forEach(g=>{const k=g.dataset.f,x=hsFiDe(k);if(!x)return;const e=document.createElement('button'),peu=x.f&&x.f.ty==='peu';e.className=(peu?'hs-peu':'hs-per')+(g.textContent.length>14?' long':'');e.innerHTML=esc(g.textContent)+`<span class="enc ${peu?'jade':'rouge'}"></span>`;e.setAttribute('aria-label',g.textContent+', ouvrir la fiche');e.onclick=()=>hsFiche(k);g.replaceWith(e);});
}
const hsArticle=t=>`<small class="hs-cred"><a href="https://en.wikipedia.org/wiki/${encodeURIComponent(t.replace(/ /g,'_'))}" target="_blank" rel="noopener">Vérifier\u00a0: Wikipédia, en anglais</a></small>`;
function hsCredit(c){return `<small class="hs-cred"><a href="https://commons.wikimedia.org/wiki/File:${encodeURIComponent(c[0].replace(/ /g,'_'))}" target="_blank" rel="noopener">Image\u00a0: Wikimedia Commons</a>${c[2]?', '+esc(c[2]):''}, ${c[1]?`<a href="https://creativecommons.org/licenses/by-sa/${(c[1].match(/[\d.]+/)||['4.0'])[0]}/${/ DE$/.test(c[1])?'de/':''}" target="_blank" rel="noopener">${esc(c[1])}</a> (recadrée)`:'domaine public'}</small>`;}
/* Une vie, ou un règne, avec son époque : les souverains au-dessus, les événements en bande. */
function hsVie(o){
  const F=window.FRISE,m=Math.max(3,(o.b-o.a)*.1),A=o.a-m,Z=o.b+m,X=y=>100*(y-A)/(Z-A),n=v=>v.toFixed(2)+'%',L=Math.min(innerWidth,460)-52;
  const R=F.S.map((s,k)=>[s,k]).filter(([s,k])=>k!==o.k&&s[5]<Z&&s[6]>A&&(o.g?s[0]===o.g:(!s[0]||['Wei','Sud','Song'].includes(s[0]))));
  const reg=R.map(([s])=>{const l=Math.max(0,X(s[5])),r=Math.min(100,X(s[6])),w=(r-l)*L/100;return w<7?'':(w>s[2].length*8.4+4?`<b class="m hs-halo" style="left:${n((l+r)/2)};top:9px">${esc(s[2])}</b>`:'')+`<span class="enc gris" style="left:${n(l)};width:${n(r-l)};top:28px;height:11px;border-width:0 ${Math.round(Math.min(26,w*.35))}px 0 ${Math.round(Math.min(14,w*.3))}px"></span>`;}).join('');
  let fin=-1;const ev=o.ev.map(i=>F.V[i]).sort((x,y)=>x[1]-y[1]).filter(v=>(v[2]===null?v[1]:v[2])>=o.a&&v[1]<=o.b).map(v=>{const a=Math.max(A,v[1]),b=Math.min(Z,v[2]===null?v[1]:v[2]),l=X(a),w=Math.max(1.2,X(b)-l),c=l+w/2,lw=100*Math.max(v[0].length*7.4,84)/L;let g=Math.max(0,Math.min(100-lw,c-lw/2));const txt=g>=fin;if(txt)fin=g+lw+2;
    return `<i class="bande" style="left:${n(l)};width:${n(w)}"></i>`+(txt?`<span class="ev hs-halo" style="left:${n(g)};width:${n(lw)};text-align:${c<lw/2?'left':c>100-lw/2?'right':'center'}">${esc(v[0])}<span class="dt">${hsDates({a:v[1],b:v[2]===null?v[1]:v[2]})}</span></span>`:'');}).join('');
  return `<section><h3>${o.t} et son époque</h3><div class="hs-vie hs-soie"><div class="hs-monts"></div><div>${reg}${ev}<b class="hs-halo" style="left:${n(X(o.a))};top:51px;font-size:15px;color:#8E2622">${o.t}</b><span class="enc rouge" style="left:${n(X(o.a))};width:${n(X(o.b)-X(o.a))};top:68px;height:19px"></span><span class="dt hs-halo" style="left:${n(X(o.a))};top:91px">${hsAnn(o.a)}</span><span class="dt hs-halo d" style="left:${n(X(o.b))};top:91px">${hsAnn(o.b)}</span></div></div></section>`;
}
/* « Lín Zéxú » : on colle les syllabes d’un nom, mais chacune garde la couleur de son ton. */
function hsCoupe(m,neutre){if(!m)return [];for(let n=Math.min(6,m.length);n>0;n--){const a=m.slice(0,n);if(SYL.has(pyBare(a))&&(toneOf(a)||neutre===2)){const r=hsCoupe(m.slice(n),neutre&&2);if(r)return [a,...r];}}return neutre?null:hsCoupe(m,1);} /* deuxième essai : un ton neutre après la première syllabe (Lǎma) */
const hsMots=py=>py.split(' ').map(m=>[].concat(...m.split('’').map(q=>hsCoupe(q)||[q])));
function hsSyl(py){return [].concat(...hsMots(py)).join(' ');}
function hsPy(py){return py.split(' ').map(m=>m.split('’').map(q=>(hsCoupe(q)||[q]).map(x=>pinyin(x)).join('')).join('’')).join(' ');}
const HS_FI={h:.56};
/* Fiche d’un peuple : où il vit. [fond, description, noms posés en % ; 1 : le peuple lui-même]. */
const HS_FIC={carte:['nord-est','Carte en relief du Nord-Est',[['Grand Khingan',30,20],['Monts Changbai',74,60],['Pékin',14,84],['Les Jurchens',52,44,1]]],
  'carte-tibet':['tibet-voisins','Carte en relief du plateau tibétain',[['Himalaya',36,82],['Lhassa',55,66],['Sichuan',89,70],['Les Tibétains',56,40,1]]],
  'carte-dogras':['tibet-voisins','Carte en relief de l’Himalaya et du plateau tibétain',[['Ladakh',22,27],['Plateau tibétain',58,42],['Népal',40,82],['Les Dogras',17,52,1]]]};
function hsFiche(hz){
  const x=hsFiDe(hz);if(!x)return;const F=window.FRISE,s=x.s,f=x.f;hsFerme();
  const ev=s?F.V.map((v,i)=>[v,i]).filter(([v])=>v[3]<3&&v[1]<=s[6]&&(v[2]===null?v[1]:v[2])>=s[5]).sort((p,q)=>p[0][3]-q[0][3]).slice(0,2).map(q=>q[1]):f.ev;
  const m=s?s[9]:f.m,ici=m&&m[0]===ctx.m&&m[1]===ctx.i,p=m&&hsPret(m[0]),e=p&&hsEcrans(m[0])[m[1]];
  const im=s?hsPorF(x.k):/^carte/.test(f.im)||!f.im?(f.z?`<span lang="zh">${f.z}</span>`:`<span class="let">${esc(f.n[0])}</span>`):`<img src="img/histoire/${/^p-/.test(f.im)?'frise':'oeuvres'}/${f.im}.webp?v=${BUILD}" alt="">`;
  const cr=s?hsArticle(s[10])+(F.C[s[7]]&&F.C[s[7]][0]?hsCredit(F.C[s[7]]):''):f.cr?hsCredit(Array.isArray(f.cr)?f.cr:[f.cr,'','']):'',nom=s?s[2]:f.n,z=s?s[3]:f.z,py=s?s[4]:f.p;
  const vie=s?hsVie({a:s[5],b:s[6],k:x.k,g:s[0],ev,t:'Son règne'}):f.a!==null&&f.b!==null?hsVie({a:f.a,b:f.b,g:f.g,ev,t:'Sa vie'}):'';
  const ca=f&&HS_FIC[f.im],carte=ca?`<section><h3>Où ils vivent</h3><div class="hs-fi-m"><img src="img/histoire/${ca[0]}.webp?v=${BUILD}" alt="${ca[1]}">${ca[2].map(q=>`<span class="${q[3]?'v':''}" style="left:${q[1]}%;top:${q[2]}%">${q[0]}</span>`).join('')}</div></section>`:'';
  const c=`<div class="hs-fi-t"><div class="hs-fi-i${f&&f.ty==='peu'?' peu':''}${!s&&z.length>3?' l':''}">${im}</div><div><b>${esc(nom)}</b>${z?`<span class="z" lang="zh">${esc(z)}</span> <i>${hsPy(py)}</i>`:''}<p>${s?`${esc(s[1])}, ${hsDates({a:s[5],b:s[6]})}`:f.u}</p></div></div>
    ${carte}${f&&f.noms.length?`<section><h3>Un peuple, trois noms</h3><div class="hs-fi-n">${f.noms.map(q=>`<div><span lang="zh">${q[0]}</span><div><b>${esc(q[2])}</b> ${hsPy(q[1])}<br>${esc(q[3])}</div></div>`).join('')}</div></section>`:''}${vie}
    <section><h3>À savoir</h3>${s?`<div style="line-height:1.5">${esc(s[8])}</div>`:`<ul>${f.f.map(q=>`<li>${q}</li>`).join('')}</ul>`}</section>
    ${f&&f.o?`<div class="hs-fi-o"><b class="h">Ce qu’on en dit</b><div>${f.o}</div></div>`:''}
    <div class="hs-fi-b">${z?`<button onclick="speak('${z}')">${ico('sound')}Écouter</button>`:''}${s?`<button onclick="hsRouleau(${x.k})">Voir sur la grande frise</button>`:''}${e&&!ici?`<button onclick="hsFermeFiche();hsLire('${m[0]}',${m[1]})">Lire\u00a0: ${esc(e[1])}</button>`:''}</div>${cr}`;
  let d=document.getElementById('hs-fiche');const neuf=!d;
  if(neuf){d=document.createElement('section');d.id='hs-fiche';d.className='hs-fiche';d.setAttribute('role','dialog');HS_FOCUS=document.activeElement;}
  d.setAttribute('aria-label','Fiche\u00a0: '+nom);
  d.innerHTML=`<div class="hs-fi-p" role="slider" tabindex="0" aria-label="Hauteur de la fiche" aria-valuemin="30" aria-valuemax="92" aria-valuenow="${Math.round(HS_FI.h*100)}"></div><button class="hs-rond" aria-label="Fermer la fiche" onclick="hsFermeFiche()">${ico('close')}</button><div class="hs-fi-c">${c}</div>`;
  if(neuf)document.body.appendChild(d);document.body.classList.add('hs-fio');hsFiH(HS_FI.h);hsFiPoignee(d);if(neuf)hsFiMot(HS_FOCUS);
  const b=d.querySelector('.hs-rond');if(b.focus)b.focus({preventScroll:true});
}
/* La petite frise se replie sous la fiche (téléphone) : le mot touché reste
   visible entre l’en-tête et la fiche. À la fermeture, le texte ne saute pas. */
function hsFiMot(e){
  const h=document.querySelector('.hs-haut');if(!h||!e||!e.closest||!e.closest('#hs-art')||innerWidth>899)return;
  const r=e.getBoundingClientRect(),a=Math.max(0,h.getBoundingClientRect().bottom)+64,b=innerHeight*(1-HS_FI.h)-34;
  if(r.top<a||r.bottom>b)scrollBy(0,r.top-Math.min(a+20,b-r.height));
}
function hsPorF(k){const F=window.FRISE,s=F.S[k],i=s[7];return i<0?`<span lang="zh">${s[3]}</span>`:`<span class="hr-por" style="background-size:${F.K*100}% ${F.L*100}%;background-position:${100*(i%F.K)/(F.K-1)}% ${100*Math.floor(i/F.K)/(F.L-1)}%"></span>`;}
function hsFiH(h){const d=document.getElementById('hs-fiche');if(!d)return;HS_FI.h=Math.max(.3,Math.min(.92,h));d.style.transition='height .26s ease-out';d.style.height=Math.round(HS_FI.h*innerHeight)+'px';d.querySelector('.hs-fi-p').setAttribute('aria-valuenow',Math.round(HS_FI.h*100));
  /* On peut toujours faire remonter la fin du cours au-dessus de la fiche. */
  const a=document.getElementById('hs-art');if(a)a.style.paddingBottom=Math.round(HS_FI.h*innerHeight)+'px';}
function hsFiPoignee(d){
  const e=d.querySelector('.hs-fi-p');let y0=null,h0=0,m=0;
  e.addEventListener('pointerdown',v=>{y0=v.clientY;h0=d.offsetHeight;m=0;d.style.transition='none';try{e.setPointerCapture(v.pointerId);}catch(_){}});
  e.addEventListener('pointermove',v=>{if(y0===null)return;m=Math.max(m,Math.abs(v.clientY-y0));d.style.height=Math.max(60,Math.min(innerHeight*.92,h0-(v.clientY-y0)))+'px';});
  const up=()=>{if(y0===null)return;y0=null;const h=d.offsetHeight/innerHeight;if(m<6){hsFiH(HS_FI.h>.7?.34:HS_FI.h>.45?.9:.56);return;}if(h<.2){hsFermeFiche();return;}hsFiH(h);};
  e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up);
  e.addEventListener('keydown',v=>{const k={ArrowUp:.1,ArrowDown:-.1}[v.key];if(k){v.preventDefault();hsFiH(HS_FI.h+k);}});
}
function hsFermeFiche(){const d=document.getElementById('hs-fiche');if(!d)return;d.remove();const m=HS_FOCUS&&HS_FOCUS.isConnected&&HS_FOCUS.getBoundingClientRect?HS_FOCUS:null,y=m&&m.getBoundingClientRect().top;document.body.classList.remove('hs-fio');if(m&&scrollY>0)scrollBy(0,m.getBoundingClientRect().top-y);const h=m&&m.closest('#hs-art')&&document.querySelector('.hs-haut'),k=h?m.getBoundingClientRect().top-h.getBoundingClientRect().bottom-12:0;if(k<0)scrollBy(0,k);const a=document.getElementById('hs-art');if(a)a.style.paddingBottom='';if(HS_FOCUS&&HS_FOCUS.isConnected&&HS_FOCUS.focus)HS_FOCUS.focus({preventScroll:true});HS_FOCUS=null;}

/* ---- Après chaque dessin ---- */
let HS_T=null;
function hsMonte(){
  if(!document.getElementById('hs-decor')){const d=document.createElement('div');d.id='hs-decor';d.innerHTML=HS_DEFS;document.body.insertBefore(d,document.body.firstChild);}
  if(view!=='lire'){document.body.classList.remove('hs-lit');hsFerme();hsFermeFiche();}
  if(typeof hrMonte==='function')hrMonte();
  hsRubanMonte();
  if(view==='lire'&&!ctx.x)hsNoms();
  hsRange();hsGlStop();
  const f=hsGlFig();if(f)hsGlPose(f.debut?0:(f.ans.length-1)*100);
  /* Glisser de droite à gauche pour changer d’écran, sauf sur le curseur. */
  const a=document.getElementById('hs-art');
  if(a){
    if(HS_TOURNE){a.classList.add(HS_TOURNE);HS_TOURNE='';}
    a.addEventListener('touchstart',e=>{HS_T=e.touches.length===1&&!e.target.closest('.hs-gliss')?[e.touches[0].clientX,e.touches[0].clientY]:null;},{passive:true});
    /* Le doigt entraîne le texte et la petite frise. */
    a.addEventListener('touchmove',e=>{if(!HS_T||!HS_RU.el||e.touches.length!==1)return;const x=e.touches[0].clientX-HS_T[0],y=e.touches[0].clientY-HS_T[1];if(Math.abs(x)<14||Math.abs(x)<1.8*Math.abs(y))return;
      a.style.transform=`translateX(${x*.6}px)`;hsRuTire(-x/innerWidth);},{passive:true});
    a.addEventListener('touchcancel',()=>{HS_T=null;a.style.transform='';hsRuTire(0);},{passive:true});
    a.addEventListener('touchend',e=>{if(!HS_T)return;const t=e.changedTouches[0],x=t.clientX-HS_T[0],y=t.clientY-HS_T[1];HS_T=null;a.style.transform='';
      if(Math.abs(x)<70||Math.abs(x)<1.8*Math.abs(y)||(x>0&&!ctx.i&&!ctx.x)){hsRuVa();return;}
      if(x<0&&ctx.i<hsPlat(hsMod()).length)hsVa(1);else if(x>0)hsVa(-1);},{passive:true});
  }
}
document.addEventListener('keydown',e=>{if(e.key!=='Escape')return;if(document.getElementById('hs-voile'))hsFerme();else if(document.getElementById('hs-fiche'))hsFermeFiche();else if(HS_RU.open)hsRuOuvre();else hsDezoom();});
