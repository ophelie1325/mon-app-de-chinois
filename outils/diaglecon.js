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
  const h=w.document.getElementById('app').innerHTML;
  ok(h.length>200,ou+' : écran vide');
  ok(!/n’a pas pu s’afficher/.test(h),ou+' : écran d’erreur — '+texte(h).slice(0,200));
  ok(!/\bundefined\b|\bNaN\b|\[object Object\]/.test(texte(h)),ou+' : texte suspect — '+(texte(h).match(/.{0,60}(undefined|NaN|\[object Object\]).{0,40}/)||[''])[0]);
  return h;
}

/* Résout l’activité en cours : une erreur d’abord quand c’est possible, puis la bonne réponse. */
function resoudre(w,A,ou){
  const ev=s=>w.eval(s),st=()=>ev(`lxA(ctx.l,'${A.id}')`);
  const T=A.type;let garde=0;
  if(T==='intro'){propre(w,ou);ev('lxSuivante()');return;}
  if(['qcm','vf','choisir'].includes(T)){
    A.items.forEach((it,i)=>{
      propre(w,ou+' item '+(i+1));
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
    ev('lxSuivante()');return;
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
    }
    ok(!erreurs.length,ou0+' : erreurs JS — '+erreurs.slice(0,4).join(' | '));
    w.close();
  }
  console.log(`diaglecon.js — ${lecons.length} leçon(s), ${n} contrôles.`);
  console.log(`Échecs : ${echecs.length}`);echecs.slice(0,60).forEach(e=>console.log('  ✗ '+e));
  process.exit(echecs.length?1:0);
})();
