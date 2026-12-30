/* =====================================================================
   page-frise.js — le rouleau du temps (préfixe hr-).
   Chargée à la demande par page-histoire.js, avec data-frise.js et
   frise.css. Maquette validée par Ophélie le 30 décembre 2026.

   Un seul rouleau peint, où l’on zoome. L’échelle est la même à
   l’intérieur d’une époque ; les époques récentes sont élargies (B).
   Deux affichages : les souverains, ou les événements des modules.
   Quand plusieurs États coexistent (HR_ERES), on choisit celui dont on
   voit les souverains ; les autres souverains s’effacent.
   Téléphone tenu debout : tout l’écran est tourné d’un quart de tour.
   ===================================================================== */
'use strict';
const HR_B=[[-2100,-221,330],[-221,589,330],[589,1368,330],[1368,1912,330],[1912,1978,270],[1978,2026,270]];
const HR_TU=1860,HR_H=286,HR_ZMIN=.86,HR_ZMAX=40;
const HR_ERES=[[220,280,[['Wei','Wei'],['Shu','Shu'],['Wu','Wu']]],[290,589,[['Sud','Jin et Sud'],['Nord','Nord'],['Est','Nord-Est']]],[907,1271,[['Song','Song'],['Liao','Liao'],['Xia','Xia'],['Kin','Jin']]]];
const HR_COUL={bronze:'#3F6557',laque:'#4A1712',celadon:'#8FB39F',soie:'#DDAA32',papier:'#CDB98F',verre:'#28527A'};
/* Images du fond : fichier, année, largeur, hauteur, haut, masque, filtre. */
const HR_IM=[['ding',-1250,150,150,96,0,'sepia(.2) brightness(1.5)'],['os-inscrit',-1520,90,100,40,0,'sepia(.3) brightness(1.25)'],['armee-terre-cuite',-150,220,120,92,0,'sepia(.55) brightness(1.45)'],['zhang-qian',120,170,104,26,0,'brightness(1.12)'],['yungang-bouddha',480,130,126,16,0,'sepia(.35) brightness(1.2)'],['sogdien-chameau',760,190,122,24,0,'sepia(.3) brightness(1.4)'],['qingming-pont',1115,230,128,20,1,'brightness(1.5)'],['kubilai-chasse',1335,140,120,20,0,'brightness(1.28)'],['cite-interdite-ming',1500,130,150,10,0,'brightness(1.75)'],['muraille-jinshanling',1590,190,126,24,0,'sepia(.35) brightness(1.2)'],['banniere-bleue',1762,180,122,16,0,'brightness(1.08)'],['humen',1846,160,108,120,0,'sepia(.3) brightness(1.4)'],['4-mai-tiananmen',1919,190,116,112,0,'sepia(.55) brightness(1.2)'],['tiananmen-1949',1955,140,104,24,0,'sepia(.55) brightness(1.25)'],['shenzhen-2021',2012,220,136,100,1,'sepia(.2) brightness(1.12)'],['ouverture-2008',1998,120,96,22,0,'brightness(1.4)']];
const hrImg=n=>`img/histoire/frise/${n}.webp?v=${BUILD}`;
const hrAn=y=>y<0?'−'+(-y):String(y);
const hrAnL=y=>y<0?(-y)+' av.\u00a0J.\u2011C.':String(y);
const hrMod=m=>{const p=m&&hsPret(m[0]),e=p&&hsEcrans(m[0])[m[1]];return e?p.titre+'\u00a0: '+e[1]:'';};
function hrPor(i,cl){
  const F=window.FRISE,s=F.S[i],k=s[7];
  return k<0?`<span class="hr-por sceau ${cl||''}" lang="zh" aria-hidden="true">${s[3][0]}</span>`
    :`<span class="hr-por ${cl||''}" aria-hidden="true" style="background-size:${F.K*100}% ${F.L*100}%;background-position:${100*(k%F.K)/(F.K-1)}% ${100*Math.floor(k/F.K)/(F.L-1)}%"></span>`;
}
/* L’affichage est gardé quand on part lire un écran et qu’on revient. */
const HRS={m:'s',s:-1,e:-1,act:['Wei','Sud','Song'],z:0,ox:0};
let HR=null;

