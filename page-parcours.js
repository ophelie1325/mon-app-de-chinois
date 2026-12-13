/* =====================================================================
   page-parcours.js — écran Parcours (piste C), aperçu d’une leçon et
   « Voir le plan », identiques aux maquettes validées le 11 décembre 2026
   (PisteC, Tablette, PisteC-Plan). Les leçons elles-mêmes : page-lecon.js.

   L’index (data-lecons.js, window.PARCOURS) est produit par
   outils/lecons/index.py depuis le programme et les fichiers de leçon.
   ===================================================================== */
const LXZH=['一','二','三','四','五','六','七','八','九','十','十一','十二','十三','十四','十五','十六','十七','十八','十九','二十'];
const PC_TRAIT='<svg viewBox="0 0 160 10" width="150" height="9" aria-hidden="true" style="display:block"><path d="M2 6 C40 2, 90 9, 158 4" stroke="#B8342E" stroke-width="4" fill="none" stroke-linecap="round" opacity=".85"/></svg>';
function pcLanterne(etat,zh,w,h,sansNum){
  const two=zh.length>1;
  return `<svg class="lt ${etat}" viewBox="0 0 48 70" width="${w}" height="${h}" aria-hidden="true" style="flex:none">
    <line class="t" x1="24" y1="0" x2="24" y2="7"/><rect class="c" x="15" y="7" width="18" height="5" rx="1.5"/>
    <ellipse class="b" cx="24" cy="29" rx="19" ry="17"/><ellipse class="r" cx="24" cy="29" rx="10" ry="17"/>
    <rect class="c" x="15" y="46" width="18" height="5" rx="1.5"/><line class="t" x1="24" y1="51" x2="24" y2="66"/>
    ${sansNum?'':`<text class="n" x="24" y="${two?33:34}" text-anchor="middle" font-size="${two?11:15}">${zh}</text>`}</svg>`;
}
function pcNiv(){return (window.PARCOURS&&PARCOURS.niveaux)||{};}
function pcLecons(lv){return pcNiv()[lv]||[];}
function pcToutes(){let n=0;for(const k in pcNiv())if(+k>=2)n+=pcNiv()[k].length;return n;}
function pcEcrites(){let n=0;for(const k in pcNiv())n+=pcNiv()[k].filter(l=>l.id).length;return n;}

/* État d’une leçon, et ce qu’il en reste, depuis la progression. */
function pcEtat(l){
  if(!l.id)return 'none';
  const e=(S.lecons||{})[l.id];
  const n=pcActsFaites(l),tot=pcActsTotal(l);
  /* « Terminée » seulement si toutes les activités actuelles sont faites :
     une partie ajoutée après coup remet la leçon « En cours », sans rien perdre. */
  if(e&&e.appris&&n<tot){delete e.appris;save();}
  if(e&&e.appris)return 'done';
  return n?'cur':'todo';
}
function pcFaite(lid,aid){const e=(S.lecons||{})[lid];return !!(e&&e.acts&&e.acts[aid]&&e.acts[aid].fini);}
function pcActsTotal(l){let n=0;(l.parties||[]).forEach(p=>{n+=p.acts.length;});return n;}
function pcActsFaites(l){let n=0;(l.parties||[]).forEach(p=>p.acts.forEach(a=>{if(pcFaite(l.id,a.id))n++;}));return n;}
function pcReste(l){let m=0;(l.parties||[]).forEach(p=>p.acts.forEach(a=>{if(!pcFaite(l.id,a.id))m+=a.min;}));return m;}
function pcDureeTxt(m){m=Math.round(m);if(m<60)return '≈ '+m+' min';const h=Math.floor(m/60),r=m%60;return '≈ '+h+' h'+(r>=5?' '+String(Math.round(r/5)*5).padStart(2,'0'):'');}
/* Où reprendre : première activité non faite. */
function pcIci(l){
  for(let pi=0;pi<(l.parties||[]).length;pi++){
    const P=l.parties[pi];
    for(let ai=0;ai<P.acts.length;ai++)if(!pcFaite(l.id,P.acts[ai].id))return {pi,ai,P,A:P.acts[ai]};
  }
  return null;
}
function pcEtatTx(l,s){
  if(s==='cur'){const i=pcIci(l);return 'En cours · partie '+((i?i.pi:0)+1)+' sur '+l.parties.length;}
  return s==='done'?'Terminée':s==='todo'?'À faire':'Pas encore écrite';
}
const PC_ETAT_COUL={cur:'#8E2622',done:'#3D7A69',todo:'#776E66',none:'#776E66'};
/* Numéro affiché d’une activité : les introductions et le bilan n’en ont pas. */
function pcNumAct(P,ai){let n=0;for(let k=0;k<=ai;k++)if(P.acts[k].num)n++;return P.acts[ai].num?n:0;}
function pcLeconCourante(){
  const all=[];for(const k in pcNiv())all.push.apply(all,pcNiv()[k]);
  const enCours=all.filter(l=>pcEtat(l)==='cur');
  return enCours.find(l=>l.id===S.lastLesson)||enCours[0]||null;
}

