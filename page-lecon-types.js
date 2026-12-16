/* =====================================================================
   page-lecon-types.js — types d’activités ajoutés le 16 décembre 2026
   (leçons 2 et 3), au style des maquettes validées :
   · arbre de famille à compléter pendant une écoute découpée ;
   · casse-tête à écran partagé (arbre / indices) ;
   · publication 朋友圈 avec ses commentaires ;
   · message vocal, et réponses écrites ou dictées dans un fil de messages.
   Les arbres sont des éléments d’interface (cases, traits), décrits par la
   leçon : noeuds {id,x,y,s,hz?,fixe?}, couples [[a,b]], enfants [{p,e}].
   Chargé après page-lecon.js, dont il reprend le cadre et l’état.
   ===================================================================== */

/* --- Fenêtres qui défilent : leur position survit au redessin ---------- */
(function(){
  const avant=render;
  render=function(){
    const cle=()=>view+'/'+ctx.l+'/'+ctx.p+'/'+ctx.a,k=cle(),pos={};
    document.querySelectorAll('[data-garde]').forEach(e=>{pos[e.id]=[e.scrollLeft,e.scrollTop];});
    const r=avant.apply(this,arguments);
    if(k===LXW.cle)Object.keys(pos).forEach(id=>{const e=document.getElementById(id);if(e){e.scrollLeft=pos[id][0];e.scrollTop=pos[id][1];}});
    LXW.cle=cle();
    return r;
  };
})();
const LXW={cle:''};

/* --- Glisser-déposer (doigt ou souris) --------------------------------- */
const LXG={val:null,el:null,x:0,y:0,fin:0};
function lxGPrend(e,val){
  LXG.val=val;LXG.x=e.clientX;LXG.y=e.clientY;LXG.el=null;
  document.addEventListener('pointermove',lxGBouge);
  document.addEventListener('pointerup',lxGLache);
  document.addEventListener('pointercancel',lxGAnnule);
}
function lxGBouge(e){
  if(!LXG.el){
    if(Math.hypot(e.clientX-LXG.x,e.clientY-LXG.y)<7)return;
    const g=document.createElement('div');g.className='lx-fantome zh';g.textContent=LXG.val;document.body.appendChild(g);LXG.el=g;
  }
  e.preventDefault();
  LXG.el.style.left=e.clientX+'px';LXG.el.style.top=e.clientY+'px';
  const s=lxGSous(e);
  document.querySelectorAll('.lx-nd.vise').forEach(n=>n.classList.remove('vise'));
  if(s)s.classList.add('vise');
}
function lxGSous(e){const n=document.elementFromPoint(e.clientX,e.clientY);return n&&n.closest?n.closest('[data-slot]'):null;}
function lxGAnnule(){
  document.removeEventListener('pointermove',lxGBouge);
  document.removeEventListener('pointerup',lxGLache);
  document.removeEventListener('pointercancel',lxGAnnule);
  if(LXG.el){LXG.el.remove();LXG.el=null;LXG.fin=Date.now();}
}
function lxGLache(e){
  const glisse=!!LXG.el,s=glisse?lxGSous(e):null,val=LXG.val;
  lxGAnnule();
  if(!s)return;
  const slot=s.getAttribute('data-slot'),A=lxCtxSt()[0];
  if(A.type==='casse')lxCasPose(slot,val);else if(A.type==='arbre')lxArbPose(slot,val);
}
/* Un toucher qui suit un glisser ne compte pas. */
function lxGVrai(){return Date.now()-LXG.fin>120;}