function vHsRouleau(){
  document.body.classList.add('hs','hs-rl');document.body.classList.remove('hs-lit');
  const F=window.FRISE;if(!F)return nothing('La frise n’est pas chargée : vérifiez la connexion.');
  const im=HR_IM.map(x=>`<div data-i="${x[1]}" data-w="${x[2]}" class="hr-im" style="top:${x[4]}px;width:${x[2]}px;height:${x[3]}px"><img class="m${x[5]}" src="${hrImg(x[0])}" alt="" loading="lazy" draggable="false" style="filter:${x[6]}"></div>`).join('');
  const ep=HC().epoques.map((e,i)=>`<i data-b="${i}" class="hr-ep" style="background:${HR_COUL[e.m]}"></i><button data-e="${i}" aria-label="${esc(e.n)}"><span class="hs-xw2 hl" lang="zh" style="top:16px">${e.z}</span><b class="hl" style="top:76px;font-size:18px">${esc(e.n)}</b></button>`).join('');
  const dy=F.D.map((d,i)=>{const t=[166,155,202][d[4]];return `<button class="d" data-d="${i}" aria-label="${esc(d[0])}, de ${hrAnL(d[2])} à ${hrAnL(d[3])}"><span class="enc ${['encre','or','jade'][d[4]]}" style="top:${t}px"></span><b class="hl c" style="top:${t+(d[4]===2?12:15)}px;font-size:${d[4]===2?13:15}px">${esc(d[0])} <span lang="zh">${d[1]}</span></b><span class="dt hl" style="top:${t+18}px;left:6px">${hrAn(d[2])}</span><span class="dt hl f" style="top:${t+18}px">${hrAn(d[3])}</span></button>`;}).join('');
  const so=F.S.map((s,i)=>`<button class="r" data-r="${i}" aria-label="${esc(s[2])}, ${esc(s[1])}, de ${hrAnL(s[5])} à ${hrAnL(s[6])}">${hrPor(i)}<b class="nm hl c" style="top:107px;font-size:15px">${esc(s[2])}</b><span class="enc ${i%2?'or':'encre'}" style="top:125px;height:12px"></span><span class="dt hl" style="top:138px;left:6px">${hrAn(s[5])}</span><span class="dt hl f" style="top:138px">${hrAn(s[6])}</span></button>`).join('');
  const ev=F.V.map((v,i)=>{const d=hrAn(v[1])+(v[2]===null?'':' à '+hrAn(v[2]));return `<button class="v" data-v="${i}" aria-label="${esc(v[0])}, ${d}"><b class="nm hl" style="top:0;font-size:15px">${esc(v[0])}</b>${v[2]===null?'<span class="pt"></span>':'<span class="enc rouge" style="top:19px;height:12px"></span>'}<span class="dt hl" style="top:${v[2]===null?20:33}px;left:${v[2]===null?20:0}px">${d}</span><i class="z"></i></button>`;}).join('');
  return `<div class="hr-f"><div id="hr" class="hr"><div class="hr-b"><button class="hs-rond" aria-label="Retour" onclick="back()">${ico('back')}</button><div class="hr-g"><h1>Le rouleau du temps<small></small></h1><div class="hr-et" role="group" aria-label="Quel État montrer"></div></div>
    <div class="hr-seg" role="group" aria-label="Ce que montre la frise"><button data-m="s" onclick="HR.mode('s')">Souverains</button><button data-m="e" onclick="HR.mode('e')">Événements</button></div>
    <button class="hr-nav" aria-label="Aller à une époque" onclick="HR.saute(event)"><span>${HC().epoques.map(e=>`<i>${hsMat(e.m)}</i>`).join('')}<u></u></span></button>
    <button class="hr-z" aria-label="Dézoomer" onclick="HR.loupe(.5)">−</button><button class="hr-z" aria-label="Zoomer" onclick="HR.loupe(2)">+</button></div>
    <div class="hr-c"><div class="hr-k"><div class="bois"></div><div class="pap"><div class="monts"></div>${im}${ep}${dy}${so}${ev}<canvas aria-hidden="true"></canvas></div><div class="bois"></div></div></div><div class="hr-p" role="dialog" aria-label="Fiche" hidden></div></div></div>`;
}