/* ---------- Écran Parcours ---------- */
function vParcours(){
  document.body.classList.add('lx');
  ctx.lv=ctx.lv||((S.settings.level>=2)?S.settings.level:2);
  return LX_TAB?pcTablette():pcTelephone();
}
function pcReprendre(){
  const l=pcLeconCourante();if(!l)return '';
  const i=pcIci(l);if(!i)return '';
  const n=pcNumAct(i.P,i.ai);
  const los=l.parties.map((P,k)=>{const f=P.acts.every(a=>pcFaite(l.id,a.id));
    return `<span aria-hidden="true" style="width:11px;height:11px;transform:rotate(45deg);border-radius:2px;${f?'background:#F0D08A':k===i.pi?'border:2px solid #F0D08A':'border:2px solid rgba(255,255,255,.35)'}"></span>`;}).join('');
  return `<section class="pc-rep">
    <div aria-hidden="true" class="pc-rep-fil">课</div><div aria-hidden="true" class="pc-quad"></div>
    <div style="position:relative;display:flex;gap:10px"><div style="flex:1;min-width:0">
      <div class="pc-rep-s">Reprendre</div><div class="pc-rep-n">第${LXZH[l.n-1]}课</div><div class="pc-rep-t">${esc(l.titre)}</div>
      <div class="pc-rep-d">Partie ${i.pi+1} · ${esc(i.P.titre)}<br>${n?'Activité '+n+' · ':''}${esc(i.A.court||i.A.nom)}</div>
      <div style="display:flex;gap:6px;align-items:center;margin-top:9px">${los}<span style="font-size:12.5px;margin-left:4px;color:#FBEDEA">${pcDureeTxt(pcReste(l))} restantes</span></div>
    </div><img src="img/banban-lit.webp" alt="Bànbàn lit" style="width:96px;height:96px;object-fit:contain;align-self:flex-end;margin-right:-6px"></div>
    <button class="pc-rep-b" onclick="lxReprendre('${l.id}')">Reprendre la leçon</button></section>`;
}
function pcNiveaux(){
  const C=2*Math.PI*12;
  return `<div role="tablist" aria-label="Niveau" class="pc-nivs">${[1,2,3,4,5,6].map(k=>{
    const L=pcLecons(k),on=k===ctx.lv;
    const f=k===1||!L.length?0:L.filter(l=>pcEtat(l)==='done').length/L.length;
    const encours=k>1&&L.some(l=>pcEtat(l)!=='none'&&pcEtat(l)!=='todo');
    return `<button role="tab" aria-selected="${on}" onclick="ctx.lv=${k};ctx.sel=null;render()" style="background:${on?'#FBEDEA':'transparent'};opacity:${k===1?.55:1}">
      <svg viewBox="0 0 30 30" width="30" height="30" aria-hidden="true"><circle cx="15" cy="15" r="12" fill="none" stroke="${k===1?'#C9BBA8':'#EEE4D6'}" stroke-width="3" stroke-dasharray="${k===1?'3 3':'none'}"/>
      <circle cx="15" cy="15" r="12" fill="none" stroke="#B8342E" stroke-width="3" stroke-linecap="round" stroke-dasharray="${(f*C).toFixed(1)} ${C.toFixed(1)}" transform="rotate(-90 15 15)"/>
      <text x="15" y="19.5" text-anchor="middle" font-family="Quicksand, sans-serif" font-weight="700" font-size="12" fill="${on?'#B8342E':'#2C2723'}">${k}</text></svg>
      <span style="font-size:11px;font-weight:600;color:${on?'#8E2622':'#776E66'}">${k===1?'révision':encours?'en cours':' '}</span></button>`;
  }).join('')}</div>`;
}
function pcBascule(h,fs,pad){
  const g=ctx.vue==='grille';
  return `<div role="tablist" aria-label="Affichage" style="display:flex;background:#F3EBDF;border-radius:20px;padding:3px">
    <button role="tab" aria-selected="${!g}" onclick="ctx.vue='chemin';render()" class="pc-bas${g?'':' on'}" style="height:${h}px;font-size:${fs}px;padding:0 ${pad}px">Chemin</button>
    <button role="tab" aria-selected="${g}" onclick="ctx.vue='grille';render()" class="pc-bas${g?' on':''}" style="height:${h}px;font-size:${fs}px;padding:0 ${pad}px">Grille</button></div>`;
}
const PC_HSK1='<div class="pc-hsk1">Le HSK 1 est décrit dans le programme, mais n’a pas de leçons pour l’instant : sa révision est intégrée aux leçons du HSK 2 (mots à réviser, mise en route de 3 minutes).</div>';
function pcSceau(px,fs,pos){return `<span aria-label="Sceau : leçon apprise" class="pc-sceau" style="${pos};width:${px}px;height:${px}px;font-size:${fs}px">已<br>学</span>`;}
function pcCarteStyle(s){
  return `background:${s==='cur'?'#FBEDEA':s==='none'?'#FBF6EE':'#FFFFFF'};border:${s==='cur'?'2px solid #B8342E':s==='none'?'1px dashed #E2D6C4':'1px solid #EEE4D6'}`;
}
function pcTelephone(){
  const lv=ctx.lv,L=pcLecons(lv),W=Math.min(innerWidth||390,620),H=88,xs=[52,W-52];
  let chemin='';
  if(lv!==1&&ctx.vue!=='grille'){
    let d='';
    L.forEach((l,i)=>{const x=xs[i%2],y=i*H+6;if(!i){d='M '+x+' -20 L '+x+' '+y;return;}
      const px=xs[(i-1)%2],py=(i-1)*H+6;d+=' C '+px+' '+(py+48)+', '+x+' '+(y-48)+', '+x+' '+y;});
    chemin=`<div style="position:relative;margin-top:14px;height:${L.length*H+20}px">
      <svg aria-hidden="true" width="${W}" height="${L.length*H+20}" style="position:absolute;left:0;top:0"><path d="${d}" fill="none" stroke="#C6A053" stroke-width="2" stroke-linecap="round"/></svg>
      ${L.map((l,i)=>{const s=pcEtat(l),zh=LXZH[l.n-1];
        return `<div style="position:absolute;left:12px;right:12px;top:${i*H}px;height:88px;display:flex;flex-direction:${i%2?'row-reverse':'row'};gap:4px">
          <div style="width:80px;flex:none;display:flex;justify-content:center;padding-top:6px">${pcLanterne(s,zh,40,58)}</div>
          <button class="pc-lc" onclick="ctx.sel=${i};render()" style="${pcCarteStyle(s)}">
            <span class="pc-lc-n" style="color:${s==='none'?'#A1968A':'#B8342E'}">第${zh}课</span>
            <span class="pc-lc-t" style="color:${s==='none'?'#8F857B':'#2C2723'}">${esc(l.titre)}</span>
            <span class="pc-lc-e" style="color:${PC_ETAT_COUL[s]}">${pcEtatTx(l,s)}</span>
            ${s==='done'?pcSceau(40,16,'right:-8px;top:-12px'):''}</button></div>`;}).join('')}</div>`;
  }
  const grille=lv!==1&&ctx.vue==='grille'?`<div class="pc-grille">${L.map((l,i)=>{const s=pcEtat(l),zh=LXZH[l.n-1];
    return `<button class="pc-gc" onclick="ctx.sel=${i};render()" style="${pcCarteStyle(s)}">
      <span style="display:flex;align-items:center;gap:6px">${pcLanterne(s,zh,24,35,true)}<span class="pc-lc-n" style="font-size:13px;color:${s==='none'?'#A1968A':'#B8342E'}">第${zh}课</span></span>
      <span style="font-weight:700;font-size:14px;line-height:1.2;color:${s==='none'?'#8F857B':'#2C2723'}">${esc(l.titre)}</span>
      <span style="font-size:12px;color:#776E66">${esc(l.gram_court||'programme à détailler')}</span>
      <span style="font-size:12px;color:${PC_ETAT_COUL[s]};font-weight:600;margin-top:auto">${pcEtatTx(l,s)}</span>
      ${s==='done'?pcSceau(40,16,'right:-8px;top:-12px'):''}</button>`;}).join('')}</div>`:'';
  return `<div class="lx pc">
    <div style="display:flex;align-items:center;gap:10px;padding:18px 16px 12px">
      <button class="lx-rond" aria-label="Retour à l’accueil" onclick="nav('home')">${LXI.retour}</button>
      <div><h1 class="pc-h1">Parcours <span class="pc-lu">路</span></h1>${PC_TRAIT}<div style="font-size:13px;color:#776E66">${pcEcrites()} leçon${pcEcrites()>1?'s':''} sur ${pcToutes()} · HSK 2 à 6</div></div></div>
    ${pcReprendre()}
    <div style="margin:18px 16px 0">${pcNiveaux()}</div>
    <div style="display:flex;align-items:center;justify-content:space-between;margin:16px 16px 4px">
      <h2 style="margin:0;font-size:18px">${lv===1?'HSK 1':'HSK '+lv+' · '+L.length+' leçons'}</h2>${pcBascule(36,13,14)}</div>
    ${lv===1?PC_HSK1:''}${chemin}${grille}
    ${ctx.sel!=null&&L[ctx.sel]?pcApercu(L[ctx.sel]):''}
  </div>`;
}
/* Aperçu en bas d’écran : sans code de fiche ni chiffre seul. */
function pcApercu(l){
  const s=pcEtat(l),zh=LXZH[l.n-1];
  const btn=s==='cur'?'Reprendre':s==='done'?'Refaire':s==='todo'?'Commencer':'Pas encore écrite';
  const duree=l.id?(pcDureeTxt(l.duree)+' · '+l.parties.length+' parties'+(s==='cur'?' · reste '+pcDureeTxt(pcReste(l)):'')):'estimée à l’écriture de la leçon';
  return `<button aria-label="Fermer l’aperçu" class="pc-voile" onclick="ctx.sel=null;render()"></button>
    <div class="pc-sheet" role="dialog" aria-label="Aperçu de la leçon">
      <div aria-hidden="true" style="width:40px;height:5px;border-radius:3px;background:#E2D6C4;margin:0 auto 12px"></div>
      <div style="display:flex;gap:12px;align-items:center">
        <div aria-hidden="true" class="pc-rond-n" style="font-size:${zh.length>1?20:28}px">${zh}</div>
        <div style="min-width:0"><div class="pc-lc-n" style="font-size:13px;color:#B8342E">第${zh}课 · HSK ${l.hsk}</div>
          <div style="font-size:20px;font-weight:700;line-height:1.2">${esc(l.titre)}</div>
          <div style="font-size:13px;color:${PC_ETAT_COUL[s]};font-weight:600">${pcEtatTx(l,s)}</div></div></div>
      <dl class="pc-dl"><dt>Grammaire</dt><dd>${l.gram_txt?l.gram_txt:'à fixer dans le programme'}</dd>
        <dt>Situations</dt><dd>${esc(l.situations||'détaillées à l’écriture de la leçon')}</dd>
        <dt>Mots</dt><dd>${l.mots_txt?l.mots_txt:'listés à l’écriture de la leçon'}</dd>
        <dt>Durée</dt><dd>${duree}</dd></dl>
      <div style="display:flex;gap:8px;margin-top:16px">
        <button class="pc-plan-b" ${l.id?'':'disabled'} onclick="${l.id?`go('plan',{l:'${l.id}'})`:''}">Voir le plan</button>
        <button class="pc-go" ${l.id?'':'disabled'} style="background:${l.id?'#B8342E':'#C9BBA8'}" onclick="${l.id?`pcLancer('${l.id}','${s}')`:''}">${btn}</button></div>
    </div>`;
}
function pcLancer(lid,s){
  /* Refaire n’efface rien : on rejoue chaque activité, le meilleur résultat reste. */
  ctx.sel=null;
  if(s==='done')return lxRefaireLecon(lid);
  lxReprendre(lid);
}
/* ---------- Tablette : le chemin à gauche, la leçon à droite ---------- */
function pcTablette(){
  const lv=ctx.lv,L=pcLecons(lv);
  if(ctx.sel==null){const c=pcLeconCourante();ctx.sel=c&&c.hsk===lv?L.indexOf(c):L.findIndex(l=>l.id);}
  const l=L[ctx.sel];
  const liste=lv===1?PC_HSK1:ctx.vue==='grille'?`<div class="pc-grille" style="margin:14px 22px 30px">${L.map((x,i)=>{const s=pcEtat(x),zh=LXZH[x.n-1];
    return `<button class="pc-gc" onclick="ctx.sel=${i};render()" style="${pcCarteStyle(s)}"><span class="pc-lc-n" style="font-size:13px;color:${s==='none'?'#A1968A':'#B8342E'}">第${zh}课</span>
      <span style="font-weight:700;font-size:14px;line-height:1.2;color:${s==='none'?'#8F857B':'#2C2723'}">${esc(x.titre)}</span>
      <span style="font-size:12px;color:${PC_ETAT_COUL[s]};font-weight:600;margin-top:auto">${pcEtatTx(x,s)}</span>${s==='done'?pcSceau(26,10.5,'right:9px;top:12px'):''}</button>`;}).join('')}</div>`
    :`<div style="position:relative;flex:1;overflow:auto;margin-top:6px"><div aria-hidden="true" style="position:absolute;left:52px;top:0;height:${L.length*66}px;width:2px;background:#C6A053"></div>
      ${L.map((x,i)=>{const s=pcEtat(x),zh=LXZH[x.n-1];
        return `<div style="display:flex;align-items:center;gap:10px;height:66px;padding:0 22px 0 32px;position:relative">${pcLanterne(s,zh,42,60)}
          <button class="pc-tl" onclick="ctx.sel=${i};render()" style="${pcCarteStyle(i===ctx.sel&&s!=='cur'?'cur':s)}">
            <span style="display:block;font-weight:700;font-size:14px;color:${s==='none'?'#8F857B':'#2C2723'};white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding-right:32px"><span class="pc-lc-n" style="color:${s==='none'?'#A1968A':'#B8342E'};font-size:12px;margin-right:6px">第${zh}课</span>${esc(x.titre)}</span>
            <span style="display:block;font-size:12px;font-weight:600;color:${PC_ETAT_COUL[s]}">${pcEtatTx(x,s)}</span>
            ${s==='done'?`<span aria-label="Sceau : leçon apprise" class="pc-sceau pc-sceau-p">已<br>学</span>`:''}</button></div>`;}).join('')}</div>`;
  return `<div class="lx pc pc-tab"><aside class="pc-tab-g">
      <div style="display:flex;align-items:center;gap:10px;padding:22px 22px 10px">
        <button class="lx-rond" aria-label="Retour à l’accueil" onclick="nav('home')">${LXI.retour}</button>
        <div><h1 class="pc-h1">Parcours <span class="pc-lu">路</span></h1>${PC_TRAIT}<div style="font-size:13px;color:#776E66">${pcEcrites()} leçon${pcEcrites()>1?'s':''} sur ${pcToutes()} · HSK 2 à 6</div></div></div>
      <div role="tablist" aria-label="Niveau" class="pc-nivt">${[1,2,3,4,5,6].map(k=>`<button role="tab" aria-selected="${k===lv}" onclick="ctx.lv=${k};ctx.sel=null;render()" class="${k===lv?'on':''}${k===1?' r':''}">HSK ${k}${k===1?'<br><span style="font-size:10.5px">révision</span>':''}</button>`).join('')}</div>
      <div style="display:flex;justify-content:flex-end;margin:12px 22px 0">${pcBascule(32,12.5,13)}</div>
      ${liste}</aside>
    <main class="pc-tab-d">${l?pcTabLecon(l):''}</main></div>`;
}
function pcCadre(zh,lv,grand){
  return `<div aria-hidden="true" class="pc-cadre${grand?' g':''}"><div class="pc-lune"><span class="pc-lune-n">第${zh}课</span><span class="pc-lune-h">HSK ${lv}</span></div></div>`;
}
function pcTabLecon(l){
  const s=pcEtat(l),zh=LXZH[l.n-1],i=l.id?pcIci(l):null;
  const n=i?pcNumAct(i.P,i.ai):0;
  const btn=!l.id?'':s==='cur'?`Reprendre : partie ${i.pi+1}${n?', activité '+n:''}`:s==='done'?'Refaire la leçon':'Commencer la leçon';
  const parts=(l.parties||[]).map((P,pi)=>{
    const f=P.acts.every(a=>pcFaite(l.id,a.id)),ici=s==='cur'&&i&&i.pi===pi;
    const nf=P.acts.filter(a=>pcFaite(l.id,a.id)).length;
    const st=f?'Faite':ici?(n?'Activité '+n+' · '+(i.A.court||i.A.sous).toLowerCase():'Vous êtes ici'):'À faire';
    return `<div style="display:flex;align-items:center;gap:14px;padding:10px 14px;border-radius:14px;background:${ici?'#FBEDEA':'#FFFFFF'};border:${ici?'2px solid #B8342E':'1px solid #EEE4D6'}">
      <span aria-hidden="true" style="width:16px;height:16px;flex:none;transform:rotate(45deg);border-radius:3px;${f?'background:#B8342E':ici?'border:3px solid #B8342E':'border:2px solid #D6C7B2'}"></span>
      <div style="flex:1;min-width:0"><div style="font-weight:700;font-size:15px">Partie ${pi+1} · ${esc(P.titre)}</div><div style="font-size:13px;color:#776E66">${esc(P.meta)}</div>
        ${ici?`<div style="height:6px;border-radius:3px;background:#F3DCD6;margin-top:6px;width:260px;max-width:100%"><div style="height:6px;width:${Math.round(nf/P.acts.length*100)}%;border-radius:3px;background:#B8342E"></div></div>`:''}</div>
      ${ici?'<span style="font-size:12px;font-weight:700;color:#fff;background:#B8342E;border-radius:12px;padding:4px 10px">Vous êtes ici</span>':''}
      <span style="font-size:13px;font-weight:600;color:${f?'#3D7A69':ici?'#8E2622':'#776E66'};width:118px;text-align:right">${esc(st)}</span></div>`;}).join('');
  return `<div aria-hidden="true" style="position:absolute;right:20px;top:10px;font-family:'ZCOOL XiaoWei',serif;font-size:220px;line-height:1;color:#B8342E;opacity:.05">课</div>
    <div style="display:flex;gap:26px;align-items:center;position:relative">${pcCadre(zh,l.hsk,true)}
      <div style="min-width:0"><div style="font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:#B8342E;font-weight:700">${s==='cur'?'Leçon en cours':s==='done'?'Leçon apprise':'Leçon'}</div>
        <h2 style="margin:2px 0 4px;font-size:30px;line-height:1.15">${esc(l.titre)}</h2>
        <div style="font-size:15px;color:#5B534C;line-height:1.45">${l.id?`${l.gram_long||''}<br>Mots nouveaux : ${l.mots_txt||''}<br>${pcDureeTxt(l.duree)} en tout${s==='cur'?' · reste '+pcDureeTxt(pcReste(l)):''}`:'Cette leçon n’est pas encore écrite.'}</div>
        ${l.id?`<div style="display:flex;gap:10px;margin-top:12px"><button class="pc-go" style="flex:none;padding:0 26px;font-size:16px" onclick="pcLancer('${l.id}','${s}')">${btn}</button>
          <button class="pc-plan-b" style="flex:none;padding:0 20px" onclick="go('plan',{l:'${l.id}'})">Voir tout le plan</button></div>`:''}</div></div>
    ${l.id?`<div style="background:#FFFDF8;border:1px solid #EEE4D6;border-radius:18px;padding:16px 22px 14px;display:flex;flex-direction:column;gap:8px;position:relative">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><h3 style="margin:0;font-size:17px">Plan de la leçon</h3><span style="font-family:'ZCOOL XiaoWei',serif;font-size:20px;color:#B8342E">课程</span></div>${parts}</div>`:''}
    <img src="img/banban-lit.webp" alt="Bànbàn lit" style="position:absolute;right:44px;bottom:22px;width:120px;height:auto">`;
}

