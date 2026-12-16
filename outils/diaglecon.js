/* diaglecon.js — diagnostic des leçons du parcours sous jsdom.
   Monte parcours.html (téléphone puis tablette), charge chaque leçon de
   lecons/, et la parcourt entière : chaque activité, chaque item, une
   première réponse fausse puis la bonne (ou la correction), fin de partie,
   bilan. Contrôle : aucune erreur JS, aucun « undefined » ni « NaN » à
   l’écran, reprise au bon endroit, déblocage par partie, Parcours et plan.
   Usage : NODE_PATH=<dossier contenant jsdom> node outils/diaglecon.js */
'use strict';
const fs=require('fs'),path=require('path');
const {JSDOM,VirtualConsole}=require('jsdom');
const RACINE=path.resolve(__dirname,'..');
let n=0;const echecs=[];
function ok(c,msg){n++;if(!c)echecs.push(msg);}

function monter(tab){
  let html=fs.readFileSync(path.join(RACINE,'parcours.html'),'utf8');
  html=html.replace(/<link[^>]*fonts\.(googleapis|gstatic)[^>]*>/g,'').replace(/<link rel="stylesheet"[^>]*>/g,'')
    .replace(/<script src="([^":]+?)(\?v=[^"]*)?"><\/script>/g,(m,src)=>'<script>'+fs.readFileSync(path.join(RACINE,src),'utf8').replace(/<\/script/gi,'<\\/script')+'\n</script>');
  const erreurs=[];const vc=new VirtualConsole();
  vc.on('jsdomError',e=>{const m=String(e&&e.message||e)+' @ '+String((e&&e.detail&&e.detail.stack)||'').split('\n').slice(0,5).join(' ');if(!/Not implemented|Could not parse CSS/.test(m))erreurs.push(m);});
  const dom=new JSDOM(html,{url:'http://localhost/parcours.html',runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,
    beforeParse(w){w.scrollTo=()=>{};w.speechSynthesis={getVoices:()=>[],speak(){},cancel(){},pause(){},resume(){},addEventListener(){}};
      w.SpeechSynthesisUtterance=function(){};w.matchMedia=q=>({matches:!!tab&&/min-width:900px/.test(q),addEventListener(){},addListener(){}});
      w.HTMLElement.prototype.scrollIntoView=function(){};w.addEventListener('error',ev=>{if(ev.error&&ev.error.stack)erreurs.push('pile : '+ev.error.stack.split('\n').slice(0,4).join(' ← '));});w.AudioContext=undefined;w.innerWidth=tab?1180:390;
      w.Audio=function(){return {play(){return Promise.resolve();},pause(){},addEventListener(){}};};}});
  return new Promise(r=>dom.window.addEventListener('load',()=>setTimeout(()=>r({w:dom.window,erreurs}),20)));
}
const texte=h=>h.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
function propre(w,ou){
  const h=w.document.getElementById('app').innerHTML.replace(/&nbsp;|\u00a0/g,' ');
  ok(h.length>200,ou+' : écran vide');
  ok(!/n’a pas pu s’afficher/.test(h),ou+' : écran d’erreur — '+texte(h).slice(0,200));
  ok(!/\bundefined\b|\bNaN\b|\[object Object\]/.test(texte(h)),ou+' : texte suspect — '+(texte(h).match(/.{0,60}(undefined|NaN|\[object Object\]).{0,40}/)||[''])[0]);
  return h;
}

