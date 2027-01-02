/* diaghist.js — diagnostic d’Histoire et société sous jsdom.
   Téléphone puis tablette : l’entrée et ses deux onglets, chaque époque,
   chaque famille, puis chaque module codé : plan, tous les écrans, les
   mots (feuille, pinyin contrôlé par pinyinCheck, garde au carnet), les
   villes des cartes, le curseur, la reprise, la fin, les sources.
   Usage : NODE_PATH=<dossier contenant jsdom> node outils/diaghist.js */
'use strict';
const fs=require('fs'),path=require('path');
const {JSDOM,VirtualConsole}=require('jsdom');
const R=path.resolve(__dirname,'..'),lit=f=>fs.readFileSync(path.join(R,f),'utf8');
let n=0;const echecs=[];const ok=(c,m)=>{n++;if(!c)echecs.push(m);};
/* Le fond d’une carte et son dessin doivent couvrir la même zone : une même image garde le même cadre partout (champ im si la vue est recadrée). */
{const cadre={};fs.readdirSync(path.join(R,'histoire')).filter(f=>f.endsWith('.js')).forEach(f=>{const m=lit('histoire/'+f).match(/\]=(\{[\s\S]*\});?\s*$/);if(!m)return;
  (function voir(o){if(!o||typeof o!=='object')return;if(!Array.isArray(o)&&(o.type==='carte'||o.type==='glisse')&&o.img){const c=(o.im||o.vb.split(' ').map(Number)).join(' ');(cadre[o.img]=cadre[o.img]||{});(cadre[o.img][c]=cadre[o.img][c]||[]).push(f+' « '+o.t+' »');}Object.values(o).forEach(voir);})(JSON.parse(m[1]));});
  Object.entries(cadre).forEach(([img,c])=>ok(Object.keys(c).length===1,'carte décalée : '+img+' est posée sur des zones différentes — '+JSON.stringify(c)));}