/* ---------- Voir le plan (maquette PisteC-Plan) ---------- */
function vPlan(){
  document.body.classList.add('lx');
  const l=pcTrouve(ctx.l);if(!l)return vParcours();
  const s=pcEtat(l),i=pcIci(l),zh=LXZH[l.n-1];
  if(ctx.ouv==null)ctx.ouv=i?i.pi:0;
  const parts=l.parties.map((P,pi)=>{
    const f=P.acts.every(a=>pcFaite(l.id,a.id)),ici=s==='cur'&&i&&i.pi===pi,open=ctx.ouv===pi;
    const acts=P.acts.map((a,ai)=>{
      const d=pcFaite(l.id,a.id),h=ici&&i.ai===ai,num=pcNumAct(P,ai);
      return `<li><button class="pc-pa" onclick="lxOuvrir('${l.id}',${pi},${ai})" style="border:${h?'2px solid #B8342E':'1px solid #EEE4D6'};background:${h?'#FBEDEA':'#FFFFFF'}">
        <span aria-hidden="true" class="pc-pa-d" style="background:${d?'#3D7A69':'#FFFFFF'};border:${d?'none':h?'2px solid #B8342E':'2px solid #D6C7B2'}">${d?LXI.coche(14):h?'<svg viewBox="0 0 24 24" width="12" height="12"><path d="M8 5v14l11-7z" fill="#B8342E"/></svg>':''}</span>
        <span style="flex:1;min-width:0"><span style="display:block;font-size:14px;font-weight:${h?700:600};line-height:1.3">${num?num+'. ':''}${esc(a.nom)}</span>
          <span style="display:block;font-size:12px;color:#776E66">${esc(a.sous)} · ${a.min<1?'30 s':'≈ '+a.min+' min'}</span></span>
        <span style="font-size:12px;font-weight:700;color:${d?'#3D7A69':'#8E2622'};white-space:nowrap">${d?'Faite':h?'Vous êtes ici':''}</span></button></li>`;}).join('');
    return `<div style="position:relative;background:${ici?'#FFFDF8':'#FFFFFF'};border:${ici?'2px solid #B8342E':'1px solid #EEE4D6'};border-radius:16px">
      <button class="pc-pp" aria-expanded="${open}" onclick="ctx.ouv=${open?-1:pi};render()">
        <span aria-hidden="true" style="width:15px;height:15px;flex:none;transform:rotate(45deg);border-radius:3px;margin-top:4px;${f?'background:#B8342E':ici?'background:#fff;border:3px solid #B8342E':'background:#fff;border:2px solid #D6C7B2'}"></span>
        <span style="flex:1;min-width:0"><span style="display:flex;justify-content:space-between;gap:8px;align-items:baseline">
          <span style="font-weight:700;font-size:15px">Partie ${pi+1} · ${esc(P.titre)}</span>
          ${ici?'<span style="font-size:11.5px;font-weight:700;color:#fff;background:#B8342E;border-radius:10px;padding:3px 8px;white-space:nowrap">Vous êtes ici</span>':`<span style="font-size:12.5px;font-weight:700;color:${f?'#3D7A69':'#776E66'};white-space:nowrap">${f?'Faite':'À faire'}</span>`}</span>
          <span style="display:block;font-size:12.5px;color:#8E2622;font-weight:600;margin-top:2px">${esc(P.meta)}</span>
          <span style="display:block;font-size:13px;color:#5B534C;line-height:1.4;margin-top:2px">${esc(P.desc)}</span></span>
        <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="#776E66" stroke-width="2" stroke-linecap="round" aria-hidden="true" style="flex:none;margin-top:3px;transform:rotate(${open?180:0}deg);transition:transform .2s"><path d="M6 9l6 6 6-6"/></svg></button>
      ${open?`<ol class="pc-open">${acts}</ol>`:''}</div>`;}).join('');
  const lant='<svg viewBox="0 0 48 70" width="13" height="19" aria-hidden="true" style="flex:none;margin-top:1px"><ellipse cx="24" cy="29" rx="19" ry="17" fill="#D9483C"/><rect x="15" y="7" width="18" height="5" fill="#C6A053"/><rect x="15" y="46" width="18" height="5" fill="#C6A053"/><line x1="24" y1="51" x2="24" y2="66" stroke="#C6A053" stroke-width="3"/></svg>';
  const tousMots=ctx.tousMots||l.mots.length<=12;
  const mots=(tousMots?l.mots:l.mots.slice(0,8)).map(w=>`<div class="pc-mot"><div class="zh" style="font-size:19px;line-height:1.2">${esc(w.hz)}</div><div style="font-size:12px;color:#8E2622">${esc(w.py)}</div><div style="font-size:12px;color:#5B534C;line-height:1.3">${esc(w.fr)}</div></div>`).join('');
  const bas=!i?'Refaire la leçon':s==='cur'?`Reprendre : partie ${i.pi+1}${pcNumAct(i.P,i.ai)?', activité '+pcNumAct(i.P,i.ai):''}`:'Commencer la leçon';
  return `<div class="lx pc" style="padding-bottom:100px">
    <div style="display:flex;align-items:center;gap:10px;padding:18px 16px 6px"><button class="lx-rond" aria-label="Retour au parcours" onclick="back()">${LXI.retour}</button>
      <span style="font-size:14px;color:#776E66;font-weight:600">Parcours · HSK ${l.hsk}</span></div>
    <div style="display:flex;flex-direction:column;align-items:center;padding:6px 16px 0;text-align:center">${pcCadre(zh,l.hsk)}
      <h1 style="margin:12px 0 0;font-size:28px;line-height:1.15">${esc(l.titre)}</h1>${PC_TRAIT}
      <div style="font-size:14px;color:#5B534C;margin-top:4px">${pcDureeTxt(l.duree)} en tout${s==='cur'?' · reste '+pcDureeTxt(pcReste(l)):''}</div></div>
    <section style="margin:20px 16px 0"><h2 style="margin:0 0 10px;font-size:17px">Dans cette leçon, vous allez…</h2>
      <ul style="list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:8px">${l.objectifs.map(g=>`<li style="display:flex;gap:10px;align-items:flex-start;font-size:14.5px;line-height:1.4">${lant}<span>${esc(g)}</span></li>`).join('')}</ul></section>
    <section style="margin:24px 16px 0"><div style="display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px"><h2 style="margin:0;font-size:17px">Plan de la leçon</h2><span style="font-family:'ZCOOL XiaoWei',serif;font-size:20px;color:#B8342E">课程</span></div>
      <p style="margin:0 0 10px;font-size:13px;color:#776E66">Touchez une partie pour voir ses activités. Vous pouvez ouvrir n’importe laquelle.</p>
      <div style="position:relative;display:flex;flex-direction:column;gap:10px"><div aria-hidden="true" style="position:absolute;left:21px;top:24px;bottom:24px;width:2px;background:#C6A053"></div>${parts}</div></section>
    <div style="margin:26px 16px 0;display:flex;flex-direction:column;gap:18px"><h2 style="margin:0;font-size:17px">Ce que vous allez apprendre</h2>
      <section><h3 class="pc-h3">Grammaire</h3><div style="background:#F8F7F2;border:1px solid #C9D7EE;border-radius:14px;padding:11px 12px">
        ${l.gram.map(g=>`<div style="font-weight:700;font-size:15px">${esc(g.titre)} : <span class="zh" style="color:#1F4E9E">${esc(g.nom)}</span></div>
        ${g.ex.map(e=>`<div style="display:flex;gap:10px;align-items:flex-start;margin-top:8px"><button class="lx-ecou" aria-label="Écouter" onclick="speak('${jq(e.hz)}')">${LXI.hp}</button>
          <div><div class="zh" style="font-size:17px">${esc(e.hz)}</div><div style="font-size:12.5px;color:#8E2622">${esc(e.py)}</div><div style="font-size:12.5px;color:#776E66">${esc(e.fr)}</div></div></div>`).join('')}
        <a href="grammaire.html?g=${encodeURIComponent(g.id)}" style="display:inline-flex;align-items:center;min-height:44px;font-size:14px;font-weight:700;color:#1F4E9E">Ouvrir la fiche de grammaire</a>`).join('')}</div></section>
      <section><h3 class="pc-h3">Mots nouveaux</h3><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px">${mots}</div>
        ${tousMots?'':`<button class="lx-b3" onclick="ctx.tousMots=1;render()">Voir les autres mots</button>`}
        <p style="margin:6px 0 0;font-size:12.5px;color:#776E66;line-height:1.4">Chaque mot s’ouvre dans Vocabulaire et dans Caractères au début de la partie où il apparaît.</p></section>
      ${l.oral&&l.oral.length?`<section><h3 class="pc-h3">À l’oral</h3><div style="display:flex;flex-direction:column;gap:6px">${l.oral.map(o=>`<div style="display:flex;align-items:baseline;gap:8px;flex-wrap:wrap;font-size:13px;background:#fff;border:1px solid #EEE4D6;border-radius:12px;padding:7px 10px">
        <span class="zh" style="font-size:17px">${esc(o.hz)}</span><span style="color:#8E2622">${esc(o.py)}</span><span style="color:#5B534C">${esc(o.fr)}</span><span style="color:#776E66">· plus neutre : <span class="zh">${esc(o.neutre)}</span></span></div>`).join('')}</div></section>`:''}
      ${l.revision&&l.revision.length?`<section><h3 class="pc-h3">Révision du HSK 1</h3><p style="margin:0;font-size:13.5px;color:#5B534C;line-height:1.5">Des mots du HSK 1 sur le même thème reviennent dans les activités : <span class="zh">${esc((ctx.tousRev?l.revision:l.revision.slice(0,7)).join(', '))}</span>${ctx.tousRev?'.':'… <button class="lx-b3" style="display:inline-flex;align-items:center;padding:0;font-size:13.5px;color:#B8342E !important;text-decoration:none;font-weight:700" onclick="ctx.tousRev=1;render()">Voir tous les mots à réviser</button>'}</p></section>`:''}
    </div>
    <div class="pc-basfixe"><button class="lx-b1" style="box-shadow:0 4px 12px rgba(142,38,34,.25)" onclick="pcLancer('${l.id}','${s}')">${bas}</button></div>
  </div>`;
}
function pcTrouve(id){for(const k in pcNiv()){const l=pcNiv()[k].find(x=>x.id===id);if(l)return l;}return null;}