/* Résout l’activité en cours : une erreur d’abord quand c’est possible, puis la bonne réponse. */
function resoudre(w,A,ou){
  const ev=s=>w.eval(s),st=()=>ev('lxCtxSt()[1]');
  /* Étapes d’une série, de « Appliquer » ou de la suite d’une fiche : chacune comme une activité. */
  const etapes=()=>A.etapes.forEach((e,k)=>{
    ok(ev('lxCtxSt()[0]._k')===k,ou+' étape '+(k+1)+' : mauvaise étape ouverte');
    resoudre(w,Object.assign({},e,{id:A.id,etapes:null}),ou+' étape '+(k+1));});
  if(A.type==='serie'){etapes();return;}
  const T=A.type;let garde=0;
  if(T==='intro'){propre(w,ou);ev('lxSuivante()');return;}
  if(['qcm','vf','choisir'].includes(T)){
    let nc=0;
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
      if(it.corr){
        /* Affirmation fausse : un item sur deux répond « Vrai » puis se trompe
           de correction (à revoir), l’autre répond juste du premier coup. */
        const C=it.corr,mal=nc++%2===0;
        ev(`lxQPick(${mal?0:it.a});lxQVerif()`);let h=propre(w,ou+' item '+(i+1)+' correction ouverte');
        ok(st().r[i].ph===2&&!!st().r[i].faux===mal,ou+' item '+(i+1)+' : choix de la correction non ouvert');
        ok(C.o.every(x=>h.indexOf(x)>=0||h.indexOf(x.replace(/’/g,'&rsquo;'))>=0),ou+' item '+(i+1)+' : corrections absentes de l’écran');
        if(mal){ev(`lxCPick(${(C.a+1)%3});lxQVerif()`);ok(st().r[i].st==='wrong1',ou+' item '+(i+1)+' : mauvaise correction non signalée');propre(w,ou+' item '+(i+1)+' après mauvaise correction');}
        ev(`lxCPick(${C.a});lxQVerif()`);
        ok(st().r[i].st==='correct',ou+' item '+(i+1)+' : bonne correction refusée');
        ok(st().res[i]===(mal?'mi':'ok'),ou+' item '+(i+1)+' : score de la correction faux ('+st().res[i]+')');
        propre(w,ou+' item '+(i+1)+' corrigé');ev('lxQSuite()');return;
      }
      const faux=(it.a+1)%it.o.length;
      ev(`lxQPick(${faux});lxQVerif()`);propre(w,ou+' item '+(i+1)+' après erreur');
      ok(st().r[i].st==='wrong1',ou+' item '+(i+1)+' : première erreur non signalée');
      ev(`lxQPick(${it.a});lxQVerif()`);
      ok(st().r[i].st==='correct',ou+' item '+(i+1)+' : bonne réponse refusée');
      propre(w,ou+' item '+(i+1)+' corrigé');
      ev('lxQSuite()');
    });
    return;
  }
  if(T==='fiche'){
    A.cartes.forEach((c,ci)=>c.lignes.forEach((l,li)=>{ev(`ctx.ouverte='${ci}.${li}';render()`);propre(w,ou+' ligne ouverte');ev(`lxFPick('${ci}.${li}',${li===0?(l.a+1)%3:l.a})`);}));
    ev('lxFVerif()');propre(w,ou+' vérifiée');
    ok(st().res.filter(r=>r==='ko').length===A.cartes.length,ou+' : correction de la fiche');
    ev('lxSuivante()');if(A.etapes)etapes();return;
  }
  if(T==='reperer'){
    A.lignes.forEach(x=>(x.segs||[]).forEach((s,si)=>{if(s.ex||s.k==null)return;ev(`lxRSur('${s.k}');lxRSeg('${x.n}.${si}')`);}));
    propre(w,ou+' surligné');ev('lxRVerif()');propre(w,ou+' vérifié');
    ok(st().res.every(r=>r==='ok'),ou+' : surlignages justes refusés '+JSON.stringify(st().res));
    ev('lxSuivante()');return;
  }
  if(T==='relier'){
    A.groupes.forEach((G,gi)=>{
      propre(w,ou+' groupe '+gi);
      ev('lxLVerif()');propre(w,ou+' incomplet');
      ev('lxLMontrer()');propre(w,ou+' corrigé');
      const r=st().r[gi];
      /* la correction affichée doit être juste */
      const col=[r.ord[0].map(i=>G[i].hz),r.ord[1].map(i=>G[i].py),r.ord[2].map(i=>G[i].fr)];
      ok(Object.entries(r.A).every(([i,j])=>G.some(g=>g.hz===col[0][i]&&g.py===col[1][j])),ou+' : correction fausse');
      ev('lxLSuite()');
    });return;
  }
  if(T==='ordre'){
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
      const r=()=>st().r[i];
      const toks=it.toks.concat(it.extra||[]);
      /* d’abord une étiquette en trop seule : refusée */
      ev(`lxOPose(${it.toks.length});lxOVerif()`);ok(r().st==='wrong1',ou+' item '+(i+1)+' : erreur non signalée');
      ev('lxOOte(0)');
      it.toks.forEach((t,k)=>ev(`lxOPose(${k})`));ev('lxOVerif()');
      ok(r().st==='correct',ou+' item '+(i+1)+' : phrase juste refusée');
      propre(w,ou+' item '+(i+1)+' juste');ev('lxQSuite()');
    });return;
  }
  if(T==='dictee'){
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
      ev(`document.getElementById('lx-dic').value='错';lxDVerif()`);propre(w,ou+' item '+(i+1)+' faux');
      ev(`document.getElementById('lx-dic').value=${JSON.stringify(it.hz)};lxDVerif()`);
      ok(st().r[i].st==='correct',ou+' item '+(i+1)+' : bonne dictée refusée');ev('lxQSuite()');
    });return;
  }
  if(T==='atelier'){
    propre(w,ou+' observer');ev('lxAtE(1)');
    A.ded.forEach((q,k)=>{
      propre(w,ou+' déduire '+(k+1));
      if(q.type==='ranger'){q.morceaux.forEach((m,mi)=>ev(`lxRgOn(${k},${mi});lxRgBoite(${k},${m.b})`));ev(`lxRgVerif(${k})`);}
      else ev(`lxDPick(${k},${q.a});lxDVer(${k})`);
    });
    propre(w,ou+' règle');
    const R=A.regle,pris=[];
    R.ok.forEach((x,nn)=>{const ci=R.chips.findIndex((c,i)=>c===x&&pris.indexOf(i)<0);pris.push(ci);ev(`lxChip(${ci});lxTrou(${nn})`);});
    ev('lxRegleVerif()');const h=propre(w,ou+' fiche');
    ok(/Nouvelle fiche ouverte/.test(h),ou+' : la fiche ne s’affiche pas');
    ok(ev(`!!(S.gram&&S.gram['${A.fiche.gid}']&&S.gram['${A.fiche.gid}'].vu)`),ou+' : la fiche de grammaire ne s’ouvre pas');
    A.fiche.cartes.forEach((c,ci)=>{if(ci)ev('lxCarte(1)');propre(w,ou+' carte '+(ci+1));});
    ev('lxAtE(3)');
    if(A.etapes){etapes();return;}
    A.appl.forEach((it,i)=>{propre(w,ou+' appliquer '+(i+1));ev(`lxQPick(${it.a});lxQVerif()`);ok(ev(`lxCtxSt()[1].r[${i}].st`)==='correct',ou+' appliquer '+(i+1)+' refusé');ev('lxQSuite()');});
    return;
  }
  if(T==='ecrit'){
    if((A.profil||[]).length){propre(w,ou+' profil');ev('lxProfil()');}
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
      ev(`document.getElementById('lx-ec').value='我我我我';lxEVerif()`);propre(w,ou+' item '+(i+1)+' faux');
      ok(st().r[i].st==='wrong1',ou+' item '+(i+1)+' : réponse fausse acceptée');
      ev(`document.getElementById('lx-ec').value=${JSON.stringify(it.exemple)};lxEVerif()`);
      ok(st().r[i].st==='correct',ou+' item '+(i+1)+' : exemple refusé ('+it.exemple+')');
      propre(w,ou+' item '+(i+1)+' juste');ev('lxQSuite()');
    });
    return;
  }
  if(T==='arbre'){
    A.pas.forEach((q,i)=>{
      propre(w,ou+' passage '+(i+1));
      const r=()=>st().r[i],noms=q.poser.filter(x=>!x[2]),mal=noms.length>1&&i%2===0;
      /* une erreur d’abord (deux noms échangés), un passage sur deux */
      q.poser.forEach(x=>{const k=noms.indexOf(x),v=mal&&k>=0&&k<2?noms[1-k][1]:x[1];ev(`lxArbPrend('${v}');lxArbTap('${x[0]}')`);});
      ev('lxArbVerif()');propre(w,ou+' passage '+(i+1)+' vérifié');
      if(mal){ok(r().st==='wrong1'&&r().faux.length===2,ou+' passage '+(i+1)+' : erreur non signalée');
        noms.slice(0,2).forEach(x=>ev(`lxArbPose('${x[0]}','${x[1]}')`));ev('lxArbVerif()');}
      ok(r().st==='correct',ou+' passage '+(i+1)+' : bonnes places refusées '+JSON.stringify(r()));
      propre(w,ou+' passage '+(i+1)+' juste');ev('lxArbSuite()');
    });return;
  }
  if(T==='casse'){
    propre(w,ou+' consigne');ev('lxCasPret(1)');propre(w,ou);
    const S=Object.entries(A.sol).filter(([c])=>!A.donne[c]);
    ok(A.indices.every((x,k)=>ev(`lxIndiceOk(lxCtxSt()[0].arbre,lxCtxSt()[0].sol,lxCtxSt()[0].indices[${k}])`)),ou+' : un indice contredit la solution');
    /* deux noms échangés : refusé, avec au moins un indice contredit */
    S.forEach(([c,n],k)=>{const v=k<2?S[1-k][1]:n;if(k===2){ev(`ctx.slot='${c}';render()`);propre(w,ou+' choix d’un nom');}ev(`lxCasPose('${c}','${v}')`);});
    ev('lxCasInd(0)');propre(w,ou+' indice ouvert');ev('lxCasVerif()');propre(w,ou+' erreur');
    ok(st().r.faux.length===2&&st().r.contre.length>0&&!st().r.fini,ou+' : erreur mal signalée');
    S.slice(0,2).forEach(([c,n])=>ev(`lxCasNom('${n}');lxCasTap('${c}')`));ev('lxCasVerif()');
    ok(st().r.fini===1&&st().res[0]==='mi',ou+' : solution refusée');propre(w,ou+' résolu');ev('lxSuivante()');return;
  }
  if(T==='repondre'){
    A.items.forEach((it,i)=>{
      propre(w,ou+' message '+(i+1));
      ev(`document.getElementById('lx-rp').value=${JSON.stringify(it.ex)};lxRepEnvoie()`);propre(w,ou+' message '+(i+1)+' répondu');
      const r=st().r[i];ok(r.ok,ou+' message '+(i+1)+' : réponse modèle refusée '+JSON.stringify(r.ctrl));
      if(i===0){ev('lxRepRefaire()');propre(w,ou+' réécrire');ev(`document.getElementById('lx-rp').value=${JSON.stringify(it.ex)};lxRepEnvoie()`);}
      ev('lxOralSuite()');
    });return;
  }
  if(T==='oral'||T==='oral_libre'){
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
      ok(!!it.ex,ou+' item '+(i+1)+' : pas de réponse modèle');
      ev(`lxOralJuge([${JSON.stringify(it.ex)}])`);propre(w,ou+' item '+(i+1)+' jugé');
      const r=st().r[i];
      ok(r.ok,ou+' item '+(i+1)+' : réponse modèle refusée '+JSON.stringify(r.ctrl));
      ev('lxOralSuite()');
    });
    return;
  }
  if(T==='conv'){propre(w,ou+' sans IA');ev('lxConvPasser()');return;}
  if(T==='tache'){
    propre(w,ou);
    ev(`document.getElementById('lx-ta').value=${JSON.stringify(A.ex)};lxTache()`);propre(w,ou+' vérifiée');
    ok(st().r.ctl.every(c=>c.ok),ou+' : message modèle refusé '+JSON.stringify(st().r.ctl));
    ok(ev('hanChars('+JSON.stringify(A.ex)+').length')<=A.max_car,ou+' : message modèle trop long');
    ev('lxSuivante()');return;
  }
  if(T==='bilan'){return 'bilan';}
  ok(false,ou+' : type sans résolution dans le diagnostic : '+T);
}