/* --- L’arbre ------------------------------------------------------------ */
const LXT={cw:76,rh:136,nw:68,nh:84};
function lxSilhouette(s,c){
  return s==='f'?`<svg viewBox="0 0 40 34" width="40" height="34" aria-hidden="true"><path d="M11 13c0-7 4-11 9-11s9 4 9 11v7H11z" fill="${c}"/><circle cx="20" cy="12" r="6.5" fill="#fff" opacity=".35"/><path d="M6 34c0-8 6-12 14-12s14 4 14 12z" fill="${c}"/></svg>`
    :`<svg viewBox="0 0 40 34" width="40" height="34" aria-hidden="true"><circle cx="20" cy="11" r="8" fill="${c}"/><path d="M6 34c0-8 6-12 14-12s14 4 14 12z" fill="${c}"/></svg>`;
}
/* o : {val:{id:texte}, trait:{id:texte}, cl:{id:classe}, tap:'fonction', z:zoom} */
function lxArbre(T,o){
  o=o||{};
  const z=o.z||1,N={};T.noeuds.forEach(n=>{N[n.id]=n;});
  const X=n=>(n.x+.5)*LXT.cw,Y=n=>n.y*LXT.rh+LXT.nh/2+4;
  const W=(Math.max.apply(null,T.noeuds.map(n=>n.x))+1)*LXT.cw,H=Math.max.apply(null,T.noeuds.map(n=>n.y))*LXT.rh+LXT.nh+30;
  const L=[];
  /* Un couple côte à côte est relié au milieu ; un couple séparé par des frères
     et sœurs, [a,b,'bas',x], l’est par-dessous, le cœur à l’abscisse x. */
  const C=(T.couples||[]).map(([a,b,m,x])=>{const A=N[a],B=N[b],bas=m==='bas';
    const cx=bas?(x+.5)*LXT.cw:(X(A)+X(B))/2,cy=bas?A.y*LXT.rh+LXT.nh+18:Y(A)-12,y1=A.y*LXT.rh+LXT.nh;
    L.push(bas?`<path class="bas" d="M${X(A)} ${y1}V${cy}H${X(B)}V${y1}"/>`:`<path d="M${X(A)} ${cy}H${X(B)}"/>`);
    return {a,b,cx,cy};});
  (T.enfants||[]).forEach(f=>{
    const p=f.p.map(i=>N[i]),c=C.find(q=>f.p.indexOf(q.a)>=0&&f.p.indexOf(q.b)>=0);
    const mx=c?c.cx:X(p[0]),y0=c?c.cy:Y(p[0])+LXT.nh/2,yb=(p[0].y+1)*LXT.rh-9;
    const xs=f.e.map(i=>X(N[i]));
    L.push(`<path d="M${mx} ${y0}V${yb}M${Math.min.apply(null,xs.concat(mx))} ${yb}H${Math.max.apply(null,xs.concat(mx))}"/>`);
    f.e.forEach(i=>L.push(`<path d="M${X(N[i])} ${yb}V${N[i].y*LXT.rh+6}"/>`));
  });
  const coeurs=C.map(q=>`<span aria-hidden="true" class="lx-coeur" style="left:${q.cx}px;top:${q.cy}px">♥</span>`).join('');
  const nd=T.noeuds.map(n=>{
    const v=(o.val||{})[n.id]||n.hz||'',t=(o.trait||{})[n.id]||'',cl=(o.cl||{})[n.id]||'';
    const c=n.fixe?'#C9BBA8':v?'#B8342E':'#B9AB98';
    const dedans=`${lxSilhouette(n.s,c)}<span class="v${n.fixe?' fx':' zh'}">${esc(n.fixe||v||'?')}</span>${t?`<span class="t zh">${esc(t)}</span>`:''}`;
    const st=`left:${X(n)-LXT.nw/2}px;top:${n.y*LXT.rh+4}px;width:${LXT.nw}px;min-height:${LXT.nh}px`;
    return o.tap&&!n.fixe?`<button class="lx-nd ${v?'plein':'vide'} ${cl}" data-slot="${n.id}" style="${st}" aria-label="${esc(v||'case vide')}${t?', '+esc(t):''}" onclick="if(lxGVrai())${o.tap}('${n.id}')">${dedans}</button>`
      :`<div class="lx-nd ${v?'plein':'vide'} ${cl}" style="${st}">${dedans}</div>`;
  }).join('');
  return `<div style="width:${W*z}px;height:${H*z}px;margin:0 auto"><div class="lx-arb" style="width:${W}px;height:${H}px;transform:scale(${z})"><svg width="${W}" height="${H}" aria-hidden="true">${L.join('')}</svg>${coeurs}${nd}</div></div>`;
}
/* Arbre déjà rempli, au-dessus d’un exercice. */
function lxArbreVue(T){
  return `<section class="lx-arbw" id="lx-arbv" data-garde="1" aria-label="Arbre de famille">${lxArbre(T,{z:T.z||1,trait:T.trait})}</section>
    <p class="lx-petit" style="margin:-4px 0 0">L’arbre défile au doigt, de gauche à droite. ♥ relie un couple ; les frères et sœurs sont rangés du plus âgé (à gauche) au plus jeune.</p>`;
}

