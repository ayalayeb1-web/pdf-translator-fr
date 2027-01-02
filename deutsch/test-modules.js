const{chromium,devices}=require('playwright'),http=require('http'),fs=require('fs'),assert=require('assert');
// node deutsch/test-modules.js : ouvre et parcourt les modules spécialisés dans un iPhone simulé. Captures dans $TMPDIR/deutsch-test.
const R=__dirname,T=require('os').tmpdir()+'/deutsch-test';fs.mkdirSync(T+'/shots',{recursive:true});process.chdir(T);
(async()=>{
 const srv=http.createServer((q,r)=>{const f=R+(q.url==='/'?'/index.html':q.url);if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.png')?'image/png':'text/html; charset=utf-8'});r.end(fs.readFileSync(f))});
 await new Promise(r=>srv.listen(8126,r));
 const b=await chromium.launch(),errs=[];
 const tel=async()=>{
  const c=await b.newContext({...devices['iPhone 13'],defaultBrowserType:undefined,deviceScaleFactor:1,acceptDownloads:true});
  await c.addInitScript(()=>{navigator.canShare=undefined;window.__dit=[];speechSynthesis.getVoices=()=>[{name:'Anna',lang:'de-DE',voiceURI:'a'}];window.SpeechSynthesisUtterance=function(t){this.text=t};speechSynthesis.cancel=()=>{};speechSynthesis.speak=u=>{window.__dit.push(u.text);setTimeout(()=>u.onend&&u.onend(),10)}});
  const p=await c.newPage();p.setDefaultTimeout(5000);p.on('pageerror',e=>errs.push(e.message));p.on('console',m=>m.type()==='error'&&errs.push(m.text()));p.on('dialog',d=>d.accept());
  await p.goto('http://localhost:8126/');return p};
 const p=await tel(),large=async n=>assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),n);
 await p.click('[data-profil=elle]');await p.click('[data-onglet=lecons]');
 // fermé au départ : rien d'un module dans les séances, ni dans la liste des mots
 assert.equal(await p.locator('[data-module]').count(),0);await p.screenshot({path:'shots/50-ferme.png',fullPage:true});
 assert.deepEqual(await p.evaluate(()=>[MODULES.length,ERREURS,motsDe(P()).some(moduleDe),leconsDe(P()).some(l=>l.module),poolDuo().some(moduleDe)]),[4,[],false,false,false]);
 // un examen A2 réussi ouvre les modules, un examen raté non
 assert.deepEqual(await p.evaluate(()=>{const t=(...v)=>ouvert({metier:false,examens:{'a2-1':{lesen:{pts:v[0]},hoeren:{pts:v[1]},schreiben:{pts:v[2]},sprechen:{pts:v[3]}}}});return[t(12,12,12,15),t(20,20,20,14),ouvert({metier:false,examens:{}})]}),[true,false,false]);
 await p.click('[data-metier]');assert.equal(await p.locator('[data-module]').count(),4);
 for(const m of await p.evaluate(()=>MODULES.map(m=>m.id))){
  await p.click(`[data-module=${m}]`);await large(m);await p.screenshot({path:`shots/51-${m}.png`,fullPage:true});
  // chaque leçon s'ouvre et toutes ses réponses prévues sont acceptées
  assert.deepEqual(await p.evaluate(m=>LECONS.filter(l=>l.module===m).flatMap(l=>l.exercices).filter(e=>!solution(e).every(r=>juge(r,solution(e)).ok)||e.type==='qcm'&&e.autres.some(a=>juge(a,[e.reponse]).ok)).map(e=>e.id),m),[]);
  for(const l of await p.evaluate(m=>LECONS.filter(l=>l.module===m).map(l=>l.id),m)){await p.click(`[data-lecon="${l}"]`);await large(l);await p.screenshot({path:`shots/52-${l}.png`,fullPage:true});await p.click('[data-fermer]')}
  // chaque mise en situation, du début à la note
  for(const[ex,k]of await p.evaluate(m=>EXAMENS.filter(e=>e.module===m).flatMap(e=>e.parties.map(q=>[e.id,q.id])),m)){
   const n=ex+'-'+k;await p.click(`[data-xouvre="${ex}|${k}"]`);await p.screenshot({path:`shots/53-${n}-intro.png`});await p.click('[data-xdebut="1"]');
   const nb=await p.evaluate(()=>part().blocs.length);
   for(let i=0;i<nb;i++){
    await large(n+i);await p.screenshot({path:`shots/54-${n}-${i}.png`,fullPage:true});
    const v=await p.$('.tour .son');if(v){const a=await p.evaluate(()=>__dit.length);await v.click();await p.waitForFunction(a=>__dit.length>a,a)}
    for(const f of await p.$$('[data-xtxt]')){const id=await f.getAttribute('data-xtxt');await f.fill(await p.evaluate(id=>id[0]==='f'?champs(part())[+id.slice(1)].r.at(-1):part().blocs[+id.slice(1)].modele,id))}
    if(i<nb-1)await p.click('[data-xbloc="1"]');
   }
   await p.click('[data-xrendre]');await large(n);await p.screenshot({path:`shots/55-${n}.png`,fullPage:true});
   for(const i of await p.evaluate(()=>part().grille.map((g,i)=>i)))await p.click(`[data-xnote="${i}|5"]`);
   await p.click('[data-xvalide]');assert.deepEqual(await p.evaluate(()=>[X.pts,maxi(part())===X.pts]),[await p.evaluate(()=>15+champs(part()).length),true],n);
   await p.click('.btn[data-xquitte]');assert.equal(await p.evaluate(()=>mod),m);
  }
  await p.click('[data-retour]');
 }
 // les examens Goethe gardent leur barème et leur compte
 assert.deepEqual(await p.evaluate(()=>EXAMENS.filter(e=>!e.module).map(e=>e.parties.map(maxi).join())),['15,15,15,15','15,15,15,15','20,20,20,25','20,20,20,25','30,30,100,100']);
 assert.equal(await p.evaluate(()=>bilan(P()).examens),0);
 await p.click('[data-onglet=examens]');assert.equal(await p.locator('[data-xouvre*="fsp"],[data-xouvre*="sit-"]').count(),0);
 // ajouté aux séances, le module passe en premier, pour ce profil seulement
 await p.click('[data-onglet=lecons]');await p.click('[data-module=labor]');await p.click('[data-actif=labor]');
 assert.deepEqual(await p.evaluate(()=>{const c=composer(P(),30,motsDe(P()),jour(),leconsDe(P()));return[c.neufs.every(m=>moduleDe(m)==='labor'),c.lecon.module,motsDe(D.profils.lui).some(moduleDe)]}),[true,'labor',false]);
 // un mot commencé reste en révision après le retrait
 const id=await p.evaluate(()=>{const m=MOTS.find(m=>moduleDe(m)==='labor');P().cartes[m.id]={ef:2.5,rep:1,int:1,du:jour(),oublis:0};garde();return m.id});
 await p.click('[data-actif=labor]');assert.deepEqual(await p.evaluate(()=>motsDe(P()).filter(moduleDe).map(m=>m.id)),[id]);await p.click('[data-actif=labor]');
 await p.reload();assert.deepEqual(await p.evaluate(()=>[P().modules,P().metier]),[['labor'],true]);
 // échange entre téléphones ; module inconnu refusé ; sauvegarde d'avant l'étape 4 acceptée
 await p.click('[data-onglet=nous]');const[dl]=await Promise.all([p.waitForEvent('download'),p.click('[data-exporter]')]);await dl.saveAs('e5.json');
 const q=await tel();await q.click('[data-profil=lui]');await q.click('[data-onglet=nous]');await q.setInputFiles('#fichier','e5.json');await q.click('[data-confirmer]');
 assert.deepEqual(await q.evaluate(()=>[D.profils.elle.modules,Object.keys(D.profils.elle.examens['fsp-1']).length]),[['labor'],3]);
 const x=JSON.parse(fs.readFileSync('e5.json'));x.profils.elle.modules=['rien'];fs.writeFileSync('e6.json',JSON.stringify(x));await q.setInputFiles('#fichier','e6.json');await q.waitForTimeout(200);assert(!(await q.$('[data-confirmer]')));
 for(const k in x.profils){delete x.profils[k].modules;delete x.profils[k].metier}fs.writeFileSync('e7.json',JSON.stringify(x));await q.setInputFiles('#fichier','e7.json');await q.click('[data-confirmer]');
 await q.setViewportSize({width:320,height:640});await q.click('[data-onglet=lecons]');assert(await q.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));await q.screenshot({path:'shots/56-320.png',fullPage:true});
 assert.deepEqual(errs.filter(e=>!/ERR_|Failed to load/.test(e)),[]);console.log('OK');await b.close();process.exit(0);
})().catch(e=>{console.error(e);process.exit(1)});