(async()=>{
  const lecons=fs.readdirSync(path.join(RACINE,'lecons')).filter(f=>/\.js$/.test(f));
  for(const tab of [false,true]){
    const {w,erreurs}=await monter(tab);const ev=s=>w.eval(s);
    const ou0=tab?'tablette':'téléphone';
    propre(w,ou0+' Parcours');
    ok(/Parcours/.test(w.document.getElementById('app').innerHTML),ou0+' : titre Parcours');
    ok(!/\d+ ?\/ ?\d+|sur 12\b|g\d{3}/.test(texte(w.document.getElementById('app').innerHTML)),ou0+' : compteur ou code de fiche affiché sur le Parcours');
    ev("ctx.vue='grille';render()");propre(w,ou0+' grille');ev("ctx.vue='chemin';render()");
    [1,3,6].forEach(k=>{ev(`ctx.lv=${k};ctx.sel=null;render()`);propre(w,ou0+' HSK '+k);});
    ev('ctx.lv=2;ctx.sel=0;render()');const ap=propre(w,ou0+' aperçu');
    ok(!/g\d{3}/.test(texte(ap)),ou0+' : code de fiche dans l’aperçu');
    for(const f of lecons){
      ev(fs.readFileSync(path.join(RACINE,'lecons',f),'utf8'));
      const id=f.replace(/\.js$/,'');ev(`lxPrepare('${id}')`);
      const L=ev(`LECONS['${id}']`);
      ev(`go('plan',{l:'${id}'})`);propre(w,ou0+' plan '+id);
      for(let pi=0;pi<L.parties.length;pi++){ev(`ctx.ouv=${pi};render()`);propre(w,ou0+' plan ouvert partie '+(pi+1));}
      for(let pi=0;pi<L.parties.length;pi++){
        const P=L.parties[pi];
        await ev(`lxOuvrir('${id}',${pi},0)`);
        ok(ev('view')==='act',ou0+' : partie '+(pi+1)+' non ouverte');
        (P.ouvre&&P.ouvre.mots||[]).forEach(m=>ok(ev(`!!S.lecons['${id}'].vus['${m}']`),ou0+' : mot '+m+' non ouvert au début de la partie'));
        for(let ai=0;ai<P.acts.length;ai++){
          const A=P.acts[ai],ou=`${ou0} ${A.id}`;
          ok(ev('ctx.a')===ai&&ev('ctx.p')===pi,ou+' : mauvaise activité ouverte ('+ev('ctx.p')+','+ev('ctx.a')+')');
          /* reprise : on quitte au milieu, on revient au même endroit */
          if(ai===2){ev('lxQuitter()');ok(ev('view')!=='act',ou+' : quitter');await ev(`lxReprendre('${id}')`);ok(ev('ctx.a')===ai&&ev('ctx.p')===pi,ou+' : reprise au mauvais endroit');}
          const rb=resoudre(w,A,ou);
          if(rb==='bilan'){await new Promise(r=>setTimeout(r,30));ok(ev('view')==='bilanl',ou+' : le bilan ne s’ouvre pas');}
          ok(ev(`lxFaite('${id}','${A.id}')`)||ai===P.acts.length-1&&ev('view')==='finp',ou+' : activité non terminée');
        }
        if(P.acts[P.acts.length-1].type==='bilan'){propre(w,ou0+' bilan depuis le plan');continue;}
        ok(ev('view')==='finp',ou0+' : pas d’écran de fin de partie '+(pi+1));
        propre(w,ou0+' fin de partie '+(pi+1));
      }
      ev(`go('bilanl',{l:'${id}'})`);const hb=propre(w,ou0+' bilan');
      ok(/Vos activités/.test(hb)&&/Ce que vous avez travaillé/.test(hb),ou0+' : bilan incomplet');
      ev('lxAuParcours()');const hp=propre(w,ou0+' Parcours après la leçon');
      /* Refaire n’efface rien : un passage moins bon ne remplace pas l’ancien. */
      const vf=L.parties.flatMap(P=>P.acts).find(A=>A.type==='vf'&&A.items.some(x=>x.corr));
      if(vf){
        ev(`S.lecons['${id}'].acts['${vf.id}'].score='ok';S.lecons['${id}'].acts['${vf.id}'].res=${JSON.stringify(vf.items.map(()=>'ok'))};ctx.l='${id}'`);
        await ev(`lxRefaire('${vf.id}',1)`);
        ok(ev(`lxFaite('${id}','${vf.id}')`),ou0+' : Refaire a effacé l’activité');
        const sa=()=>ev(`lxA('${id}','${vf.id}')`);
        vf.items.forEach((it,i)=>{
          ev(`lxQPick(${(it.a+1)%2});lxQVerif()`);
          if(it.corr){ev(`lxCPick(${(it.corr.a+1)%3});lxQVerif();lxCPick(${(it.corr.a+2)%3});lxQVerif()`);}
          else ev(`lxQPick(${(it.a+1)%2});lxQVerif()`);
          ok(sa().r[i].st==='revealed',ou0+' refaire item '+(i+1)+' : réponse non donnée après deux erreurs');
          ev('lxQSuite()');
        });
        ok(sa().score==='ok'&&sa().res.every(x=>x==='ok'),ou0+' : un passage moins bon a remplacé le meilleur ('+sa().score+')');
      }
      /* Leçon terminée, puis une partie ajoutée : elle repasse « En cours ». */
      const resume=ev(`pcLecons(2).find(x=>x.id==='${id}')`);
      if(resume){
        const nAct=Object.keys(ev(`S.lecons['${id}'].acts`)).length;
        ev(`S.lecons['${id}'].appris=1`);
        ok(ev(`pcEtat(pcLecons(2).find(x=>x.id==='${id}'))`)==='done',ou0+' : leçon finie non « Terminée »');
        const der=resume.parties[resume.parties.length-1].acts.map(a=>a.id);
        const sauve=ev(`JSON.stringify(S.lecons['${id}'].acts)`);
        ev(`${JSON.stringify(der)}.forEach(a=>{delete S.lecons['${id}'].acts[a];})`);
        ok(ev(`pcEtat(pcLecons(2).find(x=>x.id==='${id}'))`)==='cur',ou0+' : partie ajoutée, leçon encore « Terminée »');
        ok(Object.keys(ev(`S.lecons['${id}'].acts`)).length===nAct-der.length,ou0+' : progression perdue après ajout d’une partie');
        ev(`S.lecons['${id}'].acts=JSON.parse(${JSON.stringify(sauve)});S.lecons['${id}'].appris=1`);
        await ev(`pcLancer('${id}','done')`);
        ok(Object.keys(ev(`S.lecons['${id}'].acts`)).length===nAct&&ev(`Object.values(S.lecons['${id}'].acts).every(a=>a.fini)`),ou0+' : « Refaire » la leçon a effacé la progression');
        ok(ev('view')==='act'&&ev('ctx.p')===0&&ev('ctx.a')===0,ou0+' : « Refaire » n’ouvre pas la première activité');
        propre(w,ou0+' refaire la leçon');
      }
    }
    ok(!erreurs.length,ou0+' : erreurs JS — '+erreurs.slice(0,4).join(' | '));
    w.close();
  }
  console.log(`diaglecon.js — ${lecons.length} leçon(s), ${n} contrôles.`);
  console.log(`Échecs : ${echecs.length}`);echecs.slice(0,60).forEach(e=>console.log('  ✗ '+e));
  process.exit(echecs.length?1:0);
})();