function monter(tab,etat){
  const html=lit('histoire.html').replace(/<link[^>]*fonts\.(googleapis|gstatic)[^>]*>/g,'').replace(/<link rel="stylesheet"[^>]*>/g,'')
    .replace(/<script src="([^":]+?)(\?v=[^"]*)?"><\/script>/g,(m,s)=>'<script>'+lit(s).replace(/<\/script/gi,'<\\/script')+'\n</script>');
  const err=[],vc=new VirtualConsole();
  vc.on('jsdomError',e=>{const m=String(e&&e.message||e);if(!/Not implemented|Could not parse CSS/.test(m))err.push(m);});vc.on('error',e=>err.push(String(e&&e.message||e)));
  const dom=new JSDOM(html,{url:'http://localhost/histoire.html',runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc,beforeParse(w){
    w.scrollTo=()=>{};w.__dit=[];w.speechSynthesis={getVoices:()=>[],speak(u){w.__dit.push(u.text);},cancel(){},pause(){},resume(){},addEventListener(){}};w.SpeechSynthesisUtterance=function(t){this.text=t;};
    w.matchMedia=q=>({matches:!!tab&&/min-width:900px/.test(q),addEventListener(){},addListener(){}});w.HTMLElement.prototype.scrollIntoView=function(){};w.AudioContext=undefined;
    if(etat)w.localStorage.setItem('coach-chinois-v2',JSON.stringify(etat));}});
  return new Promise(r=>dom.window.addEventListener('load',()=>setTimeout(()=>r({w:dom.window,err}),20)));
}
function propre(w,ou){
  const h=w.document.getElementById('app').innerHTML.replace(/&nbsp;/g,'\u00a0'),t=h.replace(/<[^>]+>/g,' ');
  ok(h.length>300,ou+' : écran vide');ok(!/n’a pas pu s’afficher/.test(h),ou+' : écran d’erreur');
  ok(!/\bundefined\b|\bNaN\b|\[object Object\]|\bnull\b/.test(h),ou+' : valeur manquante — '+((h.match(/.{50}(undefined|NaN|\[object Object\]|\bnull\b).{30}/)||[''])[0]));
  ok(!/[a-zà-ÿ]'[a-zà-ÿ]/i.test(t),ou+' : apostrophe droite — '+((t.match(/.{15}[a-zà-ÿ]'[a-zà-ÿ].{15}/i)||[''])[0]));
  ok(!/[a-zà-ÿ0-9] [:;?!»]|« /.test(t.replace(/\s*\n\s*/g,'\n')),ou+' : espace insécable absente — '+((t.match(/.{20}[a-zà-ÿ0-9] [:;?!»]|« .{20}/)||[''])[0]));
  return h;
}
const compte=(h,re)=>(h.match(re)||[]).length;
(async()=>{
  for(const tab of [0,1]){
    const {w,err}=await monter(tab),ev=s=>w.eval(s),T=tab?'tablette':'téléphone';
    const H=ev('HISTOIRE'),D=w.document;
    let h=propre(w,T+' entrée');
    ok(!/class="hs-ep-b" aria-expanded="true"/.test(h)&&!/class="hs-t-\w+"[^>]*aria-pressed="true"/.test(h)&&!h.includes('hs-mods'),T+' : une époque est déjà ouverte à l’arrivée');
    ok(H.epoques.length===6&&compte(h,/class="hs-ep /g)===6,T+' : six époques');
    ok(compte(h,/class="hs-toile/g)===1,T+' : la peinture qui ouvre la grande frise');
    H.epoques.forEach((e,i)=>{ev(`HSUI.ep=${i};render()`);const x=propre(w,T+' époque '+e.n);ok(e.mods.every(m=>x.includes(ev(`esc(${JSON.stringify(m[1])})`))),T+' '+e.n+' : module absent');
      ok(e.mods.every(m=>H.prets[m[0]]||!x.includes(`hsOuvre('${m[0]}')`)),T+' '+e.n+' : module non codé cliquable');});
    ev(`hsOnglet('s')`);H.familles.forEach((f,i)=>{ev(`HSUI.fa=${i};render()`);const x=propre(w,T+' famille '+f.n);ok(f.mods.every(m=>x.includes(ev(`esc(${JSON.stringify(m[1])})`))),T+' '+f.n+' : module absent');});
    ev(`hsOnglet('h')`);
    for(const id of Object.keys(H.prets)){
      ev(lit('histoire/'+id+'.js'));const M=ev(`HISTMODS['${id}']`),L=[].concat(...M.parties.map(P=>P.ecrans));
      ok(JSON.stringify(L.map(e=>[e.id,e.t]))===JSON.stringify([].concat(...H.prets[id].parties.map(p=>p.ecrans))),id+' : catalogue et module différents');
      for(const hz in M.mots){const p=ev(`pinyinCheck(${JSON.stringify(hz.replace(/[，？！。《》]/g,''))},${JSON.stringify(M.mots[hz][3])},true)`);ok(p.ok,id+' pinyin '+hz+' '+M.mots[hz][3]+' : '+p.why);
        ok(M.mots[hz][3].split(' ').length===[...hz.replace(/[，？·！。《》]/g,'')].length,id+' syllabes de '+hz);}
      if(!tab){ev(`S.hist={};go('plan',{m:'${id}'})`);M.parties.forEach((P,k)=>{ev(`ctx.o=${k};render()`);const x=propre(w,id+' plan '+k);ok(P.ecrans.every(e=>x.includes(ev(`esc(${JSON.stringify(e.t)})`))),id+' plan : écran absent');});}
      ev(`go('lire',{m:'${id}',i:0})`);
      ok(D.body.classList.contains('exo'),id+' : la lecture doit être plein écran');
      const vus=new Set();
      for(let i=0;i<L.length;i++){
        const ou=`${T} ${id} ${L[i].id}`;h=propre(w,ou);ok(ev('ctx.i')===i,ou+' : mauvais écran');
        const nf=L[i].blocs.filter(b=>b.k==='fig').length;ok(compte(h,/class="hs-fig"/g)+compte(h,/hs-fr nu/g)===nf,ou+' : figures manquantes');
        {const G=[...D.querySelectorAll('.hs-loupe')];ok(G.length===compte(h,/class="hs-carte[" ]/g),ou+' : une carte sans bouton pour l’agrandir');
          G.forEach(b=>{const net=()=>D.getElementById('app').innerHTML.replace(/ (style|class|data-s)="[^"]*"/g,''),av=net();b.click();ok(!!D.querySelector('.hs-zoom .hz-s .hs-carte'),ou+' : la carte ne s’agrandit pas');ev('hsZ(1.5);hsZ(1.5)');ok(!!D.querySelector('.hs-carte.pres'),ou+' : zoom sans effet');ev('hsRange()');ok(!D.querySelector('.hs-zoom')&&net()===av&&!D.querySelector('.hs-carte [transform]'),ou+' : la carte ne reprend pas sa place');});}
        ok(compte(h,/class="hs-enc/g)===L[i].blocs.filter(b=>b.k==='enc').length,ou+' : encadrés manquants');
        [...D.querySelectorAll('.hs-mot,.hs-car-c')].forEach(b=>{const hz=b.textContent;vus.add(hz);b.click();const v=D.getElementById('hs-voile');ok(v&&v.querySelector('.h span').textContent===hz,ou+' : feuille de '+hz);
          ok(v&&v.querySelector('.py').textContent.replace(/\s/g,'')===M.mots[hz][3].replace(/\s/g,''),ou+' : pinyin de '+hz);
          ok(v&&!!v.querySelector('.hs-b1')===(M.mots[hz][2]==='m'),ou+' : bouton Garder de '+hz);ev('hsFerme()');});
        [...D.querySelectorAll('.hs-ville')].forEach(g=>{g.dispatchEvent(new w.MouseEvent('click',{bubbles:true}));const v=D.getElementById('hs-voile');ok(v&&v.querySelector('p').textContent.length>25,ou+' : ville '+g.getAttribute('aria-label'));ev('hsFerme()');});
        /* Sources : un bouton par passage relié, ou un seul en bas de l’écran si le module n’en a pas encore. */
        {const parPassage=L.some(e=>e.blocs.some(b=>b.s)),S=[...D.querySelectorAll('.hs-so')],q=L[i].blocs.filter(b=>b.s);ok(S.length===(parPassage?q.length:1),ou+' : boutons Sources');
          S.forEach((b,j)=>{b.click();const v=D.getElementById('hs-voile'),k=+((b.getAttribute('onclick').match(/\d+/)||[])[0]),n=parPassage?L[i].blocs[k].s.reduce((a,[t,x])=>a+(x.length||M.sources[t][1].length),0):M.sources.reduce((a,s)=>a+s[1].length,0);
            ok(v&&v.querySelectorAll('.hs-src a').length===n&&n>0&&[...v.querySelectorAll('.hs-src a')].every(l=>(M.sources[0][2]?/^https?:/:/^https:/).test(l.href)&&l.textContent.trim().length>3),ou+' : feuille des sources '+j);
            const t=v&&v.querySelector('.hs-tout');if(t){t.click();ok(D.querySelectorAll('#hs-voile .hs-src li').length===M.sources.length,ou+' : toutes les sources');}ev('hsFerme()');});}
        /* « Les deux Tibet » : trois vues, chaque zone dit son nom. */
        {const t=ev('hsTbFig()');if(t){[1,2,0].forEach(v=>{ev(`hsTb(${v})`);ok(D.querySelector('.hs-tb').dataset.v===String(v)&&D.querySelectorAll('.hs-tb-o [aria-pressed="true"]').length===1&&D.querySelectorAll('.hs-tb .nms text').length>3,ou+' : vue '+v);});
          t.z.forEach((z,j)=>{ev(`hsTbZ(${j})`);ok(D.querySelector('.hs-tb-n').textContent.includes(z[0])&&!/undefined/.test(D.querySelector('.hs-tb-n').textContent)&&D.querySelectorAll('.hs-tb .sel').length===1,ou+' : zone '+z[1]);const c=ev(`pinyinCheck(${JSON.stringify(z[0])},hsSyl(${JSON.stringify(z[2])}),true)`);ok(c.ok,'pinyin zone '+z[0]+' '+z[2]+' : '+c.why);});}}
        const g=ev('hsGlFig()');
        if(g){ok(g.tr.length===g.ans.length&&g.leg.length===g.ans.length&&g.tr.every(t=>/^M[ML Z0-9.\-]+$/.test(t)),ou+' : tracés');
          g.ans.forEach((a,j)=>{ev(`hsGlVa(${j})`);ok(D.querySelector('.hs-carte output').textContent===String(a)&&D.querySelector('.hs-gliss p').textContent===g.leg[j],ou+' : date '+a);});
          ev('hsGl(160)');ok(D.querySelector('#hs-gl .b').style.opacity==='1'&&D.querySelector('#hs-gl .a').style.opacity==='0.8',ou+' : fondu');ev('hsGlCale()');ok(ev('HS_GLP')===200,ou+' : calage');}
        ev('hsVa(1)');
        /* Pages de questions intercalées (diagexos.js les joue) : on les passe. */
        let z=0;while(ev('ctx.x')&&z++<5){ok(ev('ctx.i')===i&&!!D.querySelector('.hx-pause')&&!D.querySelector('.hs-fig'),ou+' : page de questions');ev('hsVa(1)');}
      }
      const hors=new Set([].concat(...L.map(e=>[].concat(...e.blocs.filter(b=>b.k==='fig'&&b.f.villes).map(b=>b.f.villes.map(c=>c[6]))))));
      ok(Object.keys(M.mots).every(z=>vus.has(z)||hors.has(z)),id+' : mot du lexique introuvable à l’écran — '+Object.keys(M.mots).filter(z=>!vus.has(z)&&!hors.has(z)));
      h=propre(w,T+' '+id+' sources');ok(h.includes('Module lu')&&compte(h,/<li( class="n")?>/g)===M.sources.length,id+' : fin et sources');
      ok(M.sources.every(s=>s[1].length&&s[1].every(u=>(s[2]?/^https?:\/\//:/^https:\/\//).test(u[1]))),id+' : lien de source');
      ok(ev(`hsEtat('${id}')`)==='lu',id+' : module non marqué lu');
      /* Garder un mot : une seule fois, au format du carnet. */
      const m=Object.keys(M.mots).find(z=>M.mots[z][2]==='m'&&!ev(`!!hsMotVoc(${JSON.stringify(z)})`));
      ev(`S.fav=[];ctx.i=0;render();hsMot(${JSON.stringify(m)});hsGarde(${JSON.stringify(m)});hsGarde(${JSON.stringify(m)});hsFerme()`);
      ok(ev('S.fav.length')===1&&ev('S.fav[0].hz')===m&&ev('normState(JSON.parse(JSON.stringify(S))).fav.length')===1,id+' : mot gardé');
      const E=JSON.parse(ev('JSON.stringify(S)'));E.hist[id]={i:4,lus:{},fini:0};
      const b=await monter(tab,E);
      /* Un module de Société se reprend depuis son plan ; un module d’Histoire, dès la page d’entrée. */
      if(b.w.eval(`hsEpoque('${id}')<0`))b.w.eval(`HSUI.onglet='s';HSUI.selS='${id}';`+(tab?'render()':`go('plan',{m:'${id}'})`));
      ok(b.w.eval(`hsEtat('${id}')`)==='cours'&&propre(b.w,id+' reprise').includes('Reprendre'),id+' : reprise');
      b.w.eval(`S.hist='abîmé';normState(S);render()`);propre(b.w,id+' état abîmé');b.w.close();
    }
    /* La petite frise : au bon endroit, avec les bonnes dates ; ouverte, elle liste les écrans datés. */
    for(const id of Object.keys(H.prets)){const per=H.prets[id].per;if(!per)continue;let n0=0;
      H.prets[id].parties.forEach(P=>{const L=P.ecrans.filter(e=>per[e[0]]);P.ecrans.forEach((e,j)=>{ev(`HS_RU.cle='';HS_RU.open=${j===0};go('lire',{m:'${id}',i:${n0+j}})`);const r=D.getElementById('hs-ru'),ou=T+' '+id+' '+e[0]+' : petite frise';
        ok(!!r===(L.length>1),ou);if(!r)return;ok(r.querySelectorAll('.o').length===L.length,ou+' traits');const c=r.querySelector(`[data-k="${n0+j}"]`);ok(!!c===!!per[e[0]],ou+' écran courant');if(c)ok(+c.querySelector('.rouge').style.opacity>0.9,ou+' trait rouge');
        if(j===0)ok(D.querySelectorAll('.hs-ru-l').length===L.length,ou+' ouverte');propre(w,ou);});n0+=P.ecrans.length;});ev('HS_RU.open=false');}
    /* La grande frise : chaque souverain, chaque événement, chaque État ; puis toutes les fiches. */
    ['data-frise.js','page-frise.js'].forEach(f=>{const x=D.createElement('script');x.textContent=lit(f);D.head.appendChild(x);});ev(`HSUI.onglet='h';view='home';ctx={};go('rouleau')`);propre(w,T+' rouleau');ok(ev('!!HR'),T+' : rouleau non monté');
    const F=ev('FRISE');
    for(const id of Object.keys(H.prets)){const x=ev(`JSON.stringify(HISTMODS['${id}'])`);for(const m of x.matchAll(/data-f=\\"([^"\\]+)\\"/g))ok(F.A[m[1]]!==undefined,id+' : fiche absente — '+m[1]);}
    F.S.forEach((s,k)=>{ev(`HR.choisir(${k})`);const p=D.querySelector('.hr-p').textContent;ok(p.includes(s[2])&&p.includes(s[8])&&(!s[9]||p.includes('Voir dans le cours')),T+' souverain '+s[2]);const c=ev(`pinyinCheck(${JSON.stringify(s[3])},${JSON.stringify(ev(`hsSyl(${JSON.stringify(s[4])})`))},true)`);ok(c.ok,'pinyin '+s[3]+' '+s[4]+' : '+c.why);});
    ev(`HR.mode('e')`);F.V.forEach((v,k)=>{ev(`HR.evt(${k})`);ok(D.querySelector('.hr-p').textContent.includes(v[4])&&D.querySelector('.hr-p').textContent.includes('Voir dans le cours'),T+' événement '+v[0]);});
    {const vus=new Set();for(let z=.86;z<=40;z*=1.05){ev(`HR.z=${z};HR.zl=0;HR.range()`);ev('HR.N.v.filter(o=>o.l>=0).map(o=>o.k)').forEach(k=>vus.add(k));}ok(vus.size===F.V.length,T+' : un événement ne s’affiche à aucun zoom — '+F.V.filter((v,k)=>!vus.has(k)).map(v=>v[0]));}
    ev('HR.ferme();back()');ok(!D.body.classList.contains('hs-rl')&&!ev('HR'),T+' : sortie du rouleau');
    for(const hz of Object.keys(F.A)){ev(`hsFiche(${JSON.stringify(hz)})`);const f=D.getElementById('hs-fiche');ok(f&&f.textContent.length>120&&!/undefined|NaN|null/.test(f.innerHTML),T+' fiche '+hz);}
    F.F.forEach(f=>{if(!f.z)return;const c=ev(`pinyinCheck(${JSON.stringify(f.z)},hsSyl(${JSON.stringify(f.p)}),true)`);ok(c.ok,'pinyin fiche '+f.z+' '+f.p+' : '+c.why);});
    ev('hsFermeFiche()');ok(!D.getElementById('hs-fiche'),T+' : la fiche ne se ferme pas');
    ok(!err.length,T+' : erreurs JS — '+err.slice(0,3).join(' | '));w.close();
  }
  console.log(`diaghist.js — ${n} contrôles. Échecs : ${echecs.length}`);[...new Set(echecs)].slice(0,30).forEach(e=>console.log(' ✗ '+e));process.exit(echecs.length?1:0);
})();
