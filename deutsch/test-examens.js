const{chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),assert=require('assert');
// node deutsch/test-examens.js : passe les examens blancs dans un iPhone simulé, avec une voix simulée. Captures dans $TMPDIR/deutsch-test.
const R=__dirname,T=require('os').tmpdir()+'/deutsch-test';fs.mkdirSync(T+'/shots',{recursive:true});process.chdir(T);
(async()=>{
 const srv=http.createServer((q,r)=>{const f=R+(q.url.split('?')[0]==='/'?'/index.html':q.url.split('?')[0]);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.png')?'image/png':'text/html; charset=utf-8'});r.end(fs.readFileSync(f))});
 await new Promise(r=>srv.listen(8125,r));
 const b=await chromium.launch(),errs=[],dev={...devices['iPhone 13'],defaultBrowserType:undefined,deviceScaleFactor:1};
 const tel=async()=>{
  const c=await b.newContext({...dev,acceptDownloads:true});
  await c.addInitScript(()=>{
   navigator.canShare=undefined;window.__dit=[];
   speechSynthesis.getVoices=()=>window.__sansvoix?[]:[{name:'Anna',lang:'de-DE',voiceURI:'a'},{name:'Markus',lang:'de-DE',voiceURI:'m'}];
   window.SpeechSynthesisUtterance=function(t){this.text=t};speechSynthesis.cancel=()=>{};
   speechSynthesis.speak=u=>{window.__dit.push([u.text,u.voice&&u.voice.name]);setTimeout(()=>window.__panne?u.onerror&&u.onerror({error:'x'}):u.onend&&u.onend(),20)};
  });
  const p=await c.newPage();p.setDefaultTimeout(5000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
  await p.goto('http://localhost:8125/');return[c,p]};
 const[,p]=await tel();p.on('dialog',d=>d.accept());
 await p.click('[data-profil=elle]');await p.click('[data-onglet=examens]');await p.screenshot({path:'shots/40-examens.png',fullPage:true});
 const large=async n=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),n);
 const score=()=>p.evaluate(()=>X.pts);
 // un examen entier, tout juste
 const joue=async ex=>{
  for(const k of ex!=='a1-1'&&ex!=='a1-2'?['lesen','hoeren','schreiben','sprechen']:['hoeren','lesen','schreiben','sprechen']){
   const n=`${ex}-${k}`;await p.click(`[data-xouvre="${ex}|${k}"]`);if(ex==='a1-1')await p.screenshot({path:`shots/41-${k}-intro.png`});
   await p.click('[data-xdebut="1"]');const nb=await p.evaluate(()=>part().blocs.length);
   for(let i=0;i<nb;i++){
    await large(n+i);if(ex!=='a1-2')await p.screenshot({path:`shots/42-${n}-${i}.png`,fullPage:true});
    if(k==='hoeren'||k==='lesen')for(const[c,r]of await p.evaluate(()=>questions(part()).filter(({c})=>c.startsWith(X.b+'.')).map(({q,c})=>[c,q.r])))await p.click(`[data-xrep="${c}|${r}"]`);
    if(k==='schreiben')for(const f of await p.$$('[data-xtxt]')){
     const id=await f.getAttribute('data-xtxt');
     await f.fill(await p.evaluate(id=>id[0]==='f'?part().blocs[X.b].champs.filter(c=>c.r)[+id.slice(1)].r[0]:part().blocs[+id.slice(1)].modele,id))}
    if(i<nb-1)await p.click('[data-xbloc="1"]');
   }
   await p.click('[data-xrendre]');
   if(k==='schreiben'||k==='sprechen'){
    await large(n);if(ex!=='a1-2')await p.screenshot({path:`shots/43-${n}.png`,fullPage:true});
    assert(await p.$('[data-xvalide]:disabled'));
    for(const[i,v]of await p.evaluate(()=>part().grille.map((g,i)=>[i,g.n[0][0]])))await p.click(`[data-xnote="${i}|${v}"]`);
    await p.click('[data-xvalide]');
   }
   await large(n);if(n==='a1-1-hoeren')await p.screenshot({path:'shots/44-corrige.png',fullPage:true});
   assert.equal(await score(),ex[0]==='b'?k==='lesen'||k==='hoeren'?30:100:ex[1]==='1'?15:k==='sprechen'?25:20,n);await p.click('.btn[data-xquitte]');
  }};
 await joue('a1-1');await joue('a2-1');await joue('a2-2');
 assert.deepEqual(await p.evaluate(()=>['a1-1','a2-1','a2-2'].map(i=>bilanExamen(EXAMENS.find(e=>e.id===i),P().examens[i]))),[{total:100,ok:true},{total:100,ok:true},{total:100,ok:true}]);
 await p.screenshot({path:'shots/45-fait.png',fullPage:true});
 // seuils officiels : 60 sur 100 ; en A2, l'écrit sous 45 ou l'oral sous 15 fait échouer
 assert.deepEqual(await p.evaluate(()=>{
  const t=(n,...v)=>{const f={};['hoeren','lesen','schreiben','sprechen'].forEach((k,i)=>f[k]={pts:v[i]});const b=bilanExamen(EXAMENS.find(e=>e.niveau===n),f);return[b.total,b.ok]};
  return[t('A1',9,9,9,9),t('A1',9,9,9,8),t('A2',20,20,20,14.5),t('A2',12,12,11,25),t('A2',12,12,12,15)]}),[[60,true],[58,false],[90,false],[69,false],[60,true]]);
 // B1 : quatre modules notés chacun sur 100, seuil à 60 ; un contenu noté zéro annule tout le Teil
 await joue('b1-1');assert.equal(await p.locator('text=100 sur 100, au-dessus du seuil').count(),1);await p.screenshot({path:'shots/49-b1.png',fullPage:true});
 assert.deepEqual(await p.evaluate(()=>{const e=EXAMENS.find(e=>e.id==='b1-1'),[l]=e.parties;return[surCent(e,l,18),surCent(e,l,17),/en dessous/.test(bilanModules(e,{lesen:{pts:17}})),/en dessous/.test(bilanModules(e,{lesen:{pts:18}}))]}),[60,57,true,false]);
 await p.click('[data-xouvre="b1-1|schreiben"]');await p.click('[data-xdebut="0"]');await p.click('[data-xbloc="1"]');await p.click('[data-xbloc="1"]');await p.click('[data-xrendre]');
 for(const[i,v]of await p.evaluate(()=>part().grille.map((g,i)=>[i,i?g.n[0][0]:0])))await p.click(`[data-xnote="${i}|${v}"]`);
 await p.click('[data-xvalide]');assert.equal(await score(),60);await p.click('.btn[data-xquitte]');
 // trois personnes, trois voix différentes (ici deux voix, la troisième plus grave), noms dans la transcription
 await p.click('[data-xouvre="b1-1|hoeren"]');await p.click('[data-xdebut="0"]');for(let i=0;i<3;i++)await p.click('[data-xbloc="1"]');
 await p.evaluate(()=>{window.__dit=[];const f=speechSynthesis.speak;window.__ton=[];speechSynthesis.speak=u=>{window.__ton.push(u.voice.name+(u.pitch||1));f(u)}});
 await p.click('[data-xjoue="3.0"]');assert.deepEqual(await p.evaluate(()=>[...new Set(window.__ton)]),['Anna1','Markus1','Anna0.7']);
 await p.click('[data-xrendre]');assert(await p.$('text=Frau Keller : Ehrlich gesagt'));await p.click('.btn[data-xquitte]');
 // écoute : deux voix, deux fois au plus, une panne n'est pas comptée
 const E='[data-xjoue="0.0"]',texte=t=>p.waitForFunction(t=>document.querySelector('[data-xjoue="0.0"]').textContent===t,t);
 await p.click('[data-xouvre="a1-2|hoeren"]');await p.click('[data-xdebut="1"]');await p.evaluate(()=>{window.__dit=[];window.__panne=true});
 await p.click(E);await p.waitForSelector('text=pas comptée');await texte('Écouter (2 fois)');
 await p.evaluate(()=>{window.__panne=false;window.__dit=[]});
 await p.click(E);await texte('Écouter (1 fois)');assert.deepEqual(await p.evaluate(()=>window.__dit.map(x=>x[1])),['Anna','Markus']);
 await p.click(E);await texte('Écoutes terminées');assert(await p.$(E+':disabled'));
 // coupure : réponses et écoutes gardées ; puis le temps s'écoule
 await p.click('[data-xrep="0.0.0|0"]');await p.reload();await p.click('[data-onglet=examens]');await p.screenshot({path:'shots/46-reprise.png'});await p.click('[data-xreprend]');
 assert.equal(await p.getAttribute('[data-xrep="0.0.0|0"]','aria-pressed'),'true');assert(await p.$(E+':disabled'));
 await p.evaluate(()=>{X.fin=Date.now()-1});await p.waitForSelector('text=Correction');
 assert.equal(await p.evaluate(()=>P().encours),null);assert((await score())<=1);await p.click('.btn[data-xquitte]');
 // recommencer garde le premier essai ; sans chronomètre, rien n'est enregistré
 const prem=await p.evaluate(()=>P().examens['a1-2'].hoeren.prem);await joue('a1-2');
 assert.deepEqual(await p.evaluate(()=>[P().examens['a1-2'].hoeren.pts,P().examens['a1-2'].hoeren.prem]),[15,prem]);
 await p.click('[data-xouvre="a1-2|lesen"]');await p.click('[data-xdebut="0"]');await p.click('[data-xbloc="1"]');await p.click('[data-xbloc="1"]');await p.click('[data-xrendre]');
 assert(await p.$('text=pas enregistré'));assert.equal(await p.evaluate(()=>P().examens['a1-2'].lesen.pts),15);await p.click('.btn[data-xquitte]');
 // texte tapé : compteur de mots, gardé après une interruption
 await p.click('[data-xouvre="a2-1|schreiben"]');await p.click('[data-xdebut="1"]');await p.fill('textarea','Hallo Lea, ich komme später.');assert.equal(await p.textContent('#mots0'),'5 mots');
 await p.click('[aria-label=Quitter]');await p.click('[data-xreprend]');assert.equal(await p.inputValue('textarea'),'Hallo Lea, ich komme später.');await p.click('[aria-label=Quitter]');
 // échange entre téléphones ; un résultat impossible est refusé
 await p.click('[data-onglet=nous]');await p.screenshot({path:'shots/47-nous.png'});
 const[dl]=await Promise.all([p.waitForEvent('download'),p.click('[data-exporter]')]);await dl.saveAs('e3.json');
 const[,q]=await tel();q.on('dialog',d=>d.accept());await q.click('[data-profil=lui]');await q.click('[data-onglet=nous]');
 await q.setInputFiles('#fichier','e3.json');await q.click('[data-confirmer]');
 assert.deepEqual(await q.evaluate(()=>[D.profils.elle.examens['a1-2'].lesen.pts,D.profils.elle.encours,D.actif]),[15,null,'lui']);
 const x=JSON.parse(fs.readFileSync('e3.json'));x.profils.elle.examens['a1-1'].lesen.pts=16;fs.writeFileSync('e4.json',JSON.stringify(x));
 await q.setInputFiles('#fichier','e4.json');await q.waitForTimeout(200);assert(!(await q.$('[data-confirmer]')));
 // petit écran ; sans voix allemande, textes affichés et pas d'épreuve notée
 await q.evaluate(()=>{window.__sansvoix=true;chargeVoix()});await q.setViewportSize({width:320,height:640});await q.click('[data-onglet=examens]');await q.screenshot({path:'shots/48-320.png'});
 assert(await q.evaluate(()=>[...document.querySelectorAll('nav button')].every(b=>b.scrollWidth<=b.clientWidth+1)&&document.documentElement.scrollWidth<=innerWidth));
 await q.click('[data-xouvre="a1-1|hoeren"]');assert(!(await q.$('[data-xdebut="1"]')));await q.click('[data-xdebut="0"]');assert(await q.$('text=Die Apotheke ist neben der Post'));
 assert.deepEqual(errs.filter(e=>!/ERR_|Failed to load/.test(e)),[]);console.log('OK');await b.close();process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