class HsRouleau{
  constructor(r){
    this.r=r;this.el=r.querySelector('.pap');this.c=r.querySelector('canvas');this.f=r.querySelector('.hr-nav u');this.pn=r.querySelector('.hr-p');this.mo=r.querySelector('.monts');
    const F=window.FRISE,q=s=>[...this.el.querySelectorAll(s)];
    this.N={i:q('[data-i]').map(n=>({n,y:+n.dataset.i,w:+n.dataset.w})),b:q('[data-b]').map(n=>({n,ab:HR_B[+n.dataset.b]})),e:q('[data-e]').map(n=>({n,ab:HR_B[+n.dataset.e]})),
      d:q('.d').map(n=>({n,ab:F.D[+n.dataset.d].slice(2,4),j:F.D[+n.dataset.d][4]===2,ch:F.D[+n.dataset.d][4]===1&&F.D.some(d=>d[4]===0&&d[2]<F.D[+n.dataset.d][2]&&d[3]>F.D[+n.dataset.d][2]),t:n.children})),
      r:q('.r').map(n=>{const k=+n.dataset.r,s=F.S[k];return {n,k,g:s[0],vr:[s[5],s[6]],ab:[s[5],s[6]],on:1,t:n.children};}),
      v:q('.v').map(n=>{const k=+n.dataset.v,v=F.V[k];return {n,k,i:v[3],p:v[2]!==null,ab:[v[1],v[2]===null?v[1]:v[2]],t:n.children,l:-1};})};
    this.q=HRS.m==='e'?1:0;this.z=1;this.ox=-10;this.zl=0;
    this.filtre();this.taille();
    if(HRS.z){this.z=HRS.z;this.ox=HRS.ox;this.pose();}
    else{const e=HR_B[Math.max(0,hsEpoque(hsCourant()))],b=HR_B[Math.min(HR_B.length-1,Math.max(0,hsEpoque(hsCourant()))+1)];this.vise(e[0],b===e?e[1]:e[0]<1912?(e[1]+Math.min(b[1],2026))/2:b[1],0);}
    this.barre();this.fiche();this.gestes();
    if(document.fonts&&document.fonts.ready)document.fonts.ready.then(()=>{if(HR!==this)return;for(const g of ['r','d','v'])this.N[g].forEach(o=>{o.nw=0;});this.zl=0;this.pose();});
  }
  /* ---- L’échelle ---- */
  U(y){let u=0;for(const [a,b,w] of HR_B){if(y<=b||b===2026)return u+(Math.max(y,a)-a)/(b-a)*w;u+=w;}return u;}
  Y(u){for(const [a,b,w] of HR_B){if(u<=w||b===2026)return a+Math.max(0,u)/w*(b-a);u-=w;}return 2026;}
  taille(){
    const r=this.r,w=r.parentNode.clientWidth||innerWidth,h=r.parentNode.clientHeight||innerHeight;this.wh=w+'x'+h;this.rot=h>w&&w<760;
    r.classList.toggle('rot',this.rot);r.style.width=(this.rot?h:w)+'px';r.style.height=(this.rot?w:h)+'px';r.style.left=(this.rot?w:0)+'px';
    const L=this.rot?h:w,H=this.rot?w:h;this.tab=H>=600;r.classList.toggle('tab',this.tab);r.classList.toggle('etroit',L<760);
    const c=r.querySelector('.hr-c'),k=r.querySelector('.hr-k'),bh=r.querySelector('.hr-b').offsetHeight||54;
    const cs=getComputedStyle(c),pl=parseFloat(cs.paddingLeft)||0,pr=parseFloat(cs.paddingRight)||0,g=(c.clientWidth||L)-pl-pr;
    const sc=Math.max(.7,Math.min(1.75,(H-bh-(this.tab?250:6))/(HR_H+40)));this.sc=sc;
    this.W=Math.floor(g/sc)-64;this.el.style.width=this.W+'px';k.style.transform='scale('+sc+')';k.style.left=pl+'px';c.style.height=Math.ceil((HR_H+40)*sc)+'px';
    r.querySelector('h1 small').textContent=this.rot?'Tournez votre téléphone':'Pincez pour zoomer';
    const cv=this.c;cv.width=this.W*2;cv.height=66;
  }
  loc(v){const r=this.el.getBoundingClientRect();return this.rot?(v.clientY-r.top)/(r.height||1)*this.W:(v.clientX-r.left)/(r.width||1)*this.W;}
  gestes(){
    const e=this.el,P=new Map();let mv=0,x0=0,tg=null;
    e.addEventListener('pointerdown',v=>{cancelAnimationFrame(this.an);P.set(v.pointerId,this.loc(v));if(P.size===1){mv=0;tg=v.target.closest('button');}x0=this.loc(v);try{e.setPointerCapture(v.pointerId);}catch(_){}});
    e.addEventListener('pointermove',v=>{if(!P.has(v.pointerId))return;const x=this.loc(v),p=P.get(v.pointerId);
      if(P.size===1){this.ox-=x-p;mv+=Math.abs(x-p);P.set(v.pointerId,x);}
      else{const A=[...P.values()],o=Math.abs(A[0]-A[1]);P.set(v.pointerId,x);const C=[...P.values()],n=Math.abs(C[0]-C[1]);mv=99;if(o>8)this.zoom((C[0]+C[1])/2,n/o);this.ox-=((C[0]+C[1])-(A[0]+A[1]))/2;}
      this.pose();});
    const up=v=>{if(!P.has(v.pointerId))return;P.delete(v.pointerId);if(v.type!=='pointerup'||mv>=7){if(P.size)mv=99;return;}
      if(tg)this.touche(tg);else if(this.z<2.4){const E=HR_B.find(q=>this.Y((this.ox+x0)/this.z)<=q[1])||HR_B[5];this.vise(E[0],E[1],1);}};
    e.addEventListener('pointerup',up);e.addEventListener('pointercancel',up);
    /* Au clavier, le bouton envoie un clic sans doigt ni souris. */
    e.addEventListener('click',v=>{if(v.detail===0){const b=v.target.closest('button');if(b)this.touche(b);}});
    e.addEventListener('wheel',v=>{v.preventDefault();if(Math.abs(v.deltaX)>Math.abs(v.deltaY))this.ox+=v.deltaX;else this.zoom(this.loc(v),Math.exp(-v.deltaY/320));this.pose();},{passive:false});
  }
  touche(b){
    const d=b.dataset;
    if(d.v!==undefined)return this.evt(+d.v);
    if(d.r!==undefined)return this.choisir(+d.r);
    const a=d.e!==undefined?HR_B[+d.e]:window.FRISE.D[+d.d].slice(2,4);
    if(d.d!==undefined){const g={'辽':'Liao','金':'Kin','宋':'Song','晋':'Sud'}[window.FRISE.D[+d.d][1]];if(g)this.etat(g,1);}
    this.vise(a[0],a[1],1);
  }
  /* ---- Se déplacer ---- */
  zoom(x,k){const z=Math.min(HR_ZMAX,Math.max(HR_ZMIN,this.z*k));this.ox=(this.ox+x)*z/this.z-x;this.z=z;}
  loupe(k){const w=this.W/2,z=Math.min(HR_ZMAX,Math.max(HR_ZMIN,this.z*k));this.vole(z,(this.ox+w)*z/this.z-w);}
  vise(a,b,an){const u=this.U(a),w=Math.max(.5,this.U(b)-u),z=Math.min(HR_ZMAX,Math.max(HR_ZMIN,this.W*.9/w)),ox=(u+w/2)*z-this.W/2;if(an)this.vole(z,ox);else{this.z=z;this.ox=ox;this.pose();}}
  vole(z,ox){const z0=this.z,c0=(this.ox+this.W/2)/z0,c1=(ox+this.W/2)/z,t0=performance.now(),D=matchMedia('(prefers-reduced-motion: reduce)').matches?1:650;cancelAnimationFrame(this.an);
    const f=t=>{let p=Math.max(0,Math.min(1,(t-t0)/D));p=p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;this.z=z0*Math.pow(z/z0,p);const c=c0+(c1-c0)*(Math.abs(z/z0-1)<1e-6?p:(1-Math.pow(z0/z,p))/(1-z0/z));this.ox=c*this.z-this.W/2;this.pose();if(t-t0<D&&HR===this)this.an=requestAnimationFrame(f);};this.an=requestAnimationFrame(f);}
  saute(v){const r=v.currentTarget.getBoundingClientRect(),x=v.detail===0?.5:this.rot?(v.clientY-r.top)/r.height:(v.clientX-r.left)/r.width,E=HR_B[Math.max(0,Math.min(5,Math.floor(x*6)))];this.vise(E[0],E[1],1);}
  /* ---- Ce qu’on montre ---- */
  mode(m){if(m===HRS.m)return;HRS.m=m;HRS.s=HRS.e=-1;this.fiche();this.barre();cancelAnimationFrame(this.aq);
    const a=this.q,b=m==='e'?1:0,t0=performance.now(),D=matchMedia('(prefers-reduced-motion: reduce)').matches?1:320,f=t=>{const p=Math.max(0,Math.min(1,(t-t0)/D));this.q=a+(b-a)*p;this.pose();if(p<1&&HR===this)this.aq=requestAnimationFrame(f);};this.aq=requestAnimationFrame(f);}
  etat(g,sans){const i=HR_ERES.findIndex(e=>e[2].some(x=>x[0]===g));if(i<0)return;if(HRS.act[i]!==g){HRS.act[i]=g;HRS.s=-1;this.filtre();this.fiche();}this.ec='';
    const L=window.FRISE.S.filter(s=>s[0]===g);if(sans)this.pose();else this.vise(Math.min(...L.map(s=>s[5])),Math.max(...L.map(s=>s[6])),1);}
  /* Un souverain sans groupe s’affiche toujours, mais laisse la place à l’État choisi. */
  filtre(){const A=this.N.r.filter(o=>o.g&&HRS.act.includes(o.g));
    for(const o of this.N.r){o.ab=o.vr.slice();o.on=!o.g||HRS.act.includes(o.g);if(o.g)continue;for(const x of A){if(x.vr[0]<=o.ab[0]&&x.vr[1]>o.ab[0])o.ab[0]=x.vr[1];else if(x.vr[1]>=o.ab[1]&&x.vr[0]<o.ab[1])o.ab[1]=x.vr[0];}if(o.ab[1]-o.ab[0]<1)o.on=false;}}
  choisir(k){const s=window.FRISE.S[k];HRS.s=k;HRS.e=-1;if(s[0])this.etatDe(s[0]);this.fiche();const w=this.W-(this.tab?0:350/this.sc),c=(this.U(s[5])+this.U(s[6]))/2,z=Math.max(this.z,Math.min(HR_ZMAX,96/(this.U(s[6])-this.U(s[5]))));this.vole(z,c*z-w/2);}
  etatDe(g){const i=HR_ERES.findIndex(e=>e[2].some(x=>x[0]===g));if(i>=0&&HRS.act[i]!==g){HRS.act[i]=g;this.filtre();this.ec='';}}
  evt(k){const v=window.FRISE.V[k];HRS.e=k;HRS.s=-1;this.fiche();const w=this.W-(this.tab?0:350/this.sc),c=(this.U(v[1])+this.U(v[2]===null?v[1]:v[2]))/2;this.vole(this.z,c*this.z-w/2);}
  ferme(){HRS.s=HRS.e=-1;this.fiche();}
  barre(){this.r.querySelectorAll('.hr-seg button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===HRS.m));}
  fiche(){
    const F=window.FRISE,s=F.S[HRS.s],v=F.V[HRS.e],p=this.pn;
    this.N.r.forEach(o=>o.n.classList.toggle('sel',o.k===HRS.s));this.N.v.forEach(o=>o.n.classList.toggle('sel',o.k===HRS.e));
    p.hidden=!s&&!v;this.r.classList.toggle('pan',!!(s||v));if(!s&&!v){p.innerHTML='';return;}
    const m=s?s[9]:v[6],t=hrMod(m),x=`<button class="hs-rond" aria-label="Fermer la fiche" onclick="HR.ferme()">${ico('close')}</button>`;
    const c=(s?hsArticle(s[10]):'')+(s&&F.C[s[7]]&&F.C[s[7]][0]?hsCredit(F.C[s[7]]):'');
    p.innerHTML=x+(s?`<div class="hr-id"><div class="h">${hrPor(HRS.s,'g')}<div><b>${esc(s[2])}</b><span lang="zh">${esc(s[3])}</span> <i>${hsPy(s[4])}</i></div></div><strong>${esc(s[1])}, ${hrAnL(s[5])} à ${hrAnL(s[6])}</strong></div>`
      :`<div class="hr-id">${v[5]?`<img src="img/histoire/${v[5]==='kang'?'frise':'oeuvres'}/${v[5]}.webp?v=${BUILD}" alt="">`:''}<b class="${v[5]?'':'l'}">${esc(v[0])}</b><strong>${hrAnL(v[1])}${v[2]===null?'':' à '+hrAnL(v[2])}</strong></div>`)
      +`<p>${esc(s?s[8]:v[4])}</p><div class="hr-l">${t?`<button class="hs-b1" onclick="hsLire('${m[0]}',${m[1]})">Voir dans le cours</button><small>${esc(t)}</small>`:''}${c}</div>`;
    p.scrollTop=0;
  }
  /* Les événements sur trois lignes : les plus importants d’abord, les autres quand il y a la place. */
  range(){const z=this.z;if(Math.abs(z/(this.zl||1e-9)-1)<.004)return;this.zl=z;const L=[[],[],[]];
    for(const o of this.N.v.slice().sort((a,b)=>a.i-b.i||a.ab[0]-b.ab[0])){if(!o.nw){o.n.style.display='block';o.nw=Math.max(o.t[0].offsetWidth,o.t[2].offsetWidth+o.t[2].offsetLeft)||90;o.t[3].style.width=o.nw+'px';}
      const x=this.U(o.ab[0])*z,r=Math.max(this.U(o.ab[1])*z,x+o.nw)+16,pl=o.l;o.l=-1;if(z<(o.i===3?2.6:o.i===2?1.25:0))continue;
      for(const k of (pl>=0?[pl,0,1,2]:[(o.k+1)%3,(o.k+2)%3,o.k%3]))if(L[k].every(q=>r<=q[0]||x>=q[1])){o.l=k;L[k].push([x,r]);break;}}}
  pose(){
    const z=this.z,W=this.W,T=HR_TU*z,cl=(v,a,b)=>Math.max(a,Math.min(b,v));this.ox=T<W?(T-W)/2:cl(this.ox,-14,T-W+14);
    const ox=this.ox,X=y=>this.U(y)*z-ox,N=this.N,q=this.q,fe=cl((2.7-z)/.8,0,1)*(1-q);HRS.z=z;HRS.ox=ox;if(q>0)this.range();
    const set=(n,on)=>{n.style.display=on?'block':'none';};
    this.mo.style.backgroundPositionX=(-ox*.45)+'px';
    for(const o of N.i){const x=X(o.y),f=cl((5-z)/1.6,0,1),on=f>0&&x>-o.w&&x<W+o.w;set(o.n,on);if(on){o.n.style.transform='translateX('+(x-o.w/2)+'px) scale('+Math.min(1,.25+z*.8)+')';o.n.style.opacity=f*(1-q*.72);}}
    for(const o of N.b){const x=X(o.ab[0]);o.n.style.transform='translateX('+x+'px)';o.n.style.width=(X(o.ab[1])-x)+'px';}
    for(const o of N.e){const x=X(o.ab[0]),r=X(o.ab[1]),on=fe>0&&r>0&&x<W;set(o.n,on);if(on){o.n.style.transform='translateX('+cl(16,x+16,Math.max(x+16,r-210))+'px)';o.n.style.opacity=fe;}}
    for(const o of N.d){const x=X(o.ab[0]),r=X(o.ab[1]),w=r-x,on=r>-20&&x<W+20;set(o.n,on);if(!on)continue;o.n.style.transform='translateX('+x+'px)';
      const t=o.t,l=Math.max(0,x)-x,h=Math.min(W,r)-x;if(!o.nw){t[1].style.display='';o.nw=t[1].offsetWidth||60;}const nw=o.nw;t[0].style.width=w+'px';
      t[1].style.left=cl((l+h)/2,Math.min(w/2,nw/2+44),Math.max(w/2,w-nw/2-44))+'px';t[1].style.display=w>nw+(o.j?4:-6)?'':'none';
      t[2].style.display=t[3].style.display=w>nw+92&&!o.j?'':'none';if(o.ch)t[2].style.display='none';t[3].style.left=(w-6)+'px';}
    for(const o of N.r){const x=X(o.ab[0]),r=X(o.ab[1]),w=r-x,on=o.on&&w>=30&&r>-60&&x<W+60&&z>2.35&&q<1;set(o.n,on);if(!on)continue;o.n.style.transform='translateX('+x+'px)';o.n.style.opacity=cl((w-28)/10,0,1)*cl((z-2.3)/.6,0,1)*(1-q);
      const t=o.t,d=cl(w-7,24,84),p=t[0].style;p.width=p.height=d+'px';p.left=(w/2-d/2)+'px';p.top=(100-d)+'px';if(!o.nw){t[1].style.display='';o.nw=t[1].offsetWidth||50;}
      t[1].style.left=w/2+'px';t[1].style.display=w>o.nw+4?'':'none';t[2].style.width=w+'px';const e=w>(o.vr[0]<0?104:88);t[3].style.display=e&&o.ab[0]===o.vr[0]?'':'none';t[4].style.display=e&&o.ab[1]===o.vr[1]?'':'none';t[4].style.left=(w-6)+'px';}
    for(const o of N.v){const x=X(o.ab[0]),w=Math.max(X(o.ab[1])-x,14),on=q>0&&o.l>=0&&x<W+20&&Math.max(x+w,x+(o.nw||0))>-20;set(o.n,on);if(!on)continue;o.n.style.transform='translate('+x+'px,'+(12+o.l*48)+'px)';o.n.style.opacity=q;
      if(o.p){o.t[1].style.width=w+'px';o.t[0].style.left=o.t[2].style.left=o.t[3].style.left=cl(10-x,0,Math.max(0,w-(o.nw||0)))+'px';}}
    this.regle(X);
    const a=cl(ox/T,0,1),b=cl((ox+W)/T,0,1);this.f.style.left=a*100+'%';this.f.style.width=Math.max(4,(b-a)*100)+'%';
    /* Le choix de l’État n’apparaît que là où il a un sens. */
    const y=this.Y((ox+W/2)/z),E=HRS.m==='s'&&z>2.6?HR_ERES.findIndex(e=>y>=e[0]&&y<=e[1]):-1,ec=E+(E<0?'':HRS.act[E]);
    if(ec!==this.ec){this.ec=ec;const g=this.r.querySelector('.hr-et');this.r.classList.toggle('choix',E>=0);g.innerHTML=E<0?'':HR_ERES[E][2].map(x=>`<button aria-pressed="${HRS.act[E]===x[0]}" onclick="HR.etat('${x[0]}')">${x[1]}</button>`).join('');}
  }
  regle(X){
    const g=this.c.getContext&&this.c.getContext('2d');if(!g)return;const w=this.W,z=this.z,h=33;
    g.setTransform(2,0,0,2,0,0);g.clearRect(0,0,w,h);g.font='700 13px Quicksand, sans-serif';g.textAlign='center';g.fillStyle=g.strokeStyle='#4A3512';
    const P=[[1000,200],[500,100],[200,50],[100,20],[50,10],[20,5],[10,2],[5,1],[2,1],[1,1]];let last=-99;
    for(const [a,b] of HR_B){const pp=(this.U(b)-this.U(a))/(b-a)*z;let s=P[0];for(const q of P)if(q[0]*pp>=66)s=q;
      for(let y=Math.ceil(Math.max(a,this.Y(Math.max(0,this.ox/z))-s[0])/s[1])*s[1];y<=b;y+=s[1]){const x=X(y);if(x>w+30)break;if(x<-30)continue;const M=y%s[0]===0;if(!M&&s[1]*pp<4)continue;
        g.globalAlpha=M?1:.55;g.lineWidth=M?1.8:1;g.beginPath();g.moveTo(x,0);g.lineTo(x,M?11:6);g.stroke();
        if(M&&x-last>44&&x>14&&x<w-14){g.globalAlpha=1;g.fillText(hrAn(y||1),x,25);last=x;}}}
  }
}
/* Après chaque dessin (appelé par hsMonte). */
function hrMonte(){
  const r=document.getElementById('hr');
  if(!r){if(HR)cancelAnimationFrame(HR.an);HR=null;document.body.classList.remove('hs-rl');return;}
  HR=new HsRouleau(r);
  if(typeof ResizeObserver==='function')new ResizeObserver(hrRetaille).observe(r.parentNode);
}
window.addEventListener('resize',()=>hrRetaille());
function hrRetaille(){
  if(!HR)return;const p=HR.r.parentNode;if(!p.isConnected||p.clientWidth+'x'+p.clientHeight===HR.wh)return;
  const c=(HR.ox+HR.W/2)/HR.z;HR.taille();HR.ox=c*HR.z-HR.W/2;HR.pose();
}