/* --- L’arbre à compléter pendant l’écoute découpée ---------------------- */
LX_TYPES.arbre=function(L,P,A,st){
  ctx.cacheTexte=false;
  lxPArmer(L.id,P._i);
  const N=A.pas.length,i=Math.min(st.i,N-1),pas=A.pas[i];
  const r=st.r[i]=st.r[i]||{n:{},t:{},st:'idle'};
  const done=r.st==='correct'||r.st==='revealed';
  const val={},trait={},cl={};
  (A.donne||[]).forEach(d=>{val[d[0]]=d[1];});
  A.pas.slice(0,i).forEach(q=>q.poser.forEach(x=>{(x[2]?trait:val)[x[0]]=x[1];}));
  Object.keys(r.n).forEach(s=>{val[s]=r.n[s];cl[s]='neuf';});
  Object.keys(r.t).forEach(s=>{trait[s]=r.t[s];if(!cl[s])cl[s]='neuf';});
  if(r.st!=='idle'){
    Object.keys(cl).forEach(s=>{cl[s]=(r.faux||[]).some(f=>f===s)?'ko':'ok';});
  }
  const pris=Object.values(r.n).concat(Object.values(r.t));
  const etq=lxArbEtq(A,i).map(([t,tr])=>`<button class="lx-etq${tr?' tr':''}${ctx.etq===t?' on':''}" ${done||pris.indexOf(t)>=0?'disabled':''} onpointerdown="lxGPrend(event,'${jq(t)}')" onclick="if(lxGVrai())lxArbPrend('${jq(t)}')">${esc(t)}</button>`).join('');
  let fb='';
  if(r.st==='wrong1')fb=lxFb('mi','Pas tout à fait.',(pas.hint||'Réécoutez le passage.')+' Les cases en rouge sont à revoir : touchez-les pour les vider.');
  else if(r.st==='correct')fb=lxFb('ok','C’est juste.',pas.why);
  else if(r.st==='revealed')fb=lxFb('ko','Voici les bonnes places.',pas.why);
  const prets=Object.keys(r.n).length+Object.keys(r.t).length===pas.poser.length;
  return lxEcran(L,P,A,(i+(done?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <div class="lx-passage" id="lx-seg">${lxSegBouton(pas)}</div>
    <section class="lx-arbw" id="lx-arbv" data-garde="1" aria-label="Arbre de famille">${lxArbre(A.arbre,{val,trait,cl,tap:done?'':'lxArbTap',z:LX_TAB?1:.9})}</section>
    ${done?'':`<div class="lx-etqs" aria-label="Étiquettes">${etq}</div><p class="lx-petit" style="margin:0">Placez ${pas.poser.length} étiquettes${pas.poser.some(x=>x[2])?', dont les étiquettes claires, qui décrivent la personne':''}. Il y en a en trop.</p>`}
    ${fb}
    ${done?lxB1(i+1<N?'Passage suivant':'Terminer','lxArbSuite()'):lxB1('Vérifier','lxArbVerif()',!prets)}</div>`);
};
function lxArbEtq(A,i){
  /* Les étiquettes du passage, plus deux intruses prises plus loin ou plus tôt (ordre stable). */
  const p=A.pas[i],e=p.poser.map(x=>[x[1],x[2]?1:0]).concat((p.trop||[]).map(x=>Array.isArray(x)?x:[x,0]));
  return e.sort((a,b)=>(a[1]-b[1])||(a[0]<b[0]?-1:1));
}
function lxSegBouton(pas){
  if(!pas){const [A,st]=lxCtxSt();pas=A.pas&&A.pas[Math.min(st.i,A.pas.length-1)];if(!pas)return '';}
  return `<button class="lx-play" aria-label="${LXP.jeu?'Mettre en pause':'Écouter le passage'}" onclick="lxSegJouer()">${LXP.jeu?LXI.pause():LXI.play()}</button>
    <div style="flex:1;min-width:0"><b>${LXP.jeu?'Écoutez…':'Écoutez le passage'}</b><div class="lx-petit" style="margin:0">${esc(pas.txt||'Réécoutez autant que vous voulez.')}</div></div>
    <div role="group" aria-label="Vitesse" class="lx-vit"><button class="${LXP.vit<1?'on':''}" onclick="lxPVit(.75)">0,75</button><button class="${LXP.vit===1?'on':''}" onclick="lxPVit(1)">1</button></div>`;
}
function lxSegJouer(){
  if(LXP.jeu){lxPPause();return;}
  const [A,st]=lxCtxSt(),pas=A.pas[Math.min(st.i,A.pas.length-1)],P=lxP();
  LXP.t=P.doc._t[pas.de-1][0]+.01;lxPJouer(pas.a);
}
function lxArbPrend(t){ctx.etq=ctx.etq===t?null:t;render();}
function lxArbPose(slot,t){
  const [A,st]=lxCtxSt(),i=st.i,r=st.r[i],tr=lxArbEtq(A,i).find(x=>x[0]===t);
  if(!tr||r.st==='correct'||r.st==='revealed')return;
  /* Une case déjà remplie à un passage précédent ne reçoit plus de nom. */
  const deja=(A.donne||[]).some(d=>d[0]===slot)||A.pas.slice(0,i).some(q=>q.poser.some(x=>x[0]===slot&&!x[2]));
  if(!tr[1]&&deja){toast('Cette personne a déjà son nom.');ctx.etq=null;render();return;}
  const M=tr[1]?r.t:r.n;
  Object.keys(M).forEach(s=>{if(M[s]===t)delete M[s];});
  M[slot]=t;ctx.etq=null;r.faux=(r.faux||[]).filter(s=>s!==slot);
  save();render();
}
function lxArbTap(slot){
  const [A,st]=lxCtxSt(),r=st.r[st.i];
  if(ctx.etq)return lxArbPose(slot,ctx.etq);
  if(r.n[slot]||r.t[slot]){delete r.n[slot];delete r.t[slot];r.faux=(r.faux||[]).filter(s=>s!==slot);save();render();return;}
  toast('Touchez d’abord une étiquette, puis la personne.');
}
function lxArbVerif(){
  const [A,st]=lxCtxSt(),i=st.i,pas=A.pas[i],r=st.r[i];
  const bon=(M,tr)=>pas.poser.filter(x=>!!x[2]===tr).every(x=>M[x[0]]===x[1])&&Object.keys(M).length===pas.poser.filter(x=>!!x[2]===tr).length;
  const f=[];
  [[r.n,false],[r.t,true]].forEach(([M,tr])=>Object.keys(M).forEach(s=>{if(!pas.poser.some(x=>x[0]===s&&!!x[2]===tr&&x[1]===M[s]))f.push(s);}));
  const ok=bon(r.n,false)&&bon(r.t,true);
  r.faux=f;
  if(ok){r.st='correct';beep('ok');}
  else if(r.st==='wrong1'){r.st='revealed';r.n={};r.t={};pas.poser.forEach(x=>{(x[2]?r.t:r.n)[x[0]]=x[1];});r.faux=[];beep('no');}
  else{r.st='wrong1';r.deja=1;beep('no');}
  if(r.st==='correct'||r.st==='revealed')st.res[i]=r.st==='revealed'?'ko':r.deja?'mi':'ok';
  ctx.etq=null;save();render();
}
function lxArbSuite(){
  const [A,st]=lxCtxSt();
  if(LXP.jeu)lxPPause();
  if(st.i+1>=A.pas.length)return lxSuivante();
  st.i++;ctx.etq=null;save();render();
}

/* --- Les liens de parenté, calculés sur l’arbre ------------------------- */
function lxLien(T,ego,alter){
  const N={};T.noeuds.forEach(n=>{N[n.id]=n;});
  const par=i=>{const f=(T.enfants||[]).find(f=>f.e.indexOf(i)>=0);return f?f.p:[];};
  const fr=i=>{const f=(T.enfants||[]).find(f=>f.e.indexOf(i)>=0);return f?f.e.filter(x=>x!==i):[];};
  const h=i=>N[i].s!=='f';
  if((T.couples||[]).some(c=>c.indexOf(ego)>=0&&c.indexOf(alter)>=0&&ego!==alter))return h(alter)?'丈夫':'妻子';
  if(par(ego).indexOf(alter)>=0)return h(alter)?'爸爸':'妈妈';
  if(par(alter).indexOf(ego)>=0)return h(alter)?'儿子':'女儿';
  if(fr(ego).indexOf(alter)>=0){const a=N[alter].x<N[ego].x;return h(alter)?(a?'哥哥':'弟弟'):(a?'姐姐':'妹妹');}
  for(const p of par(ego)){
    if(par(p).indexOf(alter)>=0)return h(p)?(h(alter)?'爷爷':'奶奶'):(h(alter)?'外公':'外婆');
    if(fr(p).indexOf(alter)>=0){if(!h(alter))return h(p)?'姑姑':'阿姨';return h(p)?(N[alter].x<N[p].x?'伯伯':'叔叔'):'舅舅';}
  }
  return '';
}
/* Un indice tient-il avec ce placement {case:nom} ? */
function lxIndiceOk(T,pose,ind){
  const ou={};Object.keys(pose).forEach(s=>{ou[pose[s]]=s;});
  return ind.regles.every(g=>{
    if(g.nb!=null)return T.noeuds.filter(n=>n.id!==ou[g.de]&&g.liens.indexOf(lxLien(T,ou[g.de],n.id))>=0).length===g.nb;
    if(g.puis)return T.noeuds.some(n=>lxLien(T,ou[g.de],n.id)===g.lien&&lxLien(T,ou[g.puis],n.id)===g.alors);
    return (lxLien(T,ou[g.de],ou[g.a])===g.lien)===!g.non;
  });
}

/* --- Le casse-tête : deux fenêtres qui défilent chacune de leur côté ---- */
LX_TYPES.casse=function(L,P,A,st){
  const r=st.r;r.pose=r.pose||Object.assign({},A.donne);r.vus=r.vus||{};
  if(!r.pret)return lxEcran(L,P,A,0,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}${lxB1(Object.keys(r.pose).length>1?'Reprendre le casse-tête':'Commencer','lxCasPret(1)')}</div>`);
  const T=A.arbre,fini=!!r.fini,z=ctx.z||(LX_TAB?1:.82);
  const cl={};
  Object.keys(A.donne).forEach(s=>{cl[s]='donne';});
  (r.faux||[]).forEach(s=>{cl[s]='ko';});
  if(fini)Object.keys(r.pose).forEach(s=>{cl[s]='ok';});
  if(ctx.lum!=null)A.indices[ctx.lum].noms.forEach(n=>{const s=Object.keys(r.pose).find(x=>r.pose[x]===n);if(s)cl[s]=(cl[s]||'')+' lum';});
  const places=Object.values(r.pose),tot=T.noeuds.length;
  const ind=A.indices.map((x,k)=>{
    let h=esc(x.hz);
    x.noms.slice().sort((a,b)=>b.length-a.length).forEach(n=>{h=h.split(n).join('\u0001'+x.noms.indexOf(n)+'\u0002');});
    h=h.replace(/\u0001(\d+)\u0002/g,(m,q)=>{const n=x.noms[+q];
      return `<button class="lx-cn${ctx.nom===n?' on':''}${places.indexOf(n)>=0?' mis':''}" onpointerdown="event.stopPropagation();lxGPrend(event,'${n}')" onclick="event.stopPropagation();if(lxGVrai())lxCasNom('${n}')">${n}</button>`;});
    const ko=(r.contre||[]).indexOf(k)>=0;
    return `<li class="${r.vus[k]?'vu':''}${ko?' ko':''}${ctx.lum===k?' lum':''}" onclick="lxCasInd(${k})"><span class="n" aria-hidden="true">${r.vus[k]?LXI.coche(13,'#776E66'):k+1}</span>
      <div style="flex:1;min-width:0"><div class="zh h">${h}</div>${ctx.lum===k?`<div class="lx-py">${esc(x.py)}</div>`:''}</div></li>`;
  }).join('');
  let msg='';
  if(fini)msg=r.montre?lxFb('ko','Voici la solution.',A.solution):lxFb('ok','Bravo, tout le monde est à sa place.',A.solution);
  else if(r.faux&&r.faux.length)msg=lxFb('mi','Pas encore.',`Les cases en rouge sont à revoir, et les indices en rouge ne tiennent pas. ${r.essais===1?'Il vous reste deux vérifications.':'Il vous reste une vérification.'}`);
  const bas=fini?lxB1('Continuer','lxSuivante()'):lxB1('Vérifier','lxCasVerif()',places.length<tot);
  let choix='';
  if(ctx.slot&&!fini){
    const libres=T.noeuds.map(n=>A.sol[n.id]).filter(n=>places.indexOf(n)<0).sort();
    choix=`<button class="pc-voile" aria-label="Fermer" onclick="ctx.slot=null;render()"></button><div class="pc-sheet" role="dialog" aria-label="Choisir un nom"><b>Qui est-ce ?</b>
      <div class="lx-etqs" style="margin-top:10px">${libres.map(n=>`<button class="lx-etq" onclick="lxCasPose('${ctx.slot}','${n}')">${n}</button>`).join('')}</div>
      ${r.pose[ctx.slot]?`<button class="lx-b2" style="margin-top:12px" onclick="lxCasOte('${ctx.slot}')">Vider la case</button>`:''}</div>`;
  }
  const part=ctx.part||52;
  return `<div class="lx lx-casse${LX_TAB?' tab':''}">${lxEntete(L,P)}
    <div class="lx-cd">
      <section class="lx-cw" id="lx-cw-a" data-garde="1" aria-label="L’arbre" style="${ctx.plein?'flex:1 1 100%':`flex:0 0 ${part}%`}">${lxArbre(T,{val:r.pose,cl:cl,tap:fini?'':'lxCasTap',z:z})}</section>
      <div class="lx-cz"><button class="lx-rond" aria-label="Réduire l’arbre" onclick="lxCasZoom(-.12)">−</button><button class="lx-rond" aria-label="Agrandir l’arbre" onclick="lxCasZoom(.12)">+</button><button class="lx-rond" aria-label="${ctx.plein?'Revoir les indices':'Arbre en plein écran'}" onclick="ctx.plein=!ctx.plein;render()">${ctx.plein?'⤡':'⤢'}</button></div>
      ${ctx.plein?'':`<div class="lx-cbar" role="separator" aria-label="Tirez pour agrandir une fenêtre" onpointerdown="lxCasBarre(event)"><span></span></div>
      <section class="lx-cw ind" id="lx-cw-i" data-garde="1" aria-label="Les indices">${msg}<ol>${ind}</ol><button class="lx-b3" onclick="lxCasPret(0)">Revoir la consigne</button></section>`}
    </div>
    <div class="lx-cbas">${ctx.nom?`<p class="lx-note" style="margin:0 0 6px">Touchez maintenant la case de <b class="zh">${ctx.nom}</b>.</p>`:''}${bas}</div>${choix}</div>`;
};
function lxCasPret(v){const [A,st]=lxCtxSt();st.r.pret=v;save();render();}
function lxCasZoom(d){ctx.z=Math.max(.5,Math.min(1.5,(ctx.z||(LX_TAB?1:.82))+d));render();}
function lxCasNom(n){ctx.nom=ctx.nom===n?null:n;render();}
function lxCasInd(k){const [A,st]=lxCtxSt(),r=st.r;if(ctx.lum===k){ctx.lum=null;}else{ctx.lum=k;r.vus[k]=r.vus[k]?0:1;}save();render();}
function lxCasTap(s){
  const [A,st]=lxCtxSt();
  if(A.donne[s]){toast('Cette personne est placée d’avance.');return;}
  if(ctx.nom){lxCasPose(s,ctx.nom);return;}
  ctx.slot=s;render();
}
function lxCasPose(s,n){
  const [A,st]=lxCtxSt(),r=st.r;
  if(r.fini||A.donne[s]||Object.values(A.donne).indexOf(n)>=0){ctx.nom=null;render();return;}
  Object.keys(r.pose).forEach(x=>{if(r.pose[x]===n)delete r.pose[x];});
  r.pose[s]=n;r.faux=(r.faux||[]).filter(x=>x!==s);r.contre=[];
  ctx.nom=null;ctx.slot=null;save();render();
}
function lxCasOte(s){const [A,st]=lxCtxSt();delete st.r.pose[s];ctx.slot=null;save();render();}
function lxCasVerif(){
  const [A,st]=lxCtxSt(),r=st.r;
  r.essais=(r.essais||0)+1;
  r.faux=A.arbre.noeuds.map(n=>n.id).filter(s=>r.pose[s]!==A.sol[s]);
  r.contre=A.indices.map((x,k)=>lxIndiceOk(A.arbre,r.pose,x)?-1:k).filter(k=>k>=0);
  if(!r.faux.length){r.fini=1;st.res=[r.essais>1?'mi':'ok'];beep('ok');}
  else{beep('no');if(r.essais>=3){r.fini=1;r.montre=1;r.pose=Object.assign({},A.sol);r.faux=[];r.contre=[];st.res=['ko'];}}
  ctx.nom=null;ctx.lum=null;ctx.plein=false;save();render();
  const w=document.getElementById('lx-cw-i');if(w)w.scrollTop=0;
}
/* La barre entre les deux fenêtres se tire. */
function lxCasBarre(e){
  e.preventDefault();
  const b=document.querySelector('.lx-cd').getBoundingClientRect(),w=document.getElementById('lx-cw-a');
  const bouge=ev=>{const p=LX_TAB?(ev.clientX-b.left)/b.width:(ev.clientY-b.top)/b.height;ctx.part=Math.max(20,Math.min(78,p*100));w.style.flex='0 0 '+ctx.part+'%';};
  const fin=()=>{document.removeEventListener('pointermove',bouge);document.removeEventListener('pointerup',fin);document.removeEventListener('pointercancel',fin);};
  document.addEventListener('pointermove',bouge);document.addEventListener('pointerup',fin);document.addEventListener('pointercancel',fin);
}

/* --- Publication 朋友圈 -------------------------------------------------- */
function lxPyq(L,P){
  const d=P.doc,q=d.pyq,per=w=>(d.perso||[]).find(p=>p.id===w)||{};
  const ph=d.lignes.slice(0,q.n),com=d.lignes.slice(q.n),moi=per(ph[0].w);
  const hp=l=>`<button class="lx-mhp" aria-label="Écouter" onclick="lxDire('${jq(l.hz)}')">${LXI.hp}</button>`;
  return `<section class="lx-pyq" id="lx-pyq" data-garde="1" aria-label="Publication et commentaires">
    <div class="couv">${lxImage(L.id,q.couv)}<span class="nm zh">${esc(moi.hz)}</span><span class="lx-pav" style="background:${moi.coul}">${esc(moi.av)}</span></div>
    <div class="post"><span class="lx-pav" style="background:${moi.coul}">${esc(moi.av)}</span><div style="flex:1;min-width:0"><b class="zh nom">${esc(moi.hz)}</b>
      ${ph.map(l=>`<div class="l"><div class="zh">${esc(l.hz)} ${hp(l)}</div><div class="lx-py">${esc(l.py)}</div></div>`).join('')}
      <div class="ph">${q.photos.map(i=>lxImage(L.id,i)).join('')}</div>
      <div class="hr"><span>${esc(q.heure)}</span><span aria-hidden="true" class="pts">••</span></div>
      <div class="com">${com.map(l=>`<div class="l"><div class="zh"><b class="nom">${esc(per(l.w).hz)}</b>${l.re?` 回复 <b class="nom">${esc(per(l.re).hz)}</b>`:''}：${esc(l.hz)} ${hp(l)}</div><div class="lx-py">${esc(l.py)}</div></div>`).join('')}</div>
    </div></div></section>`;
}

/* --- Message vocal : on l’entend, le texte ne s’affiche qu’après -------- */
function lxVocal(it,done){
  const v=it.voc,n=Math.max(2,Math.round(hanChars(it.hz).length*.3));
  return `<div class="lx-voc"><span class="lx-pav" style="background:${v.coul}">${esc(v.av)}</span><div style="min-width:0"><span class="zh lx-pet">${esc(v.hz)}</span>
    <button class="bul" style="width:${Math.min(230,92+n*11)}px" aria-label="Écouter le message vocal de ${esc(v.nom)}" onclick="lxDire('${jq(it.hz)}')"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="#2C2723" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M7 10.5a3 3 0 0 1 0 3M11 8a7 7 0 0 1 0 8M15 5.5a11 11 0 0 1 0 13"/></svg><span>${n}″</span></button>
    ${done?`<div class="txt"><div class="zh">${esc(it.hz)}</div><div class="lx-py">${esc(it.py)}</div>${it.fr?`<div class="lx-fr">${esc(it.fr)}</div>`:''}</div>`:''}</div></div>`;
}

/* --- Répondre dans un fil de messages, en écrivant ou en dictant -------- */
LX_TYPES.repondre=function(L,P,A,st){
  const N=A.items.length,i=Math.min(st.i,N-1),it=A.items[i],r=st.r[i]=st.r[i]||{};
  const ecoute=ctx.ecoute===i;
  const bul=(x,q,vu)=>x.voc?lxVocal(x,vu):`<div class="lx-bulr"><span class="lx-pav" style="background:${A.contact.coul}">${esc(A.contact.av)}</span><div class="b"><span class="zh">${esc(x.hz)}</span> <button class="lx-mhp" aria-label="Écouter" onclick="lxDire('${jq(x.hz)}')">${LXI.hp}</button><div class="lx-py">${esc(x.py)}</div></div></div>`;
  const fil=A.items.slice(Math.max(0,i-2),i).map((x,k)=>{const q=st.r[Math.max(0,i-2)+k]||{};return bul(x,q,true)+(q.trans?`<div class="lx-bulm zh">${esc(q.trans)}</div>`:'');}).join('');
  const ctrl=r.ctrl?`<section class="lx-carte lx-compris"><div class="lx-ctrl" style="border-top:none;padding-top:0">${r.ctrl.map(c=>`<span><span class="lx-pas ${c.ok?'ok':'ko'}">${c.ok?LXI.coche(12):''}</span>${c.txt}</span>`).join('')}</div>${r.ok?'':`<div class="lx-petit" style="margin:6px 0 0">Une réponse possible : <span class="zh">${esc(it.ex)}</span></div>`}</section>`:'';
  const ia=r.ia?`<section class="lx-ia"><div>Le retour du correcteur</div><p>${esc(r.ia)}</p><p class="av">${LX_AV_IA}</p></section>`:'';
  return lxEcran(L,P,A,(i+(r.fait?1:0))/N,`<div class="lx-corps">${lxMeta(A)}${lxConsigne(A)}
    <section class="lx-fil"><div class="tete zh">${esc(A.contact.hz)}</div>${fil}${bul(it,r,!!r.fait)}${r.trans?`<div class="lx-bulm zh">${esc(r.trans)}</div>`:''}</section>
    ${r.err?lxFb('mi','Le micro n’a rien donné.',esc(r.err)):''}${ctrl}${ia}
    ${r.fait?`<div class="lx-duo"><button class="lx-b2" onclick="lxRepRefaire()">Réécrire</button>${lxB1(i+1<N?'Message suivant':'Terminer','lxOralSuite()')}</div>
      ${r.ok?'':'<button class="lx-b3" onclick="lxOralConteste()">Je pense que c’est juste</button>'}`
      :`<div class="lx-envoi"><button class="lx-rond" aria-label="${ecoute?'Arrêter':'Dicter'}" style="${ecoute?'background:#FBEDEA':''}" onclick="lxRepMic()">${LXI.micro.replace(/34/g,'22').replace('#fff','#2C2723')}</button>
        <input id="lx-rp" class="lx-champ" lang="zh-CN" autocomplete="off" placeholder="${ecoute?'Je vous écoute…':'Votre réponse'}" value="${esc(r.brouillon||'')}" onkeydown="if(event.key==='Enter')lxRepEnvoie()">
        <button class="lx-b1" onclick="lxRepEnvoie()">Envoyer</button></div>`}</div>`);
};
function lxRepEnvoie(){
  const e=document.getElementById('lx-rp'),t=e?e.value.trim():'';
  if(!t)return toast('Écrivez d’abord votre réponse.');
  lxOralJuge([t]);
}
function lxRepMic(){
  if(ctx.ecoute!=null){ecouteStop();return;}
  const [A,st]=lxCtxSt(),i=st.i,r=st.r[i];
  ctx.ecoute=i;render();
  ecouterMoi({duree:9000,onresult:alts=>{ctx.ecoute=null;r.brouillon=alts[0];r.err='';save();render();},
    onerror:c=>{ctx.ecoute=null;r.err=ecouteErreur(c);save();render();}});
}
function lxRepRefaire(){const [A,st]=lxCtxSt(),r=st.r[st.i];st.r[st.i]={brouillon:r.trans};save();render();}
