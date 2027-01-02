/* diagexos.js — diagnostic des exercices d’Histoire et société sous jsdom.
   Pour chaque fichier histoire/exos/*.js, téléphone puis tablette : chaque
   question jouée juste, fausse et « Je ne sais pas » en touchant les vrais
   boutons ; le suivi des points (deux formes, un autre jour, erreur) ; la
   reprise, les révisions, le bilan, la carte et la fiche gardées.
   Usage : NODE_PATH=<dossier contenant jsdom> node outils/diagexos.js [clé…] */
'use strict';
const fs=require('fs'),path=require('path');
const {JSDOM,VirtualConsole}=require('jsdom');
const R=path.resolve(__dirname,'..'),lit=f=>fs.readFileSync(path.join(R,f),'utf8');
let n=0;const echecs=[];const ok=(c,m)=>{n++;if(!c)echecs.push(m);};
function monter(tab,etat){
  const html=lit('histoire.html').replace(/<link[^>]*fonts\.(googleapis|gstatic)[^>]*>/g,'').replace(/<link rel="stylesheet"[^>]*>/g,'')
    .replace(/<script src="([^":]+?)(\?v=[^"]*)?"><\/script>/g,(m,s)=>'<script>'+lit(s).replace(/<\/script/gi,'<\\/script')+'\n</script>');
  const err=[],vc=new VirtualConsole();
  vc.on('jsdomError',e=>{const m=String(e&&e.message||e);if(!/Not implemented|Could not parse CSS/.test(m))err.push(m);});vc.on('error',e=>err.push(String(e&&e.message||e)));
  const dom=new JSDOM(html,{url:'http://localhost/histoire.html',runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
    w.scrollTo=()=>{};w.speechSynthesis={getVoices:()=>[],speak(){},cancel(){},pause(){},resume(){},addEventListener(){}};w.SpeechSynthesisUtterance=function(t){this.text=t;};
    w.matchMedia=q=>({matches:!!tab&&/min-width:900px/.test(q),addEventListener(){},addListener(){}});w.HTMLElement.prototype.scrollIntoView=function(){};w.AudioContext=undefined;
    if(etat)w.localStorage.setItem('coach-chinois-v2',JSON.stringify(etat));}});
  return new Promise(r=>dom.window.addEventListener('load',()=>setTimeout(()=>r({w:dom.window,err}),20)));
}
function propre(w,ou){
  const h=w.document.getElementById('app').innerHTML.replace(/&nbsp;/g,'\u00a0'),t=h.replace(/<[^>]+>/g,' ');
  ok(h.length>300,ou+' : écran vide');ok(!/n’a pas pu s’afficher/.test(h),ou+' : écran d’erreur — '+(h.match(/mut sm">([^<]*)/)||['',''])[1]);
  ok(!/\bundefined\b|\bNaN\b|\[object Object\]|\bnull\b/.test(h),ou+' : valeur manquante — '+((h.match(/.{50}(undefined|NaN|\[object Object\]|\bnull\b).{30}/)||[''])[0]));
  ok(!/[a-zà-ÿ]'[a-zà-ÿ]/i.test(t),ou+' : apostrophe droite');
  ok(!/[a-zà-ÿ0-9] [:;?!»]|« /.test(h.replace(/<[^>]+>/g,'\n')),ou+' : espace insécable absente — '+((h.replace(/<[^>]+>/g,'\n').match(/.{0,20}[a-zà-ÿ0-9] [:;?!»]|« .{0,20}/)||[''])[0]));
  return h;
}
(async()=>{
  const cles=process.argv.slice(2).length?process.argv.slice(2):fs.readdirSync(path.join(R,'histoire/exos')).filter(f=>/\.js$/.test(f)).map(f=>f.slice(0,-3));
  for(const tab of [0,1])for(const k of cles){
    const id=k.replace(/-\d+$/,''),part=+k.match(/\d+$/)[0],T=(tab?'tablette ':'téléphone ')+k,{w,err}=await monter(tab),ev=s=>w.eval(s),D=w.document;
    const clic=(s,ou)=>{const b=D.querySelector(s);if(!b||b.disabled){ok(false,`${ou} : bouton absent ou inactif ${s}`);return false;}b.click();return true;};
    const c=x=>`[data-c="${x}"]`,b1=ou=>clic('.hx-bas .hs-b1',ou),nsp=ou=>clic('.hx-bas .hs-b2',ou);
    ev(lit('histoire/'+id+'.js'));ev(lit('histoire/exos/'+k+'.js'));
    const X=ev(`HISTEXOS['${k}']`),pts=Object.keys(X.pts),court=!X.q.some(q=>q.g==='fin'),bloc=part?part-1:0;
    ok(ev(`HISTOIRE.prets['${id}'].exos['${part}']`)===pts.length,T+' : catalogue à relancer (index.py)');
    /* Entrées */
    ev(`S.histex={};go('plan',{m:'${id}',o:${bloc}});ctx.o=${part?bloc:-1};render()`);ok(propre(w,T+' plan').includes(`hxOuvre('${k}')`),T+' : entrée absente du plan');
    const der=ev(`${part?'':'hsPlat(HISTMODS[\''+id+'\']).length||'}hsPlat(HISTMODS['${id}']).map(x=>x.k).lastIndexOf(${part-1})`);ev(`go('lire',{m:'${id}',i:${der}})`);const fdp=propre(w,T+' fin de partie');if(!part)ok(fdp.includes(`hxOuvre('${k}')`),T+' : synthèse absente en fin de module');
    /* Pages intercalées : chaque sujet juste après son écran, l’essentiel après le dernier ; rien en bas du texte. */
    if(part){
      const L=ev(`hsPlat(HISTMODS['${id}']).map(x=>[x.e.id,x.k])`),deb=L.findIndex(x=>x[1]===part-1),fin=der;
      ok(!fdp.includes('hxOuvre'),T+' : exercices en bas du texte');
      const pos=()=>ev('ctx.i+"."+(ctx.x|0)'),vu=[],che=[];
      ev(`S.histex={};S.hist={};stack=[];view='plan';ctx={m:'${id}'};go('lire',{m:'${id}',i:${deb}})`);
      let g=0;while(ev('view')==='lire'&&ev('ctx.i')<=fin&&g++<60){che.push(pos());const h0=propre(w,T+' lecture '+pos());
        if(ev('ctx.x')){const P=ev(`hxPauses('${id}','${'${L}'}')`.replace('${L}',L[ev('ctx.i')][0]))[ev('ctx.x')-1];vu.push(P[1]);ok(P[0]===String(part)&&!!D.querySelector('.hx-pause')&&!D.querySelector('.hs-fig'),T+' : page de questions '+pos());
          if(P[1]!=='bilan'){const s=X.sujets.find(z=>z.n===P[1]);ok(s.e===L[ev('ctx.i')][0]&&h0.includes(ev(`esc(${JSON.stringify(s.t)})`)),T+' : sujet mal placé '+s.t);}}
        clic('.hs-bas button[onclick="hsVa(1)"]',T+' lecture');}
      ok(JSON.stringify(vu)===JSON.stringify(X.sujets.map(s=>s.n).concat(court?[]:['bilan'])),T+' : pages intercalées '+vu);
      ok(Object.keys(ev(`hsProg('${id}').lus`)).length===fin-deb+1,T+' : écrans lus');
      const ret=[];g=0;while(g++<60){ev('hsVa(-1)');if(ev('ctx.i')<deb||(pos()===ret[ret.length-1]))break;ret.push(pos());if(pos()===deb+'.0')break;}
      ok(ret.join()===che.slice().reverse().join(),T+' : retour en arrière '+ret+' / '+che);
      /* Depuis la page : répondre, quitter, reprendre, finir, puis retrouver la lecture à l’écran suivant. */
      const e1=L.findIndex(x=>x[0]===X.sujets[0].e);ev(`S.histex={};stack=[];view='plan';ctx={m:'${id}'};go('lire',{m:'${id}',i:${e1}});hsVa(1)`);
      const nq=X.q.filter(q=>q.g==='s1').length;ok(propre(w,T+' page').includes(nq+' questions'),T+' : nombre de questions');
      clic('.hx-bas .hs-b1',T+' commencer');ok(ev('view')==='hxo'&&ev('HXS.L.length')===nq,T+' : la page ne lance pas ses questions');
      ev('hxVerif(1);hxSuite();back()');ok(pos()===e1+'.1'&&propre(w,T+' page reprise').includes('Reprendre'),T+' : quitter ramène à la page');clic('.hx-bas .hs-b1',T+' reprendre');ok(ev('HXS.i')===1,T+' : reprise depuis la page');
      g=0;while(ev('view')==='hxo'&&g++<60)ev('hxVerif(1);hxSuite()');const hb=propre(w,T+' bilan de lecture');ok(hb.includes('Continuer la lecture')&&hb.includes('Relire l’écran')&&!hb.includes('Mes exercices'),T+' : bilan de lecture');
      clic('.hx-bas .hs-b2',T+' relire');ok(ev('view')==='lire'&&pos()===e1+'.0'&&ev('stack.length')===1,T+' : relire l’écran');ev('hsVa(1)');ok(propre(w,T+' page faite').includes('Refaire'),T+' : page déjà faite');clic('.hx-bas .hs-b2',T+' refaire');ok(ev('view')==='hxo',T+' : refaire');
      g=0;while(ev('view')==='hxo'&&g++<60)ev('hxVerif(1);hxSuite()');clic('.hx-bas .hs-b1',T+' continuer la lecture');ok(ev('view')==='lire'&&ev('stack.length')===1&&pos()!==e1+'.1',T+' : suite de la lecture '+pos());
      if(!court){ev(`S.histex={};ctx={m:'${id}',i:${fin},x:2};render()`);let q=propre(w,T+' essentiel');ok(q.includes('Il s’ouvre quand')&&q.includes(`hxLance('${k}','syn')`),T+' : essentiel');
        ev(`HISTEXOS['${k}'].sujets.forEach(s=>{hxE('${k}').fait[s.n]=1;});render();hxLance('${k}','syn');HXS.i=HXS.L.length-1;hxSuite()`);clic('.hx-bas .hs-b1',T+' final');ok(ev(`HXS.g`)==='fin',T+' : exercice final après l’essentiel');ev('HXS.i=HXS.L.length-1;hxSuite()');clic('.hx-bas .hs-b1',T+' fin de partie lue');ok(ev('view')==='lire'&&pos()===(fin+1)+'.0',T+' : partie suivante '+pos());}
      ev(`delete HISTEXOS['${k}'];S.histex={};stack=[];view='plan';ctx={m:'${id}'};go('lire',{m:'${id}',i:${e1},x:1})`);ok(propre(w,T+' en chargement').includes('Les questions arrivent'),T+' : chargement');ev(`HXKO='${k}';render()`);ok(propre(w,T+' hors ligne').includes('Réessayer')&&!!D.querySelector('button[onclick="hsVa(1)"]'),T+' : hors ligne');ev(`HXKO=''`);ev(lit('histoire/exos/'+k+'.js'));
    }
    ev(`go('hxh',{m:'${id}',k:'${k}'})`);let h=propre(w,T+' tableau de bord');ok(X.sujets.every(s=>h.includes(ev(`esc(${JSON.stringify(s.t)})`))),T+' : sujet absent');ok(court?!h.includes('Exercice final')&&!h.includes('Retenir l’essentiel'):h.includes('Il s’ouvre quand'),T+' : exercice final');
    X.sujets.forEach((s,i)=>{ev(`HXO=${i};render()`);propre(w,T+' sujet '+i);});
    /* Jouer une question. mode : juste, faux, nsp. */
    const jouer=(q,mode)=>{
      const ou=`${T} ${q.id} ${q.f} ${mode}`;
      ev(`HXS={k:'${k}',g:'${q.g}',suj:'${q.g}',L:[{q:'${q.id}'}],i:0,cible:null,touche:{},garde:0};hxQuestion();stack=[];view='hxh';ctx={m:'${id}',k:'${k}'};go('hxo',{m:'${id}',k:'${k}'})`);
      propre(w,ou);
      const V=()=>ev('HX.v'),faux=mode==='faux';
      if(!['ANNEE','TROUS','MENTALE'].includes(q.f)&&mode==='nsp'){nsp(ou);}
      else if(q.f==='PLUS'||q.f==='DOC'){ok(D.querySelector('.hx-bas .hs-b1').disabled,ou+' : vérifiable sans réponse');q.o.forEach((o,j)=>{if(!!o[2]!==faux)clic(c('o'+j),ou);});if(q.fig)ok(D.querySelector('.hs-fig'),ou+' : document absent');b1(ou);}
      else if(q.f==='CLASSER'){for(let i=0;i<q.i.length;i++){const j=ev('hxCourant()');clic(c('k'+(faux?(q.i[j][2]+1)%q.c.length:q.i[j][2])),ou);}propre(w,ou+' placé');
        ev('hxPrend(0)');ok(ev('hxCourant()')===0,ou+' : reprendre');clic(c('k'+(faux?(q.i[0][2]+1)%q.c.length:q.i[0][2])),ou);b1(ou);}
      else if(q.f==='RELIER'){const m=q.l.length;q.l.forEach((_,i)=>{clic(c('a'+i),ou);clic(c('b'+(faux?(i+1)%m:i)),ou);});ok(D.querySelectorAll('#hx-rel path').length===m,ou+' : traits');clic(c('a0'),ou);ok(D.querySelectorAll('#hx-rel path').length===m-1,ou+' : trait retiré');clic(c('b'+(faux?1%m:0)),ou);b1(ou);}
      else if(q.f==='CHAINE'){const m=q.l.length,O=[...Array(m).keys()];if(faux){O[m-1]=m;O.reverse();}O.forEach(j=>clic(c('r'+j),ou));clic(c('s'+(m-1)),ou);clic(c('r'+O[m-1]),ou);b1(ou);}
      else if(q.f==='ERREUR'){const e=faux?(q.k+1)%q.l.length:q.k,o=q.o.findIndex(x=>!!x[1]!==faux);ok(!D.querySelector('.hx-corr'),ou+' : correction montrée trop tôt');clic(c('e'+e),ou);b1(ou);propre(w,ou+' correction');clic(c('c'+o),ou);b1(ou);}
      else if(q.f==='CARTE'){ok(!D.querySelector('.hx-map text'),ou+' : noms visibles');const m=q.l.length;if(faux){let u=0;ev('HX.lab').forEach((l,s)=>{for(let z=0;z<l.n;z++){ev(`HX.v.sel=${s}`);ev(`hxTouche(${q.p.length-1-u})`);u++;}});}
        else q.l.forEach((x,j)=>{ev(`HX.v.sel=HX.gr?HX.lab.findIndex(l=>l.t===${JSON.stringify(x[1])}):${j}`);ev(`hxTouche(${j})`);});b1(ou);ok(D.querySelectorAll('.hx-map text').length>=m,ou+' : noms absents après réponse');}
      else if(q.f==='DATE'){q.l.forEach((x,j)=>{clic(c('d'+j),ou);const i=D.querySelector('.hx-fz input');i.value=faux?(x[2]-q.b[0]>q.b[1]-x[2]?q.b[0]:q.b[1]):x[2]+x[3];i.dispatchEvent(new w.Event('input'));i.dispatchEvent(new w.Event('change'));});b1(ou);}
      else if(q.f==='ANNEE'){let g=0;while(!ev('HX.fini')&&g++<80){const x=V().L[V().i],y=q.l[x.j][2],s=ev(`hxSie(${y})`),mal=mode!=='juste'&&x.n===0;propre(w,ou+' date');
          if(mal&&mode==='nsp')nsp(ou);else if(mal&&x.j%2){ok(ev(`hxSiecles(${y})`).includes(s),ou+' : bon siècle absent');clic('.hx-gr2 '+c('s'+ev(`hxSiecles(${y}).find(z=>!hxSieBon(z,${y}))`)),ou);}
          else{clic(c('s'+s),ou);const d=Math.floor(Math.abs(y)/10)*10,de=(Math.abs(s)-1)*100;
            if(mal)clic(c('d'+[0,10,20,30,40,50,60,70,80,90].map(z=>de+z).find(z=>!ev(`hxDecBon(${z},${y})`))),ou);else{clic(c('d'+d),ou);clic(c('a'+Math.abs(y)),ou);ok(D.querySelector('.hx-ret b').textContent.includes('exacte'),ou+' : année');}}
          ok(D.querySelector('.hx-ret p').textContent.includes(ev(`hxAn(${y})`)),ou+' : date non affichée');b1(ou);}ok(g<80,ou+' : sans fin');}
      else if(q.f==='TROUS'){let g=0;while(!ev('HX.fini')&&g++<20){const x=V().L[V().i],p=q.l[x.j],W=p[0].filter(z=>typeof z!=='string'),mal=mode!=='juste'&&x.n===0;propre(w,ou+' paragraphe');ok(D.querySelectorAll('.hx-trou').length===W.length,ou+' : trous');
          if(mal&&mode==='nsp')nsp(ou);else{const O=W.map((_,i)=>i);if(mal)O.push(O.shift());O.forEach(i=>clic(c('m'+i),ou));clic(c('t0'),ou);clic(c('m'+O[0]),ou);b1(ou);}propre(w,ou+' corrigé');b1(ou);}
        ok(g<20&&D.querySelectorAll('.hx-fiche p').length===q.l.length,ou+' : fiche');}
      else{for(let i=0;i<q.i.length;i++){const j=ev('hxCourant()');ok(D.querySelector('.hx-dock .gr').textContent===q.i[j][0],ou+' : phrase');clic(c('k'+(mode==='juste'?q.i[j][2]:(q.i[j][2]+1)%4)),ou);if(i===2){ev('hxAnnule()');i--;const z=ev('hxCourant()');ok(z===j,ou+' : annuler');clic(c('k'+(mode==='juste'?q.i[z][2]:(q.i[z][2]+1)%4)),ou);i++;}}
        ok(ev('hxReste().length')===0,ou+' : tout placer');ev('hxVerif()');propre(w,ou+' corrigé');ok(!!D.querySelector('.feu.depl')===(mode!=='juste'),ou+' : déplacés');ev('hxGarde()');ok(propre(w,ou+' gardée').includes('已学'),ou+' : sceau');}
      propre(w,ou+' après');ok(ev('HX.fini'),ou+' : non terminée');
      const r=ev('HX.R'),P=ev(`hxPtsQ(HX.q)`);ok(P.length>0&&P.every(p=>p in r),ou+' : point sans note');
      ok(mode==='juste'?Object.values(r).every(x=>x):mode==='nsp'?q.f==='MENTALE'||Object.values(r).every(x=>!x):Object.values(r).some(x=>!x),ou+' : notes '+JSON.stringify(r));
      if(!['ANNEE','TROUS','MENTALE'].includes(q.f)){const t=D.querySelector('.hx-ret').textContent;ok(mode==='juste'?t.includes('C’est ça'):!t.includes('C’est ça'),ou+' : verdict');ok(ev('HXS.L.length')===(mode==='juste'?1:2),ou+' : retour de la question');}
    };
    X.q.forEach(q=>['juste','faux','nsp'].forEach(m=>jouer(q,m)));
    /* Règle d’un point : deux formes, puis un autre jour ; une erreur remet à zéro ; même forme deux fois ne suffit pas. */
    ev(`S.histex={};const j0=hxJour;window.__j=100;hxJour=()=>window.__j`);const p=pts.find(c=>!ev(`hxUneForme('${k}','${c}')`)),st=()=>ev(`hxStatut(hxE('${k}').p['${p}'])`),no=(f,o)=>ev(`hxNote('${k}','${p}','${f}',${o})`);
    ok(st()==='vu','point neuf');no('PLUS',true);no('PLUS',true);ok(st()==='une',T+' : même forme');no('CHAINE',true);ok(st()==='conf',T+' : deux formes');no('RELIER',true);ok(st()==='conf',T+' : le même jour ne confirme pas');
    ok(ev(`hxManque('${k}',['${p}']).length`)===0,T+' : à confirmer le même jour');ev('__j=101');ok(ev(`hxManque('${k}',['${p}']).length`)===1,T+' : à confirmer le lendemain');no('PLUS',true);ok(st()==='ok',T+' : acquis');no('PLUS',false);ok(st()==='ko',T+' : erreur');no('PLUS',true);ok(st()==='une',T+' : après erreur');
    /* Un point qui n’a qu’une forme de question : une réussite, puis une autre un autre jour. */
    const u=pts.find(c=>ev(`hxUneForme('${k}','${c}')`));if(u){const su=()=>ev(`hxStatut(hxE('${k}').p['${u}'])`),nu=(f,o)=>ev(`hxNote('${k}','${u}','${f}',${o})`);ev('__j=200');nu('PLUS',true);ok(su()==='conf',T+' : une seule forme, à confirmer');nu('PLUS',true);ok(su()==='conf',T+' : une seule forme, même jour');ev('__j=201');nu('PLUS',true);ok(su()==='ok',T+' : une seule forme, acquis');nu('PLUS',false);ok(su()==='ko',T+' : une seule forme, erreur');
      ev(`hxE('${k}').p['${u}']={f:['PLUS'],j:0,a:0,ko:0}`);nu('PLUS',true);ok(su()==='conf',T+' : une seule forme, ancien état');}
    /* Une vraie séance : première question fausse, elle revient ; reprise ; bilan. */
    ev(`S.histex={};stack=[];view='hxh';ctx={m:'${id}',k:'${k}'};hxLance('${k}','s1')`);const N=X.q.filter(q=>q.g==='s1').length;ok(ev('HXS.L.length')===N,T+' : séance');
    ev('hxVerif(1);hxSuite();back()');ok(propre(w,T+' interrompue').includes('Reprendre')||(ev('HXO=0;render()'),propre(w,T).includes('Reprendre')),T+' : reprise proposée');ev(`hxLance('${k}','s1')`);ok(ev('HXS.i')===1,T+' : reprise à la bonne question');
    let g=0;while(ev('view')==='hxo'&&g++<60)ev('hxVerif(1);hxSuite()');ok(ev('view')==='hxb'&&g<60,T+' : fin de séance');h=propre(w,T+' bilan');ok(h.includes('À revoir')&&h.includes('Relire le passage du cours'),T+' : bilan');
    ok(X.sujets[0].pts.every(c0=>ev(`hxStatut(hxE('${k}').p['${c0}'])`)==='ko'),T+' : tous les points du sujet doivent être vus');
    ok(ev(`hxE('${k}').fait.s1`)===1&&!ev(`hxE('${k}').s`),T+' : sujet travaillé');
    ev(`hxLance('${k}','revoir')`);ok(ev(`HXS.g==='revoir'&&HXS.L.length>0&&HXS.L.length<=8`),T+' : révision');ok(ev(`(()=>{const D=hxD('${k}'),u=new Set([].concat(...HXS.L.map(x=>hxPtsQ(D.q.find(q=>q.id===x.q)))));return HXS.cible.every(c=>u.has(c));})()`),T+' : la révision ne couvre pas tous les points');
    ev('back()');ok(ev('view')==='hxh',T+' : retour au tableau de bord');ev(`hxCours('${X.sujets[0].e}')`);ok(ev('view')==='lire'&&ev('hsPlat(hsMod())[ctx.i].e.id')===X.sujets[0].e,T+' : passage du cours');
    ev(`go('home');render()`);ok(propre(w,T+' accueil').includes('hx-acc'),T+' : Réviser');ev(`go('hxr')`);propre(w,T+' réviser');
    if(!court)['MENTALE','TROUS'].forEach(f=>{ev(`hxGardee('${k}','${f}')`);propre(w,T+' gardée '+f);});
    ev(`go('hxh',{m:'${id}',k:'${k}'});HXS.k='${k}'`);Object.keys(X.termes).forEach(t=>{ev(`hxTerme(${JSON.stringify(t)})`);ok(D.getElementById('hs-voile'),T+' : terme '+t);ev('hsFerme()');});
    /* État abîmé */
    const E=JSON.parse(ev('JSON.stringify(S)'));for(const m of ["'x'","{'"+k+"':5}","{'"+k+"':{p:{"+p+":3,Z9:null},s:{L:3},fait:[]}}"]){const b=await monter(tab,Object.assign({},E,{histex:w.eval('('+m+')')}));b.w.eval(lit('histoire/'+id+'.js'));b.w.eval(lit('histoire/exos/'+k+'.js'));propre(b.w,T+' abîmé '+m);b.w.eval(`go('hxh',{m:'${id}',k:'${k}'})`);propre(b.w,T+' abîmé '+m);b.w.close();}
    ok(!err.length,T+' : erreurs JS — '+err.slice(0,3).join(' | '));w.close();
  }
  console.log(`diagexos.js — ${n} contrôles. Échecs : ${echecs.length}`);[...new Set(echecs)].slice(0,40).forEach(e=>console.log(' ✗ '+e));process.exit(echecs.length?1:0);
})();
